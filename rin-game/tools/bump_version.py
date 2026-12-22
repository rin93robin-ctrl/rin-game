# 更新版本號＋素材指紋：改完檔案後執行 python3 tools/bump_version.py
# 1) 程式檔網址加版本號  2) 每個素材依內容算指紋，檔案有變網址就會變，瀏覽器一定抓到新檔
import re, time, os, hashlib, json
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
V = time.strftime('%Y%m%d%H%M%S')
s = open('index.html').read()
s = re.sub(r'\?v=[0-9a-z]+"', f'?v={V}"', s)
s = re.sub(r'window\.BUILD = "[^"]*"', f'window.BUILD = "{V}"', s)
open('index.html', 'w').write(s)
open('version.txt', 'w').write(V)
H = {}
for root, _, files in os.walk('assets'):
    for f in files:
        if f.startswith('.'): continue
        p = os.path.join(root, f).replace(os.sep, '/')
        H[p] = hashlib.md5(open(p, 'rb').read()).hexdigest()[:10]
open('data/asset_hash.js', 'w').write('// 自動產生：素材指紋（tools/bump_version.py）\nwindow.ASSET_HASH = ' + json.dumps(H, indent=0, sort_keys=True) + ';\n')
print('version', V, 'assets', len(H))
