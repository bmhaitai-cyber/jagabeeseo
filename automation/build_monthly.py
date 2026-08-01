# -*- coding: utf-8 -*-
"""
자가비서 월간 트렌드 리포트 빌더
사용법: python3 build_monthly.py <데이터.json> [마스코트.png]
매월 데이터 JSON만 교체하면 동일 레이아웃으로 리포트가 생성됩니다.
출력: monthly_<issue>.html / monthly_<issue>.pdf
"""
import json, sys, base64, io
from pathlib import Path

DATA_PATH = sys.argv[1] if len(sys.argv) > 1 else "월간_데이터_2026-06.json"
MASCOT = sys.argv[2] if len(sys.argv) > 2 else "mascot.png"
D = json.loads(Path(DATA_PATH).read_text(encoding="utf-8"))

def b64img(path, size):
    from PIL import Image
    im = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()

M_LOGO = b64img(MASCOT, 84)
M_BIG  = b64img(MASCOT, 300)

CSS = """
*{margin:0;padding:0;box-sizing:border-box;}
:root{--green:#14352A;--green2:#1E4A39;--green3:#2A5C48;--cream:#F6F4EC;--card:#FFFFFF;
--ink:#1A2A22;--sub:#5C685F;--faint:#8C968D;--ter:#D96D3F;--ter-bg:#F8E4D9;--gold:#C9A227;
--gold-bg:#F5ECD2;--sage:#E2EAE0;--line:#E4E0D3;--red:#C0442E;--red-bg:#F6E0DB;}
body{font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:var(--ink);}
.page{position:relative;width:1280px;height:720px;background:var(--cream);overflow:hidden;page-break-after:always;}
.phead{display:flex;justify-content:space-between;align-items:center;padding:26px 60px 0;}
.brand{display:flex;align-items:center;gap:10px;}
.mimg{width:34px;height:34px;border-radius:10px;background:#fff;border:1px solid var(--line);object-fit:contain;padding:2px;}
.brand b{font-size:20px;font-weight:900;color:var(--green);}
.brand span{font-size:12px;color:var(--faint);font-weight:700;letter-spacing:.12em;margin-left:4px;}
.meta{font-size:14px;color:var(--sub);font-weight:700;letter-spacing:.05em;}
.meta b{color:var(--green);}
.pfoot{position:absolute;bottom:0;left:0;right:0;display:flex;justify-content:space-between;align-items:center;padding:0 60px 22px;font-size:12.5px;color:var(--faint);}
.pfoot .pg{font-size:14px;font-weight:900;color:var(--green);}
.body{padding:24px 60px 0;}
.eyebrow{display:inline-block;background:var(--green);color:var(--cream);font-size:13px;font-weight:800;letter-spacing:.18em;padding:7px 16px;border-radius:20px;}
.eyebrow.ter{background:var(--ter);} .eyebrow.gold{background:var(--gold);color:#3A2E00;}
h1.sec{font-size:44px;font-weight:900;color:var(--green);letter-spacing:-.02em;margin:14px 0 6px;line-height:1.15;}
p.lede{font-size:18px;color:var(--sub);font-weight:500;line-height:1.55;}
.grid{display:grid;gap:16px;}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px 26px;}
.label{font-size:14px;font-weight:800;color:var(--sub);letter-spacing:.06em;}
.chip{display:inline-block;font-size:14px;font-weight:800;padding:5px 14px;border-radius:18px;}
.c-green{background:var(--sage);color:var(--green2);} .c-ter{background:var(--ter-bg);color:#A94E24;}
.c-gold{background:var(--gold-bg);color:#8A6D0B;} .c-red{background:var(--red-bg);color:var(--red);}
.up{color:#2E7D4F;font-weight:900;} .dn{color:var(--red);font-weight:900;}
.note{font-size:12px;color:var(--faint);}
.photo{border-radius:12px;display:flex;align-items:center;justify-content:center;position:relative;}
.photo .em{filter:drop-shadow(0 4px 10px rgba(0,0,0,.18));}
/* 표지 */
.cover{background:var(--green);color:var(--cream);}
.cover .dots{position:absolute;right:130px;top:100px;width:190px;height:130px;background-image:radial-gradient(rgba(246,244,236,.32) 2.5px,transparent 2.5px);background-size:22px 22px;}
.cover-head{display:flex;justify-content:space-between;align-items:center;padding:42px 64px 0;}
.cover-head b{font-size:24px;font-weight:900;}
.cover-head .tag{font-size:14px;letter-spacing:.28em;font-weight:700;color:rgba(246,244,236,.72);}
/* 목차 */
.toc-ch{display:flex;gap:20px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line);}
.toc-ch:last-child{border-bottom:none;}
.toc-num{font-size:25px;font-weight:900;color:var(--ter);width:56px;flex-shrink:0;}
.toc-ch h3{font-size:20px;font-weight:900;color:var(--green);}
.toc-ch .en{font-size:12px;letter-spacing:.2em;color:var(--faint);font-weight:800;}
.toc-ch .items{font-size:14px;color:var(--sub);margin-top:5px;font-weight:600;}
.toc-pg{margin-left:auto;font-size:17px;font-weight:900;color:var(--green);flex-shrink:0;}
/* 디바이더 */
.div-page{background:var(--green);color:var(--cream);}
.div-num{position:absolute;right:44px;bottom:-58px;font-size:340px;font-weight:900;color:rgba(246,244,236,.08);line-height:1;}
.div-body{padding:120px 80px 0;position:relative;z-index:2;}
.div-en{font-size:16px;letter-spacing:.32em;font-weight:800;color:#EFC98A;}
.div-body h1{font-size:72px;font-weight:900;margin:16px 0 18px;letter-spacing:-.015em;line-height:1.1;}
.div-body p{font-size:19px;color:rgba(246,244,236,.82);line-height:1.6;max-width:640px;font-weight:500;}
.div-items{margin-top:34px;display:flex;gap:12px;flex-wrap:wrap;}
.div-items span{border:1.5px solid rgba(246,244,236,.4);border-radius:20px;padding:8px 18px;font-size:15px;font-weight:700;}
/* 지표류 */
.top5 .row{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:1px solid var(--line);}
.top5 .row:last-child{border-bottom:none;}
.top5 .rk{width:34px;font-size:18px;font-weight:900;color:var(--faint);}
.top5 .nm{width:150px;font-size:18px;font-weight:800;}
.top5 .bar{flex:1;height:12px;background:var(--sage);border-radius:6px;overflow:hidden;}
.top5 .bar i{display:block;height:100%;background:var(--green2);border-radius:6px;}
.top5 .vl{width:92px;text-align:right;font-size:17px;font-weight:900;color:var(--green);}
.surv .hd,.surv .rw{display:grid;grid-template-columns:220px repeat(4,66px) 1fr 150px;align-items:center;gap:8px;}
.surv .hd{font-size:13px;font-weight:800;color:var(--faint);padding-bottom:10px;}
.surv .rw{padding:9.5px 0;border-top:1px solid var(--line);}
.surv .kw{font-size:19px;font-weight:800;}
.surv .dot{width:20px;height:20px;border-radius:50%;margin:0 auto;}
.d1{background:var(--green2);} .d2{background:var(--green2);opacity:.35;} .d0{background:#E8E4D8;}
.surv .tagz{font-size:14.5px;color:var(--sub);font-weight:600;}
.tl{position:relative;padding-left:26px;}
.tl::before{content:"";position:absolute;left:7px;top:8px;bottom:8px;width:3px;background:var(--sage);border-radius:2px;}
.tl .ev{position:relative;padding-bottom:15px;}
.tl .ev::before{content:"";position:absolute;left:-25px;top:6px;width:15px;height:15px;border-radius:50%;background:var(--ter);border:3px solid var(--cream);}
.tl .d{font-size:14px;font-weight:900;color:var(--ter);}
.tl .t{font-size:19px;font-weight:800;margin-top:2px;}
.tl .s{font-size:15px;color:var(--sub);margin-top:2px;line-height:1.5;}
/* 사례 카드(사진형) */
.case{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;}
.case .photo{height:150px;border-radius:0;}
.case .cb{padding:14px 16px;}
.case b{font-size:17px;font-weight:900;display:block;}
.case .d{font-size:13.5px;color:var(--sub);margin-top:5px;line-height:1.45;}
.case .src{font-size:11.5px;color:var(--faint);margin-top:8px;display:flex;justify-content:space-between;}
/* 브랜드 */
.bp h1.nm{font-size:56px;font-weight:900;color:var(--green);letter-spacing:-.02em;display:inline;}
.bp .en{font-size:15px;font-weight:800;color:var(--faint);letter-spacing:.2em;margin-left:14px;}
.sb{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 22px;flex:1;}
.sb .l{font-size:13.5px;font-weight:800;color:var(--sub);}
.sb .v{font-size:40px;font-weight:900;color:var(--green);margin-top:2px;}
.sb .v small{font-size:19px;font-weight:800;}
.move{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px solid var(--line);}
.move:last-child{border-bottom:none;}
.move .ic{width:38px;height:38px;border-radius:11px;background:var(--sage);display:flex;align-items:center;justify-content:center;font-size:18px;flex-shrink:0;}
.move b{font-size:17.5px;font-weight:800;display:block;}
.move span{font-size:14.5px;color:var(--sub);line-height:1.45;}
.insight{background:var(--green);color:var(--cream);border-radius:16px;padding:17px 24px;}
.insight .l{font-size:13px;letter-spacing:.18em;font-weight:800;color:#EFC98A;}
.insight p{font-size:16.5px;line-height:1.6;margin-top:7px;font-weight:600;}
.wtrend{display:flex;align-items:flex-end;gap:14px;height:100px;padding-top:6px;}
.wtrend .wb{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;}
.wtrend .col{width:100%;background:var(--sage);border-radius:8px 8px 4px 4px;}
.wtrend .col.hot{background:var(--green2);}
.wtrend .vv{font-size:14px;font-weight:900;color:var(--green);}
.wtrend .wk{font-size:12px;color:var(--faint);font-weight:700;}
/* 인스타 */
.ig{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;}
.ig .igh{display:flex;align-items:center;gap:9px;padding:11px 14px;}
.ig .av{width:28px;height:28px;border-radius:50%;}
.ig .hd{font-size:13.5px;font-weight:800;}
.ig .photo{height:172px;border-radius:0;}
.ig .igb{padding:11px 14px;}
.ig .act{font-size:13.5px;font-weight:800;color:var(--green);}
.ig .cap{font-size:13px;color:var(--sub);margin-top:6px;line-height:1.45;}
/* 밈(릴스형) */
.reel{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;}
.reel .photo{height:196px;border-radius:0;}
.reel .rb{padding:12px 14px;}
.reel .rk{font-size:12.5px;font-weight:900;color:var(--ter);letter-spacing:.08em;}
.reel b{display:block;font-size:16.5px;font-weight:900;margin-top:4px;}
.reel .m{font-size:13px;color:var(--sub);margin-top:5px;line-height:1.45;}
.reel .lik{margin-top:9px;font-size:17px;font-weight:900;color:var(--green);}
/* flavor */
.fl{display:flex;align-items:center;gap:16px;padding:12.5px 0;border-bottom:1px solid var(--line);}
.fl:last-child{border-bottom:none;}
.fl .nm{width:112px;font-size:19px;font-weight:900;}
.fl .bar{flex:1;height:15px;background:var(--sage);border-radius:8px;overflow:hidden;}
.fl .bar i{display:block;height:100%;border-radius:8px;}
.fl .sc{width:56px;text-align:right;font-size:18px;font-weight:900;color:var(--green);}
.fl .mv{width:128px;font-size:14.5px;font-weight:800;}
/* 어워드 */
.aw{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px;}
.aw .medal{width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;margin-bottom:13px;}
.aw h4{font-size:14.5px;font-weight:800;color:var(--sub);}
.aw .win{font-size:21px;font-weight:900;color:var(--green);margin-top:6px;line-height:1.3;}
.aw .why{font-size:14.5px;color:var(--sub);margin-top:9px;line-height:1.5;}
/* 플레이북 */
.pw{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;}
.pw .wk{display:inline-block;background:var(--green);color:var(--cream);font-size:14px;font-weight:900;padding:5px 14px;border-radius:16px;}
.pw b{display:block;font-size:19px;font-weight:900;margin:12px 0 6px;line-height:1.35;}
.pw p{font-size:14.5px;color:var(--sub);line-height:1.5;}
/* 부록 */
.ap td,.ap th{font-size:15px;padding:10px 12px;text-align:left;}
.ap th{color:var(--sub);font-weight:800;border-bottom:2px solid var(--line);font-size:13px;}
.ap td{border-bottom:1px solid var(--line);}
.stamp{position:absolute;right:64px;bottom:74px;width:146px;height:146px;border:3.5px solid var(--green);border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-9deg);color:var(--green);background:rgba(255,255,255,.65);}
.stamp b{font-size:18px;font-weight:900;} .stamp span{font-size:11px;font-weight:800;letter-spacing:.12em;margin-top:2px;}
"""

