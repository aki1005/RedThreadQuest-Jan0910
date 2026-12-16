#!/usr/bin/env python3
"""
生成中文版（zh/）和韩文版（ko/）网站页面。

用法（在项目根目录运行）：
    python3 tools/build.py

所有文字都写在这个文件里，格式是 L("中文", "한국어")，两种语言放在一起，
改一处就能同时看到两边。改完后重新运行本脚本，zh/ 和 ko/ 下的页面会被覆盖。
请不要直接改 zh/、ko/ 里的 html，否则下次生成时会被覆盖。
"""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parent.parent
LANG = "zh"


def asset_version(name):
    """用文件内容生成版本号，样式或脚本一改，访客浏览器就会重新加载。"""
    return hashlib.md5((ROOT / "assets" / name).read_bytes()).hexdigest()[:8]


def L(zh, ko):
    """按当前语言返回对应文字。"""
    return zh if LANG == "zh" else ko


CURRENT = ' aria-current="page"'
NOTAB = ' tabindex="-1"'
TBD = lambda: L("【待填写】", "【입력 예정】")

# ============================================================
# 基本信息（两种语言共用）
# ============================================================
EVENT_START = "2027-01-09T10:00:00+09:00"  # 倒计时目标时间（韩国时间，开始时间待确认）

# 活动地点（来自官方 X 账号 @RTQ_HappyDay 主页）
VENUE_NAME = "카페 이상현상"
VENUE_ADDR_KO = "서울특별시 마포구 와우산로35길 9-7 B1F"
NAVER_MAP = "https://map.naver.com/p/search/" + "%EC%99%80%EC%9A%B0%EC%82%B0%EB%A1%9C35%EA%B8%B8%209-7"
KAKAO_MAP = "https://map.kakao.com/?q=" + "%EC%99%80%EC%9A%B0%EC%82%B0%EB%A1%9C35%EA%B8%B8%209-7"
GOOGLE_MAP = "https://www.google.com/maps/search/?api=1&query=" + "%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C%20%EB%A7%88%ED%8F%AC%EA%B5%AC%20%EC%99%80%EC%9A%B0%EC%82%B0%EB%A1%9C35%EA%B8%B8%209-7"
X_URL = "https://x.com/RTQ_HappyDay"


def site_name():
    return L("红线挑战二周年咖啡厅", "홍실 퀘스트 2주년 카페")


def date_text():
    return L("2027.01.09（六）– 01.10（日）", "2027.01.09(토) – 01.10(일)")


# ============================================================
# 页面列表：文件名、导航名、图标、简介
# ============================================================
def pages():
    return [
        ("index", L("首页", "홈"), "☕", L("活动概览与最新公告", "행사 개요 및 최신 공지")),
        ("info", L("活动信息", "행사 정보"), "⌂", L("地点、交通方式与举办时间", "장소, 교통편, 운영 시간")),
        ("sessions", L("场次", "회차"), "◷", L("两天的入场场次与名额", "이틀간의 입장 회차와 정원")),
        ("booking", L("预约方式", "예약 안내"), "✎", L("预约流程、费用与退改规则", "예약 방법, 요금, 취소 규정")),
        ("goods", L("活动制品", "굿즈"), "✦", L("制品一览与宣传图", "굿즈 목록과 홍보 이미지")),
        ("guide", L("须知 & 问答", "유의사항 & FAQ"), "?", L("入场须知与常见问题", "입장 유의사항과 자주 묻는 질문")),
    ]


# ============================================================
# 公共部分：头部、导航、页脚
# ============================================================
def head(title):
    full = site_name() if title is None else f"{title} · {site_name()}"
    return f"""<!doctype html>
<html lang="{L('zh-CN', 'ko')}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="theme-color" content="#fff8fb" />
    <title>{full}</title>
    <meta name="description" content="{L('红线挑战（Red Thread Quest）二周年线下咖啡厅活动：地点、交通、场次、预约与活动制品。', '홍실 퀘스트(Red Thread Quest) 2주년 카페: 장소, 교통, 회차, 예약 및 굿즈 안내.')}" />
    <meta name="robots" content="noai, noimageai, noimageindex" />
    <meta property="og:title" content="{site_name()}" />
    <meta property="og:description" content="{date_text()}" />
    <meta property="og:image" content="../images/posters/cover.jpg" />
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>☕</text></svg>" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800;900&family={L('Noto+Sans+SC', 'Noto+Sans+KR')}:wght@400;500;700;900&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="../assets/style.css?v={asset_version('style.css')}" />
    <script>document.documentElement.classList.add("js");</script>
  </head>
  <body lang="{LANG}">
    <div class="page-glow page-glow--one" aria-hidden="true"></div>
    <div class="page-glow page-glow--two" aria-hidden="true"></div>
"""


