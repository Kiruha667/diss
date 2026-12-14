# Перенос авторского текста в LaTeX

Сгенерировано `python -m src.paper_text_transfer`. Документ автора — `paper/source/doc_copy_2026-12-11.md`; текст статьи — `paper/sections/*.tex` (в порядке `\input` в `paper/main.tex`); номера `\ref` — из `paper/main.aux`, порядок литературы в PDF — из `paper/main.bbl`.

**Итог: расхождений: 23; допустимых: 2.**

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
| I. Introduction | 28 | 23 | 0 | расхождения |
| II. Related Work | 25 | 21 | 0 | расхождения |
| III. Methods / A. Problem Formulation and Data | 23 | 25 | 0 | расхождения |
| III. Methods / B. Features and Predictors | 10 | 15 | 0 | расхождения |
| III. Methods / C. Evaluation Protocol | 39 | 61 | 0 | расхождения (кроме 1 допустимых) |
| IV. Results and Discussion / A. Sources of the Pooled Signal | 26 | 26 | 35 | расхождения |
| IV. Results and Discussion / B. Attempt-Level Discrimination | 26 | 26 | 0 | расхождения |
| IV. Results and Discussion / C. The Agent's Words | 19 | 19 | 28 | расхождения |
| IV. Results and Discussion / D. Transfer to New Models and Log Formats | 6 | 6 | 0 | совпало |
| IV. Results and Discussion / E. Interpretation, Limitations, and Future Work | 23 | 23 | 0 | совпало |
| V. Conclusion | 6 | 6 | 0 | совпало |
| Acknowledgment | 8 | 2 | 0 | расхождения |
| Сноски | 1 | 1 | — | совпало |

## Допустимые расхождения (согласованы с автором)

- п. 7, авторы; ф2, один блок с общей аффилиацией, Authors: документ «[TODO: authors — 1st author: given name surname, dept., Astana IT University, Astana, Kazakhstan, email, ORCID; 2nd author: the same]» → LaTeX «Kirill Selivankin, Assel Yerbolova School of Artificial Intelligence and Data Science Astana IT University Astana, Kazakhstan 263063@astanait.edu.kz, a.yerbolova@astanait.edu.kz»
- п. 7, URL репозитория, III. Methods / C. Evaluation Protocol: документ «The project repository contains the analysis code, protocols committed before the corresponding analyses, reports, and feature tables. [TODO: repository URL, anonymized if the review is double-blind]» → LaTeX «The project repository contains the analysis code, protocols committed before the corresponding analyses, reports, and feature tables: https://github.com/Kiruha667/agent-completion-veracity.»

## Прочие расхождения

### I. Introduction

- в документе: «Findings.» «In the highest-risk tenth, the failure rate is 1.89 times the base rate (precision 0.603 [0.542; 0.658]), yet replacing length with structure changes the pooled area under the receiver operating characteristic curve (AUROC) by just +0.003 [−0.003; +0.009] when model identity is kept.» «For pairs of finished attempts, the interval includes chance in each setting (AUROC 0.510 [0.459; 0.557] for devstral-2512 under within-setting training) and excludes it across both settings only under pooled training.» «Overall, we detected success claims at similar rates across outcomes, while devstral-2512's stated probability gave a weak signal on all finished pairs (AUROC 0.551 [0.520; 0.584]) that pairs with only new answers did not confirm.» «We found no measurable loss in AUROC on held-out models using the same log format, but AUROC fell across formats, where the models also differed.»
  в LaTeX: —

### II. Related Work

- в документе: «Empirical comparisons cover both static and dynamic methods [wang2020apca].»
  в LaTeX: —
- в документе: «It neither runs additional tests nor uses a reference patch.» «The hidden tests provide the outcome against which we evaluate its score.»
  в LaTeX: —
- в документе: «Our pooled comparison also finds no measurable gain from replacing length with structure when model identity is kept (Section IV-A).»
  в LaTeX: —

### III. Methods / A. Problem Formulation and Data

- в документе: —
  в LaTeX: «Table I lists the combinations, settings, and held-out models.» «[TABLE I] Agent–model combinations and settings»
- таблицы, строка таблицы: документ ['0'] / LaTeX ['1']

### III. Methods / B. Features and Predictors