I = D["issue"]
PAGES = []
_pn = [0]

def head(right):
    return (f'<div class="phead"><div class="brand">'
            f'<img class="mimg" src="data:image/png;base64,{M_LOGO}" alt="">'
            f'<b>JAGABEE.SEO</b><span>MONTHLY {I["month"]}호</span></div>'
            f'<div class="meta">{right}</div></div>')

def page(right, body, footnote=""):
    _pn[0] += 1
    n = f"{_pn[0]:02d}"
    PAGES.append(
        f'<div class="page">{head(right)}<div class="body">{body}</div>'
        f'<div class="pfoot"><span>JAGABEE.SEO | AI TREND ASSISTANT · 정리: AI 자가비서</span>'
        f'<span class="note">{footnote}</span><span class="pg">{n}</span></div></div>')
    return n

def photo(color, emoji, h=None, fs=64, cls=""):
    style = f"background:linear-gradient(145deg,{color}22,{color}55);border:1px solid {color}44;"
    if h: style += f"height:{h}px;"
    return f'<div class="photo {cls}" style="{style}"><span class="em" style="font-size:{fs}px;">{emoji}</span></div>'

# ═══ 표지 ═══
PAGES.append(f"""
<div class="page cover"><div class="dots"></div>
 <div class="cover-head"><div style="display:flex;align-items:center;gap:12px;">
   <img src="data:image/png;base64,{M_LOGO}" style="width:40px;height:40px;border-radius:12px;background:#fff;padding:3px;">
   <b>JAGABEE.SEO</b></div>
  <div class="tag">DATA · INSIGHT · OPPORTUNITY</div></div>
 <div style="padding:52px 64px 0;position:relative;z-index:2;">
  <div style="display:inline-block;border:1.5px solid rgba(246,244,236,.5);border-radius:22px;padding:8px 20px;font-size:15px;font-weight:800;letter-spacing:.16em;margin-bottom:24px;">MONTHLY TREND REPORT · VOL. {I["vol"]}</div>
  <div style="font-size:100px;font-weight:900;line-height:1.03;letter-spacing:-.015em;">MONTHLY<br>TREND<br><span style="color:#EFC98A;">REPORT</span></div>
  <div style="margin-top:24px;font-size:19px;line-height:1.6;color:rgba(246,244,236,.85);max-width:600px;font-weight:500;">한 달의 식품 시장을 다시 읽고, 다음 달의 움직임을 제안하는<br>자가비서의 월간 트렌드 매거진입니다.</div>
 </div>
 <img src="data:image/png;base64,{M_BIG}" style="position:absolute;right:70px;bottom:150px;width:265px;filter:drop-shadow(0 14px 30px rgba(0,0,0,.35));z-index:2;">
 <div style="position:absolute;left:64px;bottom:84px;display:flex;gap:16px;z-index:2;">
  <div style="background:rgba(246,244,236,.1);border:1px solid rgba(246,244,236,.22);border-radius:14px;padding:15px 22px;min-width:185px;"><div style="font-size:12px;letter-spacing:.18em;color:rgba(246,244,236,.65);font-weight:700;">ISSUE</div><div style="font-size:20px;font-weight:900;margin-top:5px;">{I["label"]}</div></div>
  <div style="background:rgba(246,244,236,.1);border:1px solid rgba(246,244,236,.22);border-radius:14px;padding:15px 22px;min-width:185px;"><div style="font-size:12px;letter-spacing:.18em;color:rgba(246,244,236,.65);font-weight:700;">PERIOD</div><div style="font-size:20px;font-weight:900;margin-top:5px;">{I["period"]}</div></div>
  <div style="background:rgba(246,244,236,.1);border:1px solid rgba(246,244,236,.22);border-radius:14px;padding:15px 22px;min-width:185px;"><div style="font-size:12px;letter-spacing:.18em;color:rgba(246,244,236,.65);font-weight:700;">SCOPE</div><div style="font-size:20px;font-weight:900;margin-top:5px;">식품 트렌드 한정</div></div>
 </div>
 <div style="position:absolute;bottom:0;left:0;right:0;display:flex;justify-content:space-between;padding:0 64px 24px;font-size:13px;color:rgba(246,244,236,.6);z-index:2;"><span>JAGABEE.SEO | AI TREND ASSISTANT</span><span>All Rights Reserved.</span></div>
</div>""")

