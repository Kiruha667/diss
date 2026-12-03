# Сборка статьи

Сгенерировано `python -m src.paper_build` 2026-12-03: `latexmk -gg -pdf` в `paper/` (полная сборка с нуля). Инструменты: pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026); latexmk John Collins, 8 November 2026. Version 4.89. PDF (`paper/main.pdf`) в git не добавляется.

**Итог: собрано, замечаний нет.**

- Код выхода latexmk: 0.
- Страниц: 5 (224 КБ); объём по плану — 6.0 с. вместе с заголовком, аннотацией и литературой (`paper_kit/11_paper_outline.md`).
- Переполнения боксов (Overfull): 0; недозаполнения (Underfull): 7.
- Неразрешённые ссылки (\ref): 0; цитаты (\cite): 0; нужен повторный проход: нет.
- BibTeX: ошибок 0, предупреждений 0.
- Ошибки LaTeX: 0; прочие предупреждения LaTeX и пакетов: 0.

## Underfull

- `sections/00_front.tex`: \hbox (badness 4403) in paragraph at lines 9--11
- `sections/02_data.tex`: \hbox (badness 3792) in paragraph at lines 33--36
- `sections/03_decomposition.tex`: \hbox (badness 7925) in paragraph at lines 30--31
- `sections/03_decomposition.tex`: \hbox (badness 5681) in paragraph at lines 30--31
- `sections/04_attempt_level.tex`: \hbox (badness 3713) in paragraph at lines 35--1
- `sections/04_attempt_level.tex`: \hbox (badness 3281) in paragraph at lines 35--1
- `sections/04_attempt_level.tex`: \hbox (badness 1997) in paragraph at lines 8--9

