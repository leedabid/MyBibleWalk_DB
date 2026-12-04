# -*- coding: utf-8 -*-
"""
장별 해석(AI 해석 형식, Claude 작성)을 쓰는 데 쓰는 도구 모음. 작성 지침: docs/CHAPTER_WRITING.md

명령줄:
  python3 tools/chapter_kit.py next 6          # 아직 안 쓴 다음 장 6개(작성 순서대로)
  python3 tools/chapter_kit.py check FILE...   # 장 파일 형식·분량 검사(문제 있으면 종료 코드 1)
  python3 tools/chapter_kit.py progress        # 진행 상황

장 파일을 만드는 스크립트에서:
  import sys; sys.path.insert(0, 'tools'); import chapter_kit as K
  K.save(book, chapter, overview=[...], geography={...}, history=[...], language=[...], culture=[...], interpretation=[...])
  - overview/history/language/culture/interpretation: [{"heading": "…", "body": "문단\\n문단"}, …]
  - K.book_level(book) : 같은 권의 다른 장에 이미 쓴 '권 단위' 소제목(개요 1~4번, 해석 1번)을 돌려준다 → 그대로 재사용 가능
  - K.coord('rameses') 또는 K.coord_by_name('라암셋') : 공용 지명 자료의 대표 좌표 (모르면 (None, None))
  - K.journey(book) : 이 권의 여정 경로·순서 {"routes": [...], "timeline": [...]} (shared/geo.json에서)
"""
import json, os, sys, glob, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (권 번호, 이름, 장 수) — 개역개정 기준
BOOKS = [
    (1, '창세기', 50), (2, '출애굽기', 40), (3, '레위기', 27), (4, '민수기', 36), (5, '신명기', 34),
    (6, '여호수아', 24), (7, '사사기', 21), (8, '룻기', 4), (9, '사무엘상', 31), (10, '사무엘하', 24),
    (11, '열왕기상', 22), (12, '열왕기하', 25), (13, '역대상', 29), (14, '역대하', 36), (15, '에스라', 10),
    (16, '느헤미야', 13), (17, '에스더', 10), (18, '욥기', 42), (19, '시편', 150), (20, '잠언', 31),
    (21, '전도서', 12), (22, '아가', 8), (23, '이사야', 66), (24, '예레미야', 52), (25, '예레미야애가', 5),
    (26, '에스겔', 48), (27, '다니엘', 12), (28, '호세아', 14), (29, '요엘', 3), (30, '아모스', 9),
    (31, '오바댜', 1), (32, '요나', 4), (33, '미가', 7), (34, '나훔', 3), (35, '하박국', 3),
    (36, '스바냐', 3), (37, '학개', 2), (38, '스가랴', 14), (39, '말라기', 4),
    (40, '마태복음', 28), (41, '마가복음', 16), (42, '누가복음', 24), (43, '요한복음', 21), (44, '사도행전', 28),
    (45, '로마서', 16), (46, '고린도전서', 16), (47, '고린도후서', 13), (48, '갈라디아서', 6), (49, '에베소서', 6),
    (50, '빌립보서', 4), (51, '골로새서', 4), (52, '데살로니가전서', 5), (53, '데살로니가후서', 3),
    (54, '디모데전서', 6), (55, '디모데후서', 4), (56, '디도서', 3), (57, '빌레몬서', 1), (58, '히브리서', 13),
    (59, '야고보서', 5), (60, '베드로전서', 5), (61, '베드로후서', 3), (62, '요한일서', 5), (63, '요한이서', 1),
    (64, '요한삼서', 1), (65, '유다서', 1), (66, '요한계시록', 22),
]
NAME = {b: n for b, n, _ in BOOKS}
COUNT = {b: c for b, _, c in BOOKS}
# 작성 순서: 출애굽기부터 요한계시록까지, 그다음 창세기 (사용자가 2026-12-03에 정함)
ORDER = list(range(2, 67)) + [1]

