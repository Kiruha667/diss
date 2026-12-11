# Текст статьи: изменения против `fefcdfd`

Сгенерировано `python -m src.paper_text_transfer --against fefcdfd`. Сравнивается текст `paper/sections/*.tex` (в порядке `\input`) с `paper/` ревизии `fefcdfd` (извлечена `git archive` и собрана во временной папке ради номеров `\ref`). Обе стороны приводятся к тексту так же, как в `paper/TEXT_TRANSFER.md`; `\cite` → ключи по алфавиту (номера литературы сменились вместе с порядком разделов). Предложения сопоставляются независимо от раздела, поэтому перенос текста расхождением не считается; заголовки — строки «§ …». Каждое оставшееся расхождение должно быть одним из намеренных изменений (`CHANGES` в `src/paper_text_transfer.py`) с номером пункта задачи IEEE DG 2027 от 10.12.2026: 1 — оформление, 2 — название, 3 — аннотация и предложение об AUROC `M+S`, 4 — сокращения, 5 — структура; 7 — финальные поля (авторы, URL репозитория, ни одного TODO); задача от 11.12.2026: 11.12/1 — правки автора по документу `paper/source/doc_copy_2026-12-11.md` (`refs.bib` — в таблице литературы ниже); задача об оформлении от 11.12.2026: ф1 — «nonempty» без дефиса (замена применяется к прежнему тексту до сравнения, см. «Замены оформления»), ф2 — один блок авторов с общей аффилиацией. Сверка с документом автора — `paper/TEXT_TRANSFER.md`.

**Итог: всё сходится.**

- Предложений и заголовков: было 268, стало 266; общих 226; перенесено в другой раздел (предложений): 184.
- Намеренных изменений: 28 из 28; не найдено в тексте: 0; неучтённых: было 0, стало 0; ячеек таблиц изменено: 0.

## Перенос между разделами

| было | стало | предложений |
|---|---|---|
| I. Introduction | II. Related Work | 1 |
| II. Data and protocol / A. Problem Formulation and Data | III. Methods / A. Problem Formulation and Data | 22 |
| II. Data and protocol / B. Methodology | III. Methods / B. Features and Predictors | 10 |
| II. Data and protocol / B. Methodology | III. Methods / C. Evaluation Protocol | 33 |
| III. Decomposition | IV. Results and Discussion / A. Sources of the Pooled Signal | 20 |
| IV. Attempt Level | IV. Results and Discussion / B. Attempt-Level Discrimination | 23 |
| V. The Agent's Words | IV. Results and Discussion / C. The Agent's Words | 18 |
| VI. Transfer and Limitations | IV. Results and Discussion / D. Transfer to New Models and Log Formats | 6 |
| VI. Transfer and Limitations | IV. Results and Discussion / E. Interpretation, Limitations, and Future Work | 7 |
| VII. Discussion | IV. Results and Discussion / E. Interpretation, Limitations, and Future Work | 14 |
| VIII. Related Work | II. Related Work | 23 |
| IX. Conclusion | V. Conclusion | 6 |
| IX. Conclusion | IV. Results and Discussion / E. Interpretation, Limitations, and Future Work | 1 |

## Замены оформления (до сравнения)

- **ф1: «non-empty» → «nonempty»** — предложений и ячеек: 5
  - «The main sample contains 7 732 submitted non-empty patches on 500 tasks.»
  - «For transfer we held out 984 submitted runs with non-empty patches from Claude Opus 4.5 (high reasoning effort) and Claude Opus 4.6.»
  - «Table I compares predictors on the 7 732 submissions with non-empty patches.»
  - «[TABLE I] Predictors of unresolved outcomes among submitted non-empty patches.»
  - «The structure analysis defines finishing by a last agent message without a tool call; elicitation requires a non-empty final message, yielding 1 475 rather than 1 493 devstral-2512 pairs.»

## Намеренные изменения

- **п. 1, 7; ф2, авторы: блок шаблона, заполнен (без ORCID); один блок с общей аффилиацией**
  было: «[TODO: authors]»
  стало: «Kirill Selivankin, Assel Yerbolova School of Artificial Intelligence and Data Science Astana IT University Astana, Kazakhstan 263063@astanait.edu.kz, a.yerbolova@astanait.edu.kz»
