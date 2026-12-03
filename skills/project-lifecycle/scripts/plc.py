"""PLC scaffold / structural checker. Not a product verifier."""

import argparse
import json
import re
import sys
from pathlib import Path
from installer import install, uninstall, update
from diagnostics import VERSION, integrations, doctor

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"
TOOLS = {
    "spec-kit": "https://github.com/github/spec-kit",
    "superpowers": "https://github.com/obra/superpowers",
    "graphify": "https://github.com/Graphify-Labs/graphify",
    "unslop": "https://github.com/heydamir/unslop",
    "ponytail": "https://github.com/DietrichGebert/ponytail",
}
PROFILES = ("lite", "standard", "production")
VERDICTS = ("PASS", "FAIL", "BLOCKED", "NOT_RUN", "NA")


def safe_path(root, rel):
    p = root / rel
    if not p.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Path escapes project: {rel}")
    return p


def write_new(root, rel, value):
    p = safe_path(root, rel)
    p.parent.mkdir(parents=True, exist_ok=True)
    try:
        with p.open("x", encoding="utf-8") as f:
            f.write(value)
        print("CREATED", rel)
    except FileExistsError:
        print("PRESERVED", rel)


def init(root, profile):
    if not root.is_dir():
        raise ValueError("Project root must exist")
    state = {
        "schema_version": 1,
        "profile": profile,
        "project_status": "draft",
        "active_feature": None,
        "gates": {
            f"G{i}": {
                "verdict": "NOT_RUN",
                "evidence": None,
                "commit": None,
                "reviewer": None,
                "reason": None,
            }
            for i in range(9)
        },
    }
    manifest = {
        "schema_version": 1,
        "tools": {
            name: {
                "source": url,
                "status": "unchecked",
                "version": None,
                "revision": None,
                "host": None,
                "invocation": None,
                "smoke": "NOT_RUN",
            }
            for name, url in TOOLS.items()
        },
    }
    files = {
        ".plc/state.json": json.dumps(state, indent=2) + "\n",
        ".plc/integrations.json": json.dumps(manifest, indent=2) + "\n",
    }
    for rel, name in {
        ".plc/STATUS.md": "status.md",
        ".plc/HANDOFF.md": "handoff.md",
        "docs/project-brief.md": "project-brief.md",
    }.items():
        files[rel] = (TEMPLATES / name).read_text(encoding="utf-8")
    # Check destinations before writing; never replace pre-existing files.
    for rel in files:
        p = safe_path(root, rel)
        if p.exists() and not p.is_file():
            raise ValueError(f"Not a file: {rel}")
    for rel, content in files.items():
        write_new(root, rel, content)
    print("Scaffold only; no gate passed and no upstream installed.")


def check(root):
    errors = []
    warnings = []

    def read_json(rel):
        try:
            value = json.loads(safe_path(root, rel).read_text(encoding="utf-8"))
            if not isinstance(value, dict):
                raise ValueError("expected object")
            return value
        except (OSError, ValueError) as e:
            errors.append(f"{rel}: {e}")
            return {}

    for rel in (".plc/STATUS.md", ".plc/HANDOFF.md", "docs/project-brief.md"):
        if not safe_path(root, rel).is_file():
            errors.append(f"Missing {rel}")
    state = read_json(".plc/state.json")
    manifest = read_json(".plc/integrations.json")
    if state.get("schema_version") != 1:
        errors.append("Invalid state schema_version")
    if manifest.get("schema_version") != 1:
        errors.append("Invalid manifest schema_version")
    if state.get("profile") not in PROFILES:
        errors.append("Invalid profile")
    if state.get("project_status") not in (
        "draft",
        "active",
        "blocked",
        "released",
        "maintenance",
    ):
        errors.append("Invalid project status")
    gates = state.get("gates")
    gates = gates if isinstance(gates, dict) else {}
    for i in range(9):
        gid = f"G{i}"
        gate = gates.get(gid)
        if not isinstance(gate, dict) or gate.get("verdict") not in VERDICTS:
            errors.append(f"{gid}: invalid gate")
            continue
        verdict = gate["verdict"]
        if (
            verdict in ("NA", "FAIL", "BLOCKED")
            and not str(gate.get("reason") or "").strip()
        ):
            errors.append(f"{gid}: reason required")
        if verdict == "PASS":
            for field in ("evidence", "commit", "reviewer"):
                if not isinstance(gate.get(field), str) or not gate[field].strip():
                    errors.append(f"{gid}: missing {field}")
            if isinstance(gate.get("commit"), str) and not re.fullmatch(
                r"[0-9a-fA-F]{7,64}", gate["commit"]
            ):
                errors.append(f"{gid}: invalid commit format")
            ev = gate.get("evidence")
            if isinstance(ev, str) and ev.strip():
                if Path(ev).is_absolute() or not safe_path(root, ev).is_file():
                    errors.append(f"{gid}: evidence must be a local project file")
    if state.get("project_status") == "released":
        for gid in ("G5", "G6", "G7"):
            if (
                not isinstance(gates.get(gid), dict)
                or gates[gid].get("verdict") != "PASS"
            ):
                errors.append(f"Released state requires {gid} PASS")
    tools = manifest.get("tools")
    tools = tools if isinstance(tools, dict) else {}
    for name, url in TOOLS.items():
        entry = tools.get(name)
        if not isinstance(entry, dict) or entry.get("source") != url:
            errors.append(f"{name}: missing or invalid source")
            continue
        status = entry.get("status")
        if status not in (
            "unchecked",
            "native",
            "fallback",
            "blocked",
            "not_applicable",
        ):
            errors.append(f"{name}: invalid status")
        if status == "native":
            for field in ("version", "host", "invocation"):
                if not entry.get(field):
                    errors.append(f"{name}: native requires {field}")
            if entry.get("smoke") != "PASS":
                errors.append(f"{name}: native requires smoke PASS")
            if not entry.get("revision"):
                warnings.append(f"{name}: revision not recorded")
        if status in ("unchecked", "blocked"):
            warnings.append(f"{name}: {status}")
    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERROR:", e)
    print(
        "STRUCTURAL",
        "FAIL" if errors else "PASS",
        "- NOT product verification, approval, or release readiness",
    )
    return 1 if errors else 0