# 권마다 지리 탭 지도에 함께 그릴 여정(없으면 shared/geo.json에서 그 권에 붙은 여정을 씀)
JOURNEYS = {
    2: ['exodus-sinai', 'sinai-moab', 'jordan-canaan'],   # 출애굽기: 목적지까지 이어지는 전체 여정
    3: ['exodus-sinai', 'sinai-moab'],
    4: ['sinai-moab', 'jordan-canaan'],
    5: ['sinai-moab', 'jordan-canaan'],
}

# 분량 기준(글자 수). 출애굽기 1장 시범본 기준에 맞춤
MIN_BODY = {'overview': 250, 'history': 250, 'language': 200, 'culture': 250, 'interpretation': 250}
MIN_SECTIONS = {'overview': 6, 'history': 6, 'language': 8, 'culture': 7, 'interpretation': 9}
MIN_TOTAL = 12000


def path(book, chapter):
    return os.path.join(ROOT, 'chapters', '%02d' % book, '%03d.json' % chapter)


def done():
    out = set()
    for f in glob.glob(os.path.join(ROOT, 'chapters', '*', '*.json')):
        m = re.search(r'(\d\d)[/\\](\d\d\d)\.json$', f)
        if m:
            out.add((int(m.group(1)), int(m.group(2))))
    return out


def next_chapters(n):
    have = done()
    res = []
    for b in ORDER:
        for c in range(1, COUNT[b] + 1):
            if (b, c) not in have:
                res.append((b, c))
                if len(res) >= n:
                    return res
    return res


# ---------------------------------------------------------------- 지명·여정
_geo = None


def geo():
    global _geo
    if _geo is None:
        _geo = json.load(open(os.path.join(ROOT, 'shared', 'geo.json'), encoding='utf-8'))
    return _geo


def _best(p):
    if not p or not p.get('mapped') or not p.get('candidates'):
        return (None, None)
    c = p['candidates'][p.get('primary', 0)]
    if (c.get('score') or 0) < 150:   # 위치가 불확실한 지명은 좌표를 쓰지 않는다
        return (None, None)
    return (c['lat'], c['lng'])


def coord(place_id):
    for p in geo()['places']:
        if p['id'] == place_id:
            return _best(p)
    return (None, None)


def coord_by_name(name):
    for p in geo()['places']:
        if p['name'] == name:
            return _best(p)
    return (None, None)


def place_ids(query):
    """한글 이름 일부로 공용 지명 자료의 id를 찾는다(작성할 때 참고용)."""
    return [(p['id'], p['name'], _best(p)) for p in geo()['places'] if query in p['name']]


def journey(book):
    ids = JOURNEYS.get(book) or [j['id'] for j in geo()['journeys'] if book in (j.get('books') or [])]
    pmap = {p['id']: p for p in geo()['places']}
    colors = ['#2979C8', '#E65100', '#2E7D32', '#6A1B9A']
    routes, timeline = [], []
    for k, jid in enumerate(ids[:4]):
        j = next((x for x in geo()['journeys'] if x['id'] == jid), None)
        if not j:
            continue
        pts = []
        for st in j['stops']:
            lat, lng = _best(pmap.get(st.get('placeId', '')))
            ev = st.get('event', '')
            pts.append({'name': st['name'], 'lat': lat, 'lng': lng, 'note': ev[:15]})
            if len(timeline) < 40:
                timeline.append({'no': len(timeline) + 1, 'time': st.get('time', ''), 'place': st['name'],
                                 'event': ev[:60], 'ref': st.get('verses', '')})
        routes.append({'title': j['title'], 'color': colors[k % 4], 'note': j.get('period', ''), 'points': pts[:30]})
    return {'routes': routes, 'timeline': timeline}