def header(current):
    other = "ko" if LANG == "zh" else "zh"
    links = "\n".join(
        f'          <a href="{slug}.html"{CURRENT if slug == current else ""}>{name}</a>'
        for slug, name, _, _ in pages()
    )
    return f"""
    <header class="site-header">
      <div class="header-inner">
        <a class="brand" href="index.html">
          <span class="brand-mark" aria-hidden="true">♥</span>
          <span><small>RED THREAD QUEST</small>{site_name()}</span>
        </a>
        <div class="header-right">
          <nav class="site-nav" aria-label="{L('页面导航', '페이지 메뉴')}">
{links}
          </nav>
          <a class="lang-switch" href="../{other}/{current}.html" lang="{other}">{L('한국어', '中文')}</a>
        </div>
      </div>
    </header>
"""


def pager(current):
    ps = pages()
    i = [p[0] for p in ps].index(current)
    prev_html = next_html = ""
    if i > 0:
        p = ps[i - 1]
        prev_html = f'<a class="prev" href="{p[0]}.html"><small>← {L("上一页", "이전")}</small><strong>{p[1]}</strong></a>'
    if i < len(ps) - 1:
        p = ps[i + 1]
        next_html = f'<a class="next" href="{p[0]}.html"><small>{L("下一页", "다음")} →</small><strong>{p[1]}</strong></a>'
    return f'      <nav class="pager" aria-label="{L("翻页", "페이지 이동")}">{prev_html}{next_html}</nav>\n'


def footer():
    # 中文版不显示微博；韩文版保留카카오톡 오픈채팅
    kakao = L("", f"            <li><b>카카오톡 오픈채팅</b>{TBD()}</li>\n")
    return f"""
    <footer class="site-footer">
      <div class="footer-inner">
        <div>
          <strong>{L('联系我们 / 获取最新消息', '문의 / 최신 소식')}</strong>
          <ul class="contact-list">
            <li><b>{L('官方 X', '공식 X')}</b><a href="{X_URL}" target="_blank" rel="noopener">@RTQ_HappyDay</a></li>
{kakao}            <li><b>{L('小红书', '인스타그램')}</b>{TBD()}</li>
            <li><b>{L('邮箱', '이메일')}</b>{TBD()}</li>
          </ul>
          <p>{L('请保管好个人物品，文明参与活动。现场如有疑问，欢迎随时向工作人员咨询。', '개인 소지품은 직접 관리해 주시고, 현장에서 궁금한 점은 언제든 스태프에게 문의해 주세요.')}</p>
          <p class="credit">{L('网站内所有插画与制品图片 © 主办方，禁止保存、转载、二次加工及用于 AI 训练。', '사이트 내 모든 일러스트와 굿즈 이미지 © 주최 측. 저장·재배포·2차 가공 및 AI 학습 이용을 금지합니다.')}</p>
        </div>
        <button class="art art--footer sticker" type="button" aria-label="{L('点一下', '눌러 보세요')}"><img src="../images/deco/hug.jpg" alt="" draggable="false" /></button>
        <span class="footer-mark">Red Thread Quest · 2nd Anniversary <b>♥</b></span>
      </div>
    </footer>
"""


def tail(lightbox=False):
    lb = ""
    if lightbox:
        lb = f"""
    <div class="lightbox" hidden>
      <button class="lightbox-close" type="button" aria-label="{L('关闭', '닫기')}">×</button>
      <img alt="" />
    </div>
"""
    return f"""{lb}
    <script src="../assets/script.js?v={asset_version('script.js')}"></script>
  </body>
</html>
"""


PAGE_ART = ["sketch.png", "hug.jpg", "duo.png"]
_page_art_i = [0]


