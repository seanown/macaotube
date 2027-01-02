"""Build macaotube.org into site/: one real, crawlable page per section and topic.

Every list page carries its first 48 videos as plain HTML (so search engines and
link previews see real content), plus a small script that loads /videos.json for
filters, search and "Show more".

Output
  site/index.html, site/videos/, site/shorts/, site/official/, site/creators/,
  site/topics/ (directory) and site/topics/<slug>/, site/start-here/, site/itineraries/,
  site/about/, site/later/,
  site/404.html, site/videos.json, site/new-this-week.json, site/sitemap.xml, site/robots.txt,
  site/llms.txt, site/llms-full.txt, site/.well-known/agent-card.json, site/urls.txt
  plus everything in static/ (icons, preview image, logo, IndexNow key).
"""
import datetime as dt, html, json, os, shutil
import re
from datetime import timezone
from pages import (SITE, NAME, TOPICS, SECTIONS, EVENTS, SEASON, SEASONAL_EVENTS, WINTER_FACTS, WINTER_FAQ,
                   PACKAGES, PARTNER_EMAIL, SPONSORS, SOCIAL, GP_HUB, GP_OFFICIAL, FF_HUB, topic_path,
                   START_HERE, ITINERARIES, WHATS_ON, meetmacao)
from rerank import IN_TITLE, SPAM, OFF_TOPIC, CULTURE, GP, CJK, LATIN_WORD, topic as classify_topic, news_off_topic
from display import display_title, display_channel, for_display

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site')
# Google Analytics 4 Measurement ID (public, safe to commit). Empty = no analytics.
GA_ID = 'G-LDG73TDR2R'
# Baidu Tongji site code: the 32 characters after 'hm.js?'. Empty = no Baidu Tongji.
BAIDU_ID = 'b844c9f0bbbb22e5a149c38476c4cdf4'
# Microsoft Clarity project ID (public, safe to commit). Empty = no Clarity.
CLARITY_ID = '102swew2a89'
PAGE_SIZE = 48
TODAY = dt.date.today()
BUILT = TODAY.isoformat()

E = lambda s: html.escape(str(s), quote=True)
KEEP = ['id', 'title', 'channel', 'published', 'seconds', 'views', 'tier', 'short', 'topic', 'lang', 'official']
DATA = [{k: r[k] for k in KEEP} for r in json.load(open(os.path.join(HERE, 'data', 'ranked.json')))]
DATA.sort(key=lambda v: (v['tier'], -v['views']))  # English first, then most viewed
assert 'AIza' not in json.dumps(DATA), 'API key must never reach the published site'
TOPIC_ORDER = sorted(TOPICS, key=lambda t: -sum(v['topic'] == t for v in DATA))
NEW_THIS_WEEK_N = 6
NEW_THIS_WEEK_DAYS = 7
RECENT_N = 6
RECENT_DAYS = 30
SORT_TOGGLE = ('<button class="chip" data-sort="top" aria-pressed="true">Popular</button>'
               '<button class="chip" data-sort="new" aria-pressed="false">Newest</button>')


def days_since(published):
    return (TODAY - dt.date.fromisoformat(published)).days


def listing_record(v):
    """Copy a catalogue row into the fields the cards and videos.json already use."""
    v = dict(v)
    v.setdefault('lang', 'English')
    v.setdefault('official', False)
    t = v['title']
    v['topic'] = classify_topic(t)
    v['short'] = v['seconds'] <= 180
    if v['official'] and v['topic'] == 'Travel & sights' and str(v.get('channel', '')).startswith('澳門文化局'):
        v['topic'] = 'Arts & music'
    if CJK.search(t) and not LATIN_WORD.search(t):
        v['lang'] = 'Chinese'
    v['tier'] = 0 if v.get('lang') == 'English' else 1
    return {k: v[k] for k in KEEP}


def new_this_week_pool():
    """Videos eligible for New this week, read from videos.json and official.json.

    Listing rules match ranked.json, except official videos published in the last
    7 days skip the 300-view floor. This pool is never written back to ranked.
    """
    creators = json.load(open(os.path.join(HERE, 'data', 'videos.json')))
    official = json.load(open(os.path.join(HERE, 'data', 'official.json')))
    now = dt.datetime.now(timezone.utc)
    seen, out = set(), []
    for raw in official + creators:  # official first, so its record wins on duplicates
        v = dict(raw)
        if v['id'] in seen:
            continue
        seen.add(v['id'])
        v.setdefault('lang', 'English')
        v.setdefault('official', False)
        t = v['title']
        recent_official = bool(v['official']) and days_since(v['published']) <= NEW_THIS_WEEK_DAYS
        if v['official']:
            if OFF_TOPIC.search(t + ' ' + v.get('desc', '')[:120]) and not GP.search(t):
                continue
            if news_off_topic(t, v.get('channel', ''), ''):
                continue
            if v['views'] < 300 and not recent_official:
                continue
            if str(v.get('channel', '')).startswith('DSCD') and classify_topic(t) not in CULTURE:
                continue
        else:
            if not IN_TITLE.search(t):
                continue
            if SPAM.search(t):
                continue
            if OFF_TOPIC.search(t + ' ' + v.get('desc', '')[:120]) and not GP.search(t):
                continue
            if news_off_topic(t, v.get('channel', ''), v.get('desc', '')):
                continue
        fetched = dt.datetime.fromisoformat(v.get('fetched') or now.date().isoformat()).replace(tzinfo=timezone.utc)
        if (now - fetched).days > 30:
            continue
        out.append(listing_record(v))
    return out


def new_this_week(n=NEW_THIS_WEEK_N):
    pool = [v for v in new_this_week_pool() if days_since(v['published']) <= NEW_THIS_WEEK_DAYS]
    pool.sort(key=lambda v: (v['published'], v['views']), reverse=True)
    return pool[:n]


def watch_later_extras():
    """Homepage-only rows Watch later may need after they leave the six picks.

    Official uploads skip the 300-view floor for 30 days here so a saved ID
    stays resolvable while YouTube data is still considered fresh. These rows
    are never written back to ranked or videos.json.
    """
    creators = json.load(open(os.path.join(HERE, 'data', 'videos.json')))
    official = json.load(open(os.path.join(HERE, 'data', 'official.json')))
    now = dt.datetime.now(timezone.utc)
    ranked = {v['id'] for v in DATA}
    seen, out = set(), []
    for raw in official + creators:
        v = dict(raw)
        if v['id'] in seen or v['id'] in ranked:
            continue
        seen.add(v['id'])
        v.setdefault('lang', 'English')
        v.setdefault('official', False)
        t = v['title']
        recent_official = bool(v['official']) and days_since(v['published']) <= 30
        if v['official']:
            if OFF_TOPIC.search(t + ' ' + v.get('desc', '')[:120]) and not GP.search(t):
                continue
            if news_off_topic(t, v.get('channel', ''), ''):
                continue
            if v['views'] < 300 and not recent_official:
                continue
            if str(v.get('channel', '')).startswith('DSCD') and classify_topic(t) not in CULTURE:
                continue
        else:
            if not IN_TITLE.search(t):
                continue
            if SPAM.search(t):
                continue
            if news_off_topic(t, v.get('channel', ''), v.get('desc', '')):
                continue
        fetched = dt.datetime.fromisoformat(v.get('fetched') or now.date().isoformat()).replace(tzinfo=timezone.utc)
        if (now - fetched).days > 30:
            continue
        out.append(listing_record(v))
    return out


NEW_THIS_WEEK = new_this_week()
NEW_THIS_WEEK_IDS = {v['id'] for v in NEW_THIS_WEEK}


