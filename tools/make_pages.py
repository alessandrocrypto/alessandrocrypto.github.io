"""Generate the three static language pages. No build step is needed to serve them."""
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[1]
copy = {
    "ru": {
        "file": "index.html", "title": "AlessandroCryptoLAB — исследования структуры рынка", "description": "AlessandroCryptoLAB — финансовая инженерия, алгоритмическая аналитика крипторынка и исследование рыночной динамики.",
        "strap": "MARKET STRUCTURE &nbsp; / &nbsp; DATA &nbsp; / &nbsp; RESEARCH", "headline": "Структура рынка.<br>Данные. <em>Аналитика.</em>",
        "intro": "Профессиональная экосистема алгоритмической аналитики крипторынка. Поиск формаций, рыночные фазы, торговые модели и исследование рыночной динамики.",
        "terminal": "Открыть аналитический терминал", "about": "О проекте", "tools": "Инструменты экосистемы", "status": "Открыть →", "coming": "В разработке",
        "cards": [("RADAR", "PAPER TRADING · четыре портфеля V5/Legacy MFD ON/OFF, Equity, позиции и сделки."), ("MARKET FIELD", "Поля 1m, 3m, 5m, 15m и текущие фазы рынка."), ("Trading Lab", "Будущий самостоятельный торговый продукт экосистемы."), ("Market Analytics", "Будущий продукт для анализа и исследования рынка.")],
        "research": "Исследования и разработки", "research_text": "Финансовая инженерия, торговые алгоритмы, опционная аналитика и новые направления исследования рынка.",
        "telegram_sub": "Новости и обновления", "email": "Почта", "bot": "Бот волатильности", "footer": "Исследовательские инструменты. Не является инвестиционной рекомендацией.",
    },
    "en": {
        "file": "en.html", "title": "AlessandroCryptoLAB — Market Structure Research", "description": "AlessandroCryptoLAB — financial engineering, algorithmic crypto market analytics and research into market dynamics.",
        "strap": "MARKET STRUCTURE &nbsp; / &nbsp; DATA &nbsp; / &nbsp; RESEARCH", "headline": "Market structure.<br>Data. <em>Analytics.</em>",
        "intro": "A professional ecosystem for algorithmic crypto market analytics. Pattern discovery, market phases, trading models and research into market dynamics.",
        "terminal": "Open analytics terminal", "about": "About the project", "tools": "Ecosystem tools", "status": "Open →", "coming": "In development",
        "cards": [("RADAR", "PAPER TRADING · four V5/Legacy MFD ON/OFF portfolios, equity, positions and trades."), ("MARKET FIELD", "Live 1m, 3m, 5m and 15m fields and market phases."), ("Trading Lab", "A future standalone trading product in the ecosystem."), ("Market Analytics", "A future product for market analysis and research.")],
        "research": "Research & development", "research_text": "Financial engineering, trading algorithms, options analytics and new directions in market research.",
        "telegram_sub": "News and updates", "email": "Email", "bot": "Volatility bot", "footer": "Research tools. Not investment advice.",
    },
    "it": {
        "file": "it.html", "title": "AlessandroCryptoLAB — Ricerca sulla struttura del mercato", "description": "AlessandroCryptoLAB — ingegneria finanziaria, analisi algoritmica del mercato crypto e ricerca sulla dinamica dei mercati.",
        "strap": "MARKET STRUCTURE &nbsp; / &nbsp; DATA &nbsp; / &nbsp; RESEARCH", "headline": "Struttura del mercato.<br>Dati. <em>Analisi.</em>",
        "intro": "Un ecosistema professionale per l’analisi algoritmica del mercato crypto. Ricerca di pattern, fasi di mercato, modelli di trading e studio della dinamica dei mercati.",
        "terminal": "Apri il terminale analitico", "about": "Il progetto", "tools": "Strumenti dell’ecosistema", "status": "Apri →", "coming": "In sviluppo",
        "cards": [("RADAR", "PAPER TRADING · quattro portafogli V5/Legacy MFD ON/OFF, equity, posizioni e operazioni."), ("MARKET FIELD", "Campi 1m, 3m, 5m e 15m e fasi di mercato aggiornate."), ("Trading Lab", "Un futuro prodotto autonomo di trading dell’ecosistema."), ("Market Analytics", "Un futuro prodotto per l’analisi e la ricerca di mercato.")],
        "research": "Ricerca e sviluppo", "research_text": "Ingegneria finanziaria, algoritmi di trading, analisi delle opzioni e nuove direzioni di ricerca sul mercato.",
        "telegram_sub": "Notizie e aggiornamenti", "email": "Email", "bot": "Bot sulla volatilità", "footer": "Strumenti di ricerca. Non costituisce una raccomandazione di investimento.",
    },
}