# ═══ 목차 ═══
TOC = [
 ("01","THIS MONTH","이달의 요약","한눈에 보기 · 키워드 생존 분석","02"),
 ("02","STORY","이달의 이야기","스토리 타임라인 · 대표 장면 · 신제품 캘린더","05"),
 ("03","BRAND WATCH","자사와 경쟁 4사","해태 · 오리온 · 롯데웰푸드 · 크라운 · 농심 · 종합 비교","09"),
 ("04","CONSUMER & SNS","소비자와 화면 속 반응","감성 변화 · 인스타그램 게시물 · 밈/릴스 결산","16"),
 ("05","INSIGHT & NEXT","발견과 다음 달","이달의 재발견 · 맛 지형도 · 어워드 · 다음 달 플레이북","20"),
]
toc_html = "".join(
    f'<div class="toc-ch"><span class="toc-num">{n}</span>'
    f'<div><div class="en">{en}</div><h3>{ko}</h3><div class="items">{it}</div></div>'
    f'<span class="toc-pg">{pg}p</span></div>' for n,en,ko,it,pg in TOC)
page(f'CONTENTS · <b>{I["label"]}</b>',
 f'<span class="eyebrow">CONTENTS</span><h1 class="sec">이번 호에서 다루는 것</h1>'
 f'<div class="card" style="margin-top:12px;padding:8px 30px;">{toc_html}</div>',
 "구성: 5개 챕터 · 본문 25페이지 · 실데이터/예시 구분은 각 페이지 하단 표기 · 밈/릴스 페이지만 전체 분야")

