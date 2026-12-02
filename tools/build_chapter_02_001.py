# 출애굽기 1장 장별 해설(시범) — 문장마다 근거 번호. 실행하면 chapters/02/001.json 을 만든다.
import json, sys
ACC = "2026-12-02"
KD = ("C. F. Keil · F. Delitzsch, Biblical Commentary on the Old Testament: The Pentateuch(1857–78), "
      "Exodus 1 (sacred-texts.com 전자판)")
KD_URL = "https://sacred-texts.com/bib/cmt/kad/exo001.htm"
C = "Thomas L. Constable, Notes on Exodus, 2026 Edition(Sonic Light)"
C_URL = "https://soniclight.com/tcon/notes/html/exodus/exodus.htm"
NET = "The NET Bible, First Edition 각주(Biblical Studies Press), 출애굽기 1장 — biblia.com 판"
NET_URL = "https://biblia.com/bible/gs-netbible/Ex1"

refs = []
def ref(key, cite, where, url, level="full", note=None):
    r = {"n": len(refs) + 1, "key": key, "cite": cite, "where": where, "url": url,
         "accessed": ACC, "level": level, "evidence": []}
    if note: r["note"] = note
    refs.append(r)
R = {}
def add(key, *a, **k):
    ref(key, *a, **k); R[key] = len(refs)

# Keil & Delitzsch — 주해 표제(라벨)별
add("kd1", KD, "'Exo 1:1' 주해(1–5절)", KD_URL)
add("kd6", KD, "'Exo 1:6' 주해(6–7절)", KD_URL)
add("kd8", KD, "'Exo 1:8', 'Exo 1:8-9' 주해와 그 각주", KD_URL)
add("kd10", KD, "'Exo 1:10-14' 주해(10–14절)", KD_URL)
add("kd15", KD, "'Exo 1:15' 주해(15–16절)", KD_URL)
add("kd17", KD, "'Exo 1:17' 주해", KD_URL)
add("kd18", KD, "'Exo 1:18' 주해(18–19절)", KD_URL)
add("kd20", KD, "'Exo 1:20' 주해(20–21절)", KD_URL)
add("kd22", KD, "'Exo 1:22' 주해", KD_URL)
# Constable
add("c1", C, "Exposition I.A.1 'The growth of Jacob's family 1:1-7'", C_URL)
add("c8", C, "Exposition I.A.2 'The Israelites' bondage in Egypt 1:8-22' — 8절 해설과 'Identifications of Significant Pharaohs after Joseph and in Exodus' 표", C_URL)
add("c11", C, "Exposition I.A.2 — 11절 해설(비돔과 라암셋)", C_URL)
add("c15", C, "Exposition I.A.2 — 15–21절 해설(산파)", C_URL)
add("c22", C, "Exposition I.A.2 — 22절 해설(계획 D)", C_URL)
add("c9", C, "Exposition I.A.2 — 9–22절에 나오는 바로의 계획 A–D 해설", C_URL)
add("ct", C, "Exposition I.A.2 — 단락의 신학적 요약(Gordon Johnston 인용, 각주 57의 민수기 22–24장 비교)", C_URL)
# NET 각주(biblia.com 판 번호)
for v, num, what in [
    ("1:1", "1", "장 전체 개관(sn)"), ("1:1", "2", "we'elleh(tn)"), ("1:1", "3", "책 이름 셰모트(sn)"),
    ("1:5", "8", "70과 75(tc)"), ("1:6", "11", "죽음의 언급(sn)"), ("1:7", "13", "대조의 접속사(tn)"),
    ("1:7", "14", "창조 기사와의 연결(sn)"), ("1:8", "15", "연대(sn)"), ("1:8", "16", "'요셉을 알지 못하는'(sn)"),
    ("1:8", "17", "qam(tn)"), ("1:10", "20", "khakam 히트파엘(tn)"), ("1:10", "25", "바로의 정책(tn·sn)"),
    ("1:11", "26", "sare와 mas(tn)"), ("1:11", "28", "'anah(tn·sn)"), ("1:11", "30", "라암셋과 출애굽 연대(sn)"),
    ("1:12", "32", "압제와 번성의 비교(tn·sn)"), ("1:14", "36", "marar(sn)"), ("1:15", "41", "산파의 출신(tn·sn)"),
    ("1:16", "45", "해산 자리(tn)"), ("1:16", "46", "명령의 범위(sn)"), ("1:17", "49", "살려 두다(tn)"),
    ("1:20", "55", "잘 대하다(tn)"), ("1:21", "57", "집(tn)"), ("1:22", "60", "장의 절정(sn)")]:
    add("net" + num, NET, v + " 각주 " + num + " — " + what, NET_URL)