def page_hero(eyebrow, title, note):
    # 子页面右上角轮流放一张主办方插画，可点击互动
    art = PAGE_ART[_page_art_i[0] % len(PAGE_ART)]
    _page_art_i[0] += 1
    cls = "art art--page sticker" if art.endswith(".jpg") else "art art--page"
    return f"""      <section class="page-hero">
        <button class="{cls}" type="button" aria-label="{L('点一下', '눌러 보세요')}"><img src="../images/deco/{art}" alt="" draggable="false" /></button>
        <p class="eyebrow">{eyebrow}</p>
        <h1>{title}</h1>
        <p class="page-note">{note}</p>
      </section>
"""


# ============================================================
# 各页面内容
# ============================================================
def page_index():
    quick = "\n".join(
        f"""          <a class="guide-row" href="{slug}.html">
            <span class="g-num">{i:02d}</span>
            <strong>{name}</strong>
            <span class="g-desc">{desc}</span>
            <span class="g-arrow" aria-hidden="true">→</span>
          </a>"""
        for i, (slug, name, icon, desc) in enumerate(pages()[1:], 1)
    )
    # 新公告加在最上面
    news = [
        ("2026-11-30", L("公告", "공지"), L("活动信息网站上线，具体地点与预约时间将陆续公布。", "행사 안내 사이트가 오픈되었습니다. 장소와 예약 일정은 순차적으로 공개됩니다.")),
    ]
    news_html = "\n".join(
        f'          <li><time datetime="{d}">{d.replace("-", ".")}</time><p><span class="news-tag">{tag}</span>{text}</p></li>'
        for d, tag, text in news
    )
    return f"""      <section class="hero" data-enter>
        <div class="hero-copy">
          <p class="eyebrow">RED THREAD QUEST · 2ND ANNIVERSARY CAFE</p>
          <h1>{L('红线挑战<br /><em>二周年咖啡厅</em>', '홍실 퀘스트<br /><em>2주년 카페</em>')}</h1>
          <ul class="hero-facts">
            <li><b>{L('日期', '일정')}</b>{date_text()}</li>
            <li><b>{L('地点', '장소')}</b>{L('韩国首尔 · 弘大', '서울 마포구 · 홍대')}</li>
          </ul>
          <div class="countdown" data-countdown="{EVENT_START}" data-started-label="{L('活动进行中', '행사 진행 중')}" data-started-text="{L('欢迎光临 ♡', '어서 오세요 ♡')}" aria-live="polite">
            <span class="countdown-label">{L('距离活动开始', '오픈까지')}</span>
            <span class="countdown-value"><b data-unit="days">--</b>{L('天', '일')} <b data-unit="hours">--</b>{L('时', '시간')} <b data-unit="minutes">--</b>{L('分', '분')}</span>
          </div>
          <div class="hero-actions">
            <a class="primary-button" href="info.html">{L('查看活动信息', '행사 정보 보기')} →</a>
            <a class="ghost-button" href="sessions.html">{L('查看场次', '회차 보기')}</a>
          </div>
        </div>
        <div class="hero-art" data-parallax aria-label="{L('主办方原创插画', '주최 측 오리지널 일러스트')}">
          <span class="thread" data-depth="6"></span>
          <span class="spark spark--one" data-depth="14">♥</span>
          <span class="spark spark--two" data-depth="10">✧</span>
          <span class="spark spark--three" data-depth="18">♥</span>
          <div class="sun-disc" data-depth="4"></div>
          <!-- 两个小人用同一张图左右各显示一半，分别点击可跳起 -->
          <button class="art art--chibi art--left" type="button" data-depth="8" data-say="{L('欢迎光临 ♡', '어서 오세요 ♡')}" aria-label="{L('点一下', '눌러 보세요')}"><span class="chibi-jump"><img src="../images/deco/duo.png" alt="" draggable="false" /></span></button>
          <button class="art art--chibi art--right" type="button" data-depth="8" data-say="{L('欢迎光临 ♡', '어서 오세요 ♡')}" aria-label="{L('点一下', '눌러 보세요')}"><span class="chibi-jump"><img src="../images/deco/duo.png" alt="" draggable="false" /></span></button>
          <span class="art-hint" aria-hidden="true">{L('点点看 ♡', '눌러 보세요 ♡')}</span>
        </div>
      </section>

      <section class="section">
        <h2>{L('活动指南', '행사 안내')}</h2>
        <div class="guide-list">
{quick}
        </div>
      </section>

      <section class="section">
        <h2>{L('最新公告', '최신 공지')}</h2>
        <ul class="news-list">
{news_html}
        </ul>
      </section>

      <!-- 结尾插画：一张图左右各显示一半，点任意一人两人会靠近，中间飘出爱心和蓝色小花 -->
      <section class="section pair-section">
        <div class="pair-art" aria-label="{L('主办方原创插画', '주최 측 오리지널 일러스트')}">
          <button class="art art--pair art--pair-l" type="button" aria-label="{L('点一下', '눌러 보세요')}"><span class="pair-move"><img src="../images/deco/pair.webp" alt="" draggable="false" loading="lazy" /></span></button>
          <button class="art art--pair art--pair-r" type="button" aria-label="{L('点一下', '눌러 보세요')}"><span class="pair-move"><img src="../images/deco/pair.webp" alt="" draggable="false" loading="lazy" /></span></button>
        </div>
        <p class="pair-hint" aria-hidden="true">{L('点点看 ♡', '눌러 보세요 ♡')}</p>
      </section>
"""


