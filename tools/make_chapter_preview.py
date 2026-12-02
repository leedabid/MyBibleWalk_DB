# -*- coding: utf-8 -*-
"""장별 해설 JSON을 읽기 쉬운 마크다운으로: python3 tools/make_chapter_preview.py  → preview/chapters/NN_이름_C장.md"""
import json, glob, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LV = {"full": "원문 확인", "abstract": "요약·검색 결과로만 확인", "secondary": "2차 자료", "reference": "구절 위치만"}
os.makedirs(os.path.join(root, 'preview', 'chapters'), exist_ok=True)
for f in sorted(glob.glob(os.path.join(root, 'chapters', '*', '*.json'))):
    if f.endswith('index.json'):
        continue
    d = json.load(open(f, encoding='utf-8'))
    L = [f"# {d['name']} {d['chapter']}장 — 장별 해설 ({'초안' if d['status'] == 'draft' else d['status']}, {d['updated']})", "",
         f"_{d.get('author', '')}_", ""]
    L += [f"> {n}" for n in d.get('notes', [])] + [""]
    if d.get('style') == 'ai':
        names = {'overview': '개요', 'geography': '지리', 'history': '역사', 'language': '언어', 'culture': '문화', 'interpretation': '해석'}
        for k, t in d['tabs'].items():
            L.append(f"## {names.get(k, k)}")
            if k == 'geography':
                L += ["### 지리적 배경"] + ["　" + p for p in t.get('summary', '').split('\n') if p.strip()] + [""]
                L.append("### 지명")
                L += [f"- {p['name']}: {p.get('note', '')}" for p in t.get('places', [])] + [""]
                j = t.get('journey', {})
                L += ["### 여정 전체 개요"] + ["　" + p for p in j.get('summary', '').split('\n') if p.strip()] + [""]
                L.append("### 여정 순서")
                L += [f"{e['no']}. {e.get('time', '')} {e['place']} — {e['event']} ({e.get('ref', '')})" for e in j.get('timeline', [])] + [""]
                continue
            for s in t['sections']:
                L.append(f"### {s['heading']}")
                L += ["　" + p for p in s['body'].split('\n') if p.strip()] + [""]
        out = os.path.join(root, 'preview', 'chapters', f"{d['book']:02d}_{d['name']}_{d['chapter']}장.md")
        open(out, 'w', encoding='utf-8').write("\n".join(L) + "\n")
        print(os.path.relpath(out, root))
        continue
    for t in d['tabs'].values():
        L.append(f"## {t['title']}")
        for s in t['sections']:
            L.append(f"### {s['heading']}")
            para = []
            for st in s['sentences']:
                if st.get('br') and para:
                    L += ["　" + " ".join(para), ""]; para = []
                para.append(st['text'] + "".join(f"[{n}]" for n in st['refs']) + (" (근거 없는 정리 문장)" if st.get('unsourced') else ""))
            if para:
                L += ["　" + " ".join(para), ""]
    L.append("## 참고 자료")
    for r in d['refs']:
        L.append(f"{r['n']}. {r['cite']} — {r['where']}" + (f" — <{r['url']}>" if r['url'] else "")
                 + f" ({LV.get(r['level'], r['level'])}, {r['accessed']})")
    out = os.path.join(root, 'preview', 'chapters', f"{d['book']:02d}_{d['name']}_{d['chapter']}장.md")
    open(out, 'w', encoding='utf-8').write("\n".join(L) + "\n")
    print(os.path.relpath(out, root))
