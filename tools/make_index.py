# -*- coding: utf-8 -*-
"""DB를 고친 뒤 커밋하기 전에 한 번 실행: python3 tools/make_index.py
index.json의 각 파일에 rev(내용 지문)를 다시 계산해 넣습니다. 앱은 이 rev를 받은 파일과 비교해 '업데이트 있음'을 알립니다."""
import json, hashlib, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(root, 'index.json')
idx = json.load(open(p, encoding='utf-8'))
def rev(rel):
    b = open(os.path.join(root, rel), 'rb').read().replace(b'\r\n', b'\n').rstrip(b'\n')
    return hashlib.sha1(b).hexdigest()[:12]
n = 0
for key in ('books', 'shared'):
    for e in idx.get(key, []):
        f = e.get('file')
        if f and os.path.exists(os.path.join(root, f)):
            r = rev(f)
            if e.get('rev') != r:
                e['rev'] = r; n += 1
json.dump(idx, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('rev 갱신:', n)

# 장별 해설 목록: chapters/index.json = {schema, updated, chapters: {"권번호": {"장번호": {"rev", "status"}}}}
# 앱은 이 작은 파일만 먼저 받아, 지금 읽는 장의 해설이 DB에 있는지 확인한다.
import glob, datetime
chap = {}
for f in sorted(glob.glob(os.path.join(root, 'chapters', '*', '*.json'))):
    rel = os.path.relpath(f, root).replace(os.sep, '/')
    if rel.endswith('/index.json'):
        continue
    d = json.load(open(f, encoding='utf-8'))
    chap.setdefault(str(d['book']), {})[str(d['chapter'])] = {'rev': rev(rel), 'status': d.get('status', 'draft')}
cp = os.path.join(root, 'chapters', 'index.json')
old = json.load(open(cp, encoding='utf-8')) if os.path.exists(cp) else {}
if old.get('chapters') != chap:
    os.makedirs(os.path.dirname(cp), exist_ok=True)
    json.dump({'schema': 1, 'updated': datetime.date.today().isoformat(), 'chapters': chap},
              open(cp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('chapters/index.json 갱신:', sum(len(v) for v in chap.values()), '장')