# 기타
add("bdb", "Brown-Driver-Briggs Hebrew and English Lexicon, H6531 פֶּרֶךְ 항목(Blue Letter Bible 제공)",
    "H6531 사전 항목과 성경 용례 목록", "https://blueletterbible.org/lexicon/h6531", level="abstract",
    note="검색 결과에 보인 사전 항목과 용례 목록까지 확인함")
add("strong", "Strong's Hebrew Dictionary, H6531(Blue Letter Bible 제공)", "H6531 Strong's 정의(어원)",
    "https://blueletterbible.org/lexicon/H6531/net/wlc", level="abstract", note="검색 결과에 보인 정의까지 확인함")
add("rsb", "ESV Reformation Study Bible 주석(Bible Gateway 제공)", "출애굽기 1:11 주석",
    "https://beta.biblegateway.com/resources/reformation-study-bible/Exod.1.11", level="abstract",
    note="검색 결과에 보인 주석 본문까지 확인함")
add("tips", "Translation Insights and Perspectives(TIPS), 'Translation commentary on Exod 1:16'", "출애굽기 1:16 번역 주석",
    "https://tips.translation.bible/?p=22209", level="abstract", note="검색 결과에 보인 첫 문단까지 확인함")
add("penn", "Fabrizio Pennacchietti, 'A couple of stone disks or simply a pair of disks? About the Hebrew word obnayim (Exodus 1:16; Jeremiah 18:3)', "
    "Ł. Niesiołowski-Spanò 외 엮음, Finding Myth and History in the Bible(Equinox)", "장 요약(초록)",
    "https://equinoxpub.com/home/view-chapter/?id=23757", level="abstract")
add("ivp", "Craig S. Keener, The IVP New Testament Commentary Series: Matthew(Bible Gateway 제공)",
    "마태복음 2:13–15 해설 'Jesus Anticipated Salvation for God's People'",
    "https://www.biblegateway.com/resources/ivp-nt/Jesus-Anticipated-Salvation-Gods-People", level="abstract",
    note="검색 결과에 보인 문단까지 확인함")
# 성경 구절 위치만(본문은 싣지 않음)
add("b_ex1_22", "출애굽기", "1:22", "", level="reference")
add("b_ex5_2", "출애굽기", "5:2", "", level="reference")
add("b_lev25", "레위기", "25:43, 25:46, 25:53", "", level="reference")
add("b_acts5", "사도행전", "5:29", "", level="reference")

def S(text, *keys, br=False, unsourced=False):
    d = {"text": text, "refs": [R[k] for k in keys]}
    if br: d["br"] = True
    if unsourced or not keys:
        d["unsourced"] = True
    return d