symbols = '''<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true"><defs>
<symbol id="mark" viewBox="0 0 52 52"><path d="M4 45 26 6l22 39h-8L26 20 12 45z" fill="currentColor"/><path d="M26 35h13l4 7H22z" fill="currentColor"/></symbol>
<symbol id="arrow" viewBox="0 0 24 24"><path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="radar" viewBox="0 0 200 110"><g fill="none" stroke="currentColor" stroke-opacity=".35"><circle cx="100" cy="55" r="17"/><circle cx="100" cy="55" r="32"/><circle cx="100" cy="55" r="47"/><circle cx="100" cy="55" r="60"/><path d="M31 55h138M100 0v110"/></g><path d="M100 55 145 22A60 60 0 0 0 100-5Z" fill="currentColor" opacity=".26"/><path d="M100 55 145 22" stroke="currentColor" stroke-width="1.5"/><circle cx="100" cy="55" r="4" fill="#bafff7"/></symbol>
<symbol id="layers" viewBox="0 0 200 110"><path d="m35 45 65-27 65 27-65 27z" fill="currentColor" opacity=".36" stroke="currentColor" stroke-width="1.5"/><path d="m35 65 65 27 65-27M35 83l65 27 65-27" fill="none" stroke="currentColor" stroke-opacity=".55"/><path d="m35 45 65 28 65-28" fill="none" stroke="#b0f6ee"/></symbol>
<symbol id="candles" viewBox="0 0 200 110"><g stroke="currentColor" opacity=".8"><path d="M18 77V58m15 17V48m15 19V39m15 28V25m15 38V43m15 18V29m15 32V38m15 20V28m15 25V16m15 34V22m15 21V10"/></g><g fill="currentColor" opacity=".7"><rect x="14" y="64" width="8" height="10"/><rect x="29" y="53" width="8" height="16"/><rect x="44" y="46" width="8" height="14"/><rect x="59" y="30" width="8" height="23"/><rect x="74" y="47" width="8" height="11"/><rect x="89" y="37" width="8" height="17"/><rect x="104" y="42" width="8" height="13"/><rect x="119" y="32" width="8" height="19"/><rect x="134" y="23" width="8" height="21"/><rect x="149" y="27" width="8" height="17"/><rect x="164" y="15" width="8" height="20"/></g><path d="M9 96Q50 94 80 77T190 69" fill="none" stroke="currentColor" opacity=".45"/></symbol>
<symbol id="analytics" viewBox="0 0 200 110"><g fill="currentColor" opacity=".5"><rect x="15" y="75" width="7" height="24"/><rect x="26" y="62" width="7" height="37"/><rect x="37" y="67" width="7" height="32"/><rect x="48" y="48" width="7" height="51"/><rect x="59" y="57" width="7" height="42"/><rect x="70" y="71" width="7" height="28"/><rect x="81" y="81" width="7" height="18"/><rect x="92" y="84" width="7" height="15"/><rect x="103" y="89" width="7" height="10"/><rect x="114" y="82" width="7" height="17"/><rect x="125" y="73" width="7" height="26"/><rect x="136" y="78" width="7" height="21"/><rect x="147" y="69" width="7" height="30"/><rect x="158" y="58" width="7" height="41"/><rect x="169" y="67" width="7" height="32"/><rect x="180" y="52" width="7" height="47"/></g><path d="M12 69C40 68 48 32 77 40s39 39 68 8 37-27 48-28" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
<symbol id="telegram" viewBox="0 0 24 24"><path d="m21 3-3.5 18-6-5-3 2-.3-4L3 11zM8.2 14 21 3l-9.5 13" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></symbol>
<symbol id="mail" viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="16" rx="2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
<symbol id="github" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.61-3.37-1.18-3.37-1.18-.46-1.17-1.12-1.48-1.12-1.48-.91-.62.07-.61.07-.61 1.01.07 1.54 1.04 1.54 1.04.9 1.53 2.37 1.09 2.95.83.09-.65.35-1.09.64-1.34-2.22-.25-4.56-1.11-4.56-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.64 0 0 .84-.27 2.75 1.02A9.6 9.6 0 0 1 12 6.66c.85 0 1.71.12 2.51.34 1.91-1.29 2.75-1.02 2.75-1.02.55 1.37.2 2.39.1 2.64.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.93c0 .27.18.58.69.48A10 10 0 0 0 12 2Z" fill="currentColor"/></symbol>
</defs></svg>'''

card_urls = (
    "https://lab.alessandrocryptolab.com/radar/",
    "https://lab.alessandrocryptolab.com/market-field/",
    None,
    None,
)