def page_info():
    return page_hero("EVENT INFO", L("活动信息", "행사 정보"), L("地点、交通方式和举办时间都整理在这里。", "장소, 교통편, 운영 시간을 한눈에 확인하세요.")) + f"""
      <section class="section">
        <div class="info-block">
          <h2 class="info-label">{L('活动地点', '장소')}</h2>
          <div class="info-body">
            <p class="venue-name">{VENUE_NAME}</p>
            <p class="venue-addr">{VENUE_ADDR_KO}</p>
            <p class="info-note">{L('韩国首尔麻浦区 · 地下一层（B1F）。打车或导航时可直接出示上方韩文地址。', '지하 1층 (B1F)')}</p>
            <div class="map-links">
              <a href="{NAVER_MAP}" target="_blank" rel="noopener">{L('Naver 地图', '네이버 지도')} ↗</a>
              <a href="{KAKAO_MAP}" target="_blank" rel="noopener">{L('Kakao 地图', '카카오맵')} ↗</a>
              <a href="{GOOGLE_MAP}" target="_blank" rel="noopener">{L('Google 地图', '구글 지도')} ↗</a>
            </div>
          </div>
        </div>
        <div class="info-block">
          <h2 class="info-label">{L('交通方式', '교통편')}</h2>
          <dl class="info-body info-dl">
            <dt>{L('地铁', '지하철')}</dt><dd>{L('弘大入口站（2号线 / 机场铁路 / 京义中央线），步行约 5–10 分钟', '홍대입구역 (2호선 / 공항철도 / 경의중앙선)에서 도보 약 5~10분')}</dd>
            <dt>{L('备选', '기타')}</dt><dd>{L('新村站（2号线），步行约 10–15 分钟', '신촌역 (2호선)에서 도보 약 10~15분')}</dd>
            <dt>{L('提示', '안내')}</dt><dd>{L('弘大一带停车位少，建议乘坐地铁前往；具体出口和路线请以地图导航为准', '홍대 일대는 주차가 어려우니 대중교통 이용을 권장합니다. 출구와 경로는 지도 앱에서 확인해 주세요')}</dd>
          </dl>
        </div>
        <div class="info-block">
          <h2 class="info-label">{L('举办时间', '운영 기간')}</h2>
          <dl class="info-body info-dl">
            <dt>{L('日期', '날짜')}</dt><dd>2027.01.09 – 01.10</dd>
            <dt>{L('营业', '운영')}</dt><dd>【00:00 — 00:00】</dd>
            <dt>{L('最后入场', '마지막 입장')}</dt><dd>【00:00】</dd>
            <dt>{L('提示', '안내')}</dt><dd>{L('请按预约场次到店', '예약 회차에 맞춰 방문해 주세요')}</dd>
          </dl>
        </div>
      </section>
"""