# ---------------------------------------------------------------- 권 단위 재사용
def book_level(book):
    """같은 권에서 이미 쓴 장의 권 단위 소제목: {'overview': [개요 1~4번], 'interpretation': [해석 1번]}"""
    for c in range(1, COUNT[book] + 1):
        f = path(book, c)
        if os.path.exists(f):
            d = json.load(open(f, encoding='utf-8'))
            if d.get('style') != 'ai':
                continue
            t = d['tabs']
            return {'overview': t['overview']['sections'][:4], 'interpretation': t['interpretation']['sections'][:1]}
    return None


# ---------------------------------------------------------------- 저장과 검사
NOTES = [
    'AI(Claude)가 미리 써 둔 해석이며, 특정 주석이나 책을 옮긴 것이 아닙니다.',
    '학자들 사이에 견해가 갈리는 부분은 여러 견해를 함께 소개했습니다. 중요한 판단은 담임 목회자나 신뢰할 만한 주석과 함께 확인하세요.',
    '한글 성경 본문은 싣지 않았고, 성경 구절은 위치만 적었습니다.',
    '지도의 지명 좌표와 여정 순서는 이 저장소의 공용 지명 자료(shared/geo.json)에서 가져왔습니다. 좌표: OpenBible.info Bible Geocoding Data(CC BY 4.0).',
]


# 개역 성경체(옛 말투) 어미·표현. 해설 문장에서는 거의 쓰지 않고, 성경 본문을 옮겨 적을 때 나온다.
# 이런 말투가 보이면 한글 성경 본문을 옮긴 것으로 보고 검사에서 떨어뜨린다(본문은 싣지 않는다는 원칙).
ARCHAIC = re.compile(r'(?:할지니|할지라|지어다|하였더라|하시니라|하니라|되리라|하리라|될지라|있으리라|하옵소서|'
                     r'이르시되|가라사대|할찌|하더라|하였느니라|이니라|이로다|하매|하시매|하였나니|하시더라|느니라|'
                     r'할지어다|하라 하시|거하리라|되었더라|능하더라)(?![고는며])')  # '~되리라고 보았다' 같은 요즘 말투는 제외


def archaic_hits(doc):
    """옛 성경 말투가 나온 곳: [(탭, 소제목, 앞뒤 글)]"""
    out = []
    for key, t in doc.get('tabs', {}).items():
        if key == 'geography':
            secs = [{'heading': '지리', 'body': t.get('summary', '') + '\n' + (t.get('journey') or {}).get('summary', '')}]
            secs += [{'heading': '지명', 'body': p.get('note', '')} for p in t.get('places', [])]
        else:
            secs = t.get('sections', [])
        for sec in secs:
            for m in ARCHAIC.finditer(sec.get('heading', '') + '\n' + sec.get('body', '')):
                b = sec.get('heading', '') + '\n' + sec.get('body', '')
                out.append((key, sec.get('heading', '')[:24], b[max(0, m.start() - 30):m.end() + 5].replace('\n', ' ')))
    return out


