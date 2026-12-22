import re
import pathlib, json, datetime
OUT = pathlib.Path(__file__).resolve().parent; ACC = '#E3A33B'
D = 'https://vranen.com'
TODAY = '2026-12-21'
YM_ID = '115069558'   # номер счётчика Яндекс.Метрики
GA_ID = ''   # G-XXXXXXX из Google Analytics 4
YA_VERIFY = '173094715894f8be'
GOOGLE_VERIFY = 'FE5a50-UygDUAdrkwAAmwgKLIOm9hfA_8cqHvdC63mw'

# ---- Релизные ссылки (заполнить в день релиза — «скоро» на сайте сменится само)
BOOSTY_URL = 'https://boosty.to/vranen'
BOOSTY_ON = True
KASPI_URL = ''       # ссылка Kaspi Pay / QR (не номер телефона)
SBP_URL = ''         # ссылка/QR СБП банка для России (не номер телефона); пусто — кнопка скрыта
KASPI_QR = ''        # путь к картинке QR Kaspi, напр. /img/kaspi-qr.png (на компьютере показывается для сканирования)
SBP_QR = ''          # путь к картинке QR СБП, напр. /img/sbp-qr.png
DIRECT_DONATE = True  # прямые переводы на карту (Сергей 15.12: Boosty + карты)
KASPI_CARD = '4400 4303 6288 5573'      # номер карты Kaspi — пусто: блок скрыт
RUB_CARD = ''        # номер рублёвой карты (Россия) — пусто: блок скрыт
TBANK_URL = 'https://t.tb.ru/pm_short/3ZhUjZSXIDv'  # публичная ссылка Т-Банка (прежняя rm/… требовала входа)
TBANK_QR = '/img/tbank-qr.png'
SBP_PHONE = '+7 930 671-96-00'  # телефон для СБП, банк получателя — Райффайзенбанк; пусто — строка скрыта
DW_SUBS_VER = '1.0.0'   # версия русификатора
DW_VOICE_VER = '1.1.0'  # версия озвучки
DW_GAME_VER = '1.2'     # версия игры, на которой проверено
DW_GAME_BUILD = '271441'  # сборка Steam
DW = dict(date='15 декабря 2026', installer='', video='uRBn905etH0')  # video — id ролика YouTube
# Два варианта скачивания (Сергей 15.12): только русификатор и полный комплект. Пустые ссылки — кнопка «скоро».
DW_PACKS = [
    dict(key='subs', title=f'Русификатор {DW_SUBS_VER}', file='DW_RusText_1.0.0.zip', note='Только перевод всего текста, английская озвучка остаётся.', github='https://github.com/chumak-sergey94/vranen-site/releases/download/dawnwalker-1.0/DW_RusText_1.0.0.zip', nexus='https://www.nexusmods.com/thebloodofdawnwalker/mods/860?tab=files', yandex='', sha256='67039001369afa19718ecb001471785f34938cd15a414c5dc3232aa55227aa9f', size='8 МБ'),
    dict(key='full', title=f'Русификатор {DW_SUBS_VER} + озвучка {DW_VOICE_VER}', file='DW_RusText_1.0.0_RusVoice_1.1.0.zip', note='Полный комплект: перевод и русский дубляж всей игры.', github='https://github.com/chumak-sergey94/vranen-site/releases/download/dawnwalker-1.1.0/DW_RusText_1.0.0_RusVoice_1.1.0.zip', nexus='https://www.nexusmods.com/thebloodofdawnwalker/mods/860?tab=files', yandex='', sha256='e775663b72fcab6e6078f4acfbe5c4b2616bbd585efb0bcd0c0488e9a83a6559', size='1,1 ГБ', playground='https://www.playground.ru/blood_of_dawnwalker/file/the_blood_of_dawnwalker_rusifikator_i_russkaya_ozvuchka-1900482', playground_ver='версия 1.0'),  # когда на PlayGround появится 1.1.0 — убрать playground_ver и поправить OFFICIAL в dw_blocks
]
# ---- Mortal Shell II (выпуск 21.12.2026)
MS2_VER = '1.0'
MS2_GAME_BUILD = '27498299'  # сборка Steam, обновление 18.12.2026
MS2 = dict(date='21 декабря 2026', video='nouxtyE4U_A', nexus='https://www.nexusmods.com/mortalshell2/mods/648', playground='https://www.playground.ru/mortal_shell_2/file/mortal_shell_2_polnyj_russkij_dublyazh_i_rusifikator-1902094')  # video — id ролика YouTube, nexus — страница мода
MS2_GH = 'https://github.com/chumak-sergey94/vranen-site/releases/download/mortalshell2-1.0/'
MS2_PACKS = [
    dict(key='subs', title=f'Русификатор {MS2_VER}', file='MS2_Rus_Text_1.0.zip', note='Только наш перевод текста, английская озвучка остаётся.', github=MS2_GH+'MS2_Rus_Text_1.0.zip', nexus='', yandex='', sha256='027826c3b4bbeedaaaa495d2643a100961f185f694943fde88280d3e95690d94', size='0,5 МБ'),
    dict(key='full', title=f'Русификатор {MS2_VER} + озвучка {MS2_VER}', file='MS2_Rus_Voice_1.0.zip', note='Полный комплект: наш перевод и русская озвучка всей игры.', github=MS2_GH+'MS2_Rus_Voice_1.0.zip', nexus='', yandex='', sha256='1b32a4e3290f41fb3202926ce5273ef233138b3106e2806ed563e4b8d627baef', size='142 МБ'),
]
FORM_URL = 'https://forms.yandex.ru/u/6b1fa9ab902902f5fb760377'   # ссылка на Яндекс Форму «Какую игру озвучить»