tabs = {}
tabs["overview"] = {"title": "이 장의 흐름", "sections": [
 {"id": "flow", "heading": "장의 구성", "sentences": [
  S("Constable은 출애굽기 1장을 야곱 집안의 번성(1–7절)과 이스라엘이 이집트에서 종살이하게 된 과정(8–22절), 두 단락으로 나눈다.", "c1", "c8"),
  S("그는 1–7절의 목적을 세 가지로 든다. 이스라엘 자손을 이 책의 중심 인물로 소개하고, 그들을 야곱과 이어 이집트에 있게 된 까닭을 밝히며, 창세기와 출애굽기 사이에 수가 크게 늘어난 것을 설명하는 것이다.", "c1"),
  S("8–22절에 나오는 바로의 조치를 Constable은 계획 A부터 D까지 차례로 이어지는 계획으로 설명하며, 마지막 계획 D가 22절의 나일강 명령이다.", "c9", "c22", br=True),
  S("NET 성경 각주는 이 장이 이스라엘의 번성에서 시작해 점점 거세지는 반대로 나아가며, 그 반대를 통해 오히려 하나님의 능력이 드러난다고 요약한다.", "net1"),
 ]},
 {"id": "link", "heading": "창세기와 이어지는 시작", "sentences": [
  S("히브리어 본문에서 출애굽기는 '그리고 이것들은'(we'elleh)으로 시작하며, NET 각주는 이 접속사가 창세기에서 이어지는 새 단락임을 보여 준다고 설명한다.", "net2"),
  S("책의 히브리어 이름 '셰모트'(이름들)도 이 책을 창세기와 이어 주고, 백성이 자기 조상을 기억하고 있었음을 보여 준다는 것이 같은 각주의 설명이다.", "net3"),
  S("5절의 70명은 창세기 46:27의 수를 다시 적은 것인데, K&D는 이 수에 야곱 자신이 들어 있다고 본다.", "kd1", br=True),
  S("한편 그리스어 역본(칠십인역)의 출애굽기 1:5와 창세기 46:27, 그리고 쿰란 사본 두 개는 75명으로 적으며, NET 각주는 이를 세는 방법이 다른 데서 생긴 차이로 설명한다.", "net8"),
  S("요셉이 형제들 목록에 들지 않고 5절에서 따로 언급되는 것은 그가 이미 이집트에서 높은 자리에 있었기 때문이라고 K&D는 설명한다.", "kd1"),
 ]},
]}

tabs["geography"] = {"title": "지리", "sections": [
 {"id": "goshen", "heading": "이스라엘이 머문 땅", "sentences": [
  S("7절에서 그들로 가득 찼다는 '땅'을 K&D는 이집트, 그중에서도 고센 땅으로 본다.", "kd6"),
 ]},
 {"id": "cities", "heading": "비돔과 라암셋(11절)", "sentences": [
  S("K&D는 11절의 두 성을 수확물을 저장하고 군대에 보급하던 창고 성으로 보며, 칠십인역처럼 '요새 성'으로 옮기는 것은 받아들이지 않는다.", "kd10"),
  S("ESV 개혁주의 스터디 바이블 주석도 이 두 성을 농산물과 군수품을 저장하던 곳으로 설명하며, 전략적 요충지인 나일강 삼각주 지역에 있었다고 적는다.", "rsb"),
  S("K&D는 비돔을 헤로도토스가 언급한 파투모스와 같은 곳으로 보고, 와디 투밀라트에 두는 견해를 소개한다.", "kd10", br=True),
  S("라암셋은 오늘날의 벨베이스가 아니라 옛 헤로폴리스라는 것이 K&D의 판단이며, 그 근거로 칠십인역 창세기 46:29가 요셉과 야곱이 만난 곳을 헤로폴리스로 적은 점을 든다.", "kd10"),
  S("Constable은 비돔을 텔 엘마스후타나 텔 에르레타베, 또는 헬리오폴리스로, 라암셋을 칸티르나 타니스로 볼 수 있다고 하면서 어느 하나로 단정하지 않는다.", "c11"),
  S("이처럼 두 성의 정확한 자리는 주석가마다 다르게 본다.", "kd10", "c11"),
 ]},
 {"id": "nile", "heading": "나일강", "sentences": [
  S("22절에서 바로는 온 백성에게 히브리 남자 아기를 나일강에 던지라고 명령한다.", "b_ex1_22"),
  S("Constable은 이집트 사람들이 나일강을 신으로 여겼으므로, 바로가 이 명령을 따르는 일을 일종의 예배 행위로 삼으려 했을 수도 있다고 조심스럽게 제안한다.", "c22"),
 ]},
]}

