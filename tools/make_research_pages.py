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
        "description": "Исследовательская библиотека AlessandroCryptoLAB. Портфель, который управляет собой — исправленное финальное издание Александра Буштеца, 2026.",
        "back": "На главную", "intro": "Публикации AlessandroCryptoLAB о финансовой инженерии, аналитике и системах принятия решений.",
        "author_label": "Автор", "edition": "Исправленное финальное издание", "language": "Русский язык", "pages": "454 страницы",
        "abstract_label": "Аннотация", "abstract": "Книга рассматривает концепцию автономного управления опционным портфелем. В центре исследования — оценка доходности, риска, маржи и ликвидности, а также моделирование решений на уровне всего портфеля.",
        "read": "Читать PDF", "download": "Скачать PDF", "note": "Представлен оригинальный русскоязычный PDF без автоматического перевода.",
        "cover_alt": "Обложка книги «Портфель, который управляет собой»", "footer": "Исследовательское издание. Не является инвестиционной рекомендацией.",
        "languages_label": "Языки",
    },
    "en": {
        "file": "research-en.html", "home": "en.html", "page_title": "Research publications",
        "description": "AlessandroCryptoLAB research library. The Portfolio That Manages Itself — Alexander Bushtets, corrected final Russian edition, 2026.",
        "back": "Back to home", "intro": "AlessandroCryptoLAB publications on financial engineering, analytics and decision systems.",
        "author_label": "Author", "edition": "Corrected final edition", "language": "Russian original", "pages": "454 pages",
        "abstract_label": "Abstract", "abstract": "The book presents a concept for autonomous management of an options portfolio. It examines the assessment of returns, risk, margin and liquidity, and the modelling of decisions for the portfolio as a whole.",
        "read": "Read PDF", "download": "Download PDF", "note": "The PDF is the original corrected final Russian edition and has not been machine translated.",
        "cover_alt": "Cover of the Russian-language book Портфель, который управляет собой", "footer": "Research publication. Not investment advice.",
        "languages_label": "Languages",
    },
    "it": {
        "file": "research-it.html", "home": "it.html", "page_title": "Pubblicazioni di ricerca",
        "description": "Biblioteca di ricerca AlessandroCryptoLAB. Портфель, который управляет собой — edizione finale corretta in russo di Александр Буштец, 2026.",
        "back": "Torna alla home", "intro": "Pubblicazioni AlessandroCryptoLAB su ingegneria finanziaria, analisi e sistemi decisionali.",
        "author_label": "Autore", "edition": "Edizione finale corretta", "language": "Originale in russo", "pages": "454 pagine",
        "abstract_label": "Sinossi", "abstract": "Il libro presenta un concetto di gestione autonoma di un portafoglio di opzioni. Esamina la valutazione di rendimento, rischio, margine e liquidità, oltre alla simulazione delle decisioni per il portafoglio nel suo insieme.",
        "read": "Leggi il PDF", "download": "Scarica il PDF", "note": "Il PDF è l'edizione finale corretta originale in russo e non è stato tradotto automaticamente.",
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
  <link rel="stylesheet" href="assets/research.css?v=research-library-001">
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
        <p class="publication-edition">{escape(item['edition'])} <span>·</span> PDF <span>·</span> {escape(item['pages'])} <span>·</span> {escape(item['language'])}</p>
        <h3>{escape(item['abstract_label'])}</h3>
        <p class="publication-abstract">{escape(item['abstract'])}</p>
        <div class="publication-actions"><a class="primary-cta" href="{PDF}" target="_blank" rel="noopener noreferrer" type="application/pdf">{escape(item['read'])}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a><a class="secondary-cta" href="{PDF}" download="{DOWNLOAD_NAME}" type="application/pdf">{escape(item['download'])}</a></div>
        <p class="publication-note">{escape(item['note'])}</p>
      </div>
    </article>
  </main>
  <footer class="library-footer"><span>AlessandroCryptoLAB · FINANCIAL RESEARCH CENTER</span><span>{escape(item['footer'])}</span></footer>
</div>
</body>
</html>
'''
    (ROOT / item["file"]).write_text(page, encoding="utf-8")