def divider(num, en, ko, desc, items):
    _pn[0] += 1
    n = f"{_pn[0]:02d}"
    its = "".join(f"<span>{x}</span>" for x in items)
    PAGES.append(f"""
<div class="page div-page"><div class="div-num">{num}</div>
 <div style="display:flex;justify-content:space-between;align-items:center;padding:34px 64px 0;">
  <div style="display:flex;align-items:center;gap:10px;"><img src="data:image/png;base64,{M_LOGO}" style="width:32px;height:32px;border-radius:9px;background:#fff;padding:2px;"><b style="font-size:19px;font-weight:900;">JAGABEE.SEO</b></div>
  <span style="font-size:13px;letter-spacing:.2em;font-weight:700;color:rgba(246,244,236,.6);">MONTHLY {I["month"]}호 · CHAPTER {num}</span></div>
 <div class="div-body"><div class="div-en">CHAPTER {num} — {en}</div><h1>{ko}</h1><p>{desc}</p>
 <div class="div-items">{its}</div></div>
 <div style="position:absolute;bottom:0;left:0;right:0;display:flex;justify-content:space-between;padding:0 64px 22px;font-size:12.5px;color:rgba(246,244,236,.55);"><span>JAGABEE.SEO | AI TREND ASSISTANT</span><span style="font-size:14px;font-weight:900;color:#EFC98A;">{n}</span></div>
</div>""")

# ═══ CH1 ═══
divider("01","THIS MONTH","이달의 요약","{m}의 식품 시장을 숫자와 키워드로 압축했습니다.\n바쁘면 이 챕터만 봐도 됩니다.".replace("{m}",I["month"]).replace("\n","<br>"),
        ["월간 트렌드 지수","TOP 5 토픽","키워드 생존 분석"])

G = D["glance"]
top5 = "".join(f'<div class="row"><span class="rk">{t["rank"]}</span><span class="nm">{t["name"]}</span>'
               f'<div class="bar"><i style="width:{t["ratio"]}%"></i></div><span class="vl">{t["value"]}</span></div>' for t in G["top5"])
tags = "".join(f'<span class="chip c-green" style="margin-right:8px;">{t}</span>' for t in G["tags"])
page(f'MONTHLY AT A GLANCE · <b>{I["label"]}</b>', f"""
<span class="eyebrow">MONTHLY AT A GLANCE</span><h1 class="sec">{I["month"]}, 한눈에 보기</h1>
<div class="grid" style="grid-template-columns:1.05fr 1fr;margin-top:14px;">
 <div class="card"><div class="label">월간 트렌드 지수 · 30일 통합</div>
  <div style="display:flex;align-items:center;gap:30px;margin-top:8px;">
   <svg width="180" height="180" viewBox="0 0 200 200">
    <circle cx="100" cy="100" r="80" fill="none" stroke="#E8E4D8" stroke-width="26"/>
    <circle cx="100" cy="100" r="80" fill="none" stroke="#D96D3F" stroke-width="26" stroke-dasharray="{G["arc"]} 503" stroke-linecap="round" transform="rotate(-90 100 100)"/>
    <text x="100" y="97" text-anchor="middle" font-size="44" font-weight="900" fill="#14352A">{G["score"]}</text>
    <text x="100" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="#8C968D">/ 100</text></svg>
   <div><div style="font-size:20px;font-weight:900;color:var(--ter);">{G["mood"]} 🔥</div>
    <div style="font-size:16px;color:var(--sub);margin-top:8px;line-height:1.55;font-weight:600;">{G["mood_desc"].replace(chr(10),"<br>")}</div>
    <div style="margin-top:13px;">{tags}</div></div></div></div>
 <div class="card top5"><div class="label" style="margin-bottom:4px;">TOP 5 KEY TOPICS · 월 누적 언급량(건)</div>{top5}</div>
</div>
<div style="margin-top:16px;background:var(--green);color:var(--cream);border-radius:16px;padding:19px 26px;font-size:18px;font-weight:700;line-height:1.6;">💬 <b style="color:#EFC98A;">이달의 총평</b> — {G["summary"]}</div>
""", f'주차별 지수 흐름: {G["weekly_flow"]} (월말 주간 실데이터, 그 외 더미 예시)')

S = D["survival"]
sv = "".join(
 f'<div class="rw"><span class="kw">{r["kw"]}</span>' +
 "".join(f'<div class="dot d{d}"></div>' for d in r["dots"]) +
 f'<span class="tagz">{r["life"]}</span><span style="text-align:right"><span class="chip {r["cls"]}">{r["tag"]}</span></span></div>'
 for r in S["rows"])
