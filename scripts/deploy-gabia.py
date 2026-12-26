"""gabia-dist/ 를 가비아 FTP에 올린다. 바뀐 파일만 올린다 (.gabia-manifest.json 에 올린 파일의 해시를 기록).
접속 정보는 저장소 밖에 두지 않고 .ftp 파일(git 제외)에서 읽는다:
    host=…  user=…  password=…  dir=www   (한 줄에 하나, dir 은 웹 루트 폴더, 기본 www)  tls=1 (FTPS를 쓸 때)
실행: python3 build-pages.py && python3 scripts/build-gabia.py && python3 scripts/deploy-gabia.py [--all]
"""
import ftplib, hashlib, json, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
out = root / 'gabia-dist'
conf = dict(l.split('=', 1) for l in (root / '.ftp').read_text().splitlines() if '=' in l and not l.lstrip().startswith('#'))
conf = {k.strip(): v.strip() for k, v in conf.items()}
manifest_path = root / '.gabia-manifest.json'
manifest = {} if '--all' in sys.argv or not manifest_path.exists() else json.loads(manifest_path.read_text())
files = sorted(p for p in out.rglob('*') if p.is_file() and p.name != '.DS_Store')
todo = []
for p in files:
    rel = p.relative_to(out).as_posix(); h = hashlib.md5(p.read_bytes()).hexdigest()
    if manifest.get(rel) != h: todo.append((rel, p, h))
print(f'{len(files)}개 중 {len(todo)}개 업로드')
if not todo: sys.exit()
ftp = (ftplib.FTP_TLS if conf.get('tls') == '1' else ftplib.FTP)(conf['host'], timeout=60)
ftp.login(conf['user'], conf['password'])
if conf.get('tls') == '1': ftp.prot_p()
base = conf.get('dir', 'www').strip('/')
made = set()
def ensure(d):
    parts = [x for x in d.split('/') if x]
    for i in range(1, len(parts) + 1):
        sub = '/'.join(parts[:i])
        if sub in made: continue
        try: ftp.mkd(sub)
        except ftplib.error_perm: pass
        made.add(sub)
for i, (rel, p, h) in enumerate(todo, 1):
    target = f'{base}/{rel}' if base else rel
    ensure(target.rsplit('/', 1)[0] if '/' in target else '')
    with p.open('rb') as f: ftp.storbinary(f'STOR {target}', f)
    manifest[rel] = h
    if i % 20 == 0 or i == len(todo): print(f'  {i}/{len(todo)} {rel}'); manifest_path.write_text(json.dumps(manifest, indent=0))
ftp.quit()
manifest_path.write_text(json.dumps(manifest, indent=0))
print('완료')
