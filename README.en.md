# Project Lifecycle (PLC)

PLC is a technology-agnostic AI software development orchestration skill. It routes discovery, specification, design, implementation, verification, release and maintenance work to focused playbooks. It coordinates five independent upstreams: Spec Kit, Superpowers, Graphify, Unslop and Ponytail. It does not bundle or automatically activate them.

The latest released baseline is v1.0.0. Version 1.1.0 is under development and is **not release-ready**. See [CHANGELOG.md](CHANGELOG.md) and [HANDOFF.md](HANDOFF.md) for current progress and limits. The Vietnamese [README.md](README.md) contains the original v1.0 workflow instructions.

## Try the development installer

Python 3.11+ is required for PLC; it uses only the standard library. Upstream tools are optional and have their own prerequisites (the locked Graphify version requires Python >=3.11.5,<3.15 plus uv or pipx). In a checkout, preview a project-scoped install:

```text
python skills/project-lifecycle/scripts/plc.py install --host codex --scope project --root <your-project> --dry-run
```

Review the target, then repeat without `--dry-run`. Use `--host claude` for Claude Code. Run `python skills/project-lifecycle/scripts/plc.py doctor --host codex --scope project --root <your-project>` to check file integrity and see upstream verification status. Windows PowerShell and POSIX wrappers are available in `install.ps1`/`install.sh`; see [installation](docs/INSTALLATION.md) for policy and scope notes. The installer refuses an existing unowned skill and does not install upstreams.

## Develop and verify

Run `python -m unittest discover -s tests -v`. The local Windows run is recorded in [evidence](specs/001-universal-installer/evidence/README.md). The [CI workflow](.github/workflows/ci.yml) is configured for Windows, Linux and macOS, but a workflow file alone is not evidence that those jobs passed.

The master skill is [SKILL.md](skills/project-lifecycle/SKILL.md). It loads only relevant [playbooks](skills/project-lifecycle/references) and selects Lite, Standard or Production governance. [Architecture](docs/ARCHITECTURE.md), [compatibility](docs/COMPATIBILITY.md), and [upstream audit](docs/audit/UPSTREAM_CAPABILITIES.md) distinguish documented routes from verified activation.
