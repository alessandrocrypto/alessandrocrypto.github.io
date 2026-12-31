"""Generate the multilingual static research library pages."""

from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PDF = "assets/publications/portfolio-that-manages-itself-final-2026.pdf"
COVER = "assets/publications/portfolio-that-manages-itself-cover.jpg"
DOWNLOAD_NAME = "Портфель_который_управляет_собой_финальное_издание_1.pdf"
BOOK_TITLE = "Портфель, который управляет собой"
BOOK_AUTHOR = "Александр Буштец"

COPY = {
    "ru": {
        "file": "research.html", "home": "index.html", "page_title": "Исследовательские публикации",
        "reader": "reader.html", "reader_title": "Чтение книги", "reader_back": "К публикации",
        "reader_loading": "Загружаем книгу…", "reader_error": "Не удалось открыть PDF. Попробуйте обновить страницу.",
        "reader_page": "Страница", "reader_of": "из", "reader_fit": "По ширине", "reader_zoom_out": "Уменьшить масштаб", "reader_zoom_in": "Увеличить масштаб",
        "description": "Исследовательская библиотека AlessandroCryptoLAB. Портфель, который управляет собой — Александр Буштец, 2026.",
        "back": "На главную", "intro": "Публикации AlessandroCryptoLAB о финансовой инженерии, аналитике и системах принятия решений.",
        "author_label": "Автор", "language": "Русский язык", "pages": "454 страницы",
        "abstract_label": "Аннотация", "abstract": "Книга рассматривает концепцию автономного управления опционным портфелем. В центре исследования — оценка доходности, риска, маржи и ликвидности, а также моделирование решений на уровне всего портфеля.",
        "read": "Читать PDF", "download": "Скачать PDF",
        "cover_alt": "Обложка книги «Портфель, который управляет собой»", "footer": "Исследовательское издание. Не является инвестиционной рекомендацией.",
        "languages_label": "Языки",
    },
    "en": {
        "file": "research-en.html", "home": "en.html", "page_title": "Research publications",
        "reader": "reader-en.html", "reader_title": "Read the book", "reader_back": "Back to publication",
        "reader_loading": "Loading the book…", "reader_error": "Could not open the PDF. Please reload the page.",
        "reader_page": "Page", "reader_of": "of", "reader_fit": "Fit width", "reader_zoom_out": "Zoom out", "reader_zoom_in": "Zoom in",
        "description": "AlessandroCryptoLAB research library. The Portfolio That Manages Itself — Alexander Bushtets, 2026.",
        "back": "Back to home", "intro": "AlessandroCryptoLAB publications on financial engineering, analytics and decision systems.",
        "author_label": "Author", "language": "Russian language", "pages": "454 pages",
        "abstract_label": "Abstract", "abstract": "The book presents a concept for autonomous management of an options portfolio. It examines the assessment of returns, risk, margin and liquidity, and the modelling of decisions for the portfolio as a whole.",
        "read": "Read PDF", "download": "Download PDF",
        "cover_alt": "Cover of the Russian-language book Портфель, который управляет собой", "footer": "Research publication. Not investment advice.",
        "languages_label": "Languages",
    },
    "it": {
        "file": "research-it.html", "home": "it.html", "page_title": "Pubblicazioni di ricerca",
        "reader": "reader-it.html", "reader_title": "Leggi il libro", "reader_back": "Torna alla pubblicazione",
        "reader_loading": "Caricamento del libro…", "reader_error": "Impossibile aprire il PDF. Ricarica la pagina.",
        "reader_page": "Pagina", "reader_of": "di", "reader_fit": "Larghezza", "reader_zoom_out": "Riduci zoom", "reader_zoom_in": "Aumenta zoom",
        "description": "Biblioteca di ricerca AlessandroCryptoLAB. Портфель, который управляет собой — Александр Буштец, 2026.",
        "back": "Torna alla home", "intro": "Pubblicazioni AlessandroCryptoLAB su ingegneria finanziaria, analisi e sistemi decisionali.",
        "author_label": "Autore", "language": "Lingua russa", "pages": "454 pagine",
        "abstract_label": "Sinossi", "abstract": "Il libro presenta un concetto di gestione autonoma di un portafoglio di opzioni. Esamina la valutazione di rendimento, rischio, margine e liquidità, oltre alla simulazione delle decisioni per il portafoglio nel suo insieme.",
        "read": "Leggi il PDF", "download": "Scarica il PDF",
        "cover_alt": "Copertina del libro in russo Портфель, который управляет собой", "footer": "Pubblicazione di ricerca. Non costituisce una raccomandazione di investimento.",
        "languages_label": "Lingue",
    },
}


for lang, item in COPY.items():
    nav = "".join(
        f'<a href="{COPY[other]["file"]}" hreflang="{other}" lang="{other}"'
        + (' class="active" aria-current="page"' if other == lang else "")
        + f'>{other.upper()}</a>'
        for other in ("ru", "en", "it")
    )
    page = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#071018">
  <meta name="description" content="{escape(item['description'], quote=True)}">
  <title>AlessandroCryptoLAB — {escape(item['page_title'])}</title>
  <link rel="canonical" href="https://alessandrocryptolab.com/{item['file']}">
  <link rel="alternate" hreflang="ru" href="https://alessandrocryptolab.com/research.html">
  <link rel="alternate" hreflang="en" href="https://alessandrocryptolab.com/research-en.html">
  <link rel="alternate" hreflang="it" href="https://alessandrocryptolab.com/research-it.html">
  <link rel="stylesheet" href="assets/site.css?v=research-library-001">
  <link rel="stylesheet" href="assets/research.css?v=book-viewer-002">