- в документе: —
  в LaTeX: «For a log τ the predicted risk and the fitted coefficients are» «equation aligned r()&=(w^ z()+b), (u)=(1+e^-u)^-1, ( w, b)&=_w,b12 w^ w-C_iT_i, _i&=y_i r(_i)+(1-y_i)(1- r(_i)), aligned» «equation where z(τ) is the feature vector of τ standardized with the mean and standard deviation of the training fold \mathcalT, y_i marks an unresolved outcome of run i, and the intercept b is not penalized.»
- в документе: —
  в LaTeX: «Fig. 1 summarizes the pipeline.» «[Fig. 1] From the log of a submitted run to its risk score and the evaluation of that score.»

### III. Methods / C. Evaluation Protocol

- в документе: —
  в LaTeX: «For a run of combination m on task x,» «equation D(x,m)=1|R|_i Ry_i,» «equation where R=\i: x_i=x,\ b(m_i)\neq b(m)\ and b(m) is the model of m without the suffix @high, so the runs of that model in both scaffold generations are left out together with the run itself.»
- в документе: —
  в LaTeX: «We measure ranking by the area under the receiver operating characteristic curve (AUROC).»
- в документе: —
  в LaTeX: «For a set \mathcalP of pairs (i,j) in which run i is unresolved and run j resolved,» «equation A(P)=1|P|_(i,j)P([ r_i> r_j]+12[ r_i= r_j]),» «equation where [\cdot] is one if the condition holds and zero otherwise.» «Pooled AUROC uses all such pairs, within-task AUROC those with x_i=x_j, and within-unit AUROC those with x_i=x_j and m_i=m_j, where m is the setting for repeated runs.» «The pairs of all tasks or units form one pool, so each contributes in proportion to its number of pairs.»
- в документе: —
  в LaTeX: «With n runs, budget K=\lceil qn\rceil, and v the K-th highest risk,» «equation aligned h&=_i: r_i>vy_i+(K-n_>v) y_=v, P@q&=h/K, R@q=h/_i y_i, aligned» «equation where n_>v counts runs with risk above v and \bar y_=v is the unresolved share among runs tied at v.» «We report precision@10% and recall@10%, with q a tenth.»
- в документе: —
  в LaTeX: «For units u\in U with subsets \mathcalS_u, the change against a random submitted attempt is» «equation =1|U|_u U1|S_u|_SS_u( s(_i S^+ r_i)- s(S^+)),» «equation where s_i marks a resolved attempt, S^+ holds the submitted attempts of S, and \bar s averages s over a set, over tied minima in the first term.» «A subset without submitted attempts contributes zero.»
- в документе: —
  в LaTeX: «For attempt \ell of setting m on task x,» «equation gathered logit(y_xm=1)=_m+a_x+c_xm, a_xN(0,_a^2), c_xmN(0,_c^2), V=V_+_a^2+_c^2+^2/3, V_=_m w_m(_m-)^2, gathered» «equation where w_m is the share of attempts from setting m, \bar\mu=\sum_m w_m\mu_m, and the last term of V is the variance of the standard logistic distribution, the attempt component.» «A component's share is its variance divided by V.» «We fit the model by maximum likelihood with Gauss–Hermite quadrature over a_x and c_xm.» «Fitted to one setting, the model has a single task effect, and the attempt share is the logistic variance over its sum with the variance of that effect.»

### IV. Results and Discussion / A. Sources of the Pooled Signal

- в документе: «Table I compares predictors on the 7 732 submissions with nonempty patches.»
  в LaTeX: «Table II compares predictors on the 7 732 submissions with nonempty patches.»
- в документе: «[TABLE I] Predictors of unresolved outcomes among submitted nonempty patches.» «[TABLE I] D estimates task difficulty from other models' outcomes on that task.» «[TABLE I] M identifies the model, N is the log-transformed step count defined in Section III-B, LEN contains length features, and S describes trajectory structure.» «[TABLE I] Precision and recall use the highest-risk tenth.» «[TABLE I] Bootstrap intervals resample tasks.»
  в LaTeX: «[TABLE II] Predictors of unresolved outcomes among submitted nonempty patches.» «[TABLE II] D estimates task difficulty from other models' outcomes on that task.» «[TABLE II] M identifies the model, N is the log-transformed step count defined in Section III-B, LEN contains length features, and S describes trajectory structure.» «[TABLE II] Precision and recall use the highest-risk tenth.» «[TABLE II] Bootstrap intervals resample tasks.»
