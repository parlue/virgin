"""Package the verified Phoenix binary, matching sources and USB metadata."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import struct
import zipfile

root = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument('--binary', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
revision = '0.8.7-phoenix.1'
stage = a.out / ('Virgin-' + revision)
archive = a.out / ('Virgin-' + revision + '.zip')
if stage.exists() or archive.exists():
    raise SystemExit('Output exists; refusing to replace release bytes')
b = a.binary.read_bytes()
assert b[:6] == b'\x7fELF\x01\x01'
assert struct.unpack_from('<H', b, 18)[0] == 40
assert struct.unpack_from('<I', b, 36)[0] & 0x400
assert b'Virgin 0.8.7' in b
shutil.copytree(root / 'phoenix/pcs_ext', stage / 'pcs_ext')
shutil.copy2(a.binary, stage / 'pcs_ext/virgin/pcs_eng_bin_virgin')
shutil.copy2(root / 'phoenix/README.txt', stage / 'README.txt')
source = stage / 'source'
shutil.copytree(root / 'src', source / 'src')
shutil.copytree(root / 'phoenix', source / 'phoenix')
for name in ['CMakeLists.txt', 'LICENSE', 'THIRD_PARTY.txt']:
    shutil.copy2(root / name, source / name)
for name in ['build_phoenix_release.py', 'package_phoenix_release.py']:
    dest = source / 'tools' / name
    dest.parent.mkdir(exist_ok=True)
    shutil.copy2(root / 'tools' / name, dest)
for name in ['phoenix-beat-names-test.json', 'phoenix-beat-names-test.txt']:
    dest = stage / 'tests' / name
    dest.parent.mkdir(exist_ok=True)
    shutil.copy2(root / 'phoenix/checks' / name, dest)
report = json.loads((stage / 'tests/phoenix-beat-names-test.json').read_text())
assert report['status'] == 'PASS' and report['profiles'] == 215
files = []
for f in sorted(stage.rglob('*')):
    if f.is_file():
        files.append({'file': f.relative_to(stage).as_posix(), 'bytes': f.stat().st_size,
                      'sha256': hashlib.sha256(f.read_bytes()).hexdigest()})
manifest = {'engine_version': '0.8.7', 'package_revision': revision,
            'target': 'armv7 Linux hard-float, static; Gen1 and Gen2',
            'default': 'Adaptive', 'bot_profiles': 215,
            'user_hardware_report': 'Brief successful game test, Gen1 5.02D, same binary',
            'new_bot_name_menu_hardware_tested': False, 'gen2_hardware_tested': False,
            'certified_by_manufacturer': False, 'files': files}
(stage / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in sorted(stage.rglob('*')):
        if f.is_file():
            name = f.relative_to(stage).as_posix()
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = (0o100755 if f.name == 'pcs_eng_bin_virgin' else 0o100644) << 16
            z.writestr(info, f.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for meta in files:
        assert hashlib.sha256(z.read(meta['file'])).hexdigest() == meta['sha256']
checksum = archive.with_suffix('.zip.sha256')
checksum.write_text(hashlib.sha256(archive.read_bytes()).hexdigest() + '  ' + archive.name + '\n')
print(archive)
print(checksum)