page(f'KEYWORD SURVIVAL · <b>{I["label"]}</b>', f"""
<span class="eyebrow">키워드 생존 분석</span><h1 class="sec">한 달을 버틴 키워드는 무엇인가</h1>
<p class="lede">주차별 등장 여부로 지속 트렌드와 반짝 트렌드를 가립니다. 4주 = 지속, 1~2주 = 반짝.</p>
<div class="card surv" style="margin-top:12px;padding:16px 28px;">
 <div class="hd"><span>키워드</span><span style="text-align:center">1주</span><span style="text-align:center">2주</span><span style="text-align:center">3주</span><span style="text-align:center">4주</span><span>흐름</span><span style="text-align:right">판정</span></div>{sv}</div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:12px;">
 <div class="card" style="background:var(--sage);border:none;padding:16px 22px;"><div style="font-size:15.5px;font-weight:700;line-height:1.5;"><b style="color:var(--green2);">✦ 판독</b> — {S["good"]}</div></div>
 <div class="card" style="background:var(--ter-bg);border:none;padding:16px 22px;"><div style="font-size:15.5px;font-weight:700;line-height:1.5;"><b style="color:#A94E24;">⚠ 주의</b> — {S["warn"]}</div></div>
</div>""", "기준: 30일 재수집 · 주차 매핑 일부 더미 예시")

# ═══ CH2 ═══
ST = D["story"]
divider("02","STORY","이달의 이야기",f'{I["month"]} 한 달을 관통한 하나의 흐름을 골라, 어떻게 시작되고 퍼졌는지 따라갑니다.',
        ["스토리 타임라인","대표 장면 4","신제품 캘린더"])

tl = "".join(f'<div class="ev"><div class="d">{e["d"]}</div><div class="t">{e["t"]}</div><div class="s">{e["s"]}</div></div>' for e in ST["timeline"])
page(f'STORY OF THE MONTH · <b>{I["label"]}</b>', f"""
<span class="eyebrow ter">STORY OF THE MONTH</span><h1 class="sec">{ST["title"]}</h1>
<p class="lede">{ST["lede"]}</p>
<div class="grid" style="grid-template-columns:1.15fr 1fr;margin-top:14px;">
 <div class="card"><div class="label" style="margin-bottom:13px;">{I["month"]} 전개 타임라인</div><div class="tl">{tl}</div></div>
 <div><div class="card" style="margin-bottom:14px;">
   <div class="label">이달의 핫 키워드</div>
   <div style="display:flex;align-items:baseline;gap:14px;margin-top:8px;"><span style="font-size:42px;font-weight:900;color:var(--green);">{ST["hot_kw"]}</span><span style="font-size:25px;font-weight:900;color:var(--ter);">{ST["hot_delta"]}</span></div>
   <div class="note" style="margin-top:3px;">{ST["hot_note"]}</div>
   <svg viewBox="0 0 400 84" style="width:100%;height:84px;margin-top:10px;">
    <polyline points="20,66 115,56 210,44 305,30 380,22" fill="none" stroke="#1E4A39" stroke-width="4" stroke-linecap="round"/>
    <circle cx="380" cy="22" r="6" fill="#D96D3F"/></svg></div>
  <div class="insight"><div class="l">WHY IT MATTERS</div><p>{ST["why"]}</p></div></div>
</div>""", "출처: 30일 재수집 + 월말 주간·일일 관찰 실데이터")

cases = "".join(
 f'<div class="case">{photo(c["color"], c["emoji"], 150, 58)}<div class="cb"><b>{c["name"]}</b>'
 f'<div class="d">{c["desc"]}</div><div class="src"><span>출처: {c["src"]}</span><span style="font-weight:800;color:var(--green2);">{c["metric"]}</span></div></div></div>'
 for c in ST["cases"])
page(f'REAL SCENES · <b>{I["label"]}</b>', f"""
<span class="eyebrow ter">대표 장면 — 이달을 만든 콘텐츠</span><h1 class="sec">{I["month"]}을 만든 네 장면</h1>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px;">{cases}</div>
<div class="card" style="margin-top:16px;background:var(--sage);border:none;font-size:16.5px;font-weight:700;line-height:1.55;">✦ 네 장면의 공통점 — <b>제품명·색감·판매처가 한 화면에</b> 담겨 있습니다. 저장하고 싶어지는 콘텐츠의 기본 문법입니다.</div>
""", "본 샘플의 이미지는 일러스트 대체 — 실제 발행본에는 수집한 원본 이미지가 자동으로 들어갑니다")

cal = "".join(
 f'<div class="card" style="padding:18px 20px;"><span class="chip c-green" style="font-size:13px;">{w["wk"]}</span>' +
 "".join(f'<div style="font-size:16px;font-weight:800;padding:9px 0;border-bottom:1px solid var(--line);">· {it}</div>' for it in w["items"][:-1]) +
 f'<div style="font-size:16px;font-weight:800;padding:9px 0;">· {w["items"][-1]}</div></div>'
 for w in ST["calendar"])
page(f'NEW PRODUCT CALENDAR · <b>{I["label"]}</b>', f"""
<span class="eyebrow ter">신제품 캘린더</span><h1 class="sec">{I["month"]}, 언제 무엇이 나왔나</h1>
<p class="lede">주차별 신상·예고 흐름 — 출시 타이밍을 잡을 때 참고할 시장 리듬입니다.</p>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px;">{cal}</div>
<div style="margin-top:16px;display:flex;align-items:center;gap:10px;font-size:15.5px;color:var(--sub);font-weight:600;"><img src="data:image/png;base64,{M_LOGO}" style="width:28px;height:28px;"> 월말로 갈수록 "예고형" 신상이 늘어나는 패턴 — 다음 달 첫 주가 실제 출시 성수기입니다.</div>
""", "주차 구성 일부 더미 예시")

# ═══ CH3 브랜드 ═══
divider("03","BRAND WATCH","자사와 경쟁 4사","자사 해태를 포함한 5개 브랜드의 한 달을\n각 1페이지씩 깊게 살핍니다.".replace("\n","<br>"),
        ["해태 (자사)","오리온","롯데웰푸드","크라운","농심","종합 비교"])