CSS = '''*{box-sizing:border-box}body{margin:0;background:#111214;color:#EDE8E1;font:16px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:#EDE8E1}a:hover{color:#E3A33B}
.w{max-width:1120px;margin:0 auto;padding:0 24px}
.u{font-family:Unbounded,Inter,sans-serif;font-weight:700}
header{border-bottom:1px solid #2A2C30}
.hd{display:flex;flex-wrap:wrap;gap:12px 32px;align-items:center;justify-content:space-between;padding-top:16px;padding-bottom:16px}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;font-size:20px;letter-spacing:.06em}
nav{display:flex;flex-wrap:wrap;gap:4px 22px;font-size:15px}nav a{text-decoration:none;padding:10px 0}nav a.on{color:#E3A33B}nav a.soc{color:#EDE8E1}nav a.soc:hover{color:#E3A33B}
.kick{margin:0 0 14px;color:#E3A33B;font-size:14px;font-weight:600;letter-spacing:.12em;text-transform:uppercase}
.mut{color:#8C877F}.sub{color:#B8B2A9}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 22px;border-radius:10px;background:#E3A33B;color:#111214;font-weight:600;text-decoration:none;border:0;font:inherit;font-weight:600}
.btn:hover{color:#111214;filter:brightness(1.08)}
.btn.ghost{background:transparent;border:1px solid #3A3C40;color:#EDE8E1}
.btn[aria-disabled=true]{background:#2A2C30;color:#8C877F;cursor:default;filter:none}
.chip{display:inline-block;border:1px solid #3A3C40;border-radius:999px;padding:4px 14px;font-size:14px}
.card{background:#17181B;border:1px solid #2A2C30;border-radius:16px;overflow:hidden}
.cover{display:flex;flex-direction:column;justify-content:flex-end;gap:6px;padding:20px;background:#1C1E22;border-bottom:1px solid #2A2C30}
.cover b{font-family:Unbounded,Inter,sans-serif;font-size:22px;line-height:1.2}
.grid{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr))}
.bar{height:10px;border-radius:999px;background:#2A2C30;overflow:hidden}.bar i{display:block;height:100%;background:#E3A33B}
h2{font-family:Unbounded,Inter,sans-serif;font-weight:700;font-size:30px;margin:0}
h3{font-family:Unbounded,Inter,sans-serif;font-weight:500;font-size:21px;margin:0 0 14px}
article.n{border-top:1px solid #2A2C30;padding:22px 0;display:flex;flex-wrap:wrap;gap:8px 24px}
article.n .d{flex:0 0 160px;color:#8C877F;font-size:14px}article.n .d b{display:block;color:#E3A33B}
article.n .x{flex:999 1 400px;min-width:0}article.n h3{font-family:Inter,sans-serif;font-weight:600;font-size:19px;margin:0}
.t{width:100%;border-collapse:separate;border-spacing:0;border:1px solid #2A2C30;border-radius:12px;overflow:hidden}
.t th,.t td{padding:13px 18px;border-bottom:1px solid #2A2C30;text-align:left;font-size:15px;font-weight:400}
.t td:last-child{text-align:right}.t tfoot th,.t tfoot td{border-bottom:0;font-weight:600}.t thead th{color:#8C877F}
.steps{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:14px}
.steps li{display:flex;gap:14px}.steps span.k{flex:none;width:32px;height:32px;border-radius:50%;border:1px solid #E3A33B;color:#E3A33B;display:flex;align-items:center;justify-content:center;font-weight:600}
code{color:#EDE8E1;background:#1E2024;padding:1px 6px;border-radius:4px}
details{border-top:1px solid #2A2C30;padding:16px 0}summary{cursor:pointer;font-weight:600}
footer{border-top:1px solid #2A2C30;margin-top:24px}
.ft{display:flex;flex-wrap:wrap;gap:12px 32px;justify-content:space-between;padding-top:28px;padding-bottom:28px;color:#8C877F;font-size:14px}
.qrs{flex-basis:100%;display:flex;flex-wrap:wrap;gap:16px;margin-top:8px}.qr{margin:0;padding:16px;background:#1B1C1F;border:1px solid #2A2C30;border-radius:14px;text-align:center;font-size:14px;line-height:1.4}.qr img{display:block;width:180px;height:180px;background:#fff;border-radius:8px;padding:8px;margin:0 auto 10px}.pcards{flex-basis:100%;display:flex;flex-wrap:wrap;gap:12px;margin-top:8px}.pcard{flex:1 1 240px;display:flex;flex-direction:column;gap:8px;padding:16px;background:#1B1C1F;border:1px solid #2A2C30;border-radius:14px}.pcard .num{font-size:18px;white-space:nowrap;letter-spacing:.04em;font-variant-numeric:tabular-nums}.pcard .cp{cursor:pointer;font:inherit}.pk{display:flex;flex-direction:column;gap:10px;padding:16px 0;border-top:1px solid #2A2C30}.pk:first-of-type{border-top:0;padding-top:4px}.dd{position:relative}.dd summary{list-style:none;cursor:pointer;width:100%}.dd summary::-webkit-details-marker{display:none}.ddm{position:absolute;left:0;right:0;top:calc(100% + 6px);z-index:5;background:#1B1C1F;border:1px solid #2A2C30;border-radius:12px;padding:6px;display:flex;flex-direction:column;box-shadow:0 12px 30px rgba(0,0,0,.45)}.ddm a{padding:12px 14px;border-radius:8px;text-decoration:none;color:#EDE8E1}.ddm a:hover{background:#26282C;color:#E3A33B}@media(max-width:640px){.qr.hl{display:none}.w{padding-left:16px;padding-right:16px}h1.u{font-size:28px!important}.hero h1{font-size:34px!important}h2{font-size:24px}.pad{padding:20px!important;gap:28px!important}#download{padding:20px!important}.btn{width:100%}nav{gap:2px 16px;font-size:14px}article.n .d{flex-basis:100%}.t th,.t td{padding:11px 12px;font-size:14px}.logo{font-size:18px}}'''
LOGO = '<img src="/logo.svg" width="48" height="48" alt="" aria-hidden="true" style="display:block">'


def analytics():
    out=''
    if YM_ID:
        out+=f"""<script>(function(m,e,t,r,i,k,a){{m[i]=m[i]||function(){{(m[i].a=m[i].a||[]).push(arguments)}};m[i].l=1*new Date();k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)}})(window,document,"script","https://mc.yandex.ru/metrika/tag.js","ym");ym({YM_ID},"init",{{clickmap:true,trackLinks:true,accurateTrackBounce:true}});</script><noscript><div><img src="https://mc.yandex.ru/watch/{YM_ID}" style="position:absolute;left:-9999px" alt=""></div></noscript>\n"""
    if GA_ID:
        out+=f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA_ID}');</script>\n"""
    out+=f"""<script>window.vGoal=function(g){{try{{if(window.ym&&{YM_ID or 0})ym({YM_ID or 0},'reachGoal',g);if(window.gtag)gtag('event',g)}}catch(e){{}}}};document.addEventListener('click',function(e){{var t=e.target.closest&&e.target.closest('[data-goal]');if(t)vGoal(t.getAttribute('data-goal'))}});</script>\n"""
    return out

def page(path, title, desc, body, active='', ld=None, og_title=None):
    url = D + path
    verify = (f'<meta name="yandex-verification" content="{YA_VERIFY}" />\n' if YA_VERIFY else '') + (f'<meta name="google-site-verification" content="{GOOGLE_VERIFY}" />\n' if GOOGLE_VERIFY else '')
    navs = [('Игры','/#games'),('Новости','/news/'),('Поддержать','/support/'),('О проекте','/#about')]
    nav = ''.join(f'<a href="{h}"{" class=on" if n==active else ""}>{n}</a>' for n,h in navs)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>\n' for x in (ld or []))
    html = f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vranen">