- в документе: «M+S, the main model, reaches a pooled AUROC of 0.678 [0.653; 0.701] (Table I).»
  в LaTeX: «M+S, the main model, reaches a pooled AUROC of 0.678 [0.653; 0.701] (Table II).»
- в документе: «M+LEN gives similar precision (Table I), so the larger set of structural features is not needed to obtain this level of precision here.»
  в LaTeX: «M+LEN gives similar precision (Table II), so the larger set of structural features is not needed to obtain this level of precision here.»

### IV. Results and Discussion / B. Attempt-Level Discrimination

- в документе: «[Fig. 1] Within-unit AUROC for repeated attempts by devstral-2512 and Qwen3-32B on ASSERT-KTH.» «[Fig. 1] Finished pairs contain two attempts that ended with a final agent message and no tool call.» «[Fig. 1] Across both settings, structure alone gave an AUROC of 0.534 [0.503; 0.563] on finished pairs with pooled training and 0.503 [0.471; 0.533] with within-setting training.» «[Fig. 1] Intervals resample units and do not adjust for multiple comparisons.» «Once both attempts have finished, structure alone gives at most a weak indication of which one succeeded (Fig. 1).»
  в LaTeX: «[Fig. 2] Within-unit AUROC for repeated attempts by devstral-2512 and Qwen3-32B on ASSERT-KTH.» «[Fig. 2] Finished pairs contain two attempts that ended with a final agent message and no tool call.» «[Fig. 2] Across both settings, structure alone gave an AUROC of 0.534 [0.503; 0.563] on finished pairs with pooled training and 0.503 [0.471; 0.533] with within-setting training.» «[Fig. 2] Intervals resample units and do not adjust for multiple comparisons.» «Once both attempts have finished, structure alone gives at most a weak indication of which one succeeded (Fig. 2).»

### IV. Results and Discussion / C. The Agent's Words

- в документе: «Within a model, claims were slightly more frequent in resolved runs (Table II).»
  в LaTeX: «Within a model, claims were slightly more frequent in resolved runs (Table III).»
- в документе: «Claude proposed the message labels used to calculate the corrected estimates in Table II.»
  в LaTeX: «Claude proposed the message labels used to calculate the corrected estimates in Table III.»
- в документе: «[TABLE II] Detected claims, corrected estimates, and elicited confidence.» «[TABLE II] For detected claims, the table gives percentage-point differences in the main sample.» «[TABLE II] The corrected estimates are differences of proportions from the message audit, which included submissions with empty patches.» «[TABLE II] The strict definition requires an explicit statement about the result.» «[TABLE II] The broad definition also accepts approval of the agent's own work.» «[TABLE II] Rows for elicited confidence report within-unit AUROC or differences in AUROC for finished devstral-2512 pairs.»
  в LaTeX: «[TABLE III] Detected claims, corrected estimates, and elicited confidence.» «[TABLE III] For detected claims, the table gives percentage-point differences in the main sample.» «[TABLE III] The corrected estimates are differences of proportions from the message audit, which included submissions with empty patches.» «[TABLE III] The strict definition requires an explicit statement about the result.» «[TABLE III] The broad definition also accepts approval of the agent's own work.» «[TABLE III] Rows for elicited confidence report within-unit AUROC or differences in AUROC for finished devstral-2512 pairs.»

### Acknowledgment

- в документе: «The first author conceived the study, formulated the research questions, designed the experiments, and made the final decisions on data inclusion and interpretation.» «The first author carried out all human annotation for the success-claim audit.» «Section IV-C describes the labels used for the corrected estimates in Table II.» «The first author led the writing of the manuscript and determined how to present and interpret the findings.» «Claude (Anthropic) and GPT (OpenAI) helped develop experimental protocols, implement and run the analyses, and check reported values against script outputs.» «The first author used both tools to draft and revise passages in the Abstract, Introduction, Related Work, Methods, Results and Discussion, and Conclusion.» «The authors take full responsibility for the final text and results.» «[TODO: align with the conference AI policy]»
  в LaTeX: «The authors used Claude (Anthropic) and GPT (OpenAI) to assist with implementing the analysis scripts, checking reported values, and drafting and revising text in the Abstract, Introduction, Related Work, Methods, Results and Discussion, and Conclusion.» «The authors conceived the study, verified all code and outputs, and take full responsibility for the final text and results.»

