#!/usr/bin/env python3
"""Builds every page of the site from tools/content.py and tools/certificates.py."""
import hashlib, html, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from content import *
from certificates import CERTS

esc = lambda s: html.escape(s, quote=True)


def asset(path):
    with open(ROOT + path, 'rb') as f:
        return f'{path}?v={hashlib.md5(f.read()).hexdigest()[:8]}'


def two(pair):
    en, bn = pair
    return esc(en) if en == bn else f'<span class="en">{esc(en)}</span><span class="bn" lang="bn">{esc(bn)}</span>'


def t(key):
    return two(T[key])


def attr(name, en, bn):
    return f'{name}="{esc(en)}" data-attr="{name}" data-en="{esc(en)}" data-bn="{esc(bn)}"'


def size(path):
    return subprocess.check_output(['identify', '-format', '%w %h', ROOT + path], text=True).split()


ICON = {
    'find': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>',
    'theme': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor"/></svg>',
    'mark': '<svg viewBox="0 0 26 26" aria-hidden="true"><rect width="26" height="26" fill="#23307a"/><g fill="#f7f4ea"><rect x="4" y="4" width="18" height="4"/><rect x="4" y="11" width="14" height="4"/><rect x="4" y="18" width="18" height="4"/><rect x="4" y="4" width="4" height="18"/></g><g fill="#be1a3c"><rect x="20" y="11" width="3" height="4"/></g></svg>',
}

NAV = [('work', 'nav_work'), ('about', 'nav_about'), ('journey', 'nav_journey'), ('certificates', 'nav_cert'), ('contact', 'nav_contact')]
KIND = {'section': ('Section', 'অংশ'), 'project': ('Project', 'প্রজেক্ট'), 'cert': ('Certificate', 'সার্টিফিকেট'), 'post': ('Article', 'লেখা'), 'do': ('Action', 'কাজ'), 'file': ('File', 'ফাইল')}


def finder():
    items = [dict(en=T[k][0], bn=T[k][1], href=f'/#{i}', kind=KIND['section'], top=1) for i, k in NAV]
    items[4:4] = [dict(en='Code on GitHub', bn='GitHub-এ আমার কোড', href='/#code', kind=KIND['section'], top=1),
                  dict(en='Writing', bn='লেখালেখি', href='/#writing', kind=KIND['section'], top=1)]
    items += [dict(en='Download CV', bn='সিভি ডাউনলোড', href='/assets/Emon-Sarker-CV.pdf', kind=KIND['file'], more='resume pdf', top=1),
              dict(en='Copy my email address', bn='আমার ইমেইল কপি করুন', do='copy', kind=KIND['do'], top=1),
              dict(en='Switch light or dark', bn='আলো বা অন্ধকার থিম', do='theme', kind=KIND['do'], more='theme', top=1),
              dict(en='Read this site in Bangla', bn='ইংরেজিতে পড়ুন', do='lang', kind=KIND['do'], more='language', top=1)]
    items += [dict(en=w[2][0], bn=w[2][1], href='/#' + w[0], kind=KIND['project'], more=w[5] + ' ' + w[3][0] + ' ' + w[3][1]) for w in LIVE]
    items += [dict(en=w[4][0], bn=w[4][1], **({'project': w[0]}), kind=KIND['project'], more=w[7] + ' ' + w[1]) for w in WORK]
    items += [dict(en=a['title'][0], bn=a['title'][1], href=f"/writing/{a['slug']}", kind=KIND['post']) for a in ARTICLES]
    items += [dict(en=c[3], bn=c[3], cert='cert-' + c[0], kind=KIND['cert'], more=c[4]) for c in CERTS]
    return items


