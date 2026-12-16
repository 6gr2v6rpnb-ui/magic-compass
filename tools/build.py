"""src/app.html にデータを埋め込み index.html を生成する。
  python3 tools/build.py --public          公開用（初期データは一般的なサンプル）→ index.html
  python3 tools/build.py --private-out     個人用（初回実証ケース入り）→ private/index.html（Git管理外）
"""
import json,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
s=(R/'src/app.html').read_text(encoding='utf-8')
a=(R/'data/attr.json').read_text(encoding='utf-8').strip();n=(R/'data/snap.json').read_text(encoding='utf-8').strip()
json.loads(a);json.loads(n)
import sys
pub='--public' in sys.argv
s=s.replace('/*ATTR*/[]',a,1).replace('/*SNAP*/{}',n,1).replace('/*PUBLIC*/false','true' if pub else 'false',1)
if not pub:
    # 個人用の初期データ（Git管理外の private/seed_private.js）を差し込む
    import re
    priv=(R/'private/seed_private.js').read_text(encoding='utf-8')
    s,k=re.subn(r'/\*PRIVATE-SEED\*/.*?/\*END-PRIVATE-SEED\*/',lambda _:priv,s,flags=re.S)
    assert k==1,'private seed marker not found'
out=R/('index.html' if pub or '--private-out' not in sys.argv else 'private/index.html')
out.parent.mkdir(exist_ok=True)
out.write_text(s,encoding='utf-8');print(out.relative_to(R),'public' if pub else 'private',len(s.encode()),'bytes')