- **п. 7, доступность данных и кода: URL репозитория вместо TODO**
  было: «The project repository contains the analysis code, protocols committed before the corresponding analyses, reports, and feature tables.» «[TODO: repository URL, anonymized if the review is double-blind]»
  стало: «The project repository contains the analysis code, protocols committed before the corresponding analyses, reports, and feature tables: https://github.com/Kiruha667/agent-completion-veracity.»
- **п. 7, благодарность: удалена пометка о политике ИИ**
  было: «[TODO: align with the conference AI policy]»
  стало: —
- **п. 1, ключевые слова через точку с запятой (Keywords вместо Index Terms)**
  было: «Coding agents, trajectories, triage, self-assessment, transfer»
  стало: «coding agents; trajectories; triage; self-assessment; transfer»
- **п. 2; 11.12/1, название без символов; затем название из документа автора**
  было: «Can We Trust 'Done'?» «What a Coding Agent's Trajectory Says About Its Submitted Patch—and What It Does Not»
  стало: «Predicting Patch Outcomes from Coding Agent Trajectories on SWE-bench Verified»
- **п. 3, аннотация, второе предложение: добавлен AUROC M+S; precision и лифт — обычными числами**
  было: «In the highest-risk tenth, a score based on model identity and trajectory structure reaches precision 0.603 [0.542; 0.658], a lift of 1.89 over the base rate.»
  стало: «A score based on model identity and trajectory structure reaches a pooled area under the receiver operating characteristic curve (AUROC) of 0.678; in the highest-risk tenth, its precision is 0.603, 1.89 times the base rate.»
- **п. 3, аннотация: интервал и знаки убраны; AUROC расшифрован в предыдущем предложении**
  было: «With model identity kept, replacing length with structure changes the area under the receiver operating characteristic curve (AUROC) by +0.003 [−0.003; +0.009].»
  стало: «With model identity kept, replacing length with structure changes AUROC by 0.003.»
- **п. 3; 11.12/1, аннотация: интервал убран; затем два предложения из документа автора (Qwen3-32B назван)**
  было: «With a separate predictor trained for each agent model, AUROC for finished retries of the same task is 0.510 [0.459; 0.557] for devstral-2512, and both models' intervals include chance.»
  стало: «When we trained a separate predictor for each agent model, the intervals for ranking finished retries of the same task included chance for both devstral-2512 and Qwen3-32B.» «For devstral-2512, AUROC was 0.510.»
- **п. 3, аннотация: интервал убран**
  было: «Asked how likely its patch was to pass, devstral-2512 reached AUROC 0.551 [0.520; 0.584] on all finished pairs.»
  стало: «Asked how likely its patch was to pass, devstral-2512 reached AUROC 0.551 on all finished pairs.»
- **п. 3, результаты (IV-A): предложение об AUROC M+S перед «For a reviewer who can inspect a tenth of submissions»**
  было: —
  стало: «M+S, the main model, reaches a pooled AUROC of 0.678 [0.653; 0.701] (Table I).»
- **п. 4, AUROC расшифрован при первом упоминании в тексте (введение, Findings)**
  было: «In the highest-risk tenth, the failure rate is 1.89 times the base rate (precision 0.603 [0.542; 0.658]), yet replacing length with structure changes pooled AUROC by just +0.003 [−0.003; +0.009] when model identity is kept.»
  стало: «In the highest-risk tenth, the failure rate is 1.89 times the base rate (precision 0.603 [0.542; 0.658]), yet replacing length with structure changes the pooled area under the receiver operating characteristic curve (AUROC) by just +0.003 [−0.003; +0.009] when model identity is kept.»
- **п. 4, TF-IDF расшифрован при первом упоминании**
  было: «We also added TF-IDF features [salton1988tfidf] to M+S.»
  стало: «We also added term frequency–inverse document frequency (TF-IDF) features [salton1988tfidf] to M+S.»
- **п. 5, введение: абзац о Shi и Assunção и EsfandyariDoulabi et al. — одно предложение (первые два соединены) со ссылкой на Related Work; ASSERT-KTH цитируется в III-A**
  было: «Shi and Assunção [shi2026hardissue] study how much of a prediction made during a run comes from the task, the model, or the run itself.» «EsfandyariDoulabi et al.» «[esfandyaridoulabi2026disentangling] show why a score that works across tasks may tell us little about retries within a unit.» «We score the trajectory after submission.» «Repeated runs from ASSERT-KTH [assertkth2026artifacts] then let us compare attempts on the same issue even after we restrict attention to those the agent finished.»
  стало: «Shi and Assunção [shi2026hardissue] study how much of a prediction made during a run comes from the task, the model, or the run itself, and EsfandyariDoulabi et al.» «[esfandyaridoulabi2026disentangling] show why a score that works across tasks may tell us little about retries within a unit (Section II).»
