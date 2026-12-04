"""Check every packaged file against SHA256SUMS using the Python standard library."""
from hashlib import sha256
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
manifest = root / 'SHA256SUMS'
expected_paths = set()
issues = []
for line in manifest.read_text(encoding='utf-8').splitlines():
    expected, name = line.split('  ', 1)
    expected_paths.add(name)
    file = (root / name).resolve()
    if not file.is_relative_to(root) or not file.is_file() or sha256(file.read_bytes()).hexdigest() != expected:
        issues.append(name)
actual_paths = {path.relative_to(root).as_posix() for path in root.rglob('*') if path.is_file() and path != manifest}
extras = actual_paths - expected_paths
for name in sorted(issues):
    print('Berkas hilang atau berubah:', name)
for name in sorted(extras):
    print('Berkas tambahan:', name)
print(f'{len(expected_paths)} berkas terdaftar; {len(issues)} hilang/berubah; {len(extras)} tambahan.')
sys.exit(bool(issues or extras))
