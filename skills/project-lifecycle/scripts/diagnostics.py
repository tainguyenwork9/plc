"""Read-only PLC and upstream diagnostics."""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from installer import VERSION, destination, load_inventory, verify_owned, verify_tree


LOCK = Path(__file__).resolve().parents[1] / "references/upstreams.lock.json"
NAMES = {"spec-kit", "superpowers", "graphify", "unslop", "ponytail"}
BINARIES = {"spec-kit": "specify", "graphify": "graphify"}
VERSION_ARGS = {"spec-kit": ["version"], "graphify": ["--version"]}


def lock():
    value = json.loads(LOCK.read_text(encoding="utf-8"))
    if (
        not isinstance(value, dict)
        or value.get("schema") != 1
        or not isinstance(value.get("upstreams"), dict)
        or set(value["upstreams"]) != NAMES
    ):
        raise ValueError("Invalid upstream lock schema or names")
    for name, item in value["upstreams"].items():
        if not isinstance(item, dict) or not re.fullmatch(
            r"[0-9a-f]{40}", str(item.get("revision", ""))
        ):
            raise ValueError(f"Invalid upstream lock revision: {name}")
        for field in (
            "source",
            "license",
            "install",
            "verify",
            "host_compatibility",
            "fallback",
            "update_policy",
        ):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f"Invalid upstream lock {field}: {name}")
        capabilities = item.get("capabilities")
        if (
            not isinstance(capabilities, list)
            or not capabilities
            or any(
                not isinstance(capability, str) or not capability.strip()
                for capability in capabilities
            )
        ):
            raise ValueError(f"Invalid upstream lock capabilities: {name}")
    return value["upstreams"]


def integrations(root):
    data = lock()
    observed = {}
    path = root / ".plc/integrations.json"
    if path.is_file():
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict) or not isinstance(value.get("tools"), dict):
            raise ValueError("Invalid project integration state")
        observed = value["tools"]
        if any(not isinstance(item, dict) for item in observed.values()):
            raise ValueError("Invalid project integration entry")
    return {
        name: {
            **item,
            "status": "NOT_VERIFIED",
            "reason": "Host activation and pinned source revision are not verified for this project",
            "executable": shutil.which(BINARIES[name]) if name in BINARIES else None,
            "project_record": observed.get(name, {}).get("status", "unchecked"),
        }
        for name, item in data.items()
    }


def probe_binary(name):
    """Check CLI invocation only; it cannot establish source revision or host activation."""
    executable = shutil.which(BINARIES[name])
    result = {
        "state": "MISSING",
        "executable": executable,
        "version": None,
        "exit_code": None,
    }
    if not executable:
        return result
    try:
        completed = subprocess.run(
            [executable, *VERSION_ARGS[name]],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            errors="replace",
            timeout=5,
            check=False,
        )
    except subprocess.TimeoutExpired:
        result["state"] = "TIMED_OUT"
        return result
    except OSError:
        result["state"] = "FAILED"
        return result
    result["exit_code"] = completed.returncode
    if completed.returncode:
        result["state"] = "FAILED"
        return result
    match = re.search(
        r"\b\d+\.\d+(?:\.[0-9A-Za-z]+)*(?:[-+][0-9A-Za-z.]+)?\b",
        completed.stdout[:2048],
    )
    result["state"] = "INVOKED" if match else "INVOKED_VERSION_UNKNOWN"
    result["version"] = match.group(0) if match else None
    return result


def doctor(root, host, scope):
    print("PLC", VERSION, "Python", sys.version.split()[0])
    print(
        "Git",
        shutil.which("git") or "MISSING",
        "uv",
        shutil.which("uv") or "MISSING_OPTIONAL",
    )
    target = destination(root, host, scope)
    print("Skill path", target)
    installed = False
    try:
        inventory = load_inventory(target)
        verify_owned(target, inventory)
        verify_tree(target, inventory)
        installed = True
        print("PLC FILES_OK", inventory.get("version"))
    except (ValueError, OSError, json.JSONDecodeError) as error:
        print("PLC NOT_INSTALLED_OR_INVALID", error)
    failed_probe = False
    for name, item in integrations(root).items():
        if name in BINARIES:
            probe = probe_binary(name)
            failed_probe |= probe["state"] in ("FAILED", "TIMED_OUT")
            print(
                name,
                "NOT_VERIFIED",
                "cli=" + probe["state"],
                "version=" + (probe["version"] or "unknown"),
                "binary=" + (probe["executable"] or "missing"),
                "record=" + str(item["project_record"]),
            )
        else:
            print(
                name,
                "NOT_VERIFIED",
                "cli=SKILL_OR_PLUGIN",
                "record=" + str(item["project_record"]),
            )
    print(
        "Remedy: install PLC, then independently activate and smoke-test each needed upstream in its host."
    )
    if failed_probe:
        print(
            "Remedy: a discovered CLI failed its version probe; inspect or reinstall it from its reviewed source."
        )
    return 0 if installed and not failed_probe else 1