for b in D["brands"]:
    wt = "".join(f'<div class="wb"><span class="vv">{v}</span><div class="col{" hot" if i>=2 else ""}" style="height:{h}px;"></div><span class="wk">{i+1}주</span></div>'
                 for i,(v,h) in enumerate(b["weeks"]))
    mv = "".join(f'<div class="move"><div class="ic">{m["ic"]}</div><div><b>{m["b"]}</b><span>{m["s"]}</span></div></div>' for m in b["moves"])
    page(f'{b["watch"]} · <b>{b["nm"]}</b>', f"""
<span class="eyebrow {b["kind_cls"]}">{b["kind"]}</span>
<div style="margin-top:10px;"><h1 class="bp nm" style="font-size:54px;font-weight:900;color:var(--green);">{b["nm"]}</h1><span class="en" style="font-size:15px;font-weight:800;color:var(--faint);letter-spacing:.2em;margin-left:14px;">{b["en"]}</span></div>
<div class="grid" style="grid-template-columns:1fr 1.18fr;margin-top:8px;">
 <div>
  <div style="display:flex;gap:14px;">
   <div class="sb"><div class="l">월간 관심도</div><div class="v">{b["score"]} <small class="up">{b["delta"]}</small></div></div>
   <div class="sb"><div class="l">신메뉴 (월 누적)</div><div class="v">{b["menu"]}<small>개</small></div></div></div>
  <div class="card" style="margin-top:13px;padding:16px 22px;"><div class="label">주차별 관심도</div><div class="wtrend">{wt}</div></div>
  <div class="card" style="margin-top:13px;padding:0;overflow:hidden;">{photo(b["img_color"], b["img_emoji"], 92, 42)}<div style="padding:10px 16px;font-size:14px;font-weight:800;color:var(--sub);">📷 {b["img_name"]}</div></div>
 </div>
 <div><div class="card" style="padding:16px 24px;"><div class="label" style="margin-bottom:2px;">이달의 무브</div>{mv}</div>
  <div class="insight" style="margin-top:13px;"><div class="l">JAGABEE'S CALL</div><p>{b["call"]}</p></div></div>
</div>""", "월간 관심도: 월말 주간 실데이터 · 주차 추이 일부 더미 · 이미지는 일러스트 대체")

SC = D["scoreboard"]
rows = ""
for r in SC["rows"]:
    mine = r.get("mine")
    rows += (f'<tr style="{"background:#FBF3EC;" if mine else ""}">'
             f'<td style="font-weight:900;font-size:17px;color:{"var(--ter)" if mine else "var(--ink)"};">{r["nm"]}</td>'
             f'<td style="font-size:20px;font-weight:900;color:var(--green);">{r["sc"]}</td>'
             f'<td class="up" style="font-size:16px;">{r["ch"]}</td><td style="font-size:16px;font-weight:800;">{r["menu"]}</td></tr>')
dots = "".join(
 f'<circle cx="{40+r["pos"][0]*3.2}" cy="{175-r["pos"][1]*2.4}" r="15" fill="{"#D96D3F" if r.get("mine") else "#1E4A39"}" opacity=".9"/>' 
 f'<text x="{40+r["pos"][0]*3.2}" y="{175-r["pos"][1]*2.4-22}" font-size="13" font-weight="800" fill="#5C685F" text-anchor="middle">{r["nm"].split(" ")[0]}</text>'
 for r in SC["rows"])
page(f'BRAND SCOREBOARD · <b>{I["label"]}</b>', f"""
<span class="eyebrow">브랜드 월간 종합</span><h1 class="sec">한 달의 순위표</h1>
<div class="grid" style="grid-template-columns:1fr 1.1fr;margin-top:16px;">
 <div class="card ap"><table style="width:100%;border-collapse:collapse;">
  <tr><th>브랜드</th><th>관심도</th><th>전월 대비</th><th>신메뉴</th></tr>{rows}</table></div>
 <div class="card"><div class="label">관심도 × 상승 속도</div>
  <svg viewBox="0 0 400 195" style="width:100%;height:195px;">
   <line x1="40" y1="175" x2="385" y2="175" stroke="#D8D4C8"/><line x1="40" y1="175" x2="40" y2="15" stroke="#D8D4C8"/>
   {dots}
   <text x="385" y="190" font-size="11" fill="#9AA0AD" text-anchor="end">관심도 →</text>
   <text x="34" y="24" font-size="11" fill="#9AA0AD" text-anchor="end" transform="rotate(-90 34 24)"> </text>
   <text x="16" y="100" font-size="11" fill="#9AA0AD" transform="rotate(-90 16 100)">상승 속도 ↑</text></svg></div>
</div>
<div class="card" style="margin-top:14px;background:var(--sage);border:none;font-size:16.5px;font-weight:700;line-height:1.55;">✦ {SC["insight"]}</div>
""", "월말 주간 실데이터 기준 · 좌표는 상대 위치 예시")

# ═══ CH4 ═══
divider("04","CONSUMER & SNS","소비자와 화면 속 반응","숫자 뒤의 사람들 — 소비자가 무엇에 반응했고,\n어떤 화면이 그 반응을 만들었는지 봅니다.".replace("\n","<br>"),
        ["감성 변화","인스타그램 게시물 (식품)","밈 & 릴스 (전체 분야)"])

C = D["consumer"]
p_arc = round(int(C["pos"]) * 4.52)
n_arc = round(int(C["neu"]) * 4.52)
g_arc = round(int(C["neg"]) * 4.52)
ch_bars = "".join(
 f'<div class="fl" style="padding:10px 0;"><span class="nm" style="font-size:17px;width:100px;">{n}</span>'
 f'<div class="bar"><i style="width:{v}%;background:{c};"></i></div><span class="sc" style="font-size:17px;">{v}</span></div>'
 for n,v,c in C["channels"])
