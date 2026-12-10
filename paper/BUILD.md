# Сборка статьи

Сгенерировано `python -m src.paper_build` 2026-12-10: `latexmk -gg -pdf` в `paper/` (полная сборка с нуля). Инструменты: pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026); latexmk John Collins, 8 November 2026. Version 4.89; Ghostscript 10.08.0. PDF (`paper/main.pdf`) в git не добавляется.

**Итог: собрано, замечаний нет.**

- Код выхода latexmk: 0.
- Страниц: 6 (221 КБ); объём по плану — 6.0 с. вместе с заголовком, аннотацией и литературой (`paper_kit/11_paper_outline.md`); предел шаблона IEEE DG 2027 — 6 с.
- Формат страниц (MediaBox, pt): 0 0 595 842 — A4.
- Текст вне полосы набора: шапка на стр. 1 — 2 строк(и); прочих строк — 0; номеров страниц — 0.
- Колонки последней страницы: левая — 34 строк, низ на 355 pt; правая — 34 строк, низ на 346 pt; разница 9 pt — выровнены (допуск 12 pt).
- Переполнения боксов (Overfull): 0; недозаполнения (Underfull): 5.
- Неразрешённые ссылки (\ref): 0; цитаты (\cite): 0; нужен повторный проход: нет.
- BibTeX: ошибок 0, предупреждений 0.
- Ошибки LaTeX: 0; прочие предупреждения LaTeX и пакетов: 0.

## Underfull

- `sections/04b_attempt_level.tex`: \hbox (badness 10000) in paragraph at lines 37--5
- `sections/04b_attempt_level.tex`: \hbox (badness 3872) in paragraph at lines 37--5
- `sections/04b_attempt_level.tex`: \hbox (badness 1715) in paragraph at lines 37--5
- `sections/04b_attempt_level.tex`: \hbox (badness 4341) in paragraph at lines 37--5
- `sections/04e_interpretation.tex`: \vbox (badness 4328) has occurred while \output is active []

