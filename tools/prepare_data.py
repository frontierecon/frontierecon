"""Stage authorized, extracted inputs by content hash, without network access."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.task_catalog import TASKS


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def records(inventory):
    items = {}
    for group in ('files', 'local_supplements'):
        for item in inventory.get(group, []):
            name = item['path']
            p = Path(name)
            if (p.is_absolute() or '..' in p.parts or p.as_posix() != name or
                    name in items or not p.name or '\\' in name or
                    (group == 'files' and not name.startswith('data/')) or
                    (group != 'files' and (len(p.parts) != 1 or p.suffix not in
                                           {'.json', '.md', '.txt', '.pdf'}))):
                raise ValueError(f'Invalid input path: {name}')
            items[name] = item
    return items


def verify(directory, inventory):
    expected = records(inventory)
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('Missing local inputs. See docs/data.md and tools/prepare_data.py.')
    for path in directory.rglob('*'):
        if path.is_symlink() or (not path.is_dir() and
                (not path.is_file() or path.relative_to(directory).as_posix() not in expected)):
            raise ValueError(f'Unexpected local input: {path}')
    for name, item in expected.items():
        path = directory / name
        if not path.exists() and item in inventory.get('local_supplements', []):
            continue
        if not path.is_file() or path.stat().st_size != item['bytes'] or digest(path) != item['sha256']:
            raise ValueError(f'Missing or changed input: {name}')


def prepare(env, source, inventory, *, quiet=False):
    dest = env / 'inputs'
    if dest.exists() or dest.is_symlink():
        raise ValueError('Move existing inputs out of the task before preparing a new set.')
    expected = records(inventory)
    sizes = {r['bytes'] for r in expected.values()}
    found = {}
    for path in source.rglob('*'):
        if not path.is_symlink() and path.is_file() and path.stat().st_size in sizes:
            found[digest(path)] = path
    missing = [r['path'] for r in inventory['files'] if r['sha256'] not in found]
    if missing:
        raise ValueError('Required files without an exact hash match:\n' + '\n'.join(missing))
    with tempfile.TemporaryDirectory(dir=env, prefix='.stage-') as tmp:
        stage = Path(tmp) / 'inputs'
        for name, item in expected.items():
            if item['sha256'] not in found:
                if not quiet:
                    print('Omitted supplement:', name)
                continue
            target = stage / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(found[item['sha256']], target)
        verify(stage, inventory)
        stage.rename(dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task', required=True, choices=TASKS)
    parser.add_argument('--source-dir', required=True, type=Path)
    args = parser.parse_args()
    if not args.source_dir.is_dir():
        parser.error('Provide a directory containing extracted files.')
    env = ROOT / 'tasks' / args.task / 'environment'
    inventory = json.loads((env / 'assets/data_inventory.json').read_text())
    try:
        prepare(env, args.source_dir, inventory)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"Verified {len(inventory['files'])} study files for {args.task}.")


if __name__ == '__main__':
    main()