def status(root):
    """Print a read-only project lifecycle summary."""
    state_path = safe_path(root, ".plc/state.json")
    manifest_path = safe_path(root, ".plc/integrations.json")
    try:
        project = json.loads(state_path.read_text(encoding="utf-8"))
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"Cannot read PLC status: {error}") from error
    if not isinstance(project, dict) or not isinstance(manifest, dict):
        raise ValueError("Invalid PLC status or integration manifest")
    gates = project.get("gates")
    tools = manifest.get("tools")
    if not isinstance(gates, dict) or not isinstance(tools, dict):
        raise ValueError("Invalid PLC status or integration manifest")
    print("Project", root)
    print("Profile", project.get("profile", "unknown"))
    print("State", project.get("project_status", "unknown"))
    print("Active feature", project.get("active_feature") or "none")
    for name, gate in gates.items():
        if not isinstance(gate, dict):
            raise ValueError(f"Invalid gate entry: {name}")
        print("Gate", name, gate.get("verdict", "unknown"))
    for name, tool in tools.items():
        if not isinstance(tool, dict):
            raise ValueError(f"Invalid integration entry: {name}")
        print(
            "Integration",
            name,
            tool.get("status", "unknown"),
            "smoke=" + str(tool.get("smoke", "NOT_RUN")),
        )
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init")
    p.add_argument("--root", default=".")
    p.add_argument("--profile", choices=PROFILES, default="standard")
    p = sub.add_parser("check")
    p.add_argument("--root", default=".")
    for command in ("version", "integrations", "status"):
        p = sub.add_parser(command)
        p.add_argument("--root", default=".")
    p = sub.add_parser("doctor")
    p.add_argument("--root", default=".")
    p.add_argument("--host", required=True)
    p.add_argument("--scope", choices=("project", "user"), default="project")
    for command in ("install", "update", "uninstall"):
        p = sub.add_parser(command)
        p.add_argument("--root", default=".")
        p.add_argument("--host", required=True)
        p.add_argument("--scope", choices=("project", "user"), default="project")
        p.add_argument("--dry-run", action="store_true")
        p.add_argument("--interactive", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    try:
        if args.cmd == "init":
            init(root, args.profile)
            return 0
        if args.cmd == "version":
            print(VERSION)
            return 0
        if args.cmd == "integrations":
            print(json.dumps(integrations(root), indent=2))
            return 0
        if args.cmd == "status":
            return status(root)
        if args.cmd == "doctor":
            return doctor(root, args.host, args.scope)
        if (
            args.cmd in ("install", "update", "uninstall")
            and args.interactive
            and not args.dry_run
        ):
            {"install": install, "update": update, "uninstall": uninstall}[args.cmd](
                root, args.host, args.scope, True
            )
            if input("Proceed with this action? Type yes: ").strip().lower() != "yes":
                print("CANCELLED")
                return 2
        if args.cmd == "install":
            install(root, args.host, args.scope, args.dry_run)
            return 0
        if args.cmd == "update":
            update(root, args.host, args.scope, args.dry_run)
            return 0
        if args.cmd == "uninstall":
            uninstall(root, args.host, args.scope, args.dry_run)
            return 0
        return check(root)
    except (OSError, ValueError, EOFError) as e:
        print("ERROR:", e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