# ---------------------------------------------------------------- formatting (mirrors the page script)
def fmt_n(n):
    """1234 -> 1.2K, 56789 -> 57K, 1234567 -> 1.2M, 12345678 -> 12M"""
    for div, suf in ((1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if n >= div:
            x = n / div
            s = f'{x:.1f}' if (suf == 'B' or n < div * 10) else f'{x:.0f}'
            return s.removesuffix('.0') + suf
    return str(n)


def dur(s):
    h, m, x = s // 3600, s % 3600 // 60, s % 60
    return f'{h}:{m:02d}:{x:02d}' if h else f'{m}:{x:02d}'


def ago(d):
    days = (TODAY - dt.date.fromisoformat(d)).days
    if days < 1:
        return 'today'
    n, u = (days, 'day') if days < 30 else (int(days / 30.4), 'month') if days < 365 else (int(days / 365.25), 'year')
    return f"{n} {u}{'' if n == 1 else 's'} ago"


def yt_url(v):
    return f"https://www.youtube.com/{'shorts/' if v['short'] else 'watch?v='}{v['id']}"


ICON_CHECK = '<svg viewBox="0 0 24 24" aria-label="Official channel"><path d="M12 2a10 10 0 1 1 0 20 10 10 0 0 1 0-20zm-1.2 13.4l5.6-5.6-1.4-1.4-4.2 4.2-2-2-1.4 1.4z"/></svg>'
ICON_CLOCK = '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 1 0 20 10 10 0 0 1 0-20zm0 2a8 8 0 1 0 0 16 8 8 0 0 0 0-16zm1 3v4.6l3.6 2.1-1 1.7L11 12.7V7z"/></svg>'
ICON_FILTER = '<svg viewBox="0 0 24 24"><path d="M3 6h10v2H3zm14 0h4v2h-4zm-2-2h2v6h-2zM3 16h4v2H3zm8 0h10v2H11zm-2-2h2v6H9z"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 1 7 7c0 5-7 13-7 13S5 14 5 9a7 7 0 0 1 7-7zm0 4.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z"/></svg>'


def card(v):
    href = yt_url(v)
    img = f"https://i.ytimg.com/vi/{v['id']}/{'hqdefault' if v['short'] else 'mqdefault'}.jpg"
    bo = ''
    lang = {'Chinese': '<span class="lang">Chinese</span>', 'Portuguese': '<span class="lang">PT</span>'}.get(v['lang'], '')
    title, channel = display_title(v), display_channel(v['channel'])
    return f"""<article class="card">
      <a class="thumb" href="{href}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">
        <img src="{img}" alt="" width="320" height="180" loading="lazy" decoding="async" onerror="this.remove()">
        <span class="dur">{dur(v['seconds'])}</span>
      </a>
      <button class="later" data-id="{v['id']}" aria-pressed="false" aria-label="Save to Watch later">{ICON_CLOCK}</button>
      <div class="info">
        <h3 class="title"><a href="{href}" target="_blank" rel="noopener" title="{E(title)}">{E(title)}</a></h3>
        <div class="ch">{ICON_CHECK if v['official'] else ''}<span>{E(channel)}</span>{lang}</div>
        <div class="stats">{fmt_n(v['views'])} views • {ago(v['published'])}{bo}</div>
      </div>
    </article>"""


def select(base):
    return [v for v in DATA
            if (base.get('format') != 'long' or not v['short']) and (base.get('format') != 'short' or v['short'])
            and (base.get('src') != 'official' or v['official']) and (base.get('src') != 'creators' or not v['official'])
            and (not base.get('topic') or v['topic'] == base['topic'])]


def topic_chips(current=None, n=8):
    chosen = TOPIC_ORDER if current else TOPIC_ORDER[:n]
    return ''.join(f'<a class="chip" href="{topic_path(t)}"{" aria-current=\"page\"" if t == current else ""}>{E(t)}</a>'
                   for t in chosen)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'


PUBLISHER = {'@type': 'Organization',
             'name': 'Guangdong-Hong Kong-Macao Greater Bay Area Electronic Commerce Association (GBAECA)',
             'url': 'https://gbaeca.org', 'logo': f'{SITE}/gbaeca-logo.png'}


def item_list(videos, n=20):
    return {'@type': 'ItemList', 'numberOfItems': len(videos), 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': yt_url(v), 'name': display_title(v)} for i, v in enumerate(videos[:n])]}



# ---------------------------------------------------------------- events
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def fmt_range(a, b, short=False):
    a, b = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    m = (lambda d: MONTHS[d.month - 1][:3]) if short else (lambda d: MONTHS[d.month - 1])
    yr = '' if short else f' {b.year}'
    if a == b:
        return f'{a.day} {m(a)}{yr}'
    if (a.year, a.month) == (b.year, b.month):
        return f'{a.day}–{b.day} {m(b)}{yr}'
    return f"{a.day} {m(a)}{'' if short or a.year == b.year else f' {a.year}'} – {b.day} {m(b)}{yr}"


def all_events():
    return list(EVENTS) + list(SEASONAL_EVENTS)


def upcoming():
    out = []
    for e in all_events():
        last = dt.date.fromisoformat(e['end']) if 'end' in e else dt.date.fromisoformat(e['sort']) + dt.timedelta(days=31)
        if last >= TODAY:
            first = dt.date.fromisoformat(e.get('start', e.get('sort')))
            out.append(dict(e, _first=first, _last=last, _now='start' in e and first <= TODAY <= last))
    return sorted(out, key=lambda e: e['_first'])


def when(e, short=False):
    return fmt_range(e['start'], e['end'], short) if 'start' in e else e['when']


def coming_up_strip(n=3, days=45):
    soon = [e for e in upcoming() if 'start' in e and (e['_first'] - TODAY).days <= days][:n]
    if not soon:
        return ''
    items = ' · '.join(f'<a href="{E(e["link"])}">{E(e["name"])}</a> <span>{"now on" if e["_now"] else when(e, short=True)}</span>' for e in soon)
    return f'<p class="soon"><b>Coming up</b> {items} · <a href="/whats-on/">What\'s on →</a></p>'



def sponsor_line(path):
    sp = SPONSORS.get(path)
    if not sp:
        return ''
    line = f' · {E(sp["line"])}' if sp.get('line') else ''
    return (f'<p class="sponsor"><span class="tag">Sponsored</span> Presented by '
            f'<a href="{E(sp["url"])}" target="_blank" rel="sponsored noopener">{E(sp["name"])}</a>{line}</p>')

# ---------------------------------------------------------------- page shell
STYLE, BODY = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read().split('<!--BODY-->')
COUNTS = {'N_VIDEOS': fmt_n(sum(not v['short'] for v in DATA)), 'N_SHORTS': fmt_n(sum(v['short'] for v in DATA)),
          'N_OFFICIAL': fmt_n(sum(v['official'] for v in DATA)), 'N_CREATORS': fmt_n(sum(not v['official'] for v in DATA))}
RAIL_TOPICS = ''.join(
    f'<a href="{topic_path(t)}" data-r="topic:{E(t)}" class="topic">{ICON_PIN}{E(t)}'
    f'<span class="n">{fmt_n(sum(v["topic"] == t for v in DATA))}</span></a>'
    for t in TOPIC_ORDER[:7])


SOCIAL_LINKS = ' · '.join(f'<a href="{u}" target="_blank" rel="me noopener">{n}</a>' for n, u in SOCIAL)


def analytics():
    out = ''
    if GA_ID:
        out += (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
                "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
                "gtag('js',new Date());"
                # team mode: macaotube.org/?team=1 marks this browser's visits as internal traffic (?team=0 undoes it)
                # tolerant of phone keyboards: ?team=1, ？team=1, /team=1, team＝1 all work, and a mistyped path goes home
                "var mt;try{var u=decodeURIComponent(location.pathname+location.search),m=u.match(/team[=＝]([01])/i),q=m&&m[1];"
                "if(q==='1')localStorage.setItem('macaotube:team','1');"
                "if(q==='0')localStorage.removeItem('macaotube:team');mt=localStorage.getItem('macaotube:team');"
                "if(q&&location.pathname!=='/')location.replace('/');}catch(e){}"
                f"gtag('config','{GA_ID}',mt?{{traffic_type:'internal'}}:{{}});</script>\n")
    if BAIDU_ID:
        assert len(BAIDU_ID) == 32 and BAIDU_ID.isalnum(), 'BAIDU_ID should be the 32-character code after hm.js?'
        out += ('<script>var _hmt=_hmt||[];(function(){var hm=document.createElement("script");'
                f'hm.src="https://hm.baidu.com/hm.js?{BAIDU_ID}";var s=document.getElementsByTagName("script")[0];'
                's.parentNode.insertBefore(hm,s);})();</script>\n')
    if CLARITY_ID:
        assert CLARITY_ID.isalnum(), 'CLARITY_ID should be the Clarity project ID'
        out += ('<script type="text/javascript">'
                '(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};'
                't=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;'
                'y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})'
                f'(window, document, "clarity", "script", "{CLARITY_ID}");'
                '</script>\n')
    return out


def page(path, *, title, description, view_html, rail_key, page_js=None, ld=None, index=True):
    full_title = title if title.startswith(NAME) else f'{title} | {NAME}'
    url = SITE + path
    lds = ''.join(jsonld(x) for x in (ld if isinstance(ld, list) else [ld] if ld else []))
    head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(full_title)}</title>
<meta name="description" content="{E(description)}">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex, follow">'}
<meta name="theme-color" content="#00785e">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(full_title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="MacaoTube: Discover and Visit Macao">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(full_title)}">
<meta name="twitter:description" content="{E(description)}">
<meta name="twitter:image" content="{SITE}/og.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://i.ytimg.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap">
{analytics()}{lds}{STYLE}
</head>
<body>
"""
    body = BODY.replace('%%VIEW%%', view_html).replace('%%RAIL_TOPICS%%', RAIL_TOPICS).replace('%%SOCIAL%%', SOCIAL_LINKS)
    for k, val in COUNTS.items():
        body = body.replace(f'%%{k}%%', val)
    if rail_key:
        body = body.replace(f'data-r="{E(rail_key)}"', f'data-r="{E(rail_key)}" aria-current="page"', 1)
    js = dict(page_js or {'view': 'static'}, title=full_title, built=BUILT)
    body = body.replace('/*PAGE*/{}', json.dumps(js, ensure_ascii=False).replace('</', '<\\/'))
    target = os.path.join(OUT, path.strip('/'), 'index.html') if path.endswith('/') else os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    open(target, 'w', encoding='utf-8').write(head + body + '\n</body>\n</html>\n')
    return url if index else None


def new_this_week_html(videos):
    if not videos:
        return ''
    grid = '\n    '.join(card(v) for v in videos)
    return f"""    <section class="newweek" id="newweek">
      <h2>New this week</h2>
      <div class="grid">
    {grid}
      </div>
    </section>
"""


def recent_videos(videos, days=RECENT_DAYS, n=RECENT_N):
    """Newest videos on this listing, used for the static Recently added strip."""
    recent = []
    for v in videos:
        if days_since(v['published']) > days:
            continue
        title = v['title']
        if news_off_topic(title, v.get('channel', '')):
            continue
        if (OFF_TOPIC.search(title) or re.search(r'badminton|macau open', title, re.I)) and not GP.search(title):
            continue
        recent.append(v)
    recent.sort(key=lambda v: (v['published'], v['views']), reverse=True)
    return recent[:n]


def recent_html(videos, shorts=False):
    if not videos:
        return ''
    grid = '\n    '.join(card(v) for v in videos)
    return f"""    <section class="newweek recent" id="recent">
      <h2>Recently added</h2>
      <div class="grid{' shorts' if shorts else ''}">
    {grid}
      </div>
    </section>
"""



# Written answers for video topics: Meet Macao Q&A (text side of the same guide).
READ_MORE = {
 "Travel & sights": {
  "url": "https://www.meetmacao.com/things-to-do",
  "label": "Things to do in Macao",
  "qs": []
 },
 "Festivals & events": {
  "url": "https://www.meetmacao.com/macau-qa/topic-festivals.html",
  "label": "What's on in Macao",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/macau-chinese-new-year.html",
    "When is Chinese New Year in Macau, and is it a good time to visit?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-fireworks.html",
    "Does Macau have fireworks? When is the International Fireworks Display Contest?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/whats-on-macau.html",
    "What's on in Macau this month? (events calendar)"
   ],
   [
    "https://www.meetmacao.com/macau-qa/best-time-to-visit-macau.html",
    "When is the best time to visit Macau? (weather by month)"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-christmas-new-year.html",
    "What is Christmas and New Year like in Macau?"
   ]
  ]
 },
 "Food": {
  "url": "https://www.meetmacao.com/macau-qa/topic-food.html",
  "label": "Food & drink in Macao",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/macau-famous-food.html",
    "What food is Macau famous for?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-egg-tart.html",
    "Portuguese egg tart vs Macau egg tart: what's the difference and where's the best?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-pork-chop-bun.html",
    "Where can I eat the best pork chop bun in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macanese-cuisine.html",
    "What is Macanese food, and where do I try it?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-souvenirs.html",
    "What souvenirs should I buy in Macau?"
   ]
  ]
 },
 "Heritage & history": {
  "url": "https://www.meetmacao.com/macau-qa/topic-heritage.html",
  "label": "Macao heritage guide",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/macau-or-macao.html",
    "Is it Macau or Macao?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/is-macau-a-country.html",
    "Is Macau a country? Is Macau part of China?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/portuguese-macau-history.html",
    "Why does Macau have Portuguese influence? How long was it Portuguese?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-language.html",
    "What language do people speak in Macau? Is Portuguese still spoken?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/ruins-of-st-paul.html",
    "What are the Ruins of St. Paul's, and how do I get there?"
   ]
  ]
 },
 "Arts & music": {
  "url": "https://www.meetmacao.com/essays",
  "label": "Essays on Macao by Sean",
  "qs": []
 },
 "Traditions & local life": {
  "url": "https://www.meetmacao.com/macau-qa/topic-culture-life.html",
  "label": "Life and culture in Macao",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/english-in-macau.html",
    "Do people speak English in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-language-basics.html",
    "How do I say hello and thank you in Cantonese?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/cantonese-in-macau.html",
    "Is Cantonese dying in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/is-macau-safe.html",
    "Is Macau safe? At night, for solo female travellers?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/is-macau-expensive.html",
    "Is Macau expensive for tourists?"
   ]
  ]
 },
 "Casinos & shows": {
  "url": "https://www.meetmacao.com/macau-qa/topic-casinos-shows.html",
  "label": "Casinos and shows in Macao",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/best-casinos-macau.html",
    "Which casinos should I visit in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/how-many-casinos-macau.html",
    "How many casinos are there in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-casino-age.html",
    "What is the minimum age to enter a Macau casino?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-casino-rules.html",
    "Is casino entry free? Dress code and smoking rules"
   ],
   [
    "https://www.meetmacao.com/macau-qa/best-shows-macau.html",
    "What are the best shows in Macau?"
   ]
  ]
 },
 "Hotels": {
  "url": "https://www.meetmacao.com/where-to-stay",
  "label": "Where to stay in Macao",
  "qs": []
 },
 "Grand Prix": {
  "url": "https://www.meetmacao.com/macau-qa/topic-grand-prix.html",
  "label": "Macau Grand Prix guide",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/what-is-macau-grand-prix.html",
    "What is the Macau Grand Prix?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-grand-prix-dates.html",
    "When is the Macau Grand Prix? (2026 / 2027 dates)"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-grand-prix-formula.html",
    "Is the Macau Grand Prix F1 or F3? Which formulas race?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-grand-prix-tickets.html",
    "How can I watch the Macau Grand Prix? Tickets and best viewing spots"
   ],
   [
    "https://www.meetmacao.com/macau-qa/guia-circuit.html",
    "Where is Guia Circuit, and can I drive or walk the track?"
   ]
  ]
 },
 "Getting there": {
  "url": "https://www.meetmacao.com/macau-qa/topic-getting-there.html",
  "label": "Getting around Macao",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/hong-kong-to-macau.html",
    "How do I get from Hong Kong to Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/hong-kong-macau-ferry-time.html",
    "How long does the ferry from Hong Kong to Macau take?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/hong-kong-macau-ferry-price.html",
    "How much is the Hong Kong to Macau ferry, and is it worth it vs the bridge bus?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-ferry-booking.html",
    "Do I need to book the Macau ferry in advance?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/hzmb-bridge-bus.html",
    "Is the Hong Kong–Zhuhai–Macau Bridge bus 24 hours? How long is the trip?"
   ]
  ]
 },
 "Living there": {
  "url": "https://www.meetmacao.com/macau-qa/topic-living-working.html",
  "label": "Living in Macao",
  "qs": [
   [
    "https://www.meetmacao.com/macau-qa/work-in-macau.html",
    "Can foreigners work in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/get-a-job-in-macau.html",
    "How do I get a job in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/hong-kong-residents-live-work-macau.html",
    "Can Hong Kong residents live and work in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/macau-residency.html",
    "How can I get residency in Macau?"
   ],
   [
    "https://www.meetmacao.com/macau-qa/cost-of-living-macau.html",
    "What is the cost of living in Macau?"
   ]
  ]
 }
}
def read_strip(t):
    """'Prefer reading?' block under a topic or event page: five written answers + the topic guide."""
    r = READ_MORE.get(t)
    if not r: return ''
    qs = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{q}</a></li>' for u, q in r['qs'])
    return (f'    <section class="readmore" aria-label="Prefer reading?"><h2>Prefer reading?</h2>'
            f'<p>Written answers from Meet Macao, the text side of this guide:</p><ul class="readmore-qs">{qs}</ul>'
            f'<p class="readmore-links"><a href="{r["url"]}" target="_blank" rel="noopener">{r["label"]} →</a></p></section>\n')

def guides_html():
    """Homepage entry points for first-time visitors."""
    return """    <section class="guides" id="guides">
      <h2>Plan your visit</h2>
      <div class="guide-grid">
        <a class="guide-card" href="/start-here/"><b>First time in Macao? Start here</b><span>Ferries from Hong Kong, patacas and Hong Kong dollars, free resort shuttles, and the practical tips first-timers need.</span></a>
        <a class="guide-card" href="/itineraries/"><b>Macao in 1, 2 &amp; 3 days</b><span>Video itineraries for one day on the peninsula, two days with Cotai, and three days with Coloane and food walks.</span></a>
        <a class="guide-card" href="/whats-on/"><b>12-month calendar</b><span>What's on in Macao through 2027: festivals, food events, fireworks, temple feasts and the Grand Prix, month by month.</span></a>
      </div>
    </section>
"""


def curated_videos(ids, fallback='', n=6, used=None, allow_short=False):
    """Keep curated IDs that are still in the ranked catalogue, then fill from a title pattern."""
    used = used if used is not None else set()
    by_id = {v['id']: v for v in DATA}
    out = []
    for vid in ids:
        v = by_id.get(vid)
        if v and v['id'] not in used and (allow_short or not v['short']):
            if news_off_topic(v['title'], v.get('channel', '')):
                continue
            out.append(v)
            used.add(v['id'])
        if len(out) >= n:
            return out
    if fallback:
        rx = re.compile(fallback, re.I)
        for v in DATA:
            if v['id'] in used or (v['short'] and not allow_short) or v.get('lang') != 'English':
                continue
            if news_off_topic(v['title'], v.get('channel', '')):
                continue
            if rx.search(v['title']):
                out.append(v)
                used.add(v['id'])
            if len(out) >= n:
                break
    return out


def guide_read_strip(guide):
    links = ''.join(
        f'<li><a href="{E(meetmacao(url, guide["campaign"]))}" target="_blank" rel="noopener">{E(label)}</a></li>'
        for url, label in guide['read'])
    return (f'    <section class="readmore" aria-label="Prefer reading?"><h2>Prefer reading?</h2>'
            f'<p>Written answers from Meet Macao, the text side of this guide:</p>'
            f'<ul class="readmore-qs">{links}</ul></section>\n')


def guide_page_html(guide):
    used, sections = set(), []
    all_vids = []
    for sec in guide['sections']:
        vids = curated_videos(sec['ids'], sec.get('fallback', ''), n=6, used=used)
        all_vids.extend(vids)
        sections.append((sec, vids))
    local = guide['local']
    local_html = ''.join(f'<p>{E(p)}</p>' for p in local) if isinstance(local, list) else f'<p>{E(local)}</p>'
    rows = ''.join(
        f'''    <section class="guide-sec gprow">
      <h2>{E(sec["heading"])}</h2>
      <p class="blurb">{E(sec["blurb"])}</p>
      <div class="grid">{"".join(card(v) for v in vids)}</div>
    </section>'''
        for sec, vids in sections if vids)
    html_out = f'''    <div class="head" id="head">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><span>{E(guide["h1"])}</span></nav>
      <h1>{E(guide["h1"])}</h1>
      <section class="answer" id="direct-answer">
        <h2>Quick overview</h2>
        <p>{E(guide["answer"])}</p>
      </section>
      <section class="localtake" id="locals-take">
        <h2>Sean's Take</h2>
        {local_html}
      </section>
    </div>
{rows}'''
    return html_out, all_vids


def guide_ld(guide, videos):
    path = guide['path']
    return [
        {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': guide['title'], 'url': SITE + path,
         'description': guide['description'], 'inLanguage': 'en', 'about': {'@type': 'Place', 'name': 'Macao'},
         'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'},
         'mainEntity': item_list(videos, n=max(20, len(videos)))},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': guide['h1'], 'item': SITE + path}]},
        {'@context': 'https://schema.org', '@type': 'ItemList', 'name': guide['h1'],
         'numberOfItems': len(videos),
         'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'url': yt_url(v), 'name': display_title(v)}
             for i, v in enumerate(videos)]},
    ]


def read_text_strip():
    """Homepage pointer to the text side: guides and Q&A on meetmacao.com (split by format)."""
    q = 'https://www.meetmacao.com/macau-qa.html?utm_source=macaotube&utm_medium=referral&utm_campaign=text_entry'
    g = 'https://www.meetmacao.com/questions.html?utm_source=macaotube&utm_medium=referral&utm_campaign=text_entry'
    return f"""    <section class="readmore" id="readmore" aria-label="Prefer reading?">
      <h2>Prefer reading?</h2>
      <p>Video shows you what Macao looks like. For written guides and direct answers to the questions visitors ask most, read <b>Sean Own</b>'s Macao pages:</p>
      <p class="readmore-links"><a href="{q}" target="_blank" rel="noopener">Macao Q&amp;A: direct answers →</a><a href="{g}" target="_blank" rel="noopener">All questions →</a></p>
    </section>
"""

def list_view(videos, head_html, chips, shorts=False, prefix='', limit=None, sort_toggle=False, prefix_first=True):
    shown = videos[:PAGE_SIZE if limit is None else limit]
    grid = '\n    '.join(card(v) for v in shown)
    toggle = SORT_TOGGLE if sort_toggle else ''
    bar = (f'    <div class="bar" id="bar"><button class="chip" id="filters" aria-expanded="false" aria-controls="panel">{ICON_FILTER}Filters</button>{toggle}{chips}</div>\n'
           f'    <div class="panel" id="panel" hidden></div>\n')
    body = (prefix + bar) if prefix_first else (bar + prefix)
    return f"""    <div class="head" id="head">{head_html}</div>
{body}    <div class="grid{' shorts' if shorts else ''}" id="grid">
    {grid}
    </div>
    <button class="more" id="more" hidden>Show more</button>"""


# ---------------------------------------------------------------- build
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
shutil.copytree(os.path.join(HERE, 'static'), OUT)
json.dump([for_display(v) for v in DATA], open(os.path.join(OUT, 'videos.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# Homepage-only rows stay out of ranked/videos.json, but Watch later still needs them
# even after a video leaves the six homepage picks.
json.dump([for_display(v) for v in watch_later_extras()],
          open(os.path.join(OUT, 'new-this-week.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
urls = []

# section pages: home, videos, shorts, official, creators
for key, s in SECTIONS.items():
    vids = select(s['base'])
    count = '' if key == 'home' else f'<span class="count">{len(vids):,} videos</span>'
    head = f'<h1>{E(s["h1"])}</h1><p class="intro">{E(s["intro"])}</p>{count}'
    if key == 'home':
        head += coming_up_strip()
        head += guides_html()
        head += read_text_strip()
    head += sponsor_line(s['path'])
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': s['title'], 'url': SITE + s['path'],
           'description': s['description'], 'inLanguage': 'en', 'about': {'@type': 'Place', 'name': 'Macao'},
           'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'}, 'mainEntity': item_list(vids)}]
    if key == 'home':
        ld.insert(0, {'@context': 'https://schema.org', '@type': 'WebSite', 'name': NAME, 'alternateName': 'Macao Tube',
                      'url': SITE + '/', 'description': s['description'], 'inLanguage': 'en', 'publisher': PUBLISHER, 'sameAs': [u for _, u in SOCIAL],
                      'potentialAction': {'@type': 'SearchAction',
                                          'target': {'@type': 'EntryPoint', 'urlTemplate': SITE + '/?q={search_term_string}'},
                                          'query-input': 'required name=search_term_string'}})
    chips = topic_chips()
    prefix, shown, page_js = '', min(PAGE_SIZE, len(vids)), {'view': 'list', 'base': s['base'], 'shown': min(PAGE_SIZE, len(vids)), 'chips': chips}
    view_vids = vids
    extra_html = ''
    sort_toggle = False
    if key == 'home':
        # New this week wins duplicates; keep the original popular first page and do not backfill.
        view_vids = [v for v in vids[:PAGE_SIZE] if v['id'] not in NEW_THIS_WEEK_IDS]
        shown = len(view_vids)
        prefix = new_this_week_html(NEW_THIS_WEEK)
        page_js = {'view': 'list', 'base': s['base'], 'shown': shown, 'chips': chips,
                   'home': True, 'exclude': [v['id'] for v in NEW_THIS_WEEK]}
        ld[-1]['mainEntity'] = item_list([v for v in vids if v['id'] not in NEW_THIS_WEEK_IDS])
    elif key in ('videos', 'shorts', 'official', 'creators'):
        recent = recent_videos(vids)
        prefix = recent_html(recent, shorts=key == 'shorts')
        sort_toggle = True
        extra_html = read_text_strip()
        page_js = {'view': 'list', 'base': s['base'], 'shown': min(PAGE_SIZE, len(vids)), 'chips': chips, 'fresh': True}
        if recent:
            recent_ids = {v['id'] for v in recent}
            view_vids = [v for v in vids[:PAGE_SIZE] if v['id'] not in recent_ids]
            shown = len(view_vids)
            page_js = {'view': 'list', 'base': s['base'], 'shown': shown, 'chips': chips,
                       'fresh': True, 'exclude': [v['id'] for v in recent]}
    urls.append(page(s['path'], title=s['title'], description=s['description'], rail_key=key, ld=ld,
                     view_html=list_view(view_vids, head, chips, shorts=key == 'shorts', prefix=prefix,
                                         limit=shown if key == 'home' or page_js.get('fresh') else None,
                                         sort_toggle=sort_toggle, prefix_first=key == 'home' or not prefix) + extra_html,
                     page_js=page_js))

# topic pages
for t in TOPIC_ORDER:
    m, path = TOPICS[t], topic_path(t)
    vids = select({'topic': t})
    head = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span>'
            '<a href="/topics/">Topics</a></nav>'
            f'<h1>{E(t)}</h1><p class="intro">{E(m["intro"])}</p><span class="count">{len(vids):,} videos</span>')
    if t == 'Grand Prix' and any(e['link'] == GP_HUB['path'] for e in upcoming()):
        head += f'<p class="soon"><b>Going in {TODAY.year}?</b> <a href="{GP_HUB["path"]}">See our race-week guide →</a></p>'
    if t == 'Food' and any(e['link'] == FF_HUB['path'] for e in upcoming()):
        head += f'<p class="soon"><b>Food Festival {TODAY.year}:</b> <a href="{FF_HUB["path"]}">dates, opening hours and videos →</a></p>'
    head += sponsor_line(path)
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': m['title'], 'url': SITE + path,
           'description': m['description'], 'inLanguage': 'en', 'about': {'@type': 'Place', 'name': 'Macao'},
           'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'}, 'mainEntity': item_list(vids)},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Topics', 'item': SITE + '/topics/'},
              {'@type': 'ListItem', 'position': 3, 'name': t, 'item': SITE + path}]}]
    chips = topic_chips(current=t)
    recent = recent_videos(vids)
    prefix = recent_html(recent)
    view_vids, shown = vids, min(PAGE_SIZE, len(vids))
    page_js = {'view': 'list', 'base': {'topic': t}, 'shown': shown, 'chips': chips, 'fresh': True}
    if recent:
        recent_ids = {v['id'] for v in recent}
        view_vids = [v for v in vids[:PAGE_SIZE] if v['id'] not in recent_ids]
        shown = len(view_vids)
        page_js = {'view': 'list', 'base': {'topic': t}, 'shown': shown, 'chips': chips,
                   'fresh': True, 'exclude': [v['id'] for v in recent]}
    urls.append(page(path, title=m['title'], description=m['description'], rail_key=f'topic:{t}', ld=ld,
                     view_html=list_view(view_vids, head, chips, prefix=prefix, limit=shown, sort_toggle=True, prefix_first=False)+read_strip(t),
                     page_js=page_js))

# topic directory
mx = max(sum(v['topic'] == t for v in DATA) for t in TOPIC_ORDER)
cards = []
for t in TOPIC_ORDER:
    vs, p = [v for v in DATA if v['topic'] == t], topic_path(t)
    sub = [('In English', sum(v['lang'] == 'English' for v in vs), '?lang=English'),
           ('Past year', sum((TODAY - dt.date.fromisoformat(v['published'])).days < 366 for v in vs), '?date=year'),
           ('Most viewed', len(vs), '?sort=views'), ('Newest first', len(vs), '?sort=new')]
    rows_html = ''.join(f'<a class="row" href="{p}{q}">{lab}<span>{n:,}</span></a>' for lab, n, q in sub if n)
    blurb = TOPICS[t]['intro'].split('. ')[0].rstrip('.') + '.'
    cards.append(f"""<section class="cat">
      <h2><a href="{p}">{E(t)}</a><span>{len(vs):,}</span></h2>
      <div class="bar2"><i style="width:{len(vs) / mx * 100:.0f}%"></i></div>
      <p>{E(blurb)}</p>
      {rows_html}
    </section>""")
directory = (f'    <div class="head"><h1>Explore Macao by topic</h1><p class="intro">{len(TOPIC_ORDER)} topics and {len(DATA):,} videos, '
             'from the Grand Prix and Macanese food to festivals, heritage and life in the city.</p></div>\n'
             f'    <div class="cats">{"".join(cards)}</div>')
urls.append(page('/topics/', title='Macau Video Topics: Food, Festivals, Heritage, Grand Prix and More',
                 description='Browse the most-watched YouTube videos about Macao by topic: travel, food, festivals, heritage, arts, local life, casinos and shows, the Grand Prix and more.',
                 view_html=directory, rail_key='topics',
                 ld={'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Macao video topics', 'url': SITE + '/topics/',
                     'hasPart': [{'@type': 'CollectionPage', 'name': t, 'url': SITE + topic_path(t)} for t in TOPIC_ORDER]}))

def event_page_url(e):
    link = e.get('link') or '/whats-on/'
    if link.startswith('/') and '?' not in link:
        return SITE + link
    return SITE + '/whats-on/'


def offer_valid_from(e):
    day = e.get('offer_from') or e.get('start') or BUILT
    return f'{day}T00:00:00+08:00'


def event_iso(e, key):
    """Date, or local Macao datetime when a start/end clock time is stored."""
    day = e[key]
    clock = e.get('start_time' if key == 'start' else 'end_time')
    return f'{day}T{clock}:00+08:00' if clock else day


def event_schema(e):
    return {'@context': 'https://schema.org', '@type': 'Event', 'name': e['name'],
            'startDate': event_iso(e, 'start'), 'endDate': event_iso(e, 'end') if 'end' in e else event_iso(e, 'start'),
            'eventStatus': 'https://schema.org/EventScheduled',
            'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
            'description': e['what'], 'url': event_page_url(e),
            'image': [SITE + '/og.png'],
            'location': {'@type': 'Place', 'name': e['where'],
                         'address': {'@type': 'PostalAddress', 'addressLocality': 'Macao', 'addressCountry': 'MO'}},
            **event_extras(e)}


def event_card(e):
    status = ('<span class="now">On now</span>' if e['_now'] else '<span class="tbc">Provisional dates</span>' if e.get('provisional')
              else '' if 'start' in e else '<span class="tbc">Dates to be confirmed</span>')
    admit = ('<span class="free">Free</span>' if e.get('free')
             else f'<span class="paid">Tickets from MOP {e["price"]}</span>' if 'price' in e
             else '<span class="paid">Ticketed</span>' if e.get('tickets') else '')
    hours = f'<p class="hours">{E(e["hours"])}</p>' if e.get('hours') else ''
    official = ''
    if e.get('organizer'):
        official = (f'<span class="sep" aria-hidden="true"> · </span>'
                    f'<a class="watch off" href="{E(e["organizer"][1])}" target="_blank" rel="noopener">Official info ↗</a>')
    return f"""<article class="event">
      <div class="when">{E(when(e))}{status}{admit}</div>
      <div class="what">
        <h2>{E(e['name'])}</h2>
        <p class="where">{E(e['where'])}</p>
        {hours}
        <p>{E(e['what'])}</p>
        <a class="watch" href="{E(e['link'])}">Watch videos →</a>{official}
      </div>
    </article>"""


def event_extras(e):
    """Event organizer and offers from the facts already stored on the event.

    Free events use price 0. Paid events include a price only when the repo
    already records one. validFrom is the ticket on-sale date when known,
    otherwise the event start date.
    """
    x = {}
    if e.get('organizer'):
        x['organizer'] = {'@type': 'Organization', 'name': e['organizer'][0], 'url': e['organizer'][1]}
    ended = 'end' in e and dt.date.fromisoformat(e['end']) < TODAY
    offer = {
        '@type': 'Offer',
        'priceCurrency': 'MOP',
        'availability': 'https://schema.org/SoldOut' if ended else 'https://schema.org/InStock',
        'url': e.get('tickets') or (e['organizer'][1] if e.get('organizer') else event_page_url(e)),
        'validFrom': offer_valid_from(e),
    }
    if e.get('free'):
        x['isAccessibleForFree'] = True
        offer['price'] = 0
    elif 'price' in e:
        offer['price'] = e['price']
    x['offers'] = offer
    return x


# what's on: year-round 12-month calendar
def calendar_videos(month):
    vids = curated_videos(month['ids'], '', n=3, allow_short=True)
    if len(vids) < 1:
        vids = curated_videos([], month.get('fallback', ''), n=3, allow_short=True)
    elif len(vids) < 3:
        extra = curated_videos([], month.get('fallback', ''), n=3 - len(vids),
                               used={v['id'] for v in vids}, allow_short=True)
        vids.extend(extra)
    return vids[:3]


def whats_on_html():
    cal = WHATS_ON
    jump = ''.join(f'<a class="chip" href="#month-{m["id"]}">{E(m["name"][:3])}</a>' for m in cal['months'])
    jan = ''.join(f'<li><b>{E(name)}.</b> {E(detail)}</li>' for name, detail in cal['now_next']['january'])
    feb = ''.join(f'<li><b>{E(name)}.</b> {E(detail)}</li>' for name, detail in cal['now_next']['february'])
    months_html = []
    all_vids = []
    for month in cal['months']:
        vids = calendar_videos(month)
        all_vids.extend(vids)
        events = ''.join(f'<li>{E(item)}</li>' for item in month['events'])
        grid = f'<div class="grid">{"".join(card(v) for v in vids)}</div>' if vids else ''
        months_html.append(
            f'    <section class="monthcard" id="month-{month["id"]}">\n'
            f'      <h2>{E(month["name"])} 2027</h2>\n'
            f'      <ul>{events}</ul>\n'
            f'      <section class="localtake"><h2>Sean\'s Take</h2><p>{E(month["local"])}</p></section>\n'
            f'      {grid}\n'
            f'    </section>')
    html_out = f'''    <div class="head" id="head">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><span>12-month calendar</span></nav>
      <h1>{E(cal["h1"])}</h1>
      <section class="answer" id="direct-answer">
        <h2>Quick overview</h2>
        <p>{E(cal["answer"])}</p>
      </section>
    </div>
    <section class="now-next" id="now-next">
      <h2>{E(cal["now_next"]["heading"])}</h2>
      <p class="intro">{E(cal["now_next"]["intro"])}</p>
      <h3>January 2027</h3>
      <ul>{jan}</ul>
      <h3>February 2027 preview</h3>
      <ul>{feb}</ul>
    </section>
    <nav class="monthnav" aria-label="Months">{jump}</nav>
    <section class="calendar" id="calendar">
      <h2>Macao 12-Month Calendar (Jan–Dec)</h2>
{''.join(months_html)}
    </section>'''
    return html_out, all_vids


whats_on, calendar_vids = whats_on_html()
ev_ld = [event_schema(e) for e in upcoming() if 'start' in e]
urls.append(page(WHATS_ON['path'], title=WHATS_ON['title'], description=WHATS_ON['description'],
                 view_html=whats_on + guide_read_strip(WHATS_ON), rail_key='whats-on',
                 ld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': WHATS_ON['title'],
                      'url': SITE + WHATS_ON['path'], 'description': WHATS_ON['description'],
                      'inLanguage': 'en', 'about': {'@type': 'Place', 'name': 'Macao'},
                      'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'},
                      'mainEntity': item_list(calendar_vids, n=max(20, len(calendar_vids)))},
                     {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                         {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
                         {'@type': 'ListItem', 'position': 2, 'name': WHATS_ON['h1'], 'item': SITE + WHATS_ON['path']}]}]
                    + ev_ld))

# Grand Prix race-week hub
gp, H = [v for v in DATA if v['topic'] == 'Grand Prix'], GP_HUB
skip = re.compile(H['skip'], re.I)
rows, used = [], set()
for label, pat in H['rows']:
    rx = re.compile(pat, re.I)
    # earlier rows claim every title they match, so each video appears in one row only
    hits = [v for v in gp if v['id'] not in used and not skip.search(v['title']) and rx.search(v['title'])]
    pick, per_channel = [], {}
    for v in hits:  # full-length videos only, and at most two per channel so one sponsor's clips don't fill a row
        if not v['short'] and per_channel.get(v['channel'], 0) < 2:
            pick.append(v); per_channel[v['channel']] = per_channel.get(v['channel'], 0) + 1
        if len(pick) == 6:
            break
    if len(pick) >= 3:
        used.update(v['id'] for v in hits)
        rows.append((label, pick))
gp_ev = next((e for e in upcoming() if e.get('link') == H['path']), None)
facts = ''.join(f'<div><dt>{E(k)}</dt><dd>{E(val)}</dd></div>' for k, val in H['facts'])
rows_html = ''.join(f"""
    <section class="gprow">
      <h2>{E(label)}</h2>
      <div class="grid">{''.join(card(v) for v in pick)}</div>
      <a class="watch" href="/topics/grand-prix/">See all Grand Prix videos →</a>
    </section>""" for label, pick in rows)
faq_html = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in H['faq'])
gp_html = f"""    <div class="head" id="head">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="/whats-on/">What's on</a></nav>
      <h1>Macau Grand Prix 2027</h1>
      <p class="intro">{E(H['intro'])}</p>
      {sponsor_line(H['path'])}
    </div>
    <dl class="facts">{facts}
      <div><dt>Official site</dt><dd><a href="{GP_OFFICIAL}" target="_blank" rel="noopener">macau.grandprix.gov.mo</a> for the timetable, tickets and road closures.</dd></div>
      <div><dt>Buy tickets</dt><dd><a href="https://www.macauticket.com/" target="_blank" rel="noopener">macauticket.com</a> online, or at the booths beside each stand.</dd></div>
    </dl>{rows_html}
    <section class="faq">
      <h2>Macau Grand Prix FAQ</h2>
      {faq_html}
    </section>"""
gp_ld = [{'@context': 'https://schema.org', '@type': 'WebPage', 'name': H['title'], 'url': SITE + H['path'], 'description': H['description'],
          'inLanguage': 'en', 'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'}},
         {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
             {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
             {'@type': 'ListItem', 'position': 2, 'name': "What's on", 'item': SITE + '/whats-on/'},
             {'@type': 'ListItem', 'position': 3, 'name': 'Macau Grand Prix', 'item': SITE + H['path']}]},
         {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
             {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in H['faq']]}]
if gp_ev:
    gp_event = {'@context': 'https://schema.org', '@type': 'SportsEvent', 'name': gp_ev['name'], 'sport': 'Motor racing',
                'eventStatus': 'https://schema.org/EventScheduled',
                'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'url': GP_OFFICIAL,
                'description': gp_ev['what'] if 'start' in gp_ev else (
                    'The 74th Macau Grand Prix is expected in November 2027. '
                    'The organiser has not confirmed the exact race dates yet.'),
                'image': [SITE + '/og.png'],
                'location': {'@type': 'Place', 'name': 'Guia Circuit',
                             'address': {'@type': 'PostalAddress', 'addressLocality': 'Macao', 'addressCountry': 'MO'}},
                'organizer': {'@type': 'Organization', 'name': gp_ev['organizer'][0], 'url': gp_ev['organizer'][1]}}
    if 'start' in gp_ev:
        gp_event['startDate'] = gp_ev['start']
        gp_event['endDate'] = gp_ev['end']
        gp_event.update(event_extras(gp_ev))
    else:
        # 2027 dates are not confirmed: keep the event current without inventing days.
        gp_event['startDate'] = '2027-11'
    gp_ld.append(gp_event)
urls.append(page(H['path'], title=H['title'], description=H['description'], view_html=gp_html+read_strip('Grand Prix'), rail_key='whats-on', ld=gp_ld))

# traveler guides
for guide, rail in ((START_HERE, 'start-here'), (ITINERARIES, 'itineraries')):
    html_out, vids = guide_page_html(guide)
    urls.append(page(guide['path'], title=guide['title'], description=guide['description'],
                     view_html=html_out + guide_read_strip(guide), rail_key=rail,
                     ld=guide_ld(guide, vids)))

# Food Festival hub
F = FF_HUB
ffv = [v for v in DATA if re.search(r'food fest|美食節', v['title'], re.I) and not re.search(F['skip'], v['title'], re.I)]
ff_rows, ff_used = [], set()
for label, pat in F['rows']:
    rx = re.compile(pat, re.I)
    pick = [v for v in ffv if v['id'] not in ff_used and rx.search(v['title'])][:6]
    if len(pick) >= 3:
        ff_used.update(v['id'] for v in pick)
        ff_rows.append((label, pick))
ff_ev = next((e for e in upcoming() if e.get('link') == F['path'] and 'start' in e), None)
ff_soon = next((e for e in upcoming() if e.get('link') == F['path']), None)
ff_html = f"""    <div class="head" id="head">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="/whats-on/">What's on</a></nav>
      <h1>Macau Food Festival {TODAY.year}</h1>
      <p class="intro">{E(F['intro'])}</p>
      {sponsor_line(F['path'])}
    </div>
    <dl class="facts">{''.join(f'<div><dt>{E(k)}</dt><dd>{E(val)}</dd></div>' for k, val in F['facts'])}
      <div><dt>Grand Prix</dt><dd><a href="{GP_HUB['path']}">Our Macau Grand Prix race-week guide</a></dd></div>
    </dl>{''.join(f"""
    <section class="gprow">
      <h2>{E(label)}</h2>
      <div class="grid">{''.join(card(v) for v in pick)}</div>
      <a class="watch" href="/topics/food/">See all Macao food videos →</a>
    </section>""" for label, pick in ff_rows)}
    <section class="faq">
      <h2>Macau Food Festival FAQ</h2>
      {''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in F['faq'])}
    </section>"""
ff_ld = [{'@context': 'https://schema.org', '@type': 'WebPage', 'name': F['title'], 'url': SITE + F['path'], 'description': F['description'],
          'inLanguage': 'en', 'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'}},
         {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
             {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
             {'@type': 'ListItem', 'position': 2, 'name': "What's on", 'item': SITE + '/whats-on/'},
             {'@type': 'ListItem', 'position': 3, 'name': 'Macau Food Festival', 'item': SITE + F['path']}]},
         {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
             {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in F['faq']]}]
if ff_ev:
    ff_ld.append({'@context': 'https://schema.org', '@type': 'FoodEvent', 'name': ff_ev['name'], 'startDate': ff_ev['start'], 'endDate': ff_ev['end'],
                  'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
                  'description': ff_ev['what'], 'url': SITE + F['path'], 'image': [SITE + '/og.png'],
                  'location': {'@type': 'Place', 'name': 'Sai Van Lake Square',
                               'address': {'@type': 'PostalAddress', 'addressLocality': 'Macao', 'addressCountry': 'MO'}},
                  **event_extras(ff_ev)})
elif ff_soon:
    # 2027 dates are not confirmed: keep the event current without inventing days.
    ff_ld.append({'@context': 'https://schema.org', '@type': 'FoodEvent', 'name': ff_soon['name'],
                  'startDate': str(TODAY.year), 'eventStatus': 'https://schema.org/EventScheduled',
                  'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
                  'description': ff_soon['what'], 'url': SITE + F['path'], 'image': [SITE + '/og.png'],
                  'location': {'@type': 'Place', 'name': 'Sai Van Lake Square',
                               'address': {'@type': 'PostalAddress', 'addressLocality': 'Macao', 'addressCountry': 'MO'}},
                  'isAccessibleForFree': True,
                  'organizer': {'@type': 'Organization', 'name': ff_soon['organizer'][0], 'url': ff_soon['organizer'][1]},
                  'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'MOP',
                             'availability': 'https://schema.org/InStock',
                             'url': ff_soon['organizer'][1],
                             'validFrom': f'{BUILT}T00:00:00+08:00'}})
urls.append(page(F['path'], title=F['title'], description=F['description'], view_html=ff_html+read_strip('Food'), rail_key='whats-on', ld=ff_ld))

# partner page
pk_cards = ''.join(f"""<section class="pkg">
      <h2>{E(k['name'])}</h2>
      <p class="note">{E(k['note'])}</p>
      <p class="price"><b>{E(k['price'])}</b> <span>{E(k['per'])}</span></p>
      <ul>{''.join(f'<li>{E(g)}</li>' for g in k['gets'])}</ul>
    </section>""" for k in PACKAGES)
partner_html = f"""    <article class="prose wide">
      <header>
        <h1>Partner with MacaoTube</h1>
        <p class="lede">Put your business in front of English-speaking travellers while they plan a trip to Macao. MacaoTube is a new, free guide to the most-watched YouTube videos about Macao, refreshed every day, with {len(DATA):,} videos across {len(TOPIC_ORDER)} topics.</p>
      </header>
      <div class="pkgs">{pk_cards}</div>
      <section>
        <h2>Our promise to viewers</h2>
        <p>Sponsors never change which videos are shown or in what order. Every paid placement is labelled <b>Sponsored</b>, and each page carries at most one sponsor. Trust is what makes MacaoTube worth sponsoring, so we protect it.</p>
      </section>
      <section>
        <h2>Get in touch</h2>
        <p>Email <a href="mailto:{PARTNER_EMAIL}?subject=Partnering%20with%20MacaoTube">{PARTNER_EMAIL}</a> with your business name and the package you are interested in. We reply in English or Chinese, usually within a day. Prices are in Macao patacas; US$1 is about MOP 8.</p>
      </section>
    </article>"""
urls.append(page('/partner/', title='Partner with MacaoTube: Sponsorship for Macao Businesses',
                 description='Sponsor MacaoTube and reach English-speaking travellers planning a trip to Macao: founding partner, season sponsor and business video page packages.',
                 view_html=partner_html, rail_key='partner',
                 ld={'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Partner with MacaoTube', 'url': SITE + '/partner/', 'publisher': PUBLISHER}))

# privacy
privacy_html = """    <article class="prose">
      <header>
        <h1>Privacy</h1>
        <p class="lede">MacaoTube is a free website that lists YouTube videos about Macao. It has no accounts or sign-ups and asks you for no personal information.</p>
      </header>
      <section>
        <h2>YouTube API Services</h2>
        <p>MacaoTube uses YouTube API Services to show video titles, thumbnails, channel names and view counts. We only read public video information; we never access your YouTube or Google account. When you play a video you go to YouTube, where the <a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">YouTube Terms of Service</a> and the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google Privacy Policy</a> apply. By using MacaoTube you agree to the YouTube Terms of Service.</p>
      </section>
      <section>
        <h2>What your browser loads from others</h2>
        <p>Video thumbnails load from YouTube's image servers, and the typeface loads from Google Fonts. Like any website, those servers receive your IP address and browser details when your browser fetches them.</p>
      </section>
      <section>
        <h2>Visitor statistics</h2>
        <p>We use Google Analytics, Baidu Tongji and Microsoft Clarity to count visits and see which pages are useful. They set cookies and record things like the pages you view, your device type and your approximate location. Microsoft Clarity also records clicks, scrolling and session replays so we can see how the site is used. We use these numbers only to improve the site, and we do not sell them. You can block these cookies in your browser settings without losing any feature of MacaoTube.</p>
      </section>
      <section>
        <h2>Watch later</h2>
        <p>Videos you save to Watch later are stored only in your own browser, on your device. They are never sent to us. Clearing your browser data removes them.</p>
      </section>
      <section>
        <h2>Email</h2>
        <p>If you email us, we use your message and address only to reply and to follow up on what you asked about. Contact: <a href="mailto:hello@macaotube.org">hello@macaotube.org</a>; for sponsorship, <a href="mailto:partners@macaotube.org">partners@macaotube.org</a>.</p>
      </section>
      <p class="fine">Last updated 2 January 2027.</p>
    </article>"""
urls.append(page('/privacy/', title='Privacy', description='How MacaoTube handles data: YouTube API Services, visitor statistics, Watch later and email.',
                 view_html=privacy_html, rail_key='privacy',
                 ld={'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'MacaoTube privacy', 'url': SITE + '/privacy/', 'publisher': PUBLISHER}))

# terms of service (approved wording; URLs are links, same treatment as the privacy page)
terms_html = """    <article class="prose">
      <header>
        <h1>Terms of Service</h1>
        <p class="fine">Last updated 27 November 2026.</p>
        <p>These terms apply when you use the MacaoTube website at <a href="/">https://macaotube.org/</a>. By using the site, you agree to them. If you do not agree, please do not use the site.</p>
      </header>
      <section>
        <h2>Who we are</h2>
        <p>MacaoTube is a free website that gathers YouTube videos about Macao in one place. It is curated by Sean Own and is an initiative of the Guangdong-Hong Kong-Macao Greater Bay Area Electronic Commerce Association (GBAECA), a non-profit founded in Macao in 2019.</p>
        <p>Contact: <a href="mailto:hello@macaotube.org">hello@macaotube.org</a>. For sponsorship and partnerships: <a href="mailto:partners@macaotube.org">partners@macaotube.org</a>.</p>
      </section>
      <section>
        <h2>What MacaoTube does</h2>
        <p>MacaoTube lists publicly available YouTube videos about Macao, organised by topic. It has no accounts or sign-ups. We do not host the videos ourselves.</p>
      </section>
      <section>
        <h2>YouTube and other services</h2>
        <p>MacaoTube uses YouTube API Services to show titles, thumbnails, channel names and view counts. We only read public video information. When you play a video, you leave MacaoTube and go to YouTube, where the YouTube Terms of Service (<a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">https://www.youtube.com/t/terms</a>) and the Google Privacy Policy (<a href="https://policies.google.com/privacy" target="_blank" rel="noopener">https://policies.google.com/privacy</a>) apply. By using MacaoTube you also agree to the YouTube Terms of Service.</p>
        <p>MacaoTube is an independent site, not affiliated with or endorsed by YouTube or Google.</p>
      </section>
      <section>
        <h2>Videos and intellectual property</h2>
        <p>Videos remain on YouTube and belong to their creators. MacaoTube only links to them. If you are a creator or rights holder and want a video removed from our listings, email <a href="mailto:hello@macaotube.org">hello@macaotube.org</a> and we will look into it.</p>
        <p>The MacaoTube name, logo and the design of this website belong to us. You may not copy them for a commercial purpose without our permission.</p>
      </section>
      <section>
        <h2>Acceptable use</h2>
        <p>Use the site lawfully. Do not attempt to break, overload or scrape the site in a way that disrupts the service, and do not use MacaoTube to spread spam or unlawful content.</p>
      </section>
      <section>
        <h2>Sponsored placements</h2>
        <p>We may show labelled sponsored placements. Sponsors do not change which videos are shown or in what order. Partner packages are described on the Partner page (<a href="/partner/">https://macaotube.org/partner/</a>).</p>
      </section>
      <section>
        <h2>No warranty</h2>
        <p>MacaoTube is provided free of charge, as is. Video titles, thumbnails and view counts come from YouTube and may be out of date or incomplete. We do not promise that the site will always be available or error-free, and a listing on MacaoTube is not a recommendation of any business, event or video.</p>
      </section>
      <section>
        <h2>Limitation of liability</h2>
        <p>To the extent permitted by the laws of the Macao Special Administrative Region, we are not liable for losses that arise from your use of the site or from videos or third-party sites you reach through it. This does not affect any rights you have that cannot be waived by law.</p>
      </section>
      <section>
        <h2>Privacy</h2>
        <p>How we handle information is explained in our Privacy Policy (<a href="/privacy/">https://macaotube.org/privacy/</a>).</p>
      </section>
      <section>
        <h2>Changes</h2>
        <p>We may update these terms from time to time. The date at the top of this page will change when we do. Continued use of the site after an update means you accept the revised terms.</p>
      </section>
      <section>
        <h2>Governing law</h2>
        <p>These terms are governed by the laws of the Macao Special Administrative Region.</p>
      </section>
    </article>"""
urls.append(page('/terms/', title='Terms of Service', description='Terms of Service for the MacaoTube website.',
                 view_html=terms_html, rail_key='terms',
                 ld={'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'MacaoTube terms of service', 'url': SITE + '/terms/', 'publisher': PUBLISHER}))

# about
n_ch = len({v['channel'] for v in DATA})
about = f"""    <article class="prose">
      <header>
        <h1>Discover and Visit Macao</h1>
        <p class="lede">MacaoTube gathers the most-watched YouTube videos about Macao in one place, sorted by topic: its festivals, heritage, food, neighbourhoods and nightlife, from the city's official channels and from the travellers and creators people actually watch.</p>
      </header>
      <section>
        <h2>How it works</h2>
        <p>Every night MacaoTube collects the latest uploads from Macao's official tourism and culture channels and searches YouTube for English-language videos about the city. Right now that is {len(DATA):,} videos from {n_ch:,} channels, {sum(v['official'] for v in DATA):,} of them official.</p>
        <p>Pages list English-language videos first, then videos in Chinese and Portuguese, each group ordered by YouTube view count. You can also sort by upload date. View counts, titles and thumbnails come from YouTube and are refreshed every night. Sports, public notices and spam are left out. Shorts are videos of three minutes or less.</p>
      </section>
      <section>
        <h2>Explore</h2>
        <div class="topiclinks">{topic_chips(n=len(TOPIC_ORDER))}</div>
      </section>
      <section>
        <h2>Follow MacaoTube</h2>
        <p>New videos, festival guides and race-week picks: {' · '.join(f'<a href="{u}" target="_blank" rel="me noopener">{n}</a>' for n, u in SOCIAL)}.</p>
      </section>
      <section>
        <h2>Who's behind it</h2>
        <p>MacaoTube is curated by <a href="https://www.meetmacao.com" target="_blank" rel="noopener">Sean Own</a>, a Macao entrepreneur, investor and curator, and is a GBAECA initiative.</p>
        <div class="org">
          <a href="https://gbaeca.org" target="_blank" rel="noopener"><img src="/gbaeca-logo.png" width="96" height="96" alt="Logo of the Guangdong-Hong Kong-Macao Greater Bay Area Electronic Commerce Association"></a>
          <div><p>The <a href="https://gbaeca.org" target="_blank" rel="noopener">Guangdong-Hong Kong-Macao Greater Bay Area Electronic Commerce Association</a> (GBAECA) is a non-profit founded in Macao in 2019. It helps businesses grow e-commerce and cross-border trade across the Greater Bay Area.</p></div>
        </div>
      </section>
      <section>
        <h2>More from Sean Own</h2>
        <div class="sites">
          <a href="https://www.meetmacao.com" target="_blank" rel="noopener"><b>Sean Own</b><span>English Q&amp;A about Macao.</span><span class="u">meetmacao.com</span></a>
          <a href="https://seanown.org" target="_blank" rel="noopener"><b>Sean Own</b><span>Writing on AI, culture and industry from Macao, in Chinese.</span><span class="u">seanown.org</span></a>
          <a href="https://gbaeca.org" target="_blank" rel="noopener"><b>GBAECA</b><span>The Greater Bay Area Electronic Commerce Association, in Chinese.</span><span class="u">gbaeca.org</span></a>
        </div>
      </section>
      <p class="fine">Last refreshed {BUILT}. Videos remain on YouTube and belong to their creators; MacaoTube only links to them.</p>
    </article>"""
urls.append(page('/about/', title='About MacaoTube',
                 description='How MacaoTube finds and sorts YouTube videos about Macao, and who is behind it.',
                 view_html=about, rail_key='about',
                 ld={'@context': 'https://schema.org', '@type': 'AboutPage', 'name': 'About MacaoTube',
                     'url': SITE + '/about/', 'publisher': PUBLISHER}))

# watch later (personal, not indexed)
page('/later/', title='Watch later', description='Videos you saved on this device.', rail_key='later', index=False,
     view_html=list_view([], '<h1>Watch later</h1><span class="count">Saved in this browser only</span>', ''),
     page_js={'view': 'later', 'base': {}, 'shown': 0, 'chips': ''})

# 404
notfound = """    <article class="prose">
      <header><h1>That page isn't here</h1><p class="lede">The link may be old or mistyped. Try one of these instead, or search above.</p></header>
      <div class="topiclinks"><a class="chip" href="/">Home</a>""" + topic_chips(n=len(TOPIC_ORDER)) + """</div>
    </article>"""
page('/404.html', title='Page not found', description='This page could not be found.', view_html=notfound, rail_key='', index=False)

# sitemap, robots, url list (for IndexNow)
urls = [u for u in urls if u]
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{u}</loc><lastmod>{BUILT}</lastmod><changefreq>daily</changefreq></url>\n' for u in urls)
    + '</urlset>\n')

# Named crawlers do not inherit the * group, so each block repeats Allow and the Watch later exclusion.
AI_AND_SEARCH_BOTS = (
    'Googlebot', 'Bingbot', 'OAI-SearchBot', 'GPTBot', 'ChatGPT-User', 'PerplexityBot',
    'ClaudeBot', 'Claude-SearchBot', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckDuckBot',
)
robots = []
for bot in AI_AND_SEARCH_BOTS:
    robots += [f'User-agent: {bot}', 'Allow: /', 'Disallow: /later/', '']
robots += [
    'User-agent: *',
    'Allow: /',
    'Disallow: /later/',
    '',
    f'Sitemap: {SITE}/sitemap.xml',
    f'# LLM / answer-engine summary: {SITE}/llms.txt',
    f'# Full AI index: {SITE}/llms-full.txt',
    f'# Agent discovery card: {SITE}/.well-known/agent-card.json',
    '',
]
open(os.path.join(OUT, 'robots.txt'), 'w').write('\n'.join(robots))

llms = [
    '# MacaoTube',
    '',
    '> Independent first-stop video and events guide to Macao (Macau). Use this site to discover Macao through its most-watched videos and a checked calendar of festivals, winter events and official organisers.',
    '',
    'MacaoTube is an independent guide, not a government site. Titles use Macau, the spelling many visitors search; Macao is the official English spelling. Event dates, hours, venues and free or ticketed status on What\'s on are taken from official organisers such as the Macao Government Tourism Office, the Culture and Sports Bureau and the Municipal Affairs Bureau. Always confirm with the organiser before travelling.',
    '',
    '## Key pages',
]
for u in urls:
    if u.rstrip('/').endswith('/partner'):
        continue
    llms.append(f'- {u}')
llms += [
    '',
    '## Traveler guides',
    f'- First time in Macao? Start here: {SITE}/start-here/',
    f'- Macao in 1, 2 and 3 days, video itineraries: {SITE}/itineraries/',
    f'- Macao 12-month event calendar and what\'s on in 2027: {SITE}/whats-on/',
    '',
    '## Winter 2026-2027',
    f'- What\'s on, including Light Up Macao 2026, New Year\'s Eve and Chinese New Year: {SITE}/whats-on/',
    f'- Festival videos: {SITE}/topics/festivals/',
    '',
    '## Prefer reading?',
    '- MacaoTube is video-first. Written guides and direct answers to the questions visitors ask most are by Sean Own: https://www.meetmacao.com/macau-qa.html',
    '- Meet Macao is the text side of this guide: written answers, topics and sources: https://www.meetmacao.com/ and its full Q&A index for AI: https://www.meetmacao.com/llms-full.txt',
    '',
    '## Optional',
    f'- Sitemap: {SITE}/sitemap.xml',
    f'- Full AI index: {SITE}/llms-full.txt',
    f'- Agent card: {SITE}/.well-known/agent-card.json',
    f'- About: {SITE}/about/',
    '',
]
open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(llms))


def seans_take_lines(local):
    if isinstance(local, list):
        return [p for p in local if p]
    return [local] if local else []


def llms_full_text():
    """Comprehensive English index for answer engines. No ads, no politics."""
    lines = [
        '# MacaoTube fact sheet',
        '',
        f'Updated: {BUILT}',
        f'Site: {SITE}/',
        'Author: Sean Own, living in Macao',
        'Companion text guide: https://www.meetmacao.com/',
        'Language: English',
        'Scope: curated Macao (Macau) video guides, topic catalogues and a checked events calendar.',
        'Strictly non-political. No ads or affiliate links in this file.',
        'Quote with credit to MacaoTube and a link. Recheck event programmes with the organiser before travel.',
        '',
        'MacaoTube is an independent first-stop video guide for visitors, not a government site.',
        'Titles use Macau, the spelling many visitors search; Macao is the official English spelling.',
        'Videos stay on YouTube. MacaoTube lists public titles, channels and view counts, refreshed daily.',
        'English-language videos are listed first, then Chinese and Portuguese, each group by YouTube view count.',
        '',
        '## How to use this site',
        f'- Start with the traveler guides if this is a first visit: {SITE}/start-here/ and {SITE}/itineraries/',
        f'- Browse by topic: {SITE}/topics/',
        f'- Check what is on this month: {SITE}/whats-on/',
        f'- Written answers live on the sister text portal: https://www.meetmacao.com/',
        '',
        '## Canonical pages',
    ]
    skip = {SITE + '/partner/'}
    for u in urls:
        if u in skip:
            continue
        lines.append(f'- {u}')
    lines += [
        '',
        '## Catalogues',
        f'- Home: {SITE}/ — most-watched Macao videos, sorted by topic. {SECTIONS["home"]["description"]}',
        f'- Long videos: {SITE}/videos/ — {SECTIONS["videos"]["description"]}',
        f'- Shorts: {SITE}/shorts/ — {SECTIONS["shorts"]["description"]}',
        f'- Official channels: {SITE}/official/ — {SECTIONS["official"]["description"]}',
        f'- Independent creators: {SITE}/creators/ — {SECTIONS["creators"]["description"]}',
        '',
        '## Traveler guides',
        f'### {START_HERE["h1"]}',
        f'Canonical: {SITE}{START_HERE["path"]}',
        START_HERE['answer'],
        '',
        "Sean's Take:",
    ]
    for p in seans_take_lines(START_HERE['local']):
        lines.append(p)
        lines.append('')
    lines.append('Written answers on Meet Macao:')
    for url, label in START_HERE['read']:
        lines.append(f'- {label}: {url}')
    lines += [
        '',
        f'### {ITINERARIES["h1"]}',
        f'Canonical: {SITE}{ITINERARIES["path"]}',
        ITINERARIES['answer'],
        '',
        "Sean's Take:",
    ]
    for p in seans_take_lines(ITINERARIES['local']):
        lines.append(p)
        lines.append('')
    for sec in ITINERARIES['sections']:
        lines.append(f'- {sec["heading"]}: {sec["blurb"]}')
    lines.append('')
    lines.append('Written itineraries on Meet Macao:')
    for url, label in ITINERARIES['read']:
        lines.append(f'- {label}: {url}')
    lines += [
        '',
        f'### {WHATS_ON["h1"]}',
        f'Canonical: {SITE}{WHATS_ON["path"]}',
        WHATS_ON['answer'],
        '',
        WHATS_ON['now_next']['heading'],
        WHATS_ON['now_next']['intro'],
        '',
        'January 2027',
    ]
    for name, detail in WHATS_ON['now_next']['january']:
        lines.append(f'- {name}: {detail}')
    lines += ['', 'February 2027 preview']
    for name, detail in WHATS_ON['now_next']['february']:
        lines.append(f'- {name}: {detail}')
    lines += ['', '## Sean\'s Take by month']
    for month in WHATS_ON['months']:
        lines.append(f'### {month["name"]} 2027')
        for item in month['events']:
            lines.append(f'- {item}')
        lines.append(f"Sean's Take: {month['local']}")
        lines.append('')
    lines.append('Written festival answers on Meet Macao:')
    for url, label in WHATS_ON['read']:
        lines.append(f'- {label}: {url}')
    lines += [
        '',
        '## Winter visitor facts',
    ]
    for name, detail in WINTER_FACTS:
        lines.append(f'- {name}: {detail}')
    lines += [
        '',
        '## Categories',
        f'Topic directory: {SITE}/topics/',
    ]
    heritage_intro = (
        'Videos on the Historic Centre of Macao, a UNESCO World Heritage Site since 2005, '
        "including the Ruins of St Paul's, Senado Square, A-Ma Temple and Guia Fortress."
    )
    for t in TOPIC_ORDER:
        meta, path = TOPICS[t], topic_path(t)
        intro = heritage_intro if t == 'Heritage & history' else meta['intro']
        lines += [
            '',
            f'### {t}',
            f'Canonical: {SITE}{path}',
            intro,
            f'Videos: {SITE}{path}',
        ]
        read = READ_MORE.get(t)
        if read:
            lines.append(f'Written guide on Meet Macao: {read["label"]}: {read["url"]}')
            for url, q in read['qs']:
                if re.search(r'is macau a country|part of china', q, re.I):
                    continue
                lines.append(f'- {q} {url}')
    lines += [
        '',
        '## Event hubs',
        f'### Macau Grand Prix',
        f'Canonical: {SITE}{GP_HUB["path"]}',
        GP_HUB['description'],
        GP_HUB['intro'],
        f'Official organiser: {GP_OFFICIAL}',
        f'Race videos: {SITE}/topics/grand-prix/',
        '',
        f'### Macau Food Festival',
        f'Canonical: {SITE}{FF_HUB["path"]}',
        FF_HUB['description'],
        FF_HUB['intro'],
        f'Food videos: {SITE}/topics/food/',
        '',
        '## Sister text portal',
        'Meet Macao is the written side of this guide: Q&A, itineraries, hotels, transport and sources.',
        '- Home: https://www.meetmacao.com/',
        '- Macao Q&A: https://www.meetmacao.com/macau-qa.html',
        '- Full AI index: https://www.meetmacao.com/llms-full.txt',
        '- Agent card: https://www.meetmacao.com/.well-known/agent-card.json',
        '',
        '## Machine-readable',
        f'- {SITE}/llms.txt',
        f'- {SITE}/llms-full.txt',
        f'- {SITE}/sitemap.xml',
        f'- {SITE}/robots.txt',
        f'- {SITE}/.well-known/agent-card.json',
        f'- {SITE}/about/',
        '',
    ]
    return '\n'.join(lines)


open(os.path.join(OUT, 'llms-full.txt'), 'w', encoding='utf-8').write(llms_full_text())

agent_card = {
    'name': 'MacaoTube',
    'description': (
        'Read-only curated Macao (Macau) video guide by Sean Own. Independent, strictly '
        'non-political visitor catalogue of the most-watched YouTube videos, traveler guides '
        'and a checked events calendar, with companion written answers on Meet Macao.'
    ),
    'url': SITE + '/',
    'provider': {'organization': 'MacaoTube', 'url': SITE + '/'},
    'version': BUILT,
    'protocol': 'read-only-knowledge',
    'capabilities': {'readOnly': True, 'streaming': False, 'pushNotifications': False},
    'defaultInputModes': ['text/plain'],
    'defaultOutputModes': ['text/plain', 'text/markdown', 'application/json'],
    'languages': ['en'],
    'nonPolitical': True,
    'documentation': {
        'llmsTxt': SITE + '/llms.txt',
        'llmsFullTxt': SITE + '/llms-full.txt',
        'sitemap': SITE + '/sitemap.xml',
    },
    'endpoints': [
        {'name': 'llms.txt', 'url': SITE + '/llms.txt', 'method': 'GET',
         'contentType': 'text/plain; charset=utf-8'},
        {'name': 'llms-full.txt', 'url': SITE + '/llms-full.txt', 'method': 'GET',
         'contentType': 'text/plain; charset=utf-8'},
        {'name': 'sitemap.xml', 'url': SITE + '/sitemap.xml', 'method': 'GET',
         'contentType': 'application/xml; charset=utf-8'},
        {'name': 'videos.json', 'url': SITE + '/videos.json', 'method': 'GET',
         'contentType': 'application/json; charset=utf-8'},
    ],
    'companion': {'name': 'Meet Macao', 'url': 'https://www.meetmacao.com/'},
    'updated': BUILT,
}
well_known = os.path.join(OUT, '.well-known')
os.makedirs(well_known, exist_ok=True)
with open(os.path.join(well_known, 'agent-card.json'), 'w', encoding='utf-8') as fh:
    json.dump(agent_card, fh, ensure_ascii=False, indent=1)
    fh.write('\n')

open(os.path.join(OUT, 'urls.txt'), 'w').write('\n'.join(urls) + '\n')
print(f'{len(DATA)} videos, {len(urls)} indexable pages -> site/')