tabs["history"] = {"title": "역사", "sections": [
 {"id": "king", "heading": "'요셉을 알지 못하는 새 왕'(8절)", "sentences": [
  S("K&D는 '새롭다'는 말만으로 이 왕이 새 왕조에 속했다고 확정할 수는 없지만, 통치 방침이 바뀐 것을 가장 쉽게 설명해 주므로 그럴 가능성이 매우 크다고 본다.", "kd8"),
  S("같은 주석은 이 문제가 신학적으로 직접 중요한 것은 아니라고 덧붙인다.", "kd8"),
  S("NET 각주는 성경의 숫자를 문자 그대로 계산하면 야곱이 이집트로 내려간 때가 주전 1876년경, 요셉이 죽은 때가 주전 1806년경이 된다고 적는다.", "net15", br=True),
  S("같은 각주는 힉소스 시대에 대한 견해가 갈린다고 밝히며, 새 왕을 아흐모세나 투트모세 1세로 볼 수 있다고 한다.", "net15"),
  S("Constable은 새 왕이 제18왕조를 연 아흐모세(주전 1570–1546년 재위)였을 수도 있지만, 그 바로 뒤를 이은 왕, 그중에서도 투트모세 1세였을 가능성이 가장 크다고 본다.", "c8"),
  S("그가 실은 바로 목록은 모든 동일시를 '개연성 있는' 것으로 표시하며, 투트모세 1세(주전 1525–1512년경)를 15–22절에서 히브리 남자 아기를 죽이게 한 왕으로 놓는다.", "c8"),
  S("Constable은 Leon Wood와 John Rea가 이 새 왕을 힉소스 왕으로 본다는 것도 소개한다.", "c8"),
  S("본문이 왕의 이름을 밝히지 않은 까닭을 Constable은 강조점이 왕이 아니라 압제에 있기 때문이라고 설명한다.", "c8"),
 ]},
 {"id": "date", "heading": "'라암셋'이라는 이름과 출애굽 연대", "sentences": [
  S("NET 각주는 11절의 도시 이름 '라암셋' 때문에 이 시대의 바로를 람세스 2세로 보고 출애굽을 늦은 연대로 잡는 학자들이 많다고 소개한다.", "net30"),
  S("그러나 같은 각주는 람세스 2세가 다스리며 이스라엘을 압제하고 있었다고 가정하더라도 이때는 아직 모세가 태어나기 전이므로, 이 구절만으로 출애굽을 람세스 시대로 볼 수는 없다고 지적한다.", "net30"),
  S("NET 각주는 이 도시 이름이 나중 시대의 이름으로 바뀌어 적혔을 수 있다고 본다.", "net30", br=True),
  S("Constable도 이 도시가 힉소스 시대부터 있었고 람세스 2세가 다시 지었기 때문에 1:11이 나중 이름을 썼을 것이라는 설명을 따른다.", "c11"),
  S("ESV 개혁주의 스터디 바이블 주석 역시 이 건축이 압제의 이른 단계에 나오므로, 흔히 출애굽의 바로로 여겨지는 람세스 2세의 공사로 보기에는 너무 이르다고 설명한다.", "rsb"),
  S("이처럼 출애굽 연대를 이르게(주전 15세기) 보느냐 늦게(주전 13세기) 보느냐는 학자들 사이에 견해가 갈리며, 이 장의 본문만으로는 결론을 내리기 어렵다.", unsourced=True),
 ]},
 {"id": "aim", "heading": "압제의 목적", "sentences": [
  S("10절에서 왕이 두려워한 것은 정복이 아니라, 전쟁이 나면 이스라엘이 적과 손잡고 이집트를 떠나는 일이었다고 K&D는 설명한다.", "kd10"),
  S("K&D는 바로가 강제 노동으로 이스라엘의 몸의 힘을 꺾고, 수가 늘어나는 것을 늦추며, 자유를 바라는 마음을 짓누르려 했다고 본다.", "kd10"),
  S("NET 각주도 바로의 정책이 이스라엘을 계속 종으로 묶어 두고 빠져나가지 못하게 하려는 것이었다고 설명한다.", "net25"),
 ]},
]}

