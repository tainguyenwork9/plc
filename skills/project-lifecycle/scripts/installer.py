"""Conservative, local PLC skill installer. No upstream downloads or hooks."""

import hashlib
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re


SOURCE = Path(__file__).resolve().parents[1]
HOST_PATHS = {"codex": Path(".agents/skills"), "claude": Path(".claude/skills")}
INVENTORY = ".plc-install.json"
VERSION = "1.1.0-dev"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def destination(root, host, scope):
    if host not in HOST_PATHS:
        raise ValueError(
            f"Unsupported host: {host}; supported: {', '.join(HOST_PATHS)}"
        )
    if scope not in ("project", "user"):
        raise ValueError(f"Unsupported scope: {scope}")
    if scope == "project" and not root.is_dir():
        raise ValueError(f"Project root must exist: {root}")
    base = root if scope == "project" else Path.home()
    target = base / HOST_PATHS[host] / "project-lifecycle"
    for part in [
        base,
        *[
            base.joinpath(*target.relative_to(base).parts[:i])
            for i in range(1, len(target.relative_to(base).parts) + 1)
        ],
    ]:
        if part.is_symlink() or (hasattr(part, "is_junction") and part.is_junction()):
            raise ValueError(f"Link in destination: {part}")
    return target


def source_files():
    return {
        str(p.relative_to(SOURCE)).replace("\\", "/"): p.read_bytes()
        for p in SOURCE.rglob("*")
        if p.is_file() and not p.is_symlink() and "__pycache__" not in p.parts
    }


def inventory_path(target):
    return target / INVENTORY


def load_inventory(target):
    path = inventory_path(target)
    if not path.is_file() or path.is_symlink():
        raise ValueError(f"Not a managed installation: {target}")
    value = json.loads(path.read_text(encoding="utf-8"))
    if value.get("schema") != 1 or not isinstance(value.get("files"), dict):
        raise ValueError("Invalid installation inventory")
    for name, sha in value["files"].items():
        if (
            not isinstance(name, str)
            or not name
            or "\\" in name
            or PurePosixPath(name).is_absolute()
            or PureWindowsPath(name).is_absolute()
            or any(part in ("", ".", "..") for part in name.split("/"))
            or not isinstance(sha, str)
            or not re.fullmatch(r"[0-9a-f]{64}", sha)
        ):
            raise ValueError("Unsafe installation inventory")
    return value


def managed_path(target, name):
    path = target
    for part in name.split("/"):
        path = path / part
        if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
            raise ValueError(f"Link in managed path: {path}")
    if not path.resolve().is_relative_to(target.resolve()):
        raise ValueError(f"Managed path escaped target: {name}")
    return path


def verify_owned(target, inventory):
    for name, sha in inventory["files"].items():
        path = managed_path(target, name)
        if not path.is_file() or digest(path.read_bytes()) != sha:
            raise ValueError(f"Modified managed file: {path}")


def verify_tree(target, inventory):
    expected_files = set(inventory["files"]) | {INVENTORY}
    expected_dirs = set()
    for name in expected_files:
        parent = PurePosixPath(name).parent
        while str(parent) != ".":
            expected_dirs.add(str(parent))
            parent = parent.parent
    actual_files = set()
    actual_dirs = set()
    for path in target.rglob("*"):
        relative = path.relative_to(target).as_posix()
        if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
            raise ValueError(f"Link in installation: {path}")
        if path.is_dir():
            actual_dirs.add(relative)
        else:
            actual_files.add(relative)
    if actual_files != expected_files or actual_dirs != expected_dirs:
        raise ValueError(f"Unmanaged or missing entries in installation: {target}")


def version_key(value):
    try:
        return tuple(int(part) for part in value.split("-", 1)[0].split("."))
    except (ValueError, AttributeError):
        raise ValueError(f"Invalid installed version: {value}") from None


def staging_path(target):
    return target.with_name(target.name + ".staging")


def write_package(stage, files):
    if stage.exists() or stage.is_symlink():
        raise ValueError(f"Staging directory already exists; inspect it: {stage}")
    created = []
    stage.mkdir(parents=True, exist_ok=False)
    try:
        for name, data in files.items():
            path = stage / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as handle:
                created.append(path)
                handle.write(data)
        inventory = {
            "schema": 1,
            "version": VERSION,
            "files": {name: digest(data) for name, data in files.items()},
        }
        with inventory_path(stage).open("x", encoding="utf-8") as handle:
            created.append(inventory_path(stage))
            json.dump(inventory, handle, indent=2)
        verify_owned(stage, inventory)
        verify_tree(stage, inventory)
    except Exception:
        for path in reversed(created):
            path.unlink(missing_ok=True)
        for folder in sorted(
            (p for p in stage.rglob("*") if p.is_dir()),
            key=lambda p: len(p.parts),
            reverse=True,
        ):
            folder.rmdir()
        stage.rmdir()
        raise


def promote(stage, target):
    stage.rename(target)


def report_dry_run_dependencies(dry_run):
    if dry_run:
        print("DEPENDENCIES external=none; PLC core uses Python standard library only")