- **п. 5, ссылка на раздел через \ref, номер новой структуры**
  было: «The success-claim audit in Section V draws from all 7 864 submitted runs.»
  стало: «The success-claim audit in Section IV-C draws from all 7 864 submitted runs.»
- **п. 5, ссылка на раздел через \ref, номер новой структуры**
  было: «Our pooled comparison also finds no measurable gain from replacing length with structure when model identity is kept (Section III).»
  стало: «Our pooled comparison also finds no measurable gain from replacing length with structure when model identity is kept (Section IV-A).»
- **п. 5, подпись к таблице I: «Section II.B» текстом → \ref на III-B**
  было: «[TABLE I] M identifies the model, N is the log-transformed step count defined in Section II.B, LEN contains length features, and S describes trajectory structure.»
  стало: «[TABLE I] M identifies the model, N is the log-transformed step count defined in Section III-B, LEN contains length features, and S describes trajectory structure.»
- **п. 5, заголовки новой структуры (прежние Introduction, Problem Formulation and Data, The Agent's Words, Related Work, Conclusion, Acknowledgment сохранены)**
  было: «§ Data and protocol» «§ Methodology» «§ Decomposition» «§ Attempt Level» «§ Transfer and Limitations» «§ Discussion» «§ Data and Code Availability»
  стало: «§ Methods» «§ Features and Predictors» «§ Evaluation Protocol» «§ Results and Discussion» «§ Sources of the Pooled Signal» «§ Attempt-Level Discrimination» «§ Transfer to New Models and Log Formats» «§ Interpretation, Limitations, and Future Work»
- **п. 5, заголовки абзацев: «Features and models.» стал заголовком III-B; бывший раздел Data and Code Availability — абзац III-C с заголовком в строку**
  было: «Features and models.»
  стало: «Data and code availability.»
- **п. 5, NEW-LINK: связка перед ограничениями в IV-E**
  было: —
  стало: «Several limitations qualify these results.»
- **п. 11.12/1, III-C: D — ориентир сложности задачи, не потолок**
  было: «It serves as a diagnostic ceiling and requires outcomes that would be unavailable on an unseen task.»
  стало: «We use D as a reference for task difficulty.» «Computing it requires outcomes that would be unavailable on an unseen task.»
- **п. 11.12/1, III-C: правило выбора в сравнении с законченной попыткой**
  было: —
  стало: «In the finished-attempt comparison, both rules choose among finished submissions whenever the subset contains one.»
- **п. 11.12/1, IV-A: что показывает D**
  было: «This is a diagnostic ceiling because those outcomes would be unavailable for a new issue.»
  стало: «This comparison shows how much ranking information other models' outcomes provide about task difficulty.» «Those outcomes would be unavailable for a new issue.»
- **п. 11.12/1, подпись к таблице I: без «serves as a ceiling»**
  было: «[TABLE I] D estimates task difficulty from other models' outcomes on that task and serves as a ceiling.»
  стало: «[TABLE I] D estimates task difficulty from other models' outcomes on that task.»
- **п. 11.12/1, подпись к рис. 1 сокращена**
  было: «[Fig. 1] Within-unit AUROC for repeated attempts in the two ASSERT-KTH settings.» «[Fig. 1] On all devstral-2512 pairs, the interval for the gain over the unfinished-attempt flag includes zero.» «[Fig. 1] Across both settings, the gain clears zero only with pooled training.» «[Fig. 1] On finished pairs, neither setting on its own rules out chance for structure alone (devstral-2512, within-setting training, 0.510 [0.459; 0.557]).» «[Fig. 1] Across both settings, AUROC is 0.534 [0.503; 0.563] with pooled training and 0.503 [0.471; 0.533] with within-setting training.» «[Fig. 1] Including the agent's check outcomes gives S+O an AUROC of 0.549 [0.502; 0.593] on finished devstral-2512 pairs under within-setting training.»
  стало: «[Fig. 1] Within-unit AUROC for repeated attempts by devstral-2512 and Qwen3-32B on ASSERT-KTH.» «[Fig. 1] Finished pairs contain two attempts that ended with a final agent message and no tool call.» «[Fig. 1] Across both settings, structure alone gave an AUROC of 0.534 [0.503; 0.563] on finished pairs with pooled training and 0.503 [0.471; 0.533] with within-setting training.»
- **п. 11.12/1, IV-C: что могла обнаружить проверка**
  было: «The audit could detect only differences larger than 24 pp, leaving the corrected association uncertain.»
  стало: «The audit could detect only large differences, above about 24 pp, and both corrected intervals included zero.»
- **п. 11.12/1, благодарность: аннотирование и метки**
  было: «The first author was the sole human annotator and personally reviewed every message in the success-claim audit.» «The main audit used the labels proposed by Claude, which the first author subsequently reviewed and retained.»
  стало: «The first author carried out all human annotation for the success-claim audit.» «Section IV-C describes the labels used for the corrected estimates in Table II.»
- **п. 11.12/1, благодарность: перечень разделов**
  было: «During writing, the first author used both tools to develop and revise draft passages.»
  стало: «The first author used both tools to draft and revise passages in the Abstract, Introduction, Related Work, Methods, Results and Discussion, and Conclusion.»
- **п. 11.12/1, таблица I: подпись строки D**
  было: «TABLE I: D (ceiling) | 0.926 [0.912; 0.936] | — | 0.972 [0.957; 0.983] | 0.305»
  стало: «TABLE I: D (task difficulty) | 0.926 [0.912; 0.936] | — | 0.972 [0.957; 0.983] | 0.305»

## Литература (`paper/refs.bib`): название и авторы

| ключ | авторов | авторы | название было → стало |
|---|---|---|---|
| `advani2026confident` | 1 | без изменений | {From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents} → From confident closing to silent failure: Characterizing false success in {LLM} agents |
| `assertkth2026artifacts` | 1 | без изменений | без изменений |
| `bjarnason2026randomness` | 3 | без изменений | {On Randomness in Agentic Evals} → On randomness in agentic evals |
| `chen2026agenttests` | 7 | без изменений | {Rethinking the Value of Agent-Generated Tests for LLM-Based Software Engineering Agents} → Rethinking the value of agent-generated tests for {LLM}-based software engineering agents |
| `cho2026automata` | 7 | без изменений | {Automata from Agent Traces: Failure and Next-Step Prediction} → Automata from agent traces: Failure and next-step prediction |
| `efron1979bootstrap` | 1 | без изменений | {Bootstrap Methods: Another Look at the Jackknife} → Bootstrap methods: Another look at the jackknife |
| `esfandyaridoulabi2026disentangling` | 7 | без изменений | {Disentangling Task Difficulty from Run-Level Failure in Agent Failure Prediction} → Disentangling task difficulty from run-level failure in agent failure prediction |
| `fawcett2006roc` | 1 | без изменений | {An introduction to ROC analysis} → An introduction to {ROC} analysis |
| `ge2026psychometrics` | 5 | без изменений | {Agent psychometrics: Task-level performance prediction in agentic coding benchmarks} → Agent psychometrics: Task-level performance prediction in agentic coding benchmarks |
| `huang2026insecure` | 8 | без изменений | {Language Models Are ``Insecure'' Reporters} → Language models are `insecure' reporters |
| `jain2025r2egym` | 6 | без изменений | {R2E-Gym: Procedural Environments and Hybrid Verifiers for Scaling Open-Weights SWE Agents} → {R2E-Gym}: Procedural environments and hybrid verifiers for scaling open-weights {SWE} agents |
| `jimenez2024swebench` | 7 | без изменений | {SWE-bench: Can Language Models Resolve Real-World GitHub Issues?} → {SWE-bench}: Can language models resolve real-world {GitHub} issues? |
| `kaddour2026agentic` | 6 | без изменений | {Agentic Uncertainty Reveals Agentic Overconfidence} → Agentic uncertainty reveals agentic overconfidence |
| `khullar2026selfattribution` | 4 | без изменений | {Self-Attribution Bias: When AI Monitors Go Easy on Themselves} → Self-attribution bias: When {AI} monitors go easy on themselves |
| `li2026laststep` | 6 | без изменений | {Last Step Matters: Early Uncertainty Cannot Predict Failure in Long-Horizon Agents} → Last step matters: Early uncertainty cannot predict failure in long-horizon agents |
| `mehta2026confident` | 1 | без изменений | {Confident and Wrong: Silent Semantic Failures in Coding Agents} → Confident and wrong: Silent semantic failures in coding agents |
| `mehtiyev2026beyond` | 2 | без изменений | {Beyond Resolution Rates: Behavioral Drivers of Coding Agent Success and Failure} → Beyond resolution rates: Behavioral drivers of coding agent success and failure |
| `minisweagent2025` | 1 | без изменений | без изменений |
| `nakagawa2013r2` | 2 | без изменений | {A general and simple method for obtaining $R^2$ from generalized linear mixed-effects models} → A general and simple method for obtaining {$R^2$} from generalized linear mixed-effects models |
| `openai2024sweverified` | 1 | без изменений | {Introducing SWE-bench Verified} → Introducing {SWE-bench Verified} |
| `pan2025swegym` | 7 | без изменений | {Training Software Engineering Agents and Verifiers with SWE-Gym} → Training software engineering agents and verifiers with {SWE-Gym} |
| `pedregosa2011sklearn` | 16 | без изменений | {Scikit-learn: Machine Learning in Python} → {Scikit-learn}: Machine learning in {Python} |
| `salton1988tfidf` | 2 | без изменений | {Term-weighting approaches in automatic text retrieval} → Term-weighting approaches in automatic text retrieval |
| `shi2026earlyeval` | 6 | без изменений | {EarlyEval: Cheaper Agent Evaluation via Early Outcome Prediction} → {EarlyEval}: Cheaper agent evaluation via early outcome prediction |
| `shi2026hardissue` | 2 | без изменений | {Hard Issue, Weak Model, or Bad Run? Rethinking Failure Prediction for Coding Agents} → Hard issue, weak model, or bad run? {Rethinking} failure prediction for coding agents |
| `shu2026resolverate` | 9 | без изменений | {What Resolve Rate Hides: Trajectory Structure Diagnostics for Coding Agents} → What resolve rate hides: Trajectory structure diagnostics for coding agents |
| `shum2025swerm` | 9 | без изменений | {SWE-RM: Execution-free Feedback For Software Engineering Agents} → {SWE-RM}: Execution-free feedback for software engineering agents |
| `smith2015cure` | 4 | без изменений | {Is the cure worse than the disease? Overfitting in automated program repair} → Is the cure worse than the disease? {Overfitting} in automated program repair |
| `swebench2025issue484` | 1 | без изменений | {[Dataset \& Code Fix] Resolve gold patch validation failures caused by environment and dependency mismatches (Astropy \& PSF Requests)} → [{Dataset} \& code fix] {Resolve} gold patch validation failures caused by environment and dependency mismatches ({Astropy} \& {PSF Requests}) |
| `swebench2026bashonly` | 1 | без изменений | {SWE-bench Leaderboards: Bash Only} → {SWE-bench} leaderboards: {Bash} only |
| `tian2020representation` | 7 | без изменений | {Evaluating representation learning of code changes for predicting patch correctness in program repair} → Evaluating representation learning of code changes for predicting patch correctness in program repair |
| `valsai2026swebench` | 1 | без изменений | {SWE-bench Verified Leaderboard and Methodology} → {SWE-bench Verified} leaderboard and methodology |
| `wang2020apca` | 8 | без изменений | {Automated patch correctness assessment: How far are we?} → Automated patch correctness assessment: How far are we? |
| `wang2026failfast` | 7 | без изменений | {Fail-Fast, Restart-Smart: Early Failure Prediction and Restart for SWE Agentic Tasks} → Fail-fast, restart-smart: Early failure prediction and restart for {SWE} agentic tasks |
| `xiong2018patch` | 5 | без изменений | {Identifying patch correctness in test-based program repair} → Identifying patch correctness in test-based program repair |
| `yang2024sweagent` | 7 | без изменений | {SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering} → {SWE-agent}: Agent-computer interfaces enable automated software engineering |

Записей: было 36, стало 36; изменено названий: 34; изменено списков авторов: 0; неполных списков при числе авторов меньше шести: 0.