tabs["language"] = {"title": "언어", "sections": [
 {"id": "w1", "heading": "번성하다 — פָּרָה (파라) · שָׁרַץ (샤라츠) · רָבָה (라바) · עָצַם (아참) (7절)", "sentences": [
  S("NET 각주는 7절의 이 네 동사가 창세기 창조 기사와 문학적으로 이어져 있다고 설명한다.", "net14"),
  S("본문은 이스라엘의 번성을 생육하고 번성하여 땅에 충만하라는 하나님의 처음 명령의 말로 그려, 그 번성이 하나님의 복이자 하나님의 뜻에 맞는 일이었음을 보여 준다는 것이다.", "net14"),
  S("K&D도 '불어나다'(샤라츠)와 '번성하다'가 창세기 1:28과 8:17을, '강하다'가 창세기 18:18을 떠올리게 한다고 본다.", "kd6"),
  S("'매우'(메오드)를 두 번 겹쳐 쓴 것은 강함을 더 강조하는 표현이라고 NET 각주는 설명한다.", "net14"),
 ]},
 {"id": "w2", "heading": "일어나다 — קוּם (쿰), 알지 못하다 (8절)", "sentences": [
  S("8절의 '일어났다'(쿰)를 NET 각주는 '권력을 잡았다'는 뜻으로 풀고, K&D도 이 동사가 왕위에 올랐다는 뜻이라고 설명한다.", "net17", "kd8"),
  S("K&D는 '요셉을 알지 못했다'는 말을 단순히 잊었다는 뜻이 아니라 요셉의 공로를 인정하려 하지 않았다는 뜻으로 읽는다.", "kd8"),
  S("NET 각주는 히브리어에서 이 관계절이 문장 맨 끝에 놓인 점에 주목하며, 이것이 바로가 여호와를 알지 못한다는 주제를 처음 내놓는다고 본다.", "net16"),
  S("바로가 여호와를 알지 못한다고 직접 말하는 장면은 출애굽기 5:2에 나온다.", "b_ex5_2"),
 ]},
 {"id": "w3", "heading": "지혜롭게 하다 — חָכַם (하감)의 히트파엘형 (10절)", "sentences": [
  S("NET 각주는 이 형태가 '약삭빠르게 처리하자'는 뜻의 권유형이며, 기술과 관련된 낱말이라고 설명한다.", "net20"),
  S("K&D는 이 말을 교활하게 행한다는 뜻, 곧 정치적 꾀로 읽는다.", "kd10"),
 ]},
 {"id": "w4", "heading": "감독과 강제 노동 — שָׂרֵי מִסִּים (사레 미심) (11절)", "sentences": [
  S("NET 각주에 따르면 '사레'는 문맥에 따라 우두머리·관리·지휘관 등으로 옮겨지고, '마스'는 대가 없이 일하도록 조직된 노동 무리, 곧 부역을 가리킨다.", "net26"),
  S("K&D도 '미심'을 봉건적 의무가 아니라 노예처럼 부리는 노동자로 본다.", "kd10"),
 ]},
 {"id": "w5", "heading": "괴롭게 하다 — עָנָה (아나) (11절)", "sentences": [
  S("NET 각주는 이 동사가 학대와 모욕까지 포함하는 넓은 뜻의 압제를 가리키며, 이스라엘의 기를 꺾으려는 것이었다고 설명한다.", "net28"),
  S("K&D는 감독들이 힘든 노동으로 이스라엘을 '굽게'(아나) 하려 했다고 풀이한다.", "kd10"),
 ]},
 {"id": "w6", "heading": "엄하게 — פֶּרֶךְ (페레크) (13–14절)", "sentences": [
  S("브라운-드라이버-브릭스 사전은 이 명사를 가혹함, 엄혹함으로 풀며, 출애굽기 1:13–14 말고도 레위기 25장과 에스겔 34:4에 쓰인다고 적는다.", "bdb"),
  S("Strong 사전은 이 낱말이 '쪼개다'는 뜻의 쓰이지 않는 어근에서 왔다고 설명하고, K&D도 '부수다, 짓누르다'는 뜻의 아람어 어근과 연결한다.", "strong", "kd10"),
  S("레위기 25장에서는 이스라엘 사람이 동족을 이렇게 엄하게 부리지 말라는 규정에 같은 낱말이 쓰인다.", "b_lev25", "bdb"),
 ]},
 {"id": "w7", "heading": "쓰게 하다 — מָרַר (마라르) (14절)", "sentences": [
  S("NET 각주는 14절의 '괴롭게(쓰게) 하였다'는 동사가 유월절의 쓴 나물을 미리 내다본다고 설명한다.", "net36"),
 ]},
 {"id": "w8", "heading": "해산 자리 — אָבְנַיִם (오브나임) (16절)", "sentences": [
  S("이 낱말은 구약에서 출애굽기 1:16과 예레미야 18:3에만 나오는 쌍수형 명사로, 예레미야에서는 토기장이의 물레를 뜻하지만 출애굽기에서의 뜻은 분명하지 않다고 Pennacchietti는 설명한다.", "penn"),
  S("K&D도 예레미야 18:3의 용례를 들면서 이 낱말을 해산하는 자리에 적용하는 해석을 따른다.", "kd15"),
  S("번역 주석(TIPS)은 '두 돌'이라는 뜻에서 출발해, 여인이 앉거나 무릎을 꿇고 해산하던 두 개의 돌로 된 해산 의자를 가리킬 수 있다고 본다.", "tips"),
  S("NET 성경은 원문이 '해산 의자'이지만 오늘날 잘 알려지지 않은 물건이라 '해산할 때'로 옮겼다고 밝힌다.", "net45"),
 ]},
 {"id": "w9", "heading": "건강하다 — חָיוֹת (하요트) (19절)", "sentences": [
  S("19절에서 산파들은 히브리 여인들이 '건강하여'(하요트) 산파가 가기 전에 해산한다고 대답했는데, K&D는 이 대답으로 산파들이 왕을 속였다고 본다.", "kd18"),
 ]},
 {"id": "w10", "heading": "집 — בָּתִּים (바팀) (21절)", "sentences": [
  S("NET 각주는 21절의 '집'을 '가정' 또는 '가족'으로 옮길 수 있다고 설명한다.", "net57"),
  S("K&D는 여기서 '집'이 건물이 아니라 가족과 혈통을 뜻하며, 하나님이 산파들에게 가정을 주시고 그 자손을 지켜 주셨다는 뜻이라고 본다.", "kd20"),
  S("같은 주석은 '집을 세운다'는 같은 표현이 사무엘하 7:27과 룻기 4:11에도 나온다고 비교한다.", "kd20"),
 ]},
]}

