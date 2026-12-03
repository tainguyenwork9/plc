#!/bin/sh
set -eu
if command -v python3 >/dev/null 2>&1; then
  python_bin=python3
else
  printf '%s\n' 'Python 3.11+ is required' >&2
  exit 2
fi
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec "$python_bin" "$script_dir/skills/project-lifecycle/scripts/plc.py" uninstall "$@"