</head>
<body>
<div class="page">
  <header class="site-header">
    <a class="brand" href="{item['home']}" aria-label="AlessandroCryptoLAB"><svg class="brand-mark" viewBox="0 0 52 52" aria-hidden="true"><path d="M4 45 26 6l22 39h-8L26 20 12 45z" fill="currentColor"/><path d="M26 35h13l4 7H22z" fill="currentColor"/></svg><span class="brand-name">AlessandroCrypto<span>LAB</span></span><i class="brand-rule" aria-hidden="true"></i><span class="brand-tag">FINANCIAL RESEARCH CENTER</span></a>
    <div class="header-right"><nav class="langs" aria-label="{escape(item['languages_label'], quote=True)}">{nav}</nav></div>
  </header>
  <main class="library-main">
    <a class="library-back" href="{item['home']}">← {escape(item['back'])}</a>
    <header class="library-intro"><p class="library-kicker">RESEARCH &amp; DEVELOPMENT / PUBLICATIONS</p><h1>{escape(item['page_title'])}</h1><p>{escape(item['intro'])}</p></header>
    <article class="publication" aria-labelledby="publication-title">
      <div class="publication-cover"><img src="{COVER}" width="612" height="792" alt="{escape(item['cover_alt'], quote=True)}" decoding="async"></div>
      <div class="publication-body">
        <p class="publication-field">PORTFOLIO DECISION ENGINE <span>·</span> PDE <span>·</span> 2026</p>
        <h2 id="publication-title" lang="ru" translate="no">{BOOK_TITLE}</h2>
        <p class="publication-author">{escape(item['author_label'])}: <span lang="ru" translate="no">{BOOK_AUTHOR}</span></p>
        <p class="publication-edition">PDF <span>·</span> {escape(item['pages'])} <span>·</span> {escape(item['language'])}</p>
        <h3>{escape(item['abstract_label'])}</h3>
        <p class="publication-abstract">{escape(item['abstract'])}</p>
        <div class="publication-actions"><a class="primary-cta" href="{item['reader']}">{escape(item['read'])}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a><a class="secondary-cta" href="{PDF}" download="{DOWNLOAD_NAME}" type="application/pdf">{escape(item['download'])}</a></div>
      </div>
    </article>
  </main>
  <footer class="library-footer"><span>AlessandroCryptoLAB · FINANCIAL RESEARCH CENTER</span><span>{escape(item['footer'])}</span></footer>
</div>
</body>
</html>
'''
    (ROOT / item["file"]).write_text(page, encoding="utf-8")

    reader_nav = "".join(
        f'<a href="{COPY[other]["reader"]}" hreflang="{other}" lang="{other}"'
        + (' class="active" aria-current="page"' if other == lang else "")
        + f'>{other.upper()}</a>'
        for other in ("ru", "en", "it")
    )
    reader = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#071018">
  <meta name="description" content="{escape(item['description'], quote=True)}">
  <title>AlessandroCryptoLAB — {escape(item['reader_title'])}</title>
  <link rel="canonical" href="https://alessandrocryptolab.com/{item['reader']}">
  <link rel="alternate" hreflang="ru" href="https://alessandrocryptolab.com/reader.html">
  <link rel="alternate" hreflang="en" href="https://alessandrocryptolab.com/reader-en.html">
  <link rel="alternate" hreflang="it" href="https://alessandrocryptolab.com/reader-it.html">
  <link rel="stylesheet" href="assets/site.css?v=research-library-001">
  <link rel="stylesheet" href="assets/reader.css?v=book-viewer-002">
  <script type="module" src="assets/reader.js?v=book-viewer-002"></script>
</head>
<body class="reader-body">
  <header class="reader-header">
    <a class="reader-brand" href="{item['home']}">AlessandroCrypto<span>LAB</span></a>
    <nav class="langs" aria-label="{escape(item['languages_label'], quote=True)}">{reader_nav}</nav>
  </header>
  <main class="reader-main" data-pdf="{PDF}" data-loading="{escape(item['reader_loading'], quote=True)}" data-error="{escape(item['reader_error'], quote=True)}" data-page="{escape(item['reader_page'], quote=True)}" data-of="{escape(item['reader_of'], quote=True)}">
    <div class="reader-heading"><a class="reader-back" href="{item['file']}">← {escape(item['reader_back'])}</a><h1 lang="ru" translate="no">{BOOK_TITLE}</h1></div>
    <div class="reader-toolbar" aria-label="{escape(item['reader_title'], quote=True)}">
      <div class="reader-counter"><span id="reader-page-label">{escape(item['reader_page'])}</span> <input id="reader-page-input" inputmode="numeric" type="number" min="1" value="1" aria-labelledby="reader-page-label"> <span>{escape(item['reader_of'])} <output id="reader-total">—</output></span></div>
      <div class="reader-zoom"><button id="reader-zoom-out" type="button" aria-label="{escape(item['reader_zoom_out'], quote=True)}">−</button><button id="reader-fit" type="button">{escape(item['reader_fit'])}</button><button id="reader-zoom-in" type="button" aria-label="{escape(item['reader_zoom_in'], quote=True)}">+</button></div>
    </div>
    <p class="reader-status" id="reader-status" role="status">{escape(item['reader_loading'])}</p>
    <div class="reader-scroll" id="reader-scroll" tabindex="0" aria-label="{escape(item['reader_title'], quote=True)}"><div class="reader-pages" id="reader-pages"></div></div>
  </main>
</body>
</html>
'''
    (ROOT / item["reader"]).write_text(reader, encoding="utf-8")