def check(doc):
    """문제 목록을 돌려준다(빈 목록이면 통과)."""
    errs = []
    for key, head, snip in archaic_hits(doc):
        errs.append('%s: "%s" 옛 성경 말투(한글 성경 본문 인용 의심) → 요즘 말로 풀어 쓰기: …%s…' % (key, head, snip))
    if doc.get('style') != 'ai':
        errs.append('style이 ai가 아님')
    tabs = doc.get('tabs', {})
    total = 0
    for key in ['overview', 'history', 'language', 'culture', 'interpretation']:
        t = tabs.get(key)
        secs = (t or {}).get('sections') or []
        if len(secs) < MIN_SECTIONS[key]:
            errs.append('%s: 소제목 %d개(최소 %d)' % (key, len(secs), MIN_SECTIONS[key]))
        for s in secs:
            h, b = s.get('heading', ''), s.get('body', '')
            total += len(b)
            if not h.strip():
                errs.append('%s: 빈 소제목' % key)
            if len(b) < MIN_BODY[key]:
                errs.append('%s: "%s" 본문 %d자(최소 %d)' % (key, h[:20], len(b), MIN_BODY[key]))
            if '"' in b or '"' in h:
                errs.append('%s: "%s"에 큰따옴표 사용(작은따옴표로)' % (key, h[:20]))
    g = tabs.get('geography') or {}
    if len(g.get('summary', '')) < 400:
        errs.append('geography: summary %d자(최소 400)' % len(g.get('summary', '')))
    total += len(g.get('summary', ''))
    if not g.get('places'):
        errs.append('geography: places 없음')
    for p in g.get('places', []):
        for k in ('lat', 'lng'):
            v = p.get(k)
            if v is not None and not isinstance(v, (int, float)):
                errs.append('geography: %s 좌표가 숫자가 아님' % p.get('name'))
    j = g.get('journey')
    if not isinstance(j, dict) or 'has_journey' not in j:
        errs.append('geography: journey.has_journey 없음')
    if total < MIN_TOTAL:
        errs.append('전체 분량 %d자(최소 %d)' % (total, MIN_TOTAL))
    return errs


def save(book, chapter, overview, geography, history, language, culture, interpretation, updated=None):
    import datetime
    doc = {
        'schema': 1, 'kind': 'chapter', 'style': 'ai', 'book': book, 'name': NAME[book], 'chapter': chapter,
        'status': 'draft', 'updated': updated or datetime.date.today().isoformat(),
        'author': 'Claude(Anthropic)가 일반적인 성경 지식을 바탕으로 직접 쓴 해석',
        'notes': NOTES,
        'tabs': {
            'overview': {'sections': overview}, 'geography': geography, 'history': {'sections': history},
            'language': {'sections': language}, 'culture': {'sections': culture},
            'interpretation': {'sections': interpretation},
        },
    }
    errs = check(doc)
    if errs:
        print('검사 실패 — %s %d장:' % (NAME[book], chapter))
        for e in errs:
            print('  -', e)
        sys.exit(1)
    f = path(book, chapter)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    json.dump(doc, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n = sum(len(s['body']) for k, t in doc['tabs'].items() if k != 'geography' for s in t['sections'])
    print('저장: %s (%s %d장, 본문 %d자)' % (os.path.relpath(f, ROOT), NAME[book], chapter, n + len(geography.get('summary', ''))))
    return f


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'progress'
    if cmd == 'next':
        for b, c in next_chapters(int(sys.argv[2]) if len(sys.argv) > 2 else 6):
            print('%d %d %s %d장' % (b, c, NAME[b], c))
    elif cmd == 'revise':
        # 이미 쓴 장 가운데 검사에 걸리는(특히 성경 본문 인용) 장 목록
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 999
        bad = []
        for b in ORDER:
            for c in range(1, COUNT[b] + 1):
                f = path(b, c)
                if os.path.exists(f):
                    errs = check(json.load(open(f, encoding='utf-8')))
                    if errs:
                        bad.append((b, c, len(errs)))
        for b, c, k in bad[:n]:
            print('%d %d %s %d장 (문제 %d곳)' % (b, c, NAME[b], c, k))
        if not bad:
            print('고칠 장 없음')
    elif cmd == 'check':
        bad = 0
        for f in sys.argv[2:]:
            errs = check(json.load(open(f, encoding='utf-8')))
            print(f, 'OK' if not errs else '\n  - ' + '\n  - '.join(errs))
            bad += bool(errs)
        sys.exit(1 if bad else 0)
    else:
        have = done()
        total = sum(COUNT.values())
        print('작성 %d / %d장 (%.1f%%)' % (len(have), total, 100.0 * len(have) / total))
        nb = next_chapters(1)
        print('다음:', ('%s %d장' % (NAME[nb[0][0]], nb[0][1])) if nb else '모두 완료')
