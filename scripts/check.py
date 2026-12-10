"""Checks every library folder has a valid library.json and its library file (`<id>.<plugin>-library`)."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGINS = {'machai', 'phaser', 'sidechain', 'eq'}
problems, count = [], 0
for folder in sorted(p for p in (ROOT / 'libraries').iterdir() if p.is_dir()):
    lid, count = folder.name, count + 1
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', lid):
        problems.append(f'{lid}: folder name should be lower case with dashes')
    try:
        meta = json.loads((folder / 'library.json').read_text())
    except (OSError, json.JSONDecodeError) as e:
        problems.append(f'{lid}: library.json missing or invalid ({e})')
        continue
    for key, kind in [('name', str), ('author', str), ('description', str), ('plugins', list), ('minVersion', str), ('sounds', int)]:
        if not isinstance(meta.get(key), kind):
            problems.append(f'{lid}: "{key}" missing or the wrong type')
    for p in meta.get('plugins', []):
        if p not in PLUGINS:
            problems.append(f'{lid}: unknown plugin "{p}"')
        elif not (folder / f'{lid}.{p}-library').exists():
            problems.append(f'{lid}: missing {lid}.{p}-library')
        else:
            library = json.loads((folder / f'{lid}.{p}-library').read_text())
            if library.get('plugin') != p:
                problems.append(f'{lid}: the library file is for "{library.get("plugin")}", not "{p}"')
            elif len(library.get('sounds', [])) != meta.get('sounds'):
                problems.append(f'{lid}: library.json says {meta.get("sounds")} sounds, the file has {len(library.get("sounds", []))}')

if problems:
    print('\n'.join(problems))
    sys.exit(1)
print(f'{count} libraries OK')