for lang, c in copy.items():
    languages = ''.join(f'<a href="{copy[k]["file"]}" hreflang="{k}" lang="{k}"' + (' class="active" aria-current="page"' if k == lang else '') + f'>{k.upper()}</a>' for k in ("ru", "en", "it"))
    cards = ''
    for (name, description), icon, url in zip(c["cards"], ("radar", "layers", "candles", "analytics"), card_urls):
        tag = 'a' if url else 'div'
        href = f' href="{url}"' if url else ''
        note = c['status'] if url else c['coming']
        cards += f'<{tag} class="info-card"{href}><svg class="card-icon" aria-hidden="true"><use href="#{icon}"/></svg><h3>{name}</h3><p>{description}</p><span class="card-note">{note}</span></{tag}>'
    page = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#071018">
  <meta name="description" content="{escape(c['description'], quote=True)}">
  <title>{escape(c['title'])}</title>
  <link rel="canonical" href="https://alessandrocryptolab.com/{'' if lang == 'ru' else c['file']}">
  <link rel="alternate" hreflang="ru" href="https://alessandrocryptolab.com/">
  <link rel="alternate" hreflang="en" href="https://alessandrocryptolab.com/en.html">
  <link rel="alternate" hreflang="it" href="https://alessandrocryptolab.com/it.html">
  <link rel="stylesheet" href="assets/site.css?v=research-library-001">
  <script defer src="assets/site.js?v=orbit-001"></script>
</head>
<body>
{symbols}
<div class="page">
  <header class="site-header">
    <a class="brand" href="{c['file']}" aria-label="AlessandroCryptoLAB"><svg class="brand-mark" aria-hidden="true"><use href="#mark"/></svg><span class="brand-name">AlessandroCrypto<span>LAB</span></span><i class="brand-rule" aria-hidden="true"></i><span class="brand-tag">FINANCIAL RESEARCH CENTER</span></a>
    <div class="header-right"><nav class="langs" aria-label="Languages">{languages}</nav><a class="menu-link" href="#contact" aria-label="{c['email']}"><span></span></a></div>
  </header>
  <main>
    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-art" aria-hidden="true"><div class="hero-orbit"></div><img src="assets/globe.svg" width="700" height="540" alt=""><svg class="hero-chart" viewBox="0 0 650 130" preserveAspectRatio="none"><path d="M0 112 30 110 60 96 90 107 120 91 150 88 180 82 210 93 240 75 270 70 300 82 330 57 360 69 390 49 420 59 450 38 480 48 510 30 540 37 570 15 600 25 630 8"/>{''.join(f'<rect x="{x}" y="{y}" width="5" height="{h}" class="muted"/>' for x,y,h in ((70,77,30),(100,84,21),(145,58,27),(195,64,34),(238,47,35),(280,50,24),(325,37,35),(370,27,42),(418,18,37),(470,22,32),(520,10,37),(570,2,35)))}</svg><div class="hero-wave"></div></div>
      <div class="hero-content"><p class="eyebrow">{c['strap']}</p><h1 id="hero-title">{c['headline']}</h1><p class="hero-copy">{c['intro']}</p><div class="hero-actions"><a class="primary-cta" href="https://lab.alessandrocryptolab.com/">{c['terminal']}<svg aria-hidden="true"><use href="#arrow"/></svg></a><a class="secondary-cta" href="{'about.html' if lang == 'ru' else 'about-en.html' if lang == 'en' else 'about-it.html'}">{c['about']}</a></div></div>
    </section>
    <section aria-labelledby="tools-title"><h2 class="section-title" id="tools-title">{c['tools']}</h2><div class="cards">{cards}</div></section>
    <a class="research" id="research" href="{'research.html' if lang == 'ru' else 'research-en.html' if lang == 'en' else 'research-it.html'}" aria-labelledby="research-title"><div class="research-art" aria-hidden="true"></div><div class="research-content"><p class="research-kicker">RESEARCH &amp; DEVELOPMENT</p><h2 id="research-title">{c['research']}</h2><p>{c['research_text']}</p></div></a>
  </main>
  <footer class="site-footer" id="contact"><div class="footer-main"><a class="footer-brand" href="{c['file']}" aria-label="AlessandroCryptoLAB"><svg class="brand-mark" aria-hidden="true"><use href="#mark"/></svg><span><span class="brand-name">AlessandroCrypto<span>LAB</span></span><small>FINANCIAL RESEARCH CENTER</small></span></a><a class="footer-item" href="https://t.me/AlessandroCryptoLab" target="_blank" rel="noopener noreferrer"><svg aria-hidden="true"><use href="#telegram"/></svg><span><strong>Telegram</strong><small>{c['telegram_sub']}</small></span></a><a class="footer-item" href="mailto:alessandrocryptolab@gmail.com"><svg aria-hidden="true"><use href="#mail"/></svg><span><strong>{c['email']}</strong><small>alessandrocryptolab@gmail.com</small></span></a><div class="social"><a href="https://github.com/alessandrocrypto/alessandrocrypto.github.io" target="_blank" rel="noopener noreferrer" aria-label="GitHub"><svg aria-hidden="true"><use href="#github"/></svg></a><a href="https://t.me/Help_Volatility_Bot" target="_blank" rel="noopener noreferrer" aria-label="{c['bot']}"><svg aria-hidden="true"><use href="#telegram"/></svg></a></div></div><div class="footer-bottom"><span>RESEARCH &nbsp; / &nbsp; ANALYTICS &nbsp; / &nbsp; SYSTEMS</span><span>{c['footer']}</span></div></footer>
</div>
</body>
</html>
'''
    (root / c["file"]).write_text(page, encoding="utf-8")