page(f'CONSUMER VOICE · <b>{I["label"]}</b>', f"""
<span class="eyebrow">소비자 감성 월간 변화</span><h1 class="sec">소비자는 한 달간 어떻게 반응했나</h1>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:16px;">
 <div class="card"><div class="label">월간 감성 구성</div>
  <svg viewBox="0 0 200 200" style="width:162px;height:162px;margin:10px auto 0;display:block;">
   <circle cx="100" cy="100" r="72" fill="none" stroke="#14352A" stroke-width="30" stroke-dasharray="{p_arc} 452" transform="rotate(-90 100 100)"/>
   <circle cx="100" cy="100" r="72" fill="none" stroke="#D96D3F" stroke-width="30" stroke-dasharray="{n_arc} 452" stroke-dashoffset="-{p_arc}" transform="rotate(-90 100 100)"/>
   <circle cx="100" cy="100" r="72" fill="none" stroke="#C0442E" stroke-width="30" stroke-dasharray="{g_arc} 452" stroke-dashoffset="-{p_arc+n_arc}" transform="rotate(-90 100 100)"/>
   <text x="100" y="94" text-anchor="middle" font-size="34" font-weight="900" fill="#14352A">{C["pos"]}%</text>
   <text x="100" y="118" text-anchor="middle" font-size="13" font-weight="700" fill="#8C968D">긍정 (맛 기대)</text></svg>
  <div style="display:flex;justify-content:center;gap:12px;margin-top:10px;font-size:14px;font-weight:700;color:var(--sub);"><span>■ 긍정 {C["pos"]}</span><span style="color:var(--ter);">■ 중립 {C["neu"]}</span><span style="color:var(--red);">■ 부정 {C["neg"]}</span></div></div>
 <div class="card"><div class="label">감성 전환점</div>
  <div style="font-size:18.5px;font-weight:800;line-height:1.45;margin-top:11px;">{C["turn_title"]}</div>
  <p style="font-size:14.5px;color:var(--sub);line-height:1.55;margin-top:9px;">{C["turn_desc"]}</p>
  <div style="margin-top:13px;"><span class="chip c-red">부정 축</span></div>
  <p style="font-size:14.5px;color:var(--sub);line-height:1.55;margin-top:7px;">{C["neg_desc"]}</p></div>
 <div class="card"><div class="label">채널 믹스 (신호 비중)</div><div style="margin-top:12px;">{ch_bars}</div>
  <p style="font-size:14.5px;color:var(--sub);line-height:1.55;margin-top:11px;">{C["demo"]}</p></div>
</div>
<div class="card" style="margin-top:14px;background:var(--sage);border:none;font-size:16.5px;font-weight:700;line-height:1.55;">✦ <b>월간 판독</b> — {C["verdict"]}</div>
""", "감성·채널·인구 통계: 월말 주간 실데이터 기준, 월간 추정 일부 더미")

igs = "".join(
 f'<div class="ig"><div class="igh"><div class="av" style="background:{g["color"]};"></div><span class="hd">{g["handle"]}</span></div>'
 f'{photo(g["color"], g["emoji"], 172, 62)}'
 f'<div class="igb"><div class="act">♥ {g["likes"]} · 💬 {g["cm"]}</div><b style="font-size:15px;display:block;margin-top:6px;">{g["title"]}</b>'
 f'<div class="cap">{g["desc"]}</div></div></div>' for g in D["instagram"])
page(f'INSTAGRAM TOP POST · <b>식품</b>', f"""
<span class="eyebrow">인스타그램 TOP POST — 식품 분야</span><h1 class="sec">이달의 식품 게시물</h1>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px;">{igs}</div>
""", "업로드 일자 검증 완료 · 이미지는 일러스트 대체 (실발행본은 수집 원본 자동 삽입)")

reels = "".join(
 f'<div class="reel">{photo(m["color"], m["emoji"], 196, 66)}<div class="rb"><span class="rk">{m["rank"]}</span><b>{m["title"]}</b>'
 f'<div class="m">{m["desc"]}</div><div class="lik">❤ {m["likes"]}</div></div></div>' for m in D["meme"])
page(f'MEME & REELS · <b>전체 분야</b>', f"""
<span class="eyebrow ter">밈 & 릴스 월간 결산 — 이 페이지만 전체 분야</span><h1 class="sec">{I["month"]}의 SNS를 움직인 것들</h1>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px;">{reels}</div>
<div class="insight" style="margin-top:16px;"><div class="l">FOOD BRAND TAKEAWAY</div><p>{D["meme_takeaway"]}</p></div>
""", "릴스 반응: 실측 후보 기준 일부 실데이터 · 이미지는 일러스트 대체")

# ═══ CH5 ═══
divider("05","INSIGHT & NEXT","발견과 다음 달","한 달을 다시 읽으며 찾아낸 것들, 그리고\n다음 달에 움직일 계획입니다.".replace("\n","<br>"),
        ["이달의 재발견","맛 지형도","JAGABEE AWARDS","다음 달 플레이북"])

R = D["rediscovery"]
red = "".join(
 f'<div class="card"><span class="chip c-gold">{r["tag"]}</span>'
 f'<div style="font-size:21px;font-weight:900;margin-top:11px;line-height:1.35;">{r["title"]}</div>'
 f'<p style="font-size:14.5px;color:var(--sub);line-height:1.55;margin-top:9px;">{r["desc"]}</p>'
 f'<div class="note" style="margin-top:11px;">{r["note"]}</div></div>' for r in R["items"])
page(f'MONTHLY REDISCOVERY · <b>{I["label"]}</b>', f"""
<span class="eyebrow gold">이달의 재발견</span><h1 class="sec">하루하루 놓쳤던 흐름, 한 달이 찾아냈다</h1>
<p class="lede">{R["lede"]}</p>
<div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:16px;">{red}</div>
<div style="margin-top:15px;background:var(--green);color:var(--cream);border-radius:16px;padding:18px 26px;font-size:17px;font-weight:800;display:flex;align-items:center;gap:12px;"><img src="data:image/png;base64,{M_LOGO}" style="width:30px;height:30px;border-radius:8px;background:#fff;padding:2px;"> {R["banner"]}</div>
""", "본 페이지 사례는 더미 데이터 기반 예시")

