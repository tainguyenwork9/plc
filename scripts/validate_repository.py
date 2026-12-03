"""Check tracked Markdown links, templates and the pinned upstream lock."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")


def markdown_link_errors(root, paths):
    errors = []
    for page in paths:
        for raw in LINK.findall(page.read_text(encoding="utf-8")):
            target = raw.strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = page.parent / unquote(parsed.path)
            if not destination.exists():
                errors.append(f"{page.relative_to(root)}: missing link target {target}")
    return errors


def template_errors(root):
    folder = root / "skills/project-lifecycle/templates"
    paths = sorted(folder.glob("*.md"))
    if not paths:
        return [f"{folder}: no Markdown templates"]
    return [
        f"{path.relative_to(root)}: empty or missing title"
        for path in paths
        if not path.read_text(encoding="utf-8").lstrip().startswith("# ")
    ]


def main():
    tracked = (
        subprocess.check_output(
            ["git", "ls-files", "-z", "--", "*.md"],
            cwd=ROOT,
        )
        .decode("utf-8")
        .split("\0")
    )
    pages = [ROOT / name for name in tracked if name]
    errors = markdown_link_errors(ROOT, pages) + template_errors(ROOT)
    sys.path.insert(0, str(ROOT / "skills/project-lifecycle/scripts"))
    from diagnostics import lock

    try:
        upstreams = lock()
    except (OSError, ValueError) as error:
        errors.append(f"upstreams.lock.json: {error}")
        upstreams = {}
    skill = (ROOT / "skills/project-lifecycle/SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\nname: project-lifecycle\n"):
        errors.append("project-lifecycle/SKILL.md: invalid name frontmatter")
    for error in errors:
        print("ERROR:", error)
    print(
        f"Checked {len(pages)} Markdown files, {len(upstreams)} upstream locks, "
        f"{len(list((ROOT / 'skills/project-lifecycle/templates').glob('*.md')))} templates"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