def batch(n, start, end, open_=False):
    return f"""          <button class="batch-card{' is-open' if open_ else ''}" type="button" aria-expanded="{'true' if open_ else 'false'}">
            <span class="batch-number">{n:02d}</span>
            <span class="batch-time">{start} <small>—</small> {end}</span>
            <span class="batch-status status-open">{L('待开放', '오픈 예정')}</span>
            <span class="batch-arrow">⌄</span>
            <span class="batch-detail">{L('建议提前 15 分钟到店签到，凭预约信息入场。', '15분 전까지 도착해 체크인해 주시고, 예약 정보를 제시해 주세요.')}<b>{L('名额', '정원')}: {TBD()}</b></span>
          </button>"""


# 场次时间：每天一个列表，(开始, 结束)
SESSIONS = [
    ("01.09", "SAT", [("10:00", "12:00"), ("13:00", "15:00"), ("16:00", "18:00")]),
    ("01.10", "SUN", [("10:00", "12:00"), ("13:00", "15:00"), ("16:00", "18:00")]),
]


def page_sessions():
    weekday = {"SAT": L("周六", "토요일"), "SUN": L("周日", "일요일")}
    tabs, panels = [], []
    for i, (date, wd, slots) in enumerate(SESSIONS, 1):
        first = i == 1
        tabs.append(
            f'          <button class="day-tab{" is-active" if first else ""}" type="button" role="tab" id="tab-day-{i}" aria-controls="day-{i}" aria-selected="{"true" if first else "false"}"{"" if first else NOTAB}><small>DAY {i}</small>{date} {weekday[wd]}</button>'
        )
        cards = "\n".join(batch(n, s, e, n == 1) for n, (s, e) in enumerate(slots, 1))
        panels.append(
            f'        <div class="batch-list day-panel" id="day-{i}" role="tabpanel" aria-labelledby="tab-day-{i}"{"" if first else " hidden"}>\n{cards}\n        </div>'
        )
    return page_hero("SESSIONS", L("活动场次", "입장 회차"), L("先选日期，再点击场次查看详细提醒。", "날짜를 선택한 뒤 회차를 눌러 자세한 안내를 확인하세요.")) + f"""
      <section class="section">
        <div class="day-tabs" role="tablist" aria-label="{L('选择日期', '날짜 선택')}">
{chr(10).join(tabs)}
        </div>
{chr(10).join(panels)}
      </section>
"""


def page_booking():
    return page_hero("HOW TO BOOK", L("预约方式", "예약 안내"), L("名额有限，请留意预约开放时间。", "정원이 한정되어 있으니 예약 오픈 일정을 꼭 확인해 주세요.")) + f"""
      <section class="section">
        <ol class="steps">
          <li>
            <span class="step-num">1</span>
            <h3>{L('关注开放时间', '오픈 일정 확인')}</h3>
            <p>{L('预约将于【日期 时间】开放，请关注首页公告或官方账号。', '예약은 【날짜 시간】에 오픈됩니다. 홈 공지 또는 공식 계정을 확인해 주세요.')}</p>
          </li>
          <li>
            <span class="step-num">2</span>
            <h3>{L('选择场次预约', '회차 선택 후 예약')}</h3>
            <p>{L('通过【预约渠道】选择日期与场次，填写入场人信息。', '【예약 채널】에서 날짜와 회차를 선택하고 입장자 정보를 입력해 주세요.')}</p>
          </li>
          <li>
            <span class="step-num">3</span>
            <h3>{L('凭预约信息入场', '예약 확인 후 입장')}</h3>
            <p>{L('到店后出示预约成功页面或截图，工作人员核验后入场。', '현장에서 예약 완료 화면 또는 캡처를 제시하면 확인 후 입장할 수 있습니다.')}</p>
          </li>
        </ol>
        <div class="booking-bar">
          <dl>
            <div><dt>{L('入场费用', '입장료')}</dt><dd>{TBD()}</dd></div>
            <div><dt>{L('每人限约', '1인 예약 한도')}</dt><dd>{TBD()}</dd></div>
            <div><dt>{L('退改规则', '취소·변경')}</dt><dd>{TBD()}</dd></div>
          </dl>
          <!-- 开放后：href 换成预约链接，去掉 is-disabled 和 aria-disabled，文字改成"立即预约" -->
          <a class="primary-button is-disabled" href="#" aria-disabled="true">{L('预约暂未开放', '예약 오픈 전')}</a>
        </div>
      </section>
"""