F = D["flavor"]
fls = "".join(
 f'<div class="fl"><span class="nm">{f["nm"]}</span><div class="bar"><i style="width:{f["w"]}%;background:{f["color"]};"></i></div>'
 f'<span class="sc">{f["score"]}</span><span class="mv {f["cls"]}" style="{"color:var(--sub);" if not f["cls"] else ""}">{f["mv"]}</span></div>' for f in F["rows"])
page(f'FLAVOR MAP · <b>{I["label"]}</b>', f"""
<span class="eyebrow">FLAVOR 월간 지도</span><h1 class="sec">{I["month"]}, 맛의 지형도</h1>
<p class="lede">30일간의 뉴스·SNS·검색에서 추출한 맛 키워드 관심 지수 — 다음 신제품의 나침반.</p>
<div class="grid" style="grid-template-columns:1.4fr 1fr;margin-top:14px;">
 <div class="card">{fls}</div>
 <div><div class="card" style="background:var(--sage);border:none;margin-bottom:13px;">
   <div class="label" style="color:var(--green2);">이달의 조합 시그널</div>
   <div style="font-size:21px;font-weight:900;margin-top:8px;line-height:1.4;">{F["combo_title"]}<br><span style="font-size:15.5px;color:var(--sub);font-weight:700;">{F["combo_desc"]}</span></div></div>
  <div class="insight"><div class="l">NEXT FLAVOR BET</div><p>{F["bet"]}</p></div></div>
</div>""", "상위 5개 맛: 월말 일일 실데이터 · 산미·마라: 더미 예시")

aws = "".join(
 f'<div class="aw"><div class="medal" style="background:{a["bg"]};">{a["medal"]}</div><h4>{a["cat"]}</h4>'
 f'<div class="win">{a["win"]}</div><div class="why">{a["why"]}</div>'
 f'<div style="margin-top:11px;"><span class="chip {a["chip"]}" style="font-size:12.5px;">{a["stat"]}</span></div></div>' for a in D["awards"])
page(f'JAGABEE AWARDS · <b>{I["label"]}</b>', f"""
<span class="eyebrow gold">JAGABEE AWARDS 🏆</span><h1 class="sec">자가비서가 뽑은 {I["month"]}의 주인공</h1>
<p class="lede">지표로 후보를 고르고, 담당자가 최종 확정했습니다. 재미로 보되, 근거는 데이터입니다.</p>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px;">{aws}</div>
<div class="note" style="margin-top:14px;text-align:right;">🏠 = 자사 수상 · 선정 기준: 언급 증가율 + 반응 밀도 + 지속성</div>
""", "후보 선정은 지표 기반, 최종 확정은 담당자")

P = D["playbook"]
pws = "".join(
 f'<div class="pw"><span class="wk">{w["wk"]}</span><b>{w["b"]}</b><p>{w["p"]}</p></div>' for w in P["weeks"])
page(f'NEXT MONTH PLAYBOOK · <b>{I["next_month"]}</b>', f"""
<span class="eyebrow ter">NEXT MONTH PLAYBOOK</span><h1 class="sec">{I["next_month"]}, 이렇게 움직입니다</h1>
<p class="lede">{P["lede"]}</p>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:16px;">{pws}</div>
<div style="margin-top:16px;background:var(--green);color:var(--cream);border-radius:16px;padding:20px 26px;display:flex;justify-content:space-between;align-items:center;">
 <div><div style="font-size:12.5px;letter-spacing:.18em;font-weight:800;color:#EFC98A;">{P["banner_head"]}</div>
  <div style="font-size:18px;font-weight:800;margin-top:6px;">{P["banner_body"]}</div></div>
 <img src="data:image/png;base64,{M_LOGO}" style="width:44px;height:44px;border-radius:12px;background:#fff;padding:3px;"></div>
""", "실행 항목은 담당자 승인 후 자가비서가 수행")

A = D["appendix"]
ap_rows = "".join(f'<tr><td style="font-weight:800;width:150px;">{k}</td><td>{v}</td></tr>' for k,v in A["rows"])
qa_rows = "".join(f'✅ {q}<br>' for q in A["qa"])
page(f'APPENDIX · <b>DATA & QA</b>', f"""
<span class="eyebrow">부록 — 데이터 기준 & 검수</span><h1 class="sec">이 리포트는 이렇게 만들어졌습니다</h1>
<div class="grid" style="grid-template-columns:1.25fr 1fr;margin-top:14px;">
 <div class="card ap"><table style="width:100%;border-collapse:collapse;"><tr><th style="width:150px;">항목</th><th>기준</th></tr>{ap_rows}</table></div>
 <div class="card"><div class="label">검수 요약</div>
  <div style="margin-top:13px;font-size:16.5px;font-weight:700;line-height:2.0;">{qa_rows}</div></div>
</div>
<div style="margin-top:16px;font-size:15px;color:var(--sub);font-weight:600;">{A["next"]}</div>
<div class="stamp"><b>JAGABEE</b><span>QUALITY CHECK</span><span style="font-size:12px;margin-top:4px;">PASSED ✓</span><span style="margin-top:3px;">{I["publish"]}</span></div>
""", "본 샘플은 해커톤 시연용 — 실데이터 + 더미 혼합 (각 페이지 하단 표기)")

# ═══ 출력 ═══
html = ("<!DOCTYPE html><html lang='ko'><head><meta charset='UTF-8'>"
        f"<title>JAGABEE.SEO Monthly {I['label']}</title><style>{CSS}</style></head><body>"
        + "".join(PAGES) + "</body></html>")
out_html = f"monthly_{I['label'].replace(' ','')}.html"
Path(out_html).write_text(html, encoding="utf-8")
print("HTML:", out_html, "| 총 페이지:", len(PAGES))

from playwright.sync_api import sync_playwright
out_pdf = out_html.replace(".html", ".pdf")
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1280,"height":720})
    pg.goto(f"file://{Path(out_html).resolve()}")
    pg.wait_for_timeout(900)
    pg.pdf(path=out_pdf, width="1280px", height="720px", print_background=True,
           margin={"top":"0","bottom":"0","left":"0","right":"0"})
    b.close()
print("PDF:", out_pdf)
