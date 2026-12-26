"""가비아 업로드용 폴더 gabia-dist/ 를 만든다.
dist/ (정적 페이지) + gabia/php (PDF 신청·다운로드 PHP) + gabia/htaccess.
PDF 원본은 _private/files/ 로 옮겨 서명 링크(download.php)로만 내려받게 한다.
실행: python3 build-pages.py && python3 scripts/build-gabia.py
"""
import json, shutil, subprocess, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
dist, src, out = root / 'dist', root / 'gabia', root / 'gabia-dist'
if out.exists(): shutil.rmtree(out)
shutil.copytree(dist, out, ignore=shutil.ignore_patterns('_redirects', '_headers', 'files', '.DS_Store'))
shutil.copytree(src / 'php', out, dirs_exist_ok=True)
shutil.copy(src / 'htaccess', out / '.htaccess')
shutil.copy(src / '404.html', out / '404.html')
(out / '_private' / 'files').mkdir(parents=True, exist_ok=True)
for pdf in (dist / 'files').glob('*.pdf'): shutil.copy(pdf, out / '_private' / 'files' / pdf.name)
docs = subprocess.run(['node', '--input-type=module', '-e',
    "import {DOCS} from './functions/_lib/docs.js'; console.log(JSON.stringify(DOCS))"], cwd=root, capture_output=True, text=True, check=True).stdout
(out / '_private' / 'docs.json').write_text(json.dumps(json.loads(docs), ensure_ascii=False, indent=1))
missing = [d['file'] for d in json.loads(docs).values() if not (out / '_private' / 'files' / d['file']).exists()]
if missing: sys.exit(f'PDF 없음: {missing}')
conf = src / 'config.php'
if conf.exists(): shutil.copy(conf, out / '_private' / 'config.php')
else: print('주의: gabia/config.php 가 없습니다 (config.sample.php 를 복사해 값을 채우세요). PDF 신청은 not_configured 로 응답합니다.')
n = sum(1 for p in out.rglob('*') if p.is_file())
print(f'gabia-dist: {n}개 파일, PDF {len(list((out / "_private" / "files").glob("*.pdf")))}개')