<meta property="og:locale" content="ru_RU">
<meta property="og:title" content="{og_title or title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{D}/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#111214">
{verify}
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/icon-96.png" type="image/png" sizes="96x96"><link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Inter:wght@400;600&display=swap&subset=cyrillic" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{lds}{analytics()}</head>
<body>
<header><div class="w hd">
<a class="logo u" href="/">{LOGO}VRANEN</a>
<nav aria-label="Разделы">{nav}<a class="soc" href="https://t.me/vranen"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="currentColor" style="vertical-align:-3px;margin-right:6px"><path d="M21.4 3.6 2.9 10.8c-1.3.5-1.2 1.2-.2 1.5l4.7 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.4l2.3-2.2 4.8 3.5c.9.5 1.5.2 1.7-.8l3.1-14.7c.3-1.3-.5-1.9-1.5-1.5zM9.8 14.2l-.4 4 -1.4-4.6 10-6.3z"/></svg>Telegram</a><a class="soc" href="https://www.youtube.com/@vranen"><svg aria-hidden="true" width="18" height="16" viewBox="0 0 24 24" fill="currentColor" style="vertical-align:-3px;margin-right:6px"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15V9l5.8 3z"/></svg>YouTube</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="w ft"><span>Vranen · бесплатный нейросетевой дубляж игр на русский. Голоса синтетические, живых актёров нет.</span><span><a href="/#about">О проекте</a> · <a href="/check/">Проверить файл</a> · <a href="https://t.me/vranen">t.me/vranen</a> · <a href="https://www.youtube.com/@vranen">youtube.com/@vranen</a></span></div></footer>
</body>
</html>
'''
    f = OUT / (path.strip('/') + '/index.html' if path != '/' else 'index.html')
    # внешние ссылки — в новой вкладке (Сергей 15.12)
    html = re.sub(r'<a ((?:(?!target=)[^>])*?)href="(https?://(?!vranen\.com)[^"]+)"((?:(?!target=)[^>])*)>', r'<a \1href="\2"\3 target="_blank" rel="noopener">', html)
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(html)


def pack(pk):
    yp = pk.get('yandex_parts', 0)
    links = [(n,u) for n,u in (('GitHub',pk['github']),(f'Яндекс Диск ({yp} части)' if yp else 'Яндекс Диск',pk['yandex']),('Nexus Mods',pk['nexus']),('PlayGround' + (f' ({pk["playground_ver"]})' if pk.get('playground_ver') else ''),pk.get('playground',''))) if u]
    size = f' · {pk["size"]}' if pk['size'] else ''
    h = f'<div class="pk"><p style="margin:0;font-weight:600">{pk["title"]}{size}</p><p class="sub" style="margin:0;font-size:14px">{pk["note"]}</p>'
    if links:
        items = ''.join(f'<a href="{u}" data-goal="download_click">Скачать с {n.replace("Яндекс Диск","Яндекс Диска")}</a>' for n,u in links)
        h += f'<details class="dd"><summary class="btn">Скачать <span aria-hidden="true">▾</span></summary><div class="ddm">{items}</div></details>'
        if pk['yandex'] and pk.get('yandex_note'): h += f'<p class="mut" style="margin:0;font-size:13px">{pk["yandex_note"]}</p>'
        if pk['sha256'] and not (yp and not pk['github']): h += f'<p class="mut" style="margin:0;font-size:12px;word-break:break-all">SHA-256: <code>{pk["sha256"]}</code></p>'
    else:
        h += '<a class="btn" aria-disabled="true" data-goal="download_click">Скоро</a>'
    return h + '</div>'

def dw_blocks():
    when = DW['date'] or 'скоро'
    if DW['video']:
        video = f'<div style="aspect-ratio:16/9;border-radius:12px;overflow:hidden;border:1px solid #2A2C30"><iframe src="https://www.youtube-nocookie.com/embed/{DW["video"]}" title="Трейлер The Blood of Dawnwalker с русской озвучкой" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen style="width:100%;height:100%;border:0"></iframe></div>'
    else:
        video = '<div style="aspect-ratio:16/9;border-radius:12px;background:#0B0C0D;border:1px solid #2A2C30;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;padding:24px"><p style="margin:0;font-size:18px">Ролик со сравнением оригинала и русской озвучки скоро выйдет</p><a class="btn ghost" href="https://www.youtube.com/@vranen">YouTube-канал @vranen</a></div>'
    dl = ''.join(pack(pk) for pk in DW_PACKS)
    dl += "<script>document.addEventListener('click',function(e){document.querySelectorAll('details.dd[open]').forEach(function(d){if(!d.contains(e.target))d.removeAttribute('open')})})</script>"
    dl += '<p class="mut" style="margin:0;font-size:14px">Официально выкладываем: GitHub и Nexus Mods. На PlayGround лежит наша версия 1.0, обновление до 1.1.0 там ещё не вышло.</p>'
    dl += f'<p class="mut" style="margin:0;font-size:14px">Проверено на версии игры {DW_GAME_VER} (сборка {DW_GAME_BUILD}).</p>'
    if not any(pk['github'] or pk['nexus'] or pk['yandex'] for pk in DW_PACKS):
        dl += '<p class="sub" style="margin:0;font-size:14px">Будет на GitHub и Nexus Mods. Чтобы не пропустить — <a href="https://t.me/vranen">Telegram</a>.</p>'
    return when, video, dl

def donate_btns():
    soon = '<p class="sub" style="margin:0">Способы поддержки появятся вместе с релизом. Чтобы не пропустить — <a href="https://t.me/vranen">Telegram</a>.</p>'
    b = '' if not BOOSTY_ON else f'<a class="btn" href="{BOOSTY_URL}" data-goal="donate_boosty">Boosty</a>' if BOOSTY_URL else '<a class="btn" aria-disabled="true" data-goal="donate_boosty">Boosty — скоро</a>'
    if not DIRECT_DONATE:
        return b or soon
    def card(num, title, goal, note=''):
        if not num: return ''
        d = ''.join(ch for ch in num if ch.isdigit())
        pretty = ' '.join(d[k:k+4] for k in range(0, len(d), 4))
        return (f'<div class="pcard"><span class="mut" style="font-size:13px">{title}</span>'
                f'<b class="num">{pretty}</b>'
                + (f'<span class="mut" style="font-size:13px">{note}</span>' if note else '') +
                f'<button type="button" class="btn ghost cp" data-copy="{d}" data-goal="{goal}">Скопировать номер</button></div>')
    cards = card(KASPI_CARD, 'Карта Kaspi (Казахстан)', 'donate_kaspi', 'Перевод на карту Kaspi (для Казахстана; из других банков — по номеру карты)') + card(RUB_CARD, 'Рублёвая карта (Россия)', 'donate_sbp')
    if TBANK_URL or SBP_PHONE:
        ph = ''
        if SBP_PHONE:
            dp = ''.join(ch for ch in SBP_PHONE if ch.isdigit() or ch == '+')
            ph = (f'<span class="mut" style="font-size:13px;">СБП по номеру телефона — выберите Райффайзенбанк</span><b class="num">{SBP_PHONE}</b>'
                  f'<button type="button" class="btn ghost cp" data-copy="{dp}" data-goal="donate_sbp">Скопировать номер</button>')
        qr = '' if not TBANK_URL else f'<img src="{TBANK_QR}" alt="QR-код для перевода через Т-Банк" width="200" height="200" style="width:200px;height:200px;border-radius:10px;background:#fff;align-self:center">' if TBANK_QR else ''
        cards += (f'<div class="pcard"><span class="mut" style="font-size:13px">Россия</span>{qr}'
                  + (f'<span class="mut" style="font-size:13px">Перевод с карты любого российского банка</span><a class="btn" href="{TBANK_URL}" data-goal="donate_sbp">Перевести (Т-Банк)</a>' if TBANK_URL else '')
                  + f'{ph}</div>')
    if not cards:
        return b or soon
    parts = []
    if KASPI_CARD: parts.append('Казахстан — карта Kaspi')
    ru = [x for x in (['СБП'] if (TBANK_URL or SBP_PHONE) else []) + (['рублёвая карта'] if RUB_CARD else []) + (['Boosty'] if BOOSTY_ON else [])]
    if ru: parts.append('Россия — ' + ' или '.join(ru))
    if BOOSTY_ON: parts.append('Другие страны — Boosty')
    hint = ('<p class="sub" style="flex-basis:100%;margin:4px 0 0;font-size:14px">' + ' · '.join(parts) + '</p>') if len(parts) > 1 else ''
    js = ("<script>document.querySelectorAll('.cp').forEach(function(x){x.addEventListener('click',function(){"
          "var t=x.textContent;(navigator.clipboard?navigator.clipboard.writeText(x.getAttribute('data-copy')):Promise.reject()).then(function(){x.textContent='Скопировано'},function(){x.textContent=x.getAttribute('data-copy')});"
          "setTimeout(function(){x.textContent=t},2000)})})</script>")
    return b + hint + f'<div class="pcards">{cards}</div>' + js
DW_WHEN, DW_VIDEO, DW_DL = dw_blocks()

def news(tag, date, title, text, href):
    return f'<article class="n"><div class="d"><b>{tag}</b>{date}</div><div class="x"><h3><a href="{href}" style="text-decoration:none">{title}</a></h3><p class="sub" style="margin:6px 0 0">{text}</p></div></article>\n'
NEWS = [
 ('Релиз · Mortal Shell II','21 декабря 2026','Русский дубляж и русификатор Mortal Shell II 1.0','Свой перевод текста игры с английского и русский дубляж всех 2 846 реплик и вступительного ролика. У главных персонажей свои голоса. Русификатор можно скачать отдельно. Скачать можно на странице игры.','/mortalshell2/'),
 ('Обновление · Dawnwalker','21 декабря 2026',f'Русский дубляж The Blood of Dawnwalker {DW_VOICE_VER}','Медленные реплики подтянуты по темпу, около 1 300 криков переписаны заново, стоны, кашель и вздохи звучат оригинальными звуками игры. Озвучены 409 реплик, у которых в игре нет текста, убран лай в начале некоторых коротких реплик. Скачать можно на странице игры и на <a href="https://www.nexusmods.com/thebloodofdawnwalker/mods/860" target="_blank" rel="noopener">Nexus Mods</a>.','/dawnwalker/'),
 ('Релиз · Dawnwalker','19 декабря 2026','Озвучка The Blood of Dawnwalker 1.0','Почти все 35 тыс. реплик записаны заново, у Коэна новый голос. Реплики укладываются в тайминг оригинала и больше не наезжают друг на друга, шёпот звучит вполголоса, феи, уриаши и кобольды ближе к оригиналу, исправлены перепутанные голоса. Скачать можно на странице игры. Страница мода есть и на <a href="https://www.nexusmods.com/thebloodofdawnwalker/mods/860" target="_blank" rel="noopener">Nexus Mods</a>.','/dawnwalker/'),
 ('Обновление · Dawnwalker','18 декабря 2026','Озвучка The Blood of Dawnwalker 0.9.5','Около 23 тыс. реплик переозвучены заново: новые и почищенные голоса, исправлены перепутанные голоса, длинные фразы сокращены по смыслу и укладываются в своё время без сильного ускорения. Феи и Улей кобольдов звучат по-новому. Голос Коэна обновится в следующей версии. Скачать можно на странице игры.','/dawnwalker/'),
 ('Релиз · Dawnwalker',DW_WHEN,f'Русификатор The Blood of Dawnwalker {DW_SUBS_VER} и озвучка 0.9.0 (пилот)','Свой перевод всего текста игры и озвучка всей игры, 35 тыс. реплик, у каждого персонажа свой голос. Русификатор можно скачать отдельно. Многие голоса ещё переработаем в следующих обновлениях. Скачать можно на странице игры.','/dawnwalker/'),
 ('Сайт','14 декабря 2026','Запустили vranen.com','Здесь будут все наши озвучки, патчи, сборы на новые игры и ежемесячные отчёты о расходах.','/news/'),
]
def yt(vid, title):
    return f'<div style="aspect-ratio:16/9;background:#0B0C0D"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{title}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen style="width:100%;height:100%;border:0;display:block"></iframe></div>'

def fund(name, date, note, slug, risk='', goal=255, video=''):
    return f'''<div class="card" style="display:flex;flex-direction:column">
{yt(video, name + ' — русская озвучка') if video else ''}<div class="cover" style="min-height:150px"><span class="kick" style="margin:0">Сбор на озвучку</span><b>{name}</b></div>
<div style="padding:24px;display:flex;flex-direction:column;gap:12px;flex:1">
<p class="sub" style="margin:0">{note}</p>
<div data-fund="{slug}"><div style="display:flex;justify-content:space-between;gap:12px;font-size:15px"><span>Собрано <b data-f="sum">$0</b><small class="mut" data-f="sumx" style="display:block;font-size:12px"></small></span><span class="mut" style="text-align:right">цель <span data-f="goal">${goal}</span>*<small data-f="goalx" style="display:block;font-size:12px"></small></span></div><div class="bar" style="margin-top:8px"><i data-f="bar" style="width:0;transition:width .6s"></i></div><p class="mut" data-f="upd" style="margin:6px 0 0;font-size:12px"></p></div>
<p class="mut" style="margin:0;font-size:14px">Выход игры: {date}</p>
{risk}<a class="btn" href="/support/" data-goal="fund_click" style="margin-top:auto">Поддержать сбор</a>
</div></div>'''

FR = '<p class="mut" style="margin:0;font-size:13px;line-height:1.5">* Цель предварительная, уточним по файлам игры. Fable работает на новом закрытом движке, поэтому сроки зависят от того, как быстро разберём файлы игры. Если технически выпустить озвучку не получится, собранное пойдёт на другой наш релиз.</p>\n'
MR = '<p class="mut" style="margin:0;font-size:13px;line-height:1.5">* Цель предварительная, уточним по файлам игры. Сроки зависят от того, как быстро удастся разобрать файлы игры. Озвучка может выйти позже релиза.</p>\n'

LIVE_JS = """<script>
(function(){
 function fmt(n){return '$'+Math.floor(n).toLocaleString('ru-RU')}
 var R=null;function r3(n){if(n<=0)return 0;var p=Math.pow(10,Math.max(1,Math.floor(Math.log10(n))-2));return Math.round(n/p)*p}
 function cx(u){return R&&u>0?'≈ '+r3(u*R.rub).toLocaleString('ru-RU')+' ₽ · '+r3(u*R.kzt).toLocaleString('ru-RU')+' ₸':''}
 function ago(iso){var m=Math.round((Date.now()-new Date(iso))/60000);if(m<1)return 'только что';if(m<60)return m+' мин назад';var h=Math.round(m/60);if(h<24)return h+' ч назад';return new Date(iso).toLocaleDateString('ru-RU')}
 function load(){fetch('/funds.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json()}).then(function(d){
  R=d.rates||null;var b=d.boosty||{},tot={};
  document.querySelectorAll('[data-usd]').forEach(function(el){var x=el.querySelector('.cx');if(!x){x=document.createElement('small');x.className='cx mut';x.style.cssText='display:block;font-size:12px;white-space:nowrap';el.appendChild(x)}x.textContent=cx(+el.getAttribute('data-usd'))});
  Object.keys(d.games||{}).forEach(function(k){tot[k]=(b.total_usd||0)*((b.split||{})[k]||0)});
  (d.manual||[]).forEach(function(e){if(tot[e.game]!=null)tot[e.game]+=e.usd||0});
  document.querySelectorAll('[data-fund]').forEach(function(el){
   var k=el.getAttribute('data-fund'),g=(d.games||{})[k];if(!g)return;var v=tot[k]||0;
   el.querySelector('[data-f=sum]').textContent=fmt(v);el.querySelector('[data-f=goal]').textContent=fmt(g.goal);el.querySelector('[data-f=sumx]').textContent=cx(v);el.querySelector('[data-f=goalx]').textContent=cx(g.goal);
   el.querySelector('[data-f=bar]').style.width=Math.min(100,v/g.goal*100)+'%';
   if(d.updated)el.querySelector('[data-f=upd]').textContent='обновлено '+ago(d.updated);
  });
 }).catch(function(){})}
 load();setInterval(load,60000);
})();
</script>"""
# ---- Home
ld_home=[{"@context":"https://schema.org","@type":"WebSite","name":"Vranen","alternateName":"Vranen — русский дубляж и озвучка игр","url":D+"/","inLanguage":"ru"},
 {"@context":"https://schema.org","@type":"Organization","name":"Vranen","url":D+"/","logo":D+"/icon-512.png","sameAs":["https://t.me/vranen","https://www.youtube.com/@vranen"]}]
WISH = ('<section class="w" style="padding-bottom:56px">\n<div class="card" style="padding:32px;display:flex;flex-wrap:wrap;gap:20px 40px;align-items:center;justify-content:space-between">\n<div style="flex:999 1 420px;min-width:0"><h2 style="font-size:26px">Какую игру озвучить дальше?</h2>\n<p class="sub" style="margin:10px 0 0">Напишите игру, которой не хватает русской озвучки. Самые частые запросы попадут в следующие сборы. Имя и почта не нужны.</p></div>\n<a class="btn" href="{FORM_URL}" target="_blank" rel="noopener" data-goal="wish_game" style="flex:1 1 220px">Предложить игру</a>\n</div></section>\n').replace('{FORM_URL}', FORM_URL) if FORM_URL else ''
ABOUT = '<section id="about" class="w" style="padding-bottom:72px;scroll-margin-top:16px">\n<div class="card" style="padding:36px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:24px 48px;align-items:start">\n<div><p class="kick" style="margin:0 0 10px">О проекте</p><h2 style="font-size:28px">Бесплатный нейросетевой дубляж</h2></div>\n<div class="sub" style="display:flex;flex-direction:column;gap:12px">\n<p style="margin:0">Vranen — некоммерческий проект. Наша цель — делать бесплатный русский нейросетевой дубляж игр, который звучит как настоящий, и мы верим, что это достижимо.</p>\n<p style="margin:0">Каждую игру мы поддерживаем после выхода: выпускаем обновления по вашим отзывам, а каждая следующая игра звучит лучше предыдущей.</p>\n<p style="margin:0">Озвучки бесплатны и такими останутся. Донаты идут на аренду видеокарт и перевод, и от них зависит, сколько игр мы успеем озвучить. Хотите больше игр на русском — <a href="/support/">поддержите проект</a>. Нашли ошибку — напишите в <a href="https://t.me/vranen">Telegram</a>.</p>\n</div></div></section>\n'
home=f'''<section class="w hero" style="padding-top:72px;padding-bottom:48px">
<p class="kick">Нейросетевой дубляж игр на русский</p>
<h1 class="u" style="margin:0;font-size:52px;line-height:1.1;max-width:900px">Русский дубляж игр. Бесплатно.</h1>
<p class="sub" style="margin:20px 0 0;max-width:660px;font-size:19px">Полный русский дубляж там, где официального нет: перевод, субтитры и озвучка всех персонажей. Голоса синтетические, у каждого героя свой голос на всю игру.</p>
</section>
<section id="games" class="w" style="padding-bottom:72px;scroll-margin-top:16px">
<h2>Игры</h2>
<h3 style="font-family:Inter,sans-serif;font-weight:600;font-size:18px;color:#B8B2A9;margin:28px 0 18px">Готово</h3>
<div class="grid">
<a class="card" href="/mortalshell2/" style="text-decoration:none;display:flex;flex-direction:column">
<div class="cover" style="min-height:220px;background:linear-gradient(180deg,rgba(17,18,20,.05) 0%,rgba(17,18,20,.55) 55%,rgba(30,32,36,.97) 100%),url(/img/ms2-cover.jpg) 65% 20%/cover no-repeat #1E2024" role="img" aria-label="Mortal Shell II — арт игры"><span class="chip" style="align-self:flex-start;border-color:#E3A33B;color:#E3A33B;background:rgba(17,18,20,.6)">Русификатор {MS2_VER} · озвучка {MS2_VER}</span><b>Mortal Shell II</b></div>
<div style="padding:24px"><p class="sub" style="margin:0">Русский дубляж и русификатор: свой перевод с английского и дубляж всей игры, 2 846 реплик. Можно скачать только русификатор.</p><p style="margin:14px 0 0;font-weight:600">Подробнее и скачать →</p></div>
</a>
<a class="card" href="/dawnwalker/" style="text-decoration:none;display:flex;flex-direction:column">
<div class="cover" style="min-height:220px;background:linear-gradient(180deg,rgba(17,18,20,.05) 0%,rgba(17,18,20,.55) 55%,rgba(30,32,36,.97) 100%),url(/img/dawnwalker-cover.jpg) center 30%/cover no-repeat #1E2024" role="img" aria-label="The Blood of Dawnwalker — арт игры"><span class="chip" style="align-self:flex-start;border-color:#E3A33B;color:#E3A33B;background:rgba(17,18,20,.6)">Русификатор {DW_SUBS_VER} · озвучка {DW_VOICE_VER}</span><b>The Blood of Dawnwalker</b></div>
<div style="padding:24px"><p class="sub" style="margin:0">Русский дубляж и русификатор: свой перевод всего текста и дубляж всей игры, 35 тыс. реплик. Можно скачать только русификатор.</p><p style="margin:14px 0 0;font-weight:600">Подробнее и скачать →</p></div>
</a></div>
<div style="display:flex;flex-wrap:wrap;gap:8px 24px;align-items:baseline;justify-content:space-between;margin:48px 0 18px">
<h3 style="font-family:Inter,sans-serif;font-weight:600;font-size:18px;color:#B8B2A9;margin:0">Сбор открыт</h3><a href="/support/#how" style="font-size:15px">Как работают сборы</a></div>
<div class="grid">
{fund('Fable','23 февраля 2027','Перевод с юмором и полная озвучка — хотим успеть к официальному релизу.','fable',FR,400,'o9ANsHRRGIk')}
{fund('Metro 2039','4 февраля 2027','Русский текст и озвучка на старте — официальных нет ни того, ни другого.','metro',MR,350,'bVTQ39OC08s')}
</div>
</section>
{ABOUT}{WISH}<section class="w" style="padding-bottom:56px">
<div style="display:flex;flex-wrap:wrap;gap:8px 24px;align-items:baseline;justify-content:space-between;margin-bottom:8px"><h2>Новости</h2><a href="/news/" style="font-size:15px">Все новости и патчи</a></div>
{''.join(news(*n) for n in NEWS)}
</section>'''
page('/','Vranen — бесплатный русский дубляж и русификаторы игр','Бесплатный русский дубляж (нейросетевой) и русификаторы игр. Полный дубляж: реплики уложены в тайминг оригинала, у каждого персонажа свой голос.',home+LIVE_JS,ld=ld_home)

# ---- Dawnwalker
ld_dw=[{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Русский дубляж и русификатор The Blood of Dawnwalker","alternateName":["Русский дубляж The Blood of Dawnwalker","Русификатор The Blood of Dawnwalker","Русская озвучка The Blood of Dawnwalker","The Blood of Dawnwalker Russian translation and voiceover"],"applicationCategory":"GameApplication","applicationSubCategory":"Мод: русская озвучка и русификатор","operatingSystem":"Windows","inLanguage":"ru","softwareVersion":DW_SUBS_VER,"url":D+"/dawnwalker/","author":{"@type":"Organization","name":"Vranen","url":D+"/"},"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Русификатор The Blood of Dawnwalker (перевод всего текста: диалоги, интерфейс, варианты ответов, субтитры роликов) и полный русский дубляж (нейросетевой): 35 тыс. реплик, уложенных в тайминг оригинала, у каждого персонажа свой голос."},
 {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Vranen","item":D+"/"},{"@type":"ListItem","position":2,"name":"The Blood of Dawnwalker","item":D+"/dawnwalker/"}]}]
dw=f'''<div class="w mut" style="padding-top:24px;font-size:14px"><a class="mut" href="/#games">Игры</a> / The Blood of Dawnwalker</div>
<section class="w" style="padding-top:28px;padding-bottom:72px">
<div class="card"><div class="pad" style="padding:40px;display:flex;flex-direction:column;gap:40px">
<div style="display:flex;flex-wrap:wrap;gap:16px 32px;align-items:flex-end;justify-content:space-between">
<div><h1 class="u" style="margin:0;font-size:36px;line-height:1.15">Русский дубляж и русификатор The Blood of Dawnwalker</h1>
<p class="sub" style="margin:12px 0 0;max-width:720px"><b>Полный дубляж: реплики уложены в тайминг оригинала, у героев свои голоса.</b> Бесплатно: свой перевод всего текста игры и русский дубляж (нейросетевой). Русификатор можно скачать отдельно, без озвучки. Русификатор {DW_SUBS_VER}, озвучка {DW_VOICE_VER}.</p>
<p class="sub" style="margin:8px 0 0;max-width:720px"><b style="color:#E3A33B">Вышел дубляж {DW_VOICE_VER}.</b> Медленные реплики подтянуты по темпу, крики записаны заново, озвучены 409 реплик, у которых в игре нет текста. Голоса синтетические, найденные ошибки исправим в обновлениях. Страница мода есть и на <a href="https://www.nexusmods.com/thebloodofdawnwalker/mods/860" target="_blank" rel="noopener">Nexus Mods</a>.</p></div>
<div style="display:flex;flex-wrap:wrap;gap:8px"><span class="chip">Русификатор {DW_SUBS_VER}</span><span class="chip">Озвучка {DW_VOICE_VER}</span><span class="chip">35 тыс. реплик</span><span class="chip">34 часа речи</span><span class="chip">Steam</span><span class="chip">Бесплатно</span></div>
</div>
<div><h2 style="font-size:22px;font-weight:500;margin:0 0 16px">Трейлер</h2>
{DW_VIDEO}</div>
<div class="grid" style="gap:32px">
<div><h3>Что переведено</h3><ul style="margin:0 0 28px;padding-left:20px;display:flex;flex-direction:column;gap:8px">
<li>Все диалоги и субтитры</li><li>Интерфейс и меню</li><li>Варианты ответов в диалогах</li><li>Субтитры роликов</li></ul>
<p class="mut" style="margin:-16px 0 28px;font-size:14px">Перевод полностью наш: официального русского в игре нет.</p>
<h3>Что озвучено</h3><ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px">
<li>Сюжет, побочные квесты и все диалоги</li><li>Массовка на улицах и в тавернах</li>
<li>У каждого персонажа свой голос, главные герои звучат одинаково всю игру</li></ul>
</div>
<div id="download" style="background:#1E2024;border-radius:12px;padding:28px;display:flex;flex-direction:column;gap:14px">
<h3 style="margin:0">Скачать русификатор и озвучку</h3>
{DW_DL}
<p class="mut" style="margin:0;font-size:14px">Скачали архив не у нас? <a href="/check/">Проверьте его подлинность</a>.</p>
</div></div>
<div class="grid" style="gap:32px">
<div><h3>Как установить</h3><ol class="steps">
<li><span class="k">1</span><span>Скачайте нужный архив — только русификатор или русификатор с озвучкой — и распакуйте его.</span></li>
<li><span class="k">2</span><span>Скопируйте содержимое в папку игры и согласитесь объединить папки. Паки окажутся в <code>Content\\Paks\\~mods</code>.</span></li>
<li><span class="k">3</span><span>Запустите игру — русский включится сам.</span></li></ol>
<p class="mut" style="margin:18px 0 0;font-size:14px">Папку игры в Steam можно открыть так: ПКМ по игре → «Управление» → «Просмотреть локальные файлы». Подробности — в файле ПРОЧТИ в архиве.</p>
<p class="mut" style="margin:8px 0 0;font-size:14px">Чтобы удалить русификатор или озвучку, удалите наши паки из <code>Content\\Paks\\~mods</code> — их список есть в файле ПРОЧТИ.</p></div>
<div><h3>Что нового</h3><div style="border-left:2px solid #E3A33B;padding-left:16px"><p style="margin:0;font-weight:600">Дубляж {DW_VOICE_VER} · 21 декабря 2026</p><p class="sub" style="margin:4px 0 0">Медленные реплики подтянуты по темпу, уже ускоренные не тронуты. Около 1 300 криков переписаны заново: напряжённый повышенный голос, настоящий крик только там, где боль, смерть или ужас. Стоны, кашель, смех и вздохи звучат оригинальными звуками игры. Озвучены 409 реплик, у которых в игре нет текста. Убран лай в начале некоторых коротких реплик, перезаписаны около 170 реплик, которые не влезали в тайминг. Проверено на версии игры {DW_GAME_VER} (сборка {DW_GAME_BUILD}).</p><p style="margin:12px 0 0;font-weight:600">Озвучка 1.0 · 19 декабря 2026</p><p class="sub" style="margin:4px 0 0">Почти все 35 тыс. реплик записаны заново, у Коэна новый голос. Реплики укладываются в тайминг оригинала и больше не наезжают друг на друга, шёпот звучит вполголоса, феи, уриаши и кобольды ближе к оригиналу, исправлены перепутанные голоса. Ужатие звука не больше ×1,6, у коротких выкриков до ×2. Проверено на версии игры {DW_GAME_VER} (сборка {DW_GAME_BUILD}).</p><p style="margin:12px 0 0;font-weight:600">Озвучка 0.9.5 · 18 декабря 2026</p><p class="sub" style="margin:4px 0 0">Около 23 тыс. реплик переозвучены заново: новые и почищенные голоса, исправлены перепутанные голоса, длинные фразы сокращены по смыслу и укладываются в своё время без сильного ускорения (не больше ×1,5). Феи и Улей кобольдов звучат по-новому. Голос Коэна обновится в следующей версии. Проверено на версии игры {DW_GAME_VER} (сборка {DW_GAME_BUILD}).</p><p style="margin:12px 0 0;font-weight:600">Русификатор {DW_SUBS_VER} · озвучка 0.9.0 (пилот) · {DW_WHEN}</p><p class="sub" style="margin:4px 0 0">Перевод всего текста и пилотная озвучка всей игры, 35 тыс. реплик.</p></div>
<p style="margin:16px 0 0"><a href="/news/">Вся история версий</a></p></div>
</div>
</div></div>
<p class="mut" style="font-size:14px;margin:20px 0 0">The Blood of Dawnwalker — ролевая игра от Rebel Wolves. Официальной русской локализации нет; это любительский перевод и озвучка, не связанные с разработчиками.</p>
</section>'''
page('/dawnwalker/','Русский дубляж и русификатор The Blood of Dawnwalker — русская озвучка, скачать бесплатно | Vranen','Русский дубляж The Blood of Dawnwalker (нейросетевой): озвучка всей игры, 35 тыс. реплик в тайминг оригинала, свои голоса у героев. Плюс русификатор: свой перевод диалогов, интерфейса и субтитров. Можно скачать только русификатор. Бесплатно.',dw,active='Игры',ld=ld_dw,og_title='Русский дубляж и русификатор The Blood of Dawnwalker — бесплатно')

# ---- Mortal Shell II
def ms2_blocks():
    if MS2['video']:
        video = f'<div style="aspect-ratio:16/9;border-radius:12px;overflow:hidden;border:1px solid #2A2C30"><iframe src="https://www.youtube-nocookie.com/embed/{MS2["video"]}" title="Трейлер Mortal Shell II с русской озвучкой" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen style="width:100%;height:100%;border:0"></iframe></div>'
    else:
        video = '<div style="aspect-ratio:16/9;border-radius:12px;background:#0B0C0D;border:1px solid #2A2C30;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;padding:24px"><p style="margin:0;font-size:18px">Трейлер с русской озвучкой скоро появится</p><a class="btn ghost" href="https://www.youtube.com/@vranen">YouTube-канал @vranen</a></div>'
    packs = [dict(pk, nexus=MS2['nexus'] and MS2['nexus']+'?tab=files', playground=MS2['playground']) for pk in MS2_PACKS]
    dl = ''.join(pack(pk) for pk in packs)
    dl += "<script>document.addEventListener('click',function(e){document.querySelectorAll('details.dd[open]').forEach(function(d){if(!d.contains(e.target))d.removeAttribute('open')})})</script>"
    dl += '<p class="mut" style="margin:0;font-size:14px">Официально выкладываем: GitHub, Nexus Mods и PlayGround.</p>'
    dl += f'<p class="mut" style="margin:0;font-size:14px">Проверено на Steam-версии игры (сборка {MS2_GAME_BUILD}, обновление от 18 декабря 2026).</p>'
    return video, dl
MS2_VIDEO, MS2_DL = ms2_blocks()
NX = (f' Страница мода есть и на <a href="{MS2["nexus"]}" target="_blank" rel="noopener">Nexus Mods</a>.' if MS2['nexus'] else '')
ld_ms2=[{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Русский дубляж и русификатор Mortal Shell II","alternateName":["Русский дубляж Mortal Shell II","Русский дубляж Mortal Shell 2","Русификатор Mortal Shell II","Русская озвучка Mortal Shell II","Русификатор Mortal Shell 2","Русская озвучка Mortal Shell 2"],"applicationCategory":"GameApplication","applicationSubCategory":"Мод: русская озвучка и русификатор","operatingSystem":"Windows","inLanguage":"ru","softwareVersion":MS2_VER,"url":D+"/mortalshell2/","author":{"@type":"Organization","name":"Vranen","url":D+"/"},"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Русификатор Mortal Shell II (свой перевод диалогов, записок, описаний и подсказок с английского) и полный русский дубляж (нейросетевой): 2 846 реплик в тайминг оригинала и вступительный ролик, у главных персонажей свои голоса."},
 {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Vranen","item":D+"/"},{"@type":"ListItem","position":2,"name":"Mortal Shell II","item":D+"/mortalshell2/"}]}]
ms2=f'''<div class="w mut" style="padding-top:24px;font-size:14px"><a class="mut" href="/#games">Игры</a> / Mortal Shell II</div>
<section class="w" style="padding-top:28px;padding-bottom:72px">
<div class="card"><div class="pad" style="padding:40px;display:flex;flex-direction:column;gap:40px">
<div style="display:flex;flex-wrap:wrap;gap:16px 32px;align-items:flex-end;justify-content:space-between">
<div><h1 class="u" style="margin:0;font-size:36px;line-height:1.15">Русский дубляж и русификатор Mortal Shell II</h1>
<p class="sub" style="margin:12px 0 0;max-width:720px"><b>Полный дубляж: реплики уложены в тайминг оригинала, у героев свои голоса.</b> Бесплатно: свой перевод текста игры с английского и русский дубляж (нейросетевой). Русификатор можно скачать отдельно, без озвучки. Версия {MS2_VER}.</p>
<p class="sub" style="margin:8px 0 0;max-width:720px">Голоса нейросетевые (ИИ). Найденные ошибки исправим в обновлениях, пишите в <a href="https://t.me/vranen">Telegram</a>.{NX}</p></div>
<div style="display:flex;flex-wrap:wrap;gap:8px"><span class="chip">Русификатор {MS2_VER}</span><span class="chip">Озвучка {MS2_VER}</span><span class="chip">2 846 реплик</span><span class="chip">32 своих голоса</span><span class="chip">Steam</span><span class="chip">Бесплатно</span></div>
</div>
<img src="/img/ms2-banner.jpg" width="1280" height="720" alt="Mortal Shell II — русская ИИ-озвучка и русификатор" style="width:100%;height:auto;border-radius:12px;display:block">
<div><h2 style="font-size:22px;font-weight:500;margin:0 0 16px">Трейлер</h2>
{MS2_VIDEO}</div>
<div class="grid" style="gap:32px">
<div><h3>Что переведено</h3><ul style="margin:0 0 28px;padding-left:20px;display:flex;flex-direction:column;gap:8px">
<li>Все диалоги и субтитры</li><li>Записки, задания и лор</li><li>Предметы, умения и описания</li><li>Подсказки, обучение и названия мест</li></ul>
<p class="mut" style="margin:-16px 0 28px;font-size:14px">В игре есть официальный русский текст. Мы перевели заново с английского, чтобы сохранить манеру речи персонажей и единые термины. Меню и настройки остались официальными.</p>
<h3>Что озвучено</h3><ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px">
<li>Все разговорные реплики, 2 846 штук</li><li>Вступительный ролик</li>
<li>У главных персонажей свои голоса, у массовки — голоса по типажам</li></ul>
<p class="mut" style="margin:12px 0 0;font-size:14px">Стоны, вздохи и крики без слов звучат из оригинала. Финальный ролик пока на английском: там голос смешан с музыкой.</p>
</div>
<div id="download" style="background:#1E2024;border-radius:12px;padding:28px;display:flex;flex-direction:column;gap:14px">
<h3 style="margin:0">Скачать русификатор и озвучку</h3>
{MS2_DL}
<p class="mut" style="margin:0;font-size:14px">Скачали архив не у нас? <a href="/check/">Проверьте его подлинность</a>.</p>
</div></div>
<div class="grid" style="gap:32px">
<div><h3>Как установить</h3><ol class="steps">
<li><span class="k">1</span><span>Скачайте нужный архив — только русификатор или русификатор с озвучкой.</span></li>
<li><span class="k">2</span><span>Распакуйте его в папку игры (ту, где лежат <code>MortalShell2</code> и <code>Engine</code>) и согласитесь объединить папки. Файлы окажутся в <code>MortalShell2\\Content\\Paks\\~mods</code>.</span></li>
<li><span class="k">3</span><span>В настройках игры выберите русский язык.</span></li></ol>
<p class="mut" style="margin:18px 0 0;font-size:14px">Папку игры в Steam можно открыть так: ПКМ по игре → «Управление» → «Просмотреть локальные файлы». Подробности — в файле ПРОЧТИ в архиве.</p>
<p class="mut" style="margin:8px 0 0;font-size:14px">Чтобы удалить, уберите наши файлы <code>MS2_Rus*</code> из <code>MortalShell2\\Content\\Paks\\~mods</code>.</p></div>
<div><h3>Что нового</h3><div style="border-left:2px solid #E3A33B;padding-left:16px"><p style="margin:0;font-weight:600">Русификатор и озвучка {MS2_VER} · {MS2['date']}</p><p class="sub" style="margin:4px 0 0">Первый выпуск: свой перевод текста игры и озвучка всех 2 846 реплик и вступительного ролика. Реплики укладываются в тайминг оригинала. Проверено на сборке игры {MS2_GAME_BUILD}.</p></div>
<p style="margin:16px 0 0"><a href="/news/">Все новости</a></p></div>
</div>
</div></div>
<p class="mut" style="font-size:14px;margin:20px 0 0">Mortal Shell II — экшен-RPG от Cold Symmetry. Это любительский перевод и озвучка, не связанные с разработчиками.</p>
</section>'''
page('/mortalshell2/','Русский дубляж и русификатор Mortal Shell II — русская озвучка, скачать бесплатно | Vranen','Русский дубляж Mortal Shell II (нейросетевой): озвучка всех 2 846 реплик в тайминг оригинала и вступительного ролика, свои голоса у героев. Плюс русификатор: свой перевод с английского. Можно скачать только русификатор. Бесплатно.',ms2,active='Игры',ld=ld_ms2,og_title='Русский дубляж и русификатор Mortal Shell II — бесплатно')

# ---- News
nw=f'''<section class="w" style="max-width:880px;padding-top:64px;padding-bottom:56px">
<h1 class="u" style="margin:0;font-size:44px">Новости и патчи</h1>
<p class="sub" style="margin:12px 0 28px">Релизы, обновления озвучек, сборы и ежемесячные отчёты. То же самое — в <a href="https://t.me/vranen">Telegram</a>.</p>
{''.join(news(*n) for n in NEWS)}</section>'''
page('/news/','Новости и патчи русских озвучек — Vranen','Обновления русских озвучек и русификаторов Vranen: релизы, патчи, сборы на новые игры и отчёты о расходах.',nw,active='Новости')

# ---- Support
BOOSTY_ROW = '<tr><th scope="row">Комиссия Boosty</th><td data-usd="35">~$35</td></tr>\n' if BOOSTY_ON else ''
TOTAL = 200 + 150 + 5 + (35 if BOOSTY_ON else 0)
sp=f'''<section class="w" style="padding-top:64px;padding-bottom:56px">
<div class="grid" style="gap:48px">
<div><h1 class="u" style="margin:0;font-size:40px">Поддержать</h1>
<p class="sub" style="margin:16px 0 0">Озвучки бесплатные. Донаты только окупают работу — уровней, бонусов и закрытых постов нет. Удобнее всего поддержать сбор на конкретную игру на <a href="/#games">главной</a>.</p>
<div style="margin-top:28px;display:flex;flex-wrap:wrap;gap:12px">{donate_btns()}</div>
</div>
<div><h2 style="font-size:24px;margin:0 0 16px">Открытые расходы в месяц</h2>
<table class="t"><thead><tr><th scope="col">Статья</th><th scope="col" style="text-align:right">В месяц</th></tr></thead><tbody>
<tr><th scope="row">Подписка Claude (перевод, тексты)</th><td data-usd="200">$200</td></tr>
<tr><th scope="row">Аренда видеокарты (синтез голосов)</th><td data-usd="150">~$150</td></tr>
<tr><th scope="row">Хранение диска с голосами</th><td data-usd="5">~$5</td></tr>
{BOOSTY_ROW}<tr><th scope="row">Сайт и раздача файлов</th><td>$0</td></tr></tbody>
<tfoot><tr><th scope="row">Итого в месяц</th><td data-usd="{TOTAL}">≈ ${TOTAL}</td></tr></tfoot></table>
<p class="mut" style="margin:12px 0 0;font-size:14px">Это открытый отчёт, а не цель: сколько стоит работа студии в месяц. Каждый месяц публикуем, сколько пришло и на что ушло. Домен vranen.com — $16 в год.</p></div>
</div></section>
<section id="how" class="w" style="padding-bottom:56px">
<h2 style="font-size:28px;margin:0 0 24px">Как работают сборы</h2>
<div class="grid">
<div class="card" style="padding:24px"><p style="margin:0 0 8px;font-weight:600">Из чего цель</p><p class="sub" style="margin:0">Перевод (подписка Claude на время работы) плюс синтез голосов на арендованных видеокартах. Цели предварительные — уточним, когда увидим объём текста игры.</p></div>
<div class="card" style="padding:24px"><p style="margin:0 0 8px;font-weight:600">Озвучка — для всех</p><p class="sub" style="margin:0">Сбор не покупает доступ: озвучка всё равно выйдет бесплатно для всех.</p></div>
<div class="card" style="padding:24px"><p style="margin:0 0 8px;font-weight:600">Если собрали больше</p><p class="sub" style="margin:0">Излишек переходит на следующую игру. Всё видно в ежемесячном отчёте.</p></div>
</div></section>'''
page('/support/','Поддержать Vranen — расходы и сборы на озвучку','Как поддержать бесплатные русские озвучки игр Vranen: донаты на расходы и сборы на новые игры. Открытая таблица расходов.',sp+LIVE_JS,active='Поддержать')


# ---- Check file
ck = """<section class="w" style="max-width:880px;padding-top:64px;padding-bottom:56px">
<h1 class="u" style="margin:0;font-size:40px">Проверить файл</h1>
<p class="sub" style="margin:12px 0 28px">Убедитесь, что озвучка скачана у нас и не подменена: перетащите сюда скачанный архив .zip (например, <code>@ZIP@</code>). Распаковывать его не нужно. Файл никуда не загружается — отпечаток SHA-256 считается прямо в вашем браузере.</p>
<label id="drop" for="f" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;min-height:200px;border:2px dashed #3A3C40;border-radius:16px;padding:24px;text-align:center;cursor:pointer">
<span style="font-size:18px;font-weight:600">Перетащите архив сюда</span><span class="mut">или нажмите, чтобы выбрать</span>
<input id="f" type="file" style="position:absolute;width:1px;height:1px;opacity:0">
</label>
<div id="prog" hidden style="margin-top:24px"><div style="display:flex;justify-content:space-between;font-size:15px"><span id="pname"></span><span id="ppct">0%</span></div><div class="bar" style="margin-top:8px"><i id="pbar" style="width:0"></i></div></div>
<div id="res" hidden role="status" aria-live="polite" style="margin-top:24px;border-radius:12px;padding:20px 24px;border:1px solid #2A2C30"></div>
<details style="margin-top:32px"><summary>Как проверить вручную</summary><p class="sub" style="margin:10px 0 0">В Windows: откройте PowerShell в папке со скачанным архивом и выполните <code>Get-FileHash @ZIP@</code>. Сравните результат с отпечатком на странице игры.</p></details>
</section>
<script src="/sha256.js"></script>
<script>
(function(){
var f=document.getElementById('f'),drop=document.getElementById('drop'),res=document.getElementById('res'),prog=document.getElementById('prog');
var known=null;fetch('/hashes.json',{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){known=j.files||[]}).catch(function(){known=[]});
function show(ok,html){res.hidden=false;res.style.borderColor=ok?'#E3A33B':'#3A3C40';res.innerHTML=html}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
async function run(file){
 res.hidden=true;prog.hidden=false;document.getElementById('pname').textContent=file.name;
 var h=new Sha256(),step=8<<20,bar=document.getElementById('pbar'),pct=document.getElementById('ppct');
 for(var o=0;o<file.size;o+=step){var b=new Uint8Array(await file.slice(o,o+step).arrayBuffer());h.update(b);var p=Math.min(100,Math.round((o+b.length)/file.size*100));bar.style.width=p+'%';pct.textContent=p+'%'}
 if(!file.size){bar.style.width='100%';pct.textContent='100%'}
 var hex=h.hex();while(known===null)await new Promise(function(r){setTimeout(r,100)});
 var m=known.filter(function(k){return k.sha256.toLowerCase()===hex})[0];
 if(window.vGoal)vGoal(m?'check_ours':'check_foreign');
 if(m)show(true,'<p style="margin:0;font-weight:600;font-size:18px;color:#E3A33B">Оригинал Vranen</p><p style="margin:6px 0 0">'+esc(m.game)+' · версия '+esc(m.version)+' · '+esc(m.file)+'</p><p class="mut" style="margin:8px 0 0;font-size:13px;word-break:break-all">SHA-256: '+hex+'</p>');
 else show(false,'<p style="margin:0;font-weight:600;font-size:18px">Это не наш файл</p><p class="sub" style="margin:6px 0 0">Такого отпечатка нет среди выпущенных версий. Файл мог быть изменён или скачан не у нас — лучше скачайте озвучку заново со страницы игры.</p><p class="mut" style="margin:8px 0 0;font-size:13px;word-break:break-all">SHA-256: '+hex+'</p>');
}
f.addEventListener('change',function(){if(f.files[0])run(f.files[0])});
['dragenter','dragover'].forEach(function(e){drop.addEventListener(e,function(ev){ev.preventDefault();drop.style.borderColor='#E3A33B'})});
['dragleave','drop'].forEach(function(e){drop.addEventListener(e,function(ev){ev.preventDefault();drop.style.borderColor='#3A3C40'})});
drop.addEventListener('drop',function(ev){var x=ev.dataTransfer.files[0];if(x)run(x)});
})();
</script>"""
page('/check/','Проверить файл озвучки на подлинность — Vranen','Проверьте, что архив русской озвучки скачан у Vranen и не подменён: отпечаток SHA-256 считается прямо в браузере, файл никуда не загружается.',ck.replace('@ZIP@', DW_PACKS[1]['file']))
fp = OUT/'funds.json'
if not fp.exists():
    fp.write_text(json.dumps({"_comment":"Суммы сборов. boosty — пишет робот (.github/workflows/boosty.yml), делит пополам по split. manual — Kaspi и прочее вручную: game, date, amount, currency, usd.","updated":None,"games":{"metro":{"goal":350},"fable":{"goal":400}},"boosty":{"blog":"","total_rub":0,"total_usd":0,"rate_rub_usd":None,"split":{"metro":0.5,"fable":0.5}},"manual":[]},ensure_ascii=False,indent=2)+'\n')
hp = OUT/'hashes.json'
if not hp.exists():
    hp.write_text(json.dumps({"_comment":"Отпечатки выпущенных паков. Добавлять при каждом релизе. Этот же файл читает установщик.","files":[]},ensure_ascii=False,indent=2)+'\n')

# ---- 404, static files
page('/404-tmp/','Страница не найдена — Vranen','Страница не найдена.','<section class="w" style="padding:96px 24px"><h1 class="u" style="margin:0;font-size:40px">Такой страницы нет</h1><p class="sub"><a href="/">На главную</a> · <a href="/dawnwalker/">Русская озвучка The Blood of Dawnwalker</a></p></section>')
(OUT/'404.html').write_text((OUT/'404-tmp/index.html').read_text().replace('<link rel="canonical" href="https://vranen.com/404-tmp/">','<meta name="robots" content="noindex">'))
import shutil; shutil.rmtree(OUT/'404-tmp')
(OUT/'style.css').write_text(CSS)
# favicon.svg и logo.svg — статичные файлы (ворон по картинке Gemini, logo/vranen_raven_gemini.svg)
(OUT/'CNAME').write_text('vranen.com')
(OUT/'.nojekyll').write_text('')
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n')
urls=[('/','1.0'),('/dawnwalker/','1.0'),('/mortalshell2/','1.0'),('/news/','0.6'),('/support/','0.5'),('/check/','0.3')]
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{D}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u,p in urls)+'</urlset>\n')
print('ok')
