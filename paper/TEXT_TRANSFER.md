# Перенос авторского текста в LaTeX

Сгенерировано `python -m src.paper_text_transfer`. Документ автора — `paper/source/diss1_2026-12-08.md`; текст статьи — `paper/sections/*.tex` (в порядке `\input` в `paper/main.tex`); номера `\ref` — из `paper/main.aux`, порядок литературы в PDF — из `paper/main.bbl`.

**Итог: текст совпадает.**

Обе стороны приводятся к тексту: в LaTeX `\numsrc` → значение, `\cite` → ключи, `\ref` → номер, команды оформления (`\emph`, `\texttt`, `$…$`, `\,`, `~`, ``` `` '' ```, `---`, `--`) → текст, сноска — отдельной частью; в Markdown убираются экранирование и пометки курсива, `[n]` → ключ записи `refs.bib` с тем же названием. Кавычки выпрямляются, пробелы любого вида — один пробел. Затем текст каждой части сравнивается по предложениям, ячейки таблиц — по одной.

## Литература: номер в документе — ключ (по названию) — номер в PDF

| [n] в документе | ключ `refs.bib` по названию | [n] в PDF | название |
|---|---|---|---|
| 1 | `smith2015cure` | 1 | Is the cure worse than the disease? Overfitting in automated program r |
| 2 | `xiong2018patch` | 2 | Identifying patch correctness in test-based program repair |
| 3 | `jimenez2024swebench` | 3 | SWE-bench: Can Language Models Resolve Real-World GitHub Issues? |
| 4 | `openai2024sweverified` | 4 | Introducing SWE-bench Verified |
| 5 | `shi2026hardissue` | 5 | Hard Issue, Weak Model, or Bad Run? Rethinking Failure Prediction for  |
| 6 | `esfandyaridoulabi2026disentangling` | 6 | Disentangling Task Difficulty from Run-Level Failure in Agent Failure  |
| 7 | `assertkth2026artifacts` | 7 | agentic-evals-artifacts |
| 8 | `minisweagent2025` | 9 ← | mini-SWE-agent |
| 9 | `yang2024sweagent` | 10 ← | SWE-agent: Agent-Computer Interfaces Enable Automated Software Enginee |
| 10 | `swebench2026bashonly` | 8 ← | SWE-bench Leaderboards: Bash Only |
| 11 | `bjarnason2026randomness` | 11 | On Randomness in Agentic Evals |
| 12 | `pedregosa2011sklearn` | 12 | Scikit-learn: Machine Learning in Python |
| 13 | `fawcett2006roc` | 13 | An introduction to ROC analysis |
| 14 | `nakagawa2013r2` | 14 | A general and simple method for obtaining R² from generalized linear m |
| 15 | `efron1979bootstrap` | 15 | Bootstrap Methods: Another Look at the Jackknife |
| 16 | `salton1988tfidf` | 16 | Term-weighting approaches in automatic text retrieval |
| 17 | `valsai2026swebench` | 17 | SWE-bench Verified Leaderboard and Methodology |
| 18 | `swebench2025issue484` | 18 | \[Dataset & Code Fix\] Resolve gold patch validation failures caused b |
| 19 | `wang2020apca` | 19 | Automated patch correctness assessment: How far are we? |
| 20 | `tian2020representation` | 20 | Evaluating representation learning of code changes for predicting patc |
| 21 | `mehtiyev2026beyond` | 21 | Beyond Resolution Rates: Behavioral Drivers of Coding Agent Success an |
| 22 | `kaddour2026agentic` | 22 | Agentic Uncertainty Reveals Agentic Overconfidence |
| 23 | `khullar2026selfattribution` | 23 | Self-Attribution Bias: When AI Monitors Go Easy on Themselves |
| 24 | `huang2026insecure` | 24 | Language Models Are “Insecure” Reporters |
| 25 | `chen2026agenttests` | 25 | Rethinking the Value of Agent-Generated Tests for LLM-Based Software E |
| 26 | `jain2025r2egym` | 26 | R2E-Gym: Procedural Environments and Hybrid Verifiers for Scaling Open |

Записей в документе: 26; найдено по названию: 26; номер в PDF другой: 3 ([8], [9], [10]).
Ссылки сравниваются по ключам, не по номерам: IEEEtran нумерует литературу по первому упоминанию в тексте, поэтому номер в PDF (←) может отличаться от номера в документе.

## Части

| часть | предложений в документе | предложений в LaTeX | ячеек таблиц | итог |
|---|---|---|---|---|
| Title | 2 | 2 | 0 | совпало |
| Authors | 1 | 1 | 0 | совпало |
| Abstract | 10 | 10 | 0 | совпало |
| Index Terms | 1 | 1 | 0 | совпало |
| I. Introduction | 31 | 31 | 0 | совпало |
| II. Data and protocol / A. Problem Formulation and Data | 23 | 23 | 0 | совпало |
| II. Data and protocol / B. Methodology | 45 | 45 | 0 | совпало |
| III. Decomposition | 24 | 24 | 35 | совпало |
| IV. Attempt Level | 29 | 29 | 0 | совпало |
| V. The Agent's Words | 19 | 19 | 28 | совпало |
| VI. Transfer and Limitations | 13 | 13 | 0 | совпало |
| VII. Discussion | 14 | 14 | 0 | совпало |
| VIII. Related Work | 25 | 25 | 0 | совпало |
| IX. Conclusion | 7 | 7 | 0 | совпало |
| Data and Code Availability | 2 | 2 | 0 | совпало |
| Acknowledgment | 8 | 8 | 0 | совпало |
| Сноски | 1 | 1 | — | совпало |

## Допустимые расхождения (согласованы с автором)

- нет

## Прочие расхождения

- нет