tabs["culture"] = {"title": "문화", "sections": [
 {"id": "labor", "heading": "부역과 벽돌 일", "sentences": [
  S("NET 각주에 따르면 11절의 '마스'는 대가 없이 일하도록 조직된 노동 무리, 곧 부역을 뜻하며, 신명기 20:11, 여호수아 17:13, 열왕기상 9:15, 21에도 같은 제도가 나온다.", "net26"),
  S("K&D는 이스라엘이 한 일에 진흙으로 벽돌을 빚는 일, 그 벽돌로 짓는 일, 그리고 밭에 물을 대는 일을 포함한 들일이 들어 있었다고 설명한다.", "kd10"),
  S("같은 주석은 테베의 한 벽화에 이집트 감독 아래에서 벽돌을 만드는 외국인 노동자들이 그려져 있다고 소개하면서도, 그들이 이스라엘 사람이라고 확정할 수는 없다고 덧붙인다.", "kd10"),
 ]},
 {"id": "midwives", "heading": "산파 십브라와 부아", "sentences": [
  S("K&D는 15절의 히브리 산파들을 아마 산파들의 우두머리였을 것으로 본다.", "kd15"),
  S("Constable은 두 여인이 모든 히브리 여인의 해산을 맡을 수는 없었을 것이므로, 이들은 이집트 정부의 관리였을 가능성이 크다고 본다.", "c15"),
  S("이들이 히브리 사람이었는지에 대해 NET 각주는 히브리어 구문이 '히브리 여인들의 산파'로도 읽힐 수 있어 이집트 여인이었을 가능성도 있지만, 두 사람의 이름이 히브리식이라 그렇게 보기 어렵다고 설명한다.", "net41", br=True),
  S("Constable이 인용하는 자료는 이들을 히브리 사람이거나 적어도 셈족 사람이며 이집트 사람은 분명히 아니라고 본다.", "c15"),
 ]},
 {"id": "birth", "heading": "해산 풍습", "sentences": [
  S("16절의 '해산 자리'는 여인이 앉거나 무릎을 꿇고 해산하던 두 개의 돌로 된 의자를 가리킬 수 있다는 해석이 있다.", "tips"),
  S("그러나 이 낱말의 뜻 자체가 분명하지 않다는 지적도 있어, 당시의 해산 도구를 단정하기는 어렵다.", "penn"),
 ]},
 {"id": "nile", "heading": "나일강과 이집트 종교", "sentences": [
  S("Constable은 이집트 사람들이 나일강을 신으로 여겼다고 설명하며, 22절의 명령이 그런 종교적 의미를 띠었을 가능성을 제안한다.", "c22"),
 ]},
]}

