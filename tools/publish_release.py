"""Publish a prepared Virgin release. Credentials stay inside this process."""
import argparse, hashlib, json, os, subprocess, tempfile, urllib.request
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('version')
p.add_argument('archive', type=Path)
p.add_argument('--commit', required=True)
p.add_argument('--notes', type=Path, required=True)
p.add_argument('--prerelease', action='store_true')
p.add_argument('--make-latest', choices=['true', 'false'], default='true')
p.add_argument('--transport', choices=['urllib', 'curl'], default='urllib')
args = p.parse_args()
archive = args.archive.resolve()
checksum = archive.with_suffix(archive.suffix + '.sha256')
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
assert checksum.read_text().split()[0].lower() == digest, 'Checksum mismatch'
env = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')
result = subprocess.run(['git', 'credential', 'fill'], input='protocol=https\nhost=github.com\n\n', text=True, capture_output=True, check=True, env=env, timeout=20)
credential = dict(line.split('=', 1) for line in result.stdout.splitlines() if '=' in line)
token = credential['password']
base = 'https://api.github.com/repos/parlue/virgin'
def request(url, data=None, content_type='application/json', method=None):
    if args.transport == 'curl':
        # Windows curl uses the OS certificate store. Keep verification enabled;
        # send credentials through stdin, never command-line arguments or disk.
        temp_dir = Path(__file__).resolve().parents[1] / 'build/publish-http'
        temp_dir.mkdir(parents=True, exist_ok=True)
        payload = None
        try:
            config = ['url = '+json.dumps(url),
                      'header = '+json.dumps('Authorization: Bearer '+token),
                      'header = "Accept: application/vnd.github+json"',
                      'header = '+json.dumps('Content-Type: '+content_type)]
            if method:
                config.append('request = '+json.dumps(method))
            if data is not None:
                with tempfile.NamedTemporaryFile(dir=temp_dir, delete=False) as f:
                    f.write(data)
                    payload = Path(f.name)
                config.append('data-binary = '+json.dumps('@'+payload.as_posix()))
            r = subprocess.run(['curl.exe', '--silent', '--show-error', '--fail-with-body',
                                '--config', '-'], input='\n'.join(config),
                               capture_output=True, text=True, timeout=180, check=True)
            return json.loads(r.stdout)
        finally:
            if payload is not None:
                payload.unlink(missing_ok=True)
    req = urllib.request.Request(url, data=data, method=method, headers={'Authorization': 'Bearer '+token, 'Accept': 'application/vnd.github+json', 'Content-Type': content_type})
    with urllib.request.urlopen(req, timeout=180) as response:
        return json.load(response)
releases = request(base+'/releases')
tag = 'v'+args.version
release = next((r for r in releases if r['tag_name'] == tag), None)
if release is None:
    release = request(base+'/releases', json.dumps({'tag_name':tag, 'target_commitish':args.commit, 'name':'Virgin '+args.version+' Beta', 'body':args.notes.read_text(encoding='utf-8'), 'draft':True, 'prerelease':args.prerelease}).encode())
assert release['draft'], 'Existing published release: refusing to overwrite'
assert release['target_commitish'] == args.commit, 'Draft targets a different commit'
assert not release['assets'], 'Existing assets: inspect before retrying'
for path in [archive, checksum]:
    request(release['upload_url'].split('{')[0]+'?name='+path.name, path.read_bytes(), 'application/octet-stream')
published = request(base+'/releases/'+str(release['id']),
                    json.dumps({'draft':False, 'make_latest':args.make_latest}).encode(), method='PATCH')
print(published['html_url'])
for asset in published['assets']:
    print(asset['browser_download_url'])