def report_dry_run_conflict(dry_run, target, error):
    if dry_run:
        print("DRY RUN", target)
        print("CONFLICT", error)


def install(root, host, scope, dry_run=False):
    target = destination(root, host, scope)
    backup = target.with_name(target.name + ".backup")
    report_dry_run_dependencies(dry_run)
    if not target.exists() and (backup.exists() or backup.is_symlink()):
        error = f"Previous backup exists without active installation; run update to recover: {backup}"
        report_dry_run_conflict(dry_run, target, error)
        raise ValueError(error)
    files = source_files()
    if target.exists():
        try:
            previous = load_inventory(target)
            verify_owned(target, previous)
            verify_tree(target, previous)
        except (OSError, ValueError) as error:
            report_dry_run_conflict(dry_run, target, error)
            raise ValueError(f"Install conflict: {error}") from error
        if set(previous["files"]) != set(files) or any(
            previous["files"][n] != digest(data) for n, data in files.items()
        ):
            error = "Installed version differs; use update after review"
            report_dry_run_conflict(dry_run, target, error)
            raise ValueError(error)
        print("ALREADY INSTALLED", target)
        return
    print(("DRY RUN" if dry_run else "INSTALL"), target, len(files), "files")
    if dry_run:
        for name in sorted(files):
            print("WOULD_CREATE", name)
        return
    stage = staging_path(target)
    write_package(stage, files)
    promote(stage, target)


def update(root, host, scope, dry_run=False):
    target = destination(root, host, scope)
    backup = target.with_name(target.name + ".backup")
    report_dry_run_dependencies(dry_run)
    if not target.exists() and backup.exists():
        previous = load_inventory(backup)
        verify_owned(backup, previous)
        verify_tree(backup, previous)
        if dry_run:
            error = f"Interrupted update; backup can be restored: {backup}"
            report_dry_run_conflict(dry_run, target, error)
            raise ValueError(error)
        backup.rename(target)
        raise ValueError(
            f"Interrupted update recovered previous installation: {target}; retry after inspecting staging"
        )
    try:
        previous = load_inventory(target)
        verify_owned(target, previous)
        verify_tree(target, previous)
    except (OSError, ValueError) as error:
        report_dry_run_conflict(dry_run, target, error)
        raise ValueError(f"Update conflict: {error}") from error
    if version_key(previous.get("version")) > version_key(VERSION):
        error = "Downgrade refused"
        report_dry_run_conflict(dry_run, target, error)
        raise ValueError(error)
    files = source_files()
    changed = [
        name
        for name, data in files.items()
        if previous["files"].get(name) != digest(data)
    ]
    backup_conflict = backup.exists() or backup.is_symlink()
    if dry_run and backup_conflict:
        error = f"Backup already exists: {backup}"
        report_dry_run_conflict(dry_run, target, error)
        print("BLOCKED update actions; inspect the existing backup first")
        print("WOULD_BACKUP", target, "to", backup)
        for name in sorted(changed):
            print("WOULD_REPLACE", name)
        for name in sorted(set(previous["files"]) - set(files)):
            print("WOULD_REMOVE", name)
        raise ValueError(error)
    if backup_conflict:
        raise ValueError(f"Backup already exists: {backup}")
    print(("DRY RUN" if dry_run else "UPDATE"), target, "changed:", len(changed))
    if dry_run:
        print("WOULD_BACKUP", target, "to", backup)
        for name in sorted(changed):
            print("WOULD_REPLACE", name)
        for name in sorted(set(previous["files"]) - set(files)):
            print("WOULD_REMOVE", name)
        return
    stage = staging_path(target)
    write_package(stage, files)
    target.rename(backup)
    try:
        promote(stage, target)
    except Exception:
        backup.rename(target)
        raise


def uninstall(root, host, scope, dry_run=False):
    target = destination(root, host, scope)
    report_dry_run_dependencies(dry_run)
    try:
        inventory = load_inventory(target)
        files = inventory["files"]
        verify_owned(target, inventory)
        verify_tree(target, inventory)
    except (OSError, ValueError) as error:
        report_dry_run_conflict(dry_run, target, error)
        raise ValueError(f"Uninstall conflict: {error}") from error
    # The tree scan may take time. Refuse edits observed before destructive work.
    verify_owned(target, inventory)
    print(("DRY RUN" if dry_run else "UNINSTALL"), target)
    if dry_run:
        for name in sorted(files):
            print("WOULD_REMOVE", name)
        print("WOULD_REMOVE", INVENTORY)
        return
    for name, sha in files.items():
        path = managed_path(target, name)
        if not path.is_file() or digest(path.read_bytes()) != sha:
            raise ValueError(f"Modified managed file during uninstall: {path}")
        path.unlink()
    inventory_path(target).unlink()
    for folder in sorted(
        (p for p in target.rglob("*") if p.is_dir()),
        key=lambda p: len(p.parts),
        reverse=True,
    ):
        folder.rmdir()
    target.rmdir()
