# Перенос авторского текста в LaTeX

Сгенерировано `python -m src.paper_text_transfer`. Документ автора — `paper/source/doc_copy_2026-12-11.md`; текст статьи — `paper/sections/*.tex` (в порядке `\input` в `paper/main.tex`); номера `\ref` — из `paper/main.aux`, порядок литературы в PDF — из `paper/main.bbl`.

**Итог: текст совпадает; допустимых: 3.**

Обе стороны приводятся к тексту: в LaTeX `\numsrc` → значение, `\cite` → ключи, `\ref` → номер, команды оформления (`\emph`, `\texttt`, `$…$`, `\,`, `~`, ``` `` '' ```, `---`, `--`) → текст, сноска — отдельной частью; в Markdown убираются экранирование и пометки курсива, `[n]` → ключ записи `refs.bib` с тем же названием. Кавычки выпрямляются, пробелы любого вида — один пробел. Затем текст каждой части сравнивается по предложениям, ячейки таблиц — по одной.

## Литература: номер в документе — ключ (по названию) — номер в PDF

| [n] в документе | ключ `refs.bib` по названию | [n] в PDF | название |
|---|---|---|---|
| 1 | `smith2015cure` | 1 | Is the cure worse than the disease? Overfitting in automated program r |
| 2 | `xiong2018patch` | 2 | Identifying patch correctness in test-based program repair |
| 3 | `jimenez2024swebench` | 3 | SWE-bench: Can language models resolve real-world GitHub issues? |
| 4 | `openai2024sweverified` | 4 | Introducing SWE-bench Verified |
| 5 | `shi2026hardissue` | 5 | Hard issue, weak model, or bad run? Rethinking failure prediction for  |
| 6 | `esfandyaridoulabi2026disentangling` | 6 | Disentangling task difficulty from run-level failure in agent failure  |
| 7 | `wang2020apca` | 7 | Automated patch correctness assessment: How far are we? |
| 8 | `tian2020representation` | 8 | Evaluating representation learning of code changes for predicting patc |
| 9 | `mehtiyev2026beyond` | 9 | Beyond resolution rates: Behavioral drivers of coding agent success an |
| 10 | `kaddour2026agentic` | 10 | Agentic uncertainty reveals agentic overconfidence |
| 11 | `khullar2026selfattribution` | 11 | Self-attribution bias: When AI monitors go easy on themselves |
| 12 | `huang2026insecure` | 12 | Language models are ‘insecure’ reporters |
| 13 | `chen2026agenttests` | 13 | Rethinking the value of agent-generated tests for LLM-based software e |
| 14 | `jain2025r2egym` | 14 | R2E-Gym: Procedural environments and hybrid verifiers for scaling open |
| 15 | `swebench2026bashonly` | 15 | SWE-bench leaderboards: Bash only |
| 16 | `minisweagent2025` | 16 | mini-SWE-agent |
| 17 | `yang2024sweagent` | 17 | SWE-agent: Agent-computer interfaces enable automated software enginee |
| 18 | `assertkth2026artifacts` | 18 | agentic-evals-artifacts |
| 19 | `bjarnason2026randomness` | 19 | On randomness in agentic evals |
| 20 | `pedregosa2011sklearn` | 20 | Scikit-learn: Machine learning in Python |
| 21 | `fawcett2006roc` | 21 | An introduction to ROC analysis |
| 22 | `nakagawa2013r2` | 22 | A general and simple method for obtaining R² from generalized linear m |
| 23 | `efron1979bootstrap` | 23 | Bootstrap methods: Another look at the jackknife |
| 24 | `salton1988tfidf` | 24 | Term-weighting approaches in automatic text retrieval |
| 25 | `valsai2026swebench` | 25 | SWE-bench Verified leaderboard and methodology |
| 26 | `swebench2025issue484` | 26 | \[Dataset & code fix\] Resolve gold patch validation failures caused b |

Записей в документе: 26; найдено по названию: 26; номер в PDF другой: 0.
Ссылки сравниваются по ключам, не по номерам: IEEEtran нумерует литературу по первому упоминанию в тексте, поэтому номер в PDF (←) может отличаться от номера в документе.

## Замены оформления (до сравнения)

- **ф1: «non-empty» → «nonempty»** — предложений и ячеек: 5
  - «The main sample contains 7 732 submitted non-empty patches on 500 tasks.»
  - «For transfer we held out 984 submitted runs with non-empty patches from Claude Opus 4.5 (high reasoning effort) and Claude Opus 4.6.»
  - «Table I compares predictors on the 7 732 submissions with non-empty patches.»
  - «[TABLE I] Predictors of unresolved outcomes among submitted non-empty patches.»
  - «The structure analysis defines finishing by a last agent message without a tool call; elicitation requires a non-empty final message, yielding 1 475 rather than 1 493 devstral-2512 pairs.»

## Части

| часть | предложений в документе | предложений в LaTeX | ячеек таблиц | итог |
|---|---|---|---|---|
| Title | 1 | 1 | 0 | совпало |
| Authors | 1 | 1 | 0 | совпало (кроме 1 допустимых) |
| Abstract | 11 | 11 | 0 | совпало |
| Index Terms | 1 | 1 | 0 | совпало |
| I. Introduction | 28 | 28 | 0 | совпало |
| II. Related Work | 25 | 25 | 0 | совпало |
| III. Methods / A. Problem Formulation and Data | 23 | 23 | 0 | совпало |
| III. Methods / B. Features and Predictors | 10 | 10 | 0 | совпало |
| III. Methods / C. Evaluation Protocol | 39 | 38 | 0 | совпало (кроме 1 допустимых) |
| IV. Results and Discussion / A. Sources of the Pooled Signal | 26 | 26 | 35 | совпало |
| IV. Results and Discussion / B. Attempt-Level Discrimination | 26 | 26 | 0 | совпало |
| IV. Results and Discussion / C. The Agent's Words | 19 | 19 | 28 | совпало |
| IV. Results and Discussion / D. Transfer to New Models and Log Formats | 6 | 6 | 0 | совпало |
| IV. Results and Discussion / E. Interpretation, Limitations, and Future Work | 23 | 23 | 0 | совпало |
| V. Conclusion | 6 | 6 | 0 | совпало |
| Acknowledgment | 8 | 7 | 0 | совпало (кроме 1 допустимых) |
| Сноски | 1 | 1 | — | совпало |

## Допустимые расхождения (согласованы с автором)

- п. 7, авторы; ф2, один блок с общей аффилиацией, Authors: документ «[TODO: authors — 1st author: given name surname, dept., Astana IT University, Astana, Kazakhstan, email, ORCID; 2nd author: the same]» → LaTeX «Kirill Selivankin, Assel Yerbolova School of Artificial Intelligence and Data Science Astana IT University Astana, Kazakhstan 263063@astanait.edu.kz, a.yerbolova@astanait.edu.kz»
- п. 7, URL репозитория, III. Methods / C. Evaluation Protocol: документ «The project repository contains the analysis code, protocols committed before the corresponding analyses, reports, and feature tables. [TODO: repository URL, anonymized if the review is double-blind]» → LaTeX «The project repository contains the analysis code, protocols committed before the corresponding analyses, reports, and feature tables: https://github.com/Kiruha667/agent-completion-veracity.»
- п. 7, пометка о политике ИИ удалена, Acknowledgment: документ «[TODO: align with the conference AI policy]» → LaTeX «—»

## Прочие расхождения

- нет

