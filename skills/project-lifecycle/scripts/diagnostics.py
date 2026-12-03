"""Read-only PLC and upstream diagnostics."""
import json
import re
import shutil
import sys
from pathlib import Path

from installer import VERSION, destination, load_inventory, verify_owned


LOCK = Path(__file__).resolve().parents[1] / 'references/upstreams.lock.json'
NAMES = {'spec-kit', 'superpowers', 'graphify', 'unslop', 'ponytail'}
BINARIES = {'spec-kit': 'specify', 'graphify': 'graphify'}


def lock():
    value = json.loads(LOCK.read_text(encoding='utf-8'))
    if value.get('schema') != 1 or set(value.get('upstreams', {})) != NAMES:
        raise ValueError('Invalid upstream lock schema or names')
    for name, item in value['upstreams'].items():
        if not isinstance(item, dict) or not re.fullmatch(r'[0-9a-f]{40}', str(item.get('revision', ''))):
            raise ValueError(f'Invalid upstream lock revision: {name}')
        for field in ('source', 'license', 'install', 'verify', 'host_compatibility', 'fallback', 'update_policy'):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f'Invalid upstream lock {field}: {name}')
    return value['upstreams']


def integrations(root):
    data = lock()
    observed = {}
    path = root / '.plc/integrations.json'
    if path.is_file():
        value = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(value.get('tools'), dict):
            raise ValueError('Invalid project integration state')
        observed = value['tools']
        if any(not isinstance(item, dict) for item in observed.values()):
            raise ValueError('Invalid project integration entry')
    return {name: {**item, 'status': 'NOT_VERIFIED',
                   'executable': shutil.which(BINARIES[name]) if name in BINARIES else None,
                   'project_record': observed.get(name, {}).get('status', 'unchecked')}
            for name, item in data.items()}


def doctor(root, host, scope):
    print('PLC', VERSION, 'Python', sys.version.split()[0])
    print('Git', shutil.which('git') or 'MISSING', 'uv', shutil.which('uv') or 'MISSING_OPTIONAL')
    target = destination(root, host, scope)
    print('Skill path', target)
    installed = False
    try:
        inventory = load_inventory(target)
        verify_owned(target, inventory)
        installed = True
        print('PLC FILES_OK', inventory.get('version'))
    except (ValueError, OSError, json.JSONDecodeError) as error:
        print('PLC NOT_INSTALLED_OR_INVALID', error)
    for name, item in integrations(root).items():
        print(name, 'NOT_VERIFIED', 'binary=' + (item['executable'] or 'missing'),
              'record=' + str(item['project_record']))
    print('Remedy: install PLC, then independently activate and smoke-test each needed upstream in its host.')
    return 0 if installed else 1