def page(path, title, desc, body, home=False, data=None, extra='', index=True, share='/assets/share.jpg', share_alt='Emon Sarker, with his name woven into indigo cloth'):
    url = SITE + path
    items = finder()
    if not home:
        for it in items:
            if 'project' in it: it['href'] = '/#' + it.pop('project')
            if 'cert' in it: it['href'] = '/certificates/' + it.pop('cert')[5:]
    js = ''.join(f'<script src="{asset(p)}" defer></script>\n' for p in ('/js/loom.js', '/js/site.js'))
    nav = ''.join(f'<a href="{"" if home else "/"}#{i}">{t(k)}</a>' for i, k in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n' if data else ''
    return f'''<!DOCTYPE html>
<html lang="en" data-lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{'<link rel="canonical" href="' + url + '">' if index else '<meta name="robots" content="noindex">'}
<meta name="theme-color" content="#edf0f1">
<meta property="og:type" content="{'website' if home else 'article'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{asset(share)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(share_alt)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{asset('/assets/icon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{asset('/assets/icon-192.png')}">
<link rel="manifest" href="/manifest.json">
<link rel="preload" href="/assets/anek-latin.woff2" as="font" type="font/woff2" crossorigin>
<script src="{asset('/js/boot.js')}"></script>
<link rel="stylesheet" href="{asset('/css/site.css')}">
{extra}{ld}</head>
<body>
<a class="skip" href="#main">{t('skip')}</a>
<header class="top">
<a class="name" href="/">{ICON['mark']}{two(('Emon Sarker', 'ইমন সরকার'))}</a>
<nav class="nav" {attr('aria-label', 'Main', 'মূল মেনু')}>{nav}</nav>
<div class="tools">
<button class="tool" type="button" data-do="find" {attr('aria-label', 'Search and menu', 'খুঁজুন ও মেনু')}>{ICON['find']}<span class="find-word">{t('find')}</span></button>
<button class="tool lang" type="button" data-do="lang"><span class="en" lang="bn">বাংলা</span><span class="bn" lang="en">English</span></button>
<button class="tool icon" type="button" data-do="theme" {attr('aria-label', 'Switch light or dark', 'আলো বা অন্ধকার থিম')}>{ICON['theme']}</button>
</div>
</header>
<main id="main" tabindex="-1"{' class="home"' if home else ''}>
{body}
</main>
<footer class="foot">
<ul>{''.join(f'<li><a href="{u}" rel="me noopener">{n}</a></li>' for n, u in (('GitHub', GITHUB), ('LinkedIn', LINKEDIN), ('LeetCode', LEETCODE), ('Facebook', FACEBOOK), ('Instagram', INSTAGRAM)))}</ul>
<p>{t('foot')}</p>
</footer>
<dialog id="finder" {attr('aria-label', 'Search and menu', 'খুঁজুন ও মেনু')}>
<div class="find-head"><input id="find-input" type="text" role="combobox" aria-expanded="true" aria-controls="find-list" aria-autocomplete="list" autocomplete="off" spellcheck="false" {attr('aria-label', 'Search this site', 'এই সাইটে খুঁজুন')}><button class="tool" type="button" data-close>{two(('Close', 'বন্ধ'))}</button></div>
<ul id="find-list" role="listbox" {attr('aria-label', 'Results', 'ফলাফল')}></ul>
<p id="find-none" hidden>{two(('Nothing matches. Try a project name or a skill, such as Python.', 'কিছু মেলেনি। প্রজেক্টের নাম বা কোনো দক্ষতা লিখে দেখুন, যেমন Python।'))}</p>
</dialog>
<div id="toast" role="status"></div>
<script type="application/json" id="find-data">{json.dumps(items, ensure_ascii=False).replace('</', '<\\/')}</script>
{js}</body>
</html>
'''


def cloth(w, tag=''):
    return f'<canvas data-motif="{w[2]}" data-ground="{w[3][0]}" data-thread="{w[3][1]}"{tag} aria-hidden="true"></canvas>'


def filters(target, items):
    b = ''.join(f'<button type="button" data-filter="{f}" aria-pressed="{"true" if n == 0 else "false"}">{t(k)}</button>' for n, (f, k) in enumerate(items))
    return f'<div class="filters" role="group" data-filters="{target}" {attr("aria-label", "Filter", "বাছাই")}>{b}</div>'


def live(w):
    """A project people can open: its real screen laid on its own cloth, the highlights and the way in."""
    i, dye, title, short, points, tags, url, code, both, alt = w
    pic = lambda f, cls='': f'<img{cls} src="{asset(f"/assets/work/{f}.webp")}" width="1200" height="750" alt="{esc(title[0])}: {esc(alt)}" loading="lazy">'
    shots = pic(i + '-en', ' class="en"') + pic(i + '-bn', ' class="bn"') if both else pic(i)
    main = (url, 'open_live' if code else 'open_site', url[8:]) if url else (code, 'open_repo', code[8:])
    second = f'<a class="btn line" href="{code}" target="_blank" rel="noopener">{t("see_code")}<span class="sr"> {two(title)}</span></a>' if url and code else ''
    return f'''<li class="live{" lead" if w is LIVE[0] else ""}" id="{i}"><a class="mat" href="{main[0]}" target="_blank" rel="noopener" tabindex="-1"><canvas aria-hidden="true" data-motif="buti" data-ground="{dye[0]}" data-thread="{dye[1]}"></canvas>{shots}</a>
<h3>{two(title)}</h3><p class="short">{two(short)}</p>
<ul class="points">{"".join(f"<li>{two(x)}</li>" for x in points)}</ul>
<p class="meta">{esc(tags)}</p>
<div class="row"><a class="btn" href="{main[0]}" target="_blank" rel="noopener">{t(main[1])}<span class="sr"> {two(title)}</span></a>{second}</div></li>
'''


def home():
    hero, sm = asset('/assets/photos/hero.webp'), asset('/assets/photos/hero-sm.webp')
    P = lambda n: asset(f'/assets/photos/{n}.webp')
    work = ''.join(f'''<li class="cloth" data-cat="{w[1]}">{cloth(w)}<h3><button type="button" data-project="{w[0]}" aria-haspopup="dialog">{two(w[4])}</button></h3><p>{two(w[5])}</p></li>
''' for w in WORK)
    dialogs = ''.join(f'''<dialog class="project" id="p-{w[0]}" aria-labelledby="t-{w[0]}">
<button class="tool close" type="button" data-close>{two(('Close', 'বন্ধ'))}</button>
{cloth(w, ' data-pitch="6"')}
<div class="d-body"><h2 id="t-{w[0]}">{two(w[4])}</h2><p>{two(w[5])}</p><p>{two(w[6])}</p><p class="meta">{esc(w[7])}</p>{f'<div class="row"><a class="btn" href="{w[8]}" rel="noopener">{two(("See the code", "কোড দেখুন"))}</a></div>' if w[8] else ''}</div>
</dialog>
''' for w in WORK)
    certs = ''
    for n, c in enumerate(CERTS):
        s, f, cat, title, org, date, about, big = c
        d = f'data-viewer="cert" data-link="/certificates/{s}" data-title="{esc(title)}" data-org="{esc(org)}" data-date="{esc(date)}" data-about="{esc(about)}" data-alt="{esc(title)} certificate"'
        if f:
            th = f'/images/eca/view/{s}{"" if big else "-sm"}.webp'
            w, h = size(th)
            d += f' data-view="{asset(f"/images/eca/view/{s}.webp")}" data-file="/images/eca/{esc(f)}"'
            pic = f'<img src="{asset(th)}" width="{w}" height="{h}" alt="" loading="lazy">'
        else:
            pic = '<canvas data-motif="buti" data-ground="indigo" data-thread="turmeric" aria-hidden="true"></canvas>'
        cls = ' class="big"' if big else (' class="extra"' if n >= 12 else '')
        certs += f'''<li id="cert-{s}"{cls} data-cat="{cat}"><div class="pic">{pic}</div><h3><button type="button" {d} aria-haspopup="dialog">{esc(title)}</button></h3><p>{esc(org)}{", " + esc(date) if date else ""}</p></li>
'''
    photos = ''.join(f'<button type="button" style="--r:{w / h:.3f}" data-viewer="photo" data-view="{P(n)}" data-title="{esc(en)}" data-title-bn="{esc(bn)}" aria-haspopup="dialog"><img src="{P(n)}" width="{w}" height="{h}" alt="Emon, {esc(en)}" loading="lazy"></button>' for n, w, h, en, bn in PHOTOS)
    person = {'@context': 'https://schema.org', '@type': 'Person', 'name': 'Emon Sarker', 'alternateName': ['Md. Emon Sarker', 'ইমন সরকার'], 'url': SITE,
              'image': SITE + hero, 'email': 'mailto:' + EMAIL, 'jobTitle': 'Computer Science and Engineering student',
              'affiliation': {'@type': 'CollegeOrUniversity', 'name': 'Southeast University'}, 'homeLocation': {'@type': 'Place', 'name': 'Belkuchi, Sirajganj, Bangladesh'},
              'knowsAbout': ['Java', 'Python', 'Machine learning', 'Web development', 'Robotics'], 'sameAs': [GITHUB, LINKEDIN, LEETCODE, FACEBOOK, INSTAGRAM]}
    body = f'''<section class="hero">
<div class="hero-text">
<h1><span class="line">{t('h1a')} </span><span class="line">{t('h1b')}</span></h1>
<p>{t('lead')}</p>
<div class="row"><a class="btn" href="#work">{t('see_work')}</a><a class="btn line" href="{asset('/assets/Emon-Sarker-CV.pdf')}" download="Emon-Sarker-CV.pdf">{t('get_cv')}</a></div>
</div>
<figure class="hero-photo"><img src="{hero}" srcset="{sm} 560w, {hero} 1000w" sizes="(max-width: 860px) 92vw, 34vw" width="1000" height="1333" alt="Emon Sarker smiling in front of an old brick wall, wearing a Southeast University lanyard" fetchpriority="high"></figure>
</section>
<section class="loom" {attr('aria-label', 'Loom', 'তাঁত')}>
<canvas id="loom" data-text="EMON ইমন" role="img" {attr('aria-label', 'Indigo cloth with the name Emon woven in, in English and Bangla', 'নীল কাপড়ে ইংরেজি ও বাংলায় বোনা ইমন নাম')}></canvas>
<div class="loom-bar">
<form id="loom-form"><label for="loom-name">{t('weave_label')}<input id="loom-name" maxlength="16" autocomplete="off" spellcheck="false"></label><button class="btn" type="submit">{t('weave_btn')}</button><button class="btn line" type="button" id="loom-save" hidden>{t('weave_save')}</button></form>
<p>{t('weave_note')}</p>
</div>
</section>
<section id="work"><div class="intro"><h2>{t('work_h')}</h2><p>{t('work_p')}</p></div>
<ul class="lives">
{''.join(live(w) for w in LIVE)}</ul>
<div class="intro more"><h3>{t('more_h')}</h3><p>{t('more_p')}</p></div>
{filters('work-grid', [('all', 'f_all'), ('software', 'f_software'), ('hardware', 'f_hardware'), ('community', 'f_community'), ('business', 'f_business')])}
<ul class="cloths" id="work-grid">
{work}</ul></section>
<section class="river" id="about">
<picture><source media="(max-width: 860px)" srcset="{P('river-sm')}" width="900" height="1105"><img src="{P('river')}" width="2200" height="1200" alt="Wooden boats moored on a wide river at dusk, with power lines crossing the water" loading="lazy"></picture>
<h2>{t('about_h')}</h2>
<p class="cap">{t('river_cap')}</p>
<div class="story" style="padding-inline:var(--pad)">
<figure><img src="{P('pond-sm')}" width="700" height="1000" alt="Emon sitting on a low wall beside a pond, looking across the water" loading="lazy"><figcaption>{t('pond_cap')}</figcaption></figure>
<div><p>{t('about_1')}</p><blockquote>{t('about_q')}<cite>{t('about_qb')}</cite></blockquote><p>{t('about_2')}</p><p>{t('about_3')}</p></div>
</div></section>
<section class="kit"><div><h2>{t('tools_h')}</h2><dl>{''.join(f'<div><dt>{two(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in TOOLS)}</dl></div>
<figure><img src="{P('chip')}" width="1000" height="826" alt="A computer processor resting on an open palm" loading="lazy"><figcaption>{t('chip_cap')}</figcaption></figure></section>
<section id="journey" class="split"><h2>{t('journey_h')}</h2>
<ol class="steps">{''.join(f'<li><p class="when">{two(w)}</p><div><h3>{two(r)}</h3><p class="org">{two(o)}</p><p>{two(d)}</p></div></li>' for w, r, o, d in JOURNEY)}</ol></section>
<section class="split"><h2>{t('rec_h')}</h2>
<ul class="plain">{''.join(f'<li><h3>{two(a)}</h3><p>{two(b)}</p></li>' for a, b in RECOGNITION)}</ul></section>
<section id="certificates"><div class="intro"><h2>{t('cert_h')}</h2><p>{t('cert_p')}</p></div>
{filters('cert-grid', [('all', 'k_all'), ('tech', 'k_tech'), ('leadership', 'k_leadership'), ('design', 'k_design'), ('volunteer', 'k_volunteer'), ('language', 'k_language')])}
<ul class="certs" id="cert-grid">
{certs}</ul>
<button class="btn line after" type="button" data-more="cert-grid">{t('more_cert')}</button></section>
<section><div class="intro"><h2>{t('quotes_h')}</h2><p>{t('quotes_p')}</p></div>
<ul class="quotes">{''.join(f'<li><q lang="en">{esc(q)}</q><p>{esc(n)}, {esc(r)}</p></li>' for q, n, r in QUOTES)}</ul></section>
<section id="code"><div class="intro"><h2>{t('code_h')}</h2><p>{t('code_p')}</p></div>
<ul class="repos" id="repos">{''.join(f'<li data-repo="{n}"><a href="https://github.com/{n}">{n.split("/")[1]}</a><p>{two((d, b))}</p><p class="meta"></p></li>' for n, d, b in REPOS)}</ul>
<a class="btn line" href="{GITHUB}" rel="me noopener">{t('code_all')}</a></section>
<section class="photos" {attr('aria-label', *T['skip_photos'])}>{photos}</section>
<section id="writing" class="split"><h2>{t('write_h')}</h2>
<ul class="posts">{''.join(f"""<li><a href="/writing/{a['slug']}"><p class="meta">{two((a['date'], a['date_bn']))}</p><div><h3>{two(a['title'])}</h3><p>{two(a['sub'])}</p></div></a></li>""" for a in ARTICLES)}</ul></section>
<section id="contact" class="contact"><div class="intro"><h2>{t('contact_h')}</h2><p>{t('contact_p')}</p></div>
<div class="two">
<form id="contact-form" novalidate><label for="c-name">{t('form_name')}<input id="c-name" name="name" autocomplete="name"></label><label for="c-msg">{t('form_msg')}<textarea id="c-msg" name="message" required></textarea></label>
<div class="row"><button class="btn" type="submit">{t('form_send')}</button><button class="btn line" type="button" data-do="copy">{t('form_copy')}</button></div><p class="meta">{t('form_hint')}</p></form>
<dl><div><dt>{t('c_email')}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div><div><dt>{t('c_phone')}</dt><dd><a href="tel:{PHONE.replace(' ', '')}">{PHONE}</a></dd></div><div><dt>{t('c_place')}</dt><dd>{t('place')}</dd></div><div><dt>{t('c_time')}</dt><dd id="clock"></dd></div></dl>
</div></section>
{dialogs}<dialog id="viewer" aria-labelledby="v-title"><button class="tool close" type="button" data-close>{two(('Close', 'বন্ধ'))}</button>
<div class="d-body"><div class="v-nav"><button class="tool" type="button" data-step="-1">{two(('Previous', 'আগেরটা'))}</button><button class="tool" type="button" data-step="1">{two(('Next', 'পরেরটা'))}</button><span class="meta v-count"></span></div>
<div class="v-pic"><img src="/assets/icon.svg" alt="" hidden><canvas data-motif="buti" data-ground="indigo" data-thread="turmeric" data-pitch="6" aria-hidden="true"></canvas></div>
<h2 id="v-title"></h2><p class="v-org"></p><p class="v-about"></p><p class="meta v-date"></p><div class="row"><a class="btn line v-file" href="/" target="_blank" rel="noopener">{two(('Open the original', 'মূল ফাইল খুলুন'))}</a><button class="btn v-link" type="button" data-share>{two(('Copy link', 'লিংক কপি করুন'))}</button></div></div></dialog>'''
    return page('/', 'Emon Sarker, software and AI student from Belkuchi', T['lead'][0], body, True, person)


def article(a, w):
    body = f'''<article class="article"><h1>{two(a['title'])}</h1><p class="stand">{two(a['sub'])}</p><p class="meta">Emon Sarker, {a['date']}</p>
<canvas class="cloth-strip" data-motif="{w[0]}" data-ground="{w[1]}" data-thread="{w[2]}" aria-hidden="true"></canvas>
<div class="body" lang="en">{a['body']}</div>
<nav><a href="/#writing">{two(('All writing', 'সব লেখা'))}</a></nav></article>'''
    data = {'@context': 'https://schema.org', '@type': 'Article', 'headline': a['title'][0], 'datePublished': a['iso'], 'author': {'@type': 'Person', 'name': 'Emon Sarker', 'url': SITE}}
    return page(f"/writing/{a['slug']}", a['title'][0] + ', by Emon Sarker', a['sub'][0], body, data=data)


def certificate(c):
    s, f, cat, title, org, date, about, big = c
    if f:
        v = f'/images/eca/view/{s}.webp'
        w, h = size(v)
        pic = f'<img src="{asset(v)}" width="{w}" height="{h}" alt="{esc(title)} certificate, {esc(org)}">'
        orig = f'<a class="btn line" href="/images/eca/{esc(f)}" target="_blank" rel="noopener">{two(("Open the original", "মূল ফাইল খুলুন"))}</a>'
    else:
        pic, orig = '<canvas data-motif="buti" data-ground="indigo" data-thread="turmeric" data-pitch="6" aria-hidden="true"></canvas>', ''
    body = f'''<article class="article cert-page"><h1>{esc(title)}</h1><p class="stand">{esc(org)}{", " + esc(date) if date else ""}</p>
<div class="v-pic">{pic}</div><div class="body"><p>{esc(about)}</p></div>
<div class="row"><button class="btn" type="button" data-share>{two(("Copy link", "লিংক কপি করুন"))}</button>{orig}</div>
<nav><a href="/#certificates">{two(("All certificates", "সব সার্টিফিকেট"))}</a></nav></article>'''
    share = f'/assets/share/{s}.jpg'
    if f and not os.path.exists(ROOT + share):
        os.makedirs(ROOT + '/assets/share', exist_ok=True)
        subprocess.run(['convert', ROOT + v, '-resize', '1140x586', '-background', '#23307a', '-gravity', 'center', '-extent', '1200x630', '-quality', '84', ROOT + share], check=True)
    return page(f'/certificates/{s}', f'{title}, certificate of Emon Sarker', about, body, share=share if f else '/assets/share.jpg', share_alt=f'{title} certificate' if f else 'Emon Sarker, with his name woven into indigo cloth')


def cv():
    en = lambda p: esc(p[0])
    job = lambda w, r, o, d: f'<li><b>{en(r)}</b><i>{en(w)}</i><span>{en(o)}. {en(d)}</span></li>'
    ed, ex = [JOURNEY[0], JOURNEY[5], JOURNEY[6]], [JOURNEY[3], JOURNEY[1], JOURNEY[2]]
    ai = next(w for w in LIVE if w[0] == 'ai-projects')
    pick = [(ai[0], '', '', (), ai[2], ('Seven small AI systems that run on an ordinary laptop, with no API keys.', ''), ('', ''), 'Python, TensorFlow, scikit-learn, FastAPI, Hugging Face')]
    pick += [w for w in WORK if w[0] in ('car-rental', 'digital-market', 'smart-farm', 'blood-club', 'robot')]
    cs = [c for c in CERTS if c[0] in ('3zero', 'unicorn', 'changemakers', 'cyber', 'career', 'figma')]
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Emon Sarker, CV</title><meta name="robots" content="noindex"><style>
@font-face{{font-family:Anek;src:url(/assets/anek-latin.woff2);font-weight:350 800;font-stretch:75% 125%}}
@page{{size:A4;margin:13mm 15mm}}*{{box-sizing:border-box;margin:0;padding:0}}body{{font:420 10.6pt/1.36 Anek,sans-serif;color:#171c45;max-width:180mm;margin:auto}}
h1{{font-size:31pt;font-weight:760;font-stretch:84%;line-height:1}}h2{{font-size:14pt;font-weight:720;font-stretch:90%;color:#a81434;margin:11pt 0 4pt;padding-top:5pt;border-top:1.2pt solid #23307a}}
.c{{margin-top:4pt}}a{{color:#23307a;text-decoration:none}}li{{list-style:none;display:grid;grid-template-columns:1fr auto;column-gap:10pt;margin-bottom:4.5pt;break-inside:avoid}}li b{{font-weight:680}}li i{{font-style:normal;color:#4c5273}}li span{{grid-column:1/-1}}.t{{margin-bottom:3pt}}</style></head><body>
<h1>Emon Sarker</h1><p class="c">Belkuchi, Sirajganj, Bangladesh<br><a href="mailto:{EMAIL}">{EMAIL}</a>, {PHONE}<br><a href="{SITE}">{SITE[8:]}</a>, <a href="{GITHUB}">{GITHUB[8:]}</a>, <a href="{LINKEDIN}">{LINKEDIN[12:-1]}</a></p>
<h2>Profile</h2><p>Computer Science and Engineering student who builds AI tools, web apps and small machines for everyday problems. Founder of a national student coding league, with experience leading volunteers and running payroll and supply paperwork at a textile mill.</p>
<h2>Skills</h2>{''.join(f'<p class="t"><b>{en(k)}:</b> {esc(v)}</p>' for k, v in TOOLS)}
<h2>Education</h2><ul>{''.join(job(*j) for j in ed)}</ul>
<h2>Projects</h2><ul>{''.join(f'<li><b>{en(w[4])}</b><i>{esc(w[7])}</i><span>{en(w[5])} {en(w[6]) if w[0] in ("digital-market", "smart-farm") else ""}</span></li>' for w in pick)}</ul>
<h2 style="break-before:page;border:0">Experience</h2><ul>{''.join(job(*j) for j in ex)}</ul>
<h2>Recognition</h2><ul>{''.join(f'<li><b>{en(a)}</b><span>{en(b)}</span></li>' for a, b in RECOGNITION)}</ul>
<h2>Selected training</h2><ul>{''.join(f'<li><b>{esc(c[3])}</b><i>{esc(c[5])}</i><span>{esc(c[4])}</span></li>' for c in cs)}</ul>
</body></html>'''


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)


def build():
    write('index.html', home())
    for a, w in zip(ARTICLES, [('drop', 'indigo', 'cotton'), ('code', 'alta', 'turmeric')]):
        write(f"writing/{a['slug']}.html", article(a, w))
    for c in CERTS:
        write(f'certificates/{c[0]}.html', certificate(c))
    write('404.html', page('/404', 'Page not found, Emon Sarker', 'This page does not exist.', f'''<div class="article"><h1>{two(('This page isn’t here', 'এই পাতাটা নেই'))}</h1><p class="stand">{two(('The link may be old. My work, writing and contact details are all on the first page.', 'লিংকটা পুরোনো হতে পারে। আমার কাজ, লেখা আর যোগাযোগ সব প্রথম পাতায় আছে।'))}</p>
<canvas class="cloth-strip" data-motif="shuttle" data-ground="indigo" data-thread="alta" aria-hidden="true"></canvas><a class="btn" href="/">{two(('Go to the first page', 'প্রথম পাতায় যান'))}</a></div>''', index=False))
    write('tools/cv.html', cv())
    urls = ''.join(f'<url><loc>{SITE}{p}</loc></url>' for p in ['/'] + [f"/writing/{a['slug']}" for a in ARTICLES] + [f'/certificates/{c[0]}' for c in CERTS])
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    write('manifest.json', json.dumps({'name': 'Emon Sarker', 'short_name': 'Emon', 'start_url': '/', 'display': 'standalone', 'background_color': '#edf0f1', 'theme_color': '#23307a',
          'icons': [{'src': f'/assets/icon-{n}.png', 'sizes': f'{n}x{n}', 'type': 'image/png', 'purpose': 'any'} for n in (192, 512)]}, indent=2))


if __name__ == '__main__':
    build()