tabs["interpretation"] = {"title": "해석", "sections": [
 {"id": "p1", "heading": "1–7절 — 복 아래에서 불어난 백성", "sentences": [
  S("Constable은 고센에서 이스라엘이 번성한 것이 조상들에게 주신 약속을 하나님께서 이루어 가시며 내리신 복이었다고 설명한다.", "c1"),
  S("NET 각주는 7절이 창조 때의 '생육하고 번성하라'는 말을 되울려, 땅을 채우라는 창조의 사명이 이제 아브라함의 자손을 통해 이루어지기 시작함을 보여 준다고 본다.", "net14"),
  S("또 6절에서 요셉 세대의 죽음을 말한 것은 7절의 번성과 대비시키려는 것이라고 NET 각주는 설명한다.", "net11", "net13"),
 ]},
 {"id": "p2", "heading": "8–14절 — 압제할수록 더 번성함", "sentences": [
  S("K&D는 압제가 오히려 이스라엘의 번성을 더하게 했고, 그래서 이집트 사람들이 두려워했다고 설명한다.", "kd10"),
  S("NET 각주는 12절의 '…할수록 …하였다'는 비교 구문에 주목하며, 창세기 12장에서 약속되고 15장에서 예고된 하나님의 복이 압제 속에서도 번성을 일으켰다고 본다.", "net32"),
 ]},
 {"id": "p3", "heading": "15–21절 — 하나님을 두려워한 산파들", "sentences": [
  S("K&D는 17절에서 산파들이 두려워한 '하나님'(하엘로힘)을 참되고 인격적인 하나님으로 읽는다.", "kd17"),
  S("NET 각주는 17절의 '살렸다'가 '살려 두다, 살게 하다'는 뜻으로, 바로의 명령과 정반대의 행동이라고 설명한다.", "net49"),
  S("19절의 대답에 대해 Constable은 완전히 사실이었을 수도, 온전히 사실은 아니었을 수도 있다고 보며, 성경이 그 자리에서 거짓을 꾸짖지 않고 아기를 죽이지 않은 일을 칭찬한다는 해석을 소개한다.", "c15", br=True),
  S("K&D는 이 문제에 대해 하나님께서 산파들에게 상을 주신 것은 거짓말 때문이 아니라 하나님의 백성에게 자비를 베풀었기 때문이라는 아우구스티누스의 말을 인용한다.", "kd18"),
  S("NET 각주는 20절에서 하나님이 산파들을 잘 대하신 것이 그들의 경외와 순종에 따른 결과임을 접속사가 보여 준다고 설명한다.", "net55"),
  S("K&D는 산파들이 남자 아기를 살려 이스라엘의 가정을 세웠으므로 하나님께서 그들의 가정을 세워 주셨다고 풀이한다.", "kd20"),
 ]},
 {"id": "p4", "heading": "22절 — 마지막 명령과 다음 장으로의 연결", "sentences": [
  S("NET 각주는 22절을 이 장의 절정으로 보며, 이 구절이 바로의 딸이 모세를 건지는 다음 이야기로 넘어가는 다리 역할을 한다고 설명한다.", "net60"),
  S("Constable은 이 계획이 이집트 사람들이 협조하지 않고 바로의 딸조차 따르지 않아 실패한 것으로 보인다고 설명한다.", "c22"),
  S("K&D도 출애굽 때 이스라엘의 수를 보면 이 명령이 끝까지 다 시행되지는 않았다고 본다.", "kd22"),
 ]},
 {"id": "message", "heading": "이 장의 핵심 메시지", "sentences": [
  S("Constable은 Gordon Johnston의 말을 빌려, 하나님은 생명을 위협하는 거센 반대 속에서도 언약의 약속을 신실하게 이루신다는 것을 이 단락의 중심 생각으로 꼽는다.", "ct"),
  S("NET 각주도 이 장에서 하나님의 능력이 바로 그 반대를 통해 드러난다고 요약한다.", "net1"),
  S("Constable이 인용하는 자료는 출애굽기 1–2장과 민수기 22–24장을 나란히 놓고, 두 곳 모두 한 나라의 왕이 이스라엘을 막으려 했으나 하나님의 계획을 꺾지 못했음을 보여 준다고 비교한다.", "ct"),
 ]},
 {"id": "christ", "heading": "그리스도 중심으로 읽기", "sentences": [
  S("Keener는 마태복음 2장 해설에서 예수님을 모세보다 더 큰 약속된 분(신명기 18:18)으로 제시하며, 바로가 이스라엘 남자 아기들을 죽일 때 하나님이 모세를 지키셨던 일을 함께 언급한다.", "ivp"),
  S("같은 주석은 마태가 호세아 11:1을 인용해 예수님 안에서 새로운 출애굽이 시작됨을 보여 준다고 설명한다.", "ivp"),
 ]},
 {"id": "apply", "heading": "오늘의 적용", "sentences": [
  S("Constable은 산파들이 하나님을 두려워했기에 사람의 생명을 귀하게 여기게 되었고, 바로의 명령이 하나님의 근본 명령과 어긋났기 때문에 사람보다 하나님께 순종하기를 택했다고 설명한다.", "c15"),
  S("그는 모든 생명이 하나님께 속해 있다는 것을 그 근거로 든다.", "c15"),
  S("사람보다 하나님께 순종하는 것이 마땅하다는 말은 사도행전 5:29에 나온다.", "b_acts5"),
 ]},
 {"id": "debate", "heading": "논쟁과 유의할 점", "sentences": [
  S("새 왕이 누구인지, 출애굽이 언제였는지는 주석가마다 다르게 보며, 모든 동일시는 개연성의 수준이다.", "c8", "net15"),
  S("산파들의 대답이 거짓이었는지, 그렇다면 어떻게 보아야 하는지에 대해서도 해석이 갈린다.", "c15", "kd18"),
  S("NET 각주는 16절의 명령이 모든 아기를 죽이라는 것이었다면 히브리 백성이 사라졌을 것이므로 일시적이거나 선택적인 명령이었을 것이라고 보며, 이야기가 왕을 어리석게 그린다고 설명한다.", "net46"),
 ]},
]}

