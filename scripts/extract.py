"""Verify the pinned input and regenerate an isolated extraction for review."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
meta = json.loads((root / 'mappings/classes.json').read_text())['_meta']
apk = Path(sys.argv[2]).resolve()
with apk.open('rb') as stream:
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1048576), b''):
        digest.update(chunk)
if digest.hexdigest() != meta['sha256']:
    sys.exit('Unexpected APK digest for ' + meta['package'])
print(meta['package'], meta['apk_version'], meta['version_code'], digest.hexdigest())
if sys.argv[1] == 'verify':
    sys.exit(0)

workspace = root / '.workspace'
workspace.mkdir(exist_ok=True)
out = Path(tempfile.mkdtemp(dir=workspace, prefix='extract-'))
print('Extraction:', out, flush=True)
decoded = out / 'decoded'
subprocess.run(['apktool', 'd', '-o', decoded, apk], check=True)
with (out / 'jadx.log').open('w') as log:
    result = subprocess.run(['jadx', '-j', '4', '--no-res', '-d', out / 'jadx', apk],
                            stdout=log, stderr=subprocess.STDOUT)
if result.returncode:
    print('Partial JADX output. Review', out / 'jadx.log')
sources = out / 'jadx/sources/cu'
if not any(sources.rglob('*.java')):
    sys.exit('Missing application sources')
(out / 'app').mkdir()
(out / 'src').mkdir()
sources.rename(out / 'src/cu')
for name in ['AndroidManifest.xml', 'res', 'assets']:
    (decoded / name).rename(out / 'app' / name)
smali = out / 'smali'
smali.mkdir()
for folder in decoded.glob('smali*'):
    folder.rename(smali / folder.name)
if not any(smali.rglob('*.smali')):
    sys.exit('Missing disassembly')
archives = workspace / 'archives'
archives.mkdir(exist_ok=True)
shutil.make_archive(str(archives / (apk.stem + '-smali')), 'zip', out, 'smali')
if not any((root / 'smali').glob('smali*')):
    shutil.copytree(smali, root / 'smali', dirs_exist_ok=True)
print('Compare src/ and app/ in', out, 'before merging changes.')
