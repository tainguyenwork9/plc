# Contributing

Open a focused change with requirement/acceptance IDs from the canonical feature spec. For testable behavior, add a failing test, implement the smallest change, and run `python -m unittest discover -s tests -v`. Report OS, Python version, exit code and skipped tests. Do not change an acceptance criterion to conceal an implementation failure. Keep upstream source and licenses separate; document any new dependency and review its exact version. Do not commit generated Python caches or secrets. Changes to release scope, supported hosts and installation safety require corresponding spec, risk and compatibility updates.

CI-only Python tooling is pinned in `requirements-ci.txt`. To reproduce the dependency scan locally, install `pip-audit==2.10.1` and run `python -m pip_audit --requirement requirements-ci.txt`. This audits the pinned CI dependency tree; PLC runtime itself uses only the Python standard library, and independently installed upstreams are outside this scan.