# 참고 자료 번호를 본문에 처음 나오는 순서대로 다시 매긴다
order = []
for t in tabs.values():
    for sec in t["sections"]:
        for st in sec["sentences"]:
            for n in st["refs"]:
                if n not in order: order.append(n)
remap = {old_n: i + 1 for i, old_n in enumerate(order)}
for t in tabs.values():
    for sec in t["sections"]:
        for st in sec["sentences"]:
            st["refs"] = [remap[n] for n in st["refs"]]
refs = sorted([dict(r, n=remap[r["n"]]) for r in refs if r["n"] in remap], key=lambda r: r["n"])

doc = {
 "schema": 1, "kind": "chapter", "book": 2, "name": "출애굽기", "chapter": 1,
 "status": "draft", "updated": ACC,
 "author": "Claude(Anthropic)가 아래 출처를 직접 열어 읽고 한국어로 다시 써서 작성",
 "notes": [
  "문장 끝 번호는 맨 아래 참고 자료의 번호입니다. 번호를 누르면 출처의 정확한 위치(주해 표제·각주 번호)와 확인 수준이 나옵니다.",
  "출처를 그대로 옮기지 않고 한국어로 다시 썼으며, 원문 발췌와 한글 성경 본문은 싣지 않았습니다.",
  "Keil & Delitzsch(19세기)와 Constable(2026년판)은 보수적 복음주의 관점의 주석입니다. 비평학계의 견해는 다른 자료를 함께 보아야 합니다.",
  "확인 수준이 '요약·검색 결과로만 확인'인 출처는 전문을 열어 보지 못했습니다. 검증본(verified)으로 올리기 전에 전문과 대조해야 합니다.",
  "교단(감리교·장로교·침례교)별 해석 비교는 아직 쓰지 않았습니다.",
 ],
 "tabs": tabs,
 "refs": [{k: v for k, v in r.items() if k != "key"} for r in refs],
}
# 쓰이지 않은 참고 자료가 있으면 알려 준다
unused = [k for k, n in R.items() if n not in remap]
if unused: print("UNUSED REFS:", unused, file=sys.stderr)
out = sys.argv[1]
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("sentences:", sum(len(s["sentences"]) for t in tabs.values() for s in t["sections"]), "refs:", len(refs))