# 普通无料：(制品类型, 图片文件名)，图片放在 images/goods/，卡片上只显示类型
def goods_items():
    return [
        (L("明信片", "포스트카드"), "goods-01.jpg"),
        (L("明信片", "포스트카드"), "goods-02.jpg"),
        (L("徽章套组", "뱃지 세트"), "goods-03.jpg"),
        (L("亚克力挂件", "아크릴 키링"), "goods-04.jpg"),
        (L("亚克力小立牌", "코롯토"), "goods-05.jpg"),
        (L("明信片", "포스트카드"), "goods-06.jpg"),
        (L("方卡", "스퀘어 카드"), "goods-07.jpg"),
        (L("拍立得", "폴라로이드"), "goods-08.jpg"),
        (L("明信片", "포스트카드"), "goods-09.jpg"),
        (L("透明小卡", "투명 포토카드"), "goods-10.jpg"),
        (L("毛毡杯垫", "펠트 컵받침"), "goods-11.jpg"),
        (L("明信片", "포스트카드"), "goods-12.jpg"),
        (L("明信片", "포스트카드"), "goods-13.jpg"),
        (L("明信片", "포스트카드"), "goods-14.jpg"),
        (L("透明小卡", "투명 포토카드"), "goods-15.jpg"),
        (L("亚克力立牌", "아크릴 스탠드"), "goods-16.jpg"),
        (L("亚克力旋转立牌", "아크릴 회전 스탠드"), "goods-17.jpg"),
    ]


# 宣传图：(说明, 图片文件名或 None)，图片放在 images/posters/
def posters():
    return [
        (L("主视觉", "메인 비주얼"), None),
        (L("菜单 / 饮品", "메뉴 / 음료"), None),
        (L("制品一览", "굿즈 라인업"), None),
    ]


def page_goods():
    cards = []
    for name, img in goods_items():
        pic = (f'<img class="goods-img" src="../images/goods/{img}" alt="{name}" loading="lazy" />' if img
               else f'<div class="goods-img is-placeholder">{L("图片待上传", "이미지 준비 중")}</div>')
        cards.append(f"""          <article class="goods-card">
            {pic}
            <h3 class="goods-name">{name}</h3>
          </article>""")
    gal = []
    for cap, img in posters():
        pic = (f'<img class="gallery-img" src="../images/posters/{img}" alt="{cap}" loading="lazy" />' if img
               else f'<div class="gallery-img is-placeholder">{L("宣传图待上传", "이미지 준비 중")}</div>')
        gal.append(f'          <figure class="gallery-item">{pic}<figcaption>{cap}</figcaption></figure>')
    return page_hero("GOODS &amp; MERCH", L("活动制品", "굿즈"), L("图片仅供参考，请以实物为准。点击图片可放大查看。<br />本页图片版权归主办方所有，禁止保存、转载、二次加工及用于 AI 训练。", "이미지는 참고용이며 실제 상품과 다를 수 있습니다. 이미지를 누르면 크게 볼 수 있습니다.<br />모든 이미지의 저작권은 주최 측에 있으며, 저장·재배포·2차 가공 및 AI 학습 이용을 금지합니다.")) + f"""
      <section class="section">
        <div class="note-box">
          <strong>{L('领取方式', '수령 방법')}</strong>
          <p>{L('本次活动的所有制品均为无料，不单独售卖。在活动现场购买饮品即可获得。', '이번 카페의 모든 굿즈는 무료 특전으로, 별도 판매하지 않습니다. 현장에서 음료를 구매하시면 받으실 수 있습니다.')}</p>
        </div>
      </section>

      <section class="section">
        <h2>{L('普通无料', '일반 특전')}</h2>
        <div class="goods-grid">
{chr(10).join(cards)}
        </div>
      </section>

      <section class="section">
        <h2>{L('抽奖无料', '추첨 특전')}</h2>
        <div class="note-box">
          <p>{L('抽奖无料的内容稍后公布，敬请期待。', '추첨 특전 내용은 추후 공개됩니다. 조금만 기다려 주세요.')}</p>
        </div>
      </section>

      <section class="section">
        <h2>{L('宣传图', '홍보 이미지')}</h2>
        <div class="gallery">
{chr(10).join(gal)}
        </div>
      </section>
"""


def page_guide():
    rules = [
        L("请按预约场次到店，迟到超过【15】分钟视为自动放弃，不予补场。", "예약한 회차에 맞춰 방문해 주세요. 【15】분 이상 지각 시 입장이 취소되며 다른 회차로 변경되지 않습니다."),
        L("场内可以拍照，请勿影响他人；请勿拍摄工作人员和其他来访者正脸。", "매장 내 촬영은 가능하지만, 스태프와 다른 방문객의 얼굴은 촬영하지 말아 주세요."),
        L("请勿携带外部食物饮品入场，座位请勿长时间占用。", "외부 음식물 반입은 불가하며, 좌석을 장시간 점유하지 말아 주세요."),
        L("无料数量有限，发完即止；领取时请当面确认有无瑕疵，离场后不予更换。", "특전은 한정 수량으로 소진 시 배포가 종료됩니다. 하자는 수령 시 현장에서 확인해 주시고, 퇴장 후에는 교환이 어렵습니다."),
        L("请勿在场内及周边进行未经许可的交易、摆摊或转卖。", "매장 안팎에서의 무단 거래, 판매, 리셀 행위는 금지됩니다."),
        L("如遇不可抗力导致活动调整，将通过首页公告及官方账号通知。", "불가피한 사정으로 일정이 변경될 경우 홈 공지와 공식 계정으로 안내드립니다."),
    ]
    faqs = [
        (L("没有预约可以直接到店吗？", "예약 없이 방문할 수 있나요?"), TBD()),
        (L("可以帮朋友代约吗？预约可以转让吗？", "친구 대신 예약하거나 예약을 양도할 수 있나요?"), TBD()),
        (L("可以 cos / 带痛包入场吗？", "코스프레나 이타백을 들고 입장해도 되나요?"), TBD()),
        (L("现场有寄存处吗？", "물품 보관소가 있나요?"), TBD()),
    ]
    circled = "①②③④⑤⑥⑦⑧⑨⑩"
    rules_html = "\n".join(f"          <li><span>{circled[i]}</span>{r}</li>" for i, r in enumerate(rules))
    faq_html = "\n".join(f"          <details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    return page_hero("BEFORE YOU GO", L("须知 &amp; 问答", "유의사항 &amp; FAQ"), L("为了让每位来访者都开心，请花一分钟看完。", "모두가 즐거운 시간을 보낼 수 있도록 잠시만 읽어 주세요.")) + f"""
      <section class="section">
        <h2>{L('入场须知', '입장 유의사항')}</h2>
        <ul class="rules-grid">
{rules_html}
        </ul>
      </section>

      <section class="section">
        <h2>{L('常见问题', '자주 묻는 질문')}</h2>
        <div class="faq-list">
{faq_html}
        </div>
      </section>
"""


BUILDERS = {
    "index": page_index,
    "info": page_info,
    "sessions": page_sessions,
    "booking": page_booking,
    "goods": page_goods,
    "guide": page_guide,
}


def build():
    global LANG
    for LANG in ("zh", "ko"):
        out = ROOT / LANG
        out.mkdir(exist_ok=True)
        for slug, name, _, _ in pages():
            html = (
                head(None if slug == "index" else name)
                + header(slug)
                + '\n    <main>\n'
                + BUILDERS[slug]()
                + (pager(slug) if slug != "index" else "")
                + "    </main>\n"
                + footer()
                + tail(lightbox=slug == "goods")
            )
            (out / f"{slug}.html").write_text(html, encoding="utf-8")
            print("wrote", out.relative_to(ROOT) / f"{slug}.html")


def update_root_index():
    """语言选择页是手写的，这里只同步它的样式版本号。"""
    import re
    f = ROOT / "index.html"
    html = re.sub(r'assets/style\.css(\?v=\w+)?"', f'assets/style.css?v={asset_version("style.css")}"', f.read_text(encoding="utf-8"))
    f.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build()
    update_root_index()
