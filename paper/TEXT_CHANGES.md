# Текст статьи: изменения против `a456bc6`

Сгенерировано `python -m src.paper_text_transfer --against a456bc6`. Сравнивается текст `paper/sections/*.tex` (в порядке `\input`) с `paper/` ревизии `a456bc6` (извлечена `git archive` и собрана во временной папке ради номеров `\ref`). Обе стороны приводятся к тексту так же, как в `paper/TEXT_TRANSFER.md`; `\cite` → ключи по алфавиту (номера литературы сменились вместе с порядком разделов). Предложения сопоставляются независимо от раздела, поэтому перенос текста расхождением не считается; заголовки — строки «§ …». Каждое оставшееся расхождение должно быть одним из намеренных изменений (`CHANGES` в `src/paper_text_transfer.py`) с номером пункта задачи IEEE DG 2027 от 10.12.2026: 1 — оформление, 2 — название, 3 — аннотация и предложение об AUROC `M+S`, 4 — сокращения, 5 — структура; 7 — финальные поля (авторы, URL репозитория, ни одного TODO); задача от 11.12.2026: 11.12/1 — правки автора по документу `paper/source/doc_copy_2026-12-11.md` (`refs.bib` — в таблице литературы ниже); задача об оформлении от 11.12.2026: ф1 — «nonempty» без дефиса (замена применяется к прежнему тексту до сравнения, см. «Замены оформления»), ф2 — один блок авторов с общей аффилиацией. Сверка с документом автора — `paper/TEXT_TRANSFER.md`.

**Итог: неучтённых расхождений: 135.**

- Предложений и заголовков: было 266, стало 282; общих 229; перенесено в другой раздел (предложений): 0.
- Намеренных изменений: 0 из 28; не найдено в тексте: 28; неучтённых: было 37, стало 53; ячеек таблиц изменено: 17.

## Перенос между разделами

| было | стало | предложений |
|---|---|---|

## Замены оформления (до сравнения)

- **ф1: «non-empty» → «nonempty»** — предложений и ячеек: 0

## Намеренные изменения


## Намеренные изменения, не найденные в тексте

- п. 1, 7; ф2, авторы: блок шаблона, заполнен (без ORCID); один блок с общей аффилиацией
- п. 7, доступность данных и кода: URL репозитория вместо TODO
- п. 7, благодарность: удалена пометка о политике ИИ
- п. 1, ключевые слова через точку с запятой (Keywords вместо Index Terms)
- п. 2; 11.12/1, название без символов; затем название из документа автора
- п. 3, аннотация, второе предложение: добавлен AUROC M+S; precision и лифт — обычными числами
- п. 3, аннотация: интервал и знаки убраны; AUROC расшифрован в предыдущем предложении
- п. 3; 11.12/1, аннотация: интервал убран; затем два предложения из документа автора (Qwen3-32B назван)
- п. 3, аннотация: интервал убран
- п. 3, результаты (IV-A): предложение об AUROC M+S перед «For a reviewer who can inspect a tenth of submissions»
- п. 4, AUROC расшифрован при первом упоминании в тексте (введение, Findings)
- п. 4, TF-IDF расшифрован при первом упоминании
- п. 5, введение: абзац о Shi и Assunção и EsfandyariDoulabi et al. — одно предложение (первые два соединены) со ссылкой на Related Work; ASSERT-KTH цитируется в III-A
- п. 5, ссылка на раздел через \ref, номер новой структуры
- п. 5, ссылка на раздел через \ref, номер новой структуры
- п. 5, подпись к таблице I: «Section II.B» текстом → \ref на III-B
- п. 5, заголовки новой структуры (прежние Introduction, Problem Formulation and Data, The Agent's Words, Related Work, Conclusion, Acknowledgment сохранены)
- п. 5, заголовки абзацев: «Features and models.» стал заголовком III-B; бывший раздел Data and Code Availability — абзац III-C с заголовком в строку
- п. 5, NEW-LINK: связка перед ограничениями в IV-E
- п. 11.12/1, III-C: D — ориентир сложности задачи, не потолок
- п. 11.12/1, III-C: правило выбора в сравнении с законченной попыткой
- п. 11.12/1, IV-A: что показывает D
- п. 11.12/1, подпись к таблице I: без «serves as a ceiling»
- п. 11.12/1, подпись к рис. 1 сокращена
- п. 11.12/1, IV-C: что могла обнаружить проверка
- п. 11.12/1, благодарность: аннотирование и метки
- п. 11.12/1, благодарность: перечень разделов
- п. 11.12/1, таблица I: подпись строки D

## Неучтённые расхождения

- было: «Findings.»
- было: «In the highest-risk tenth, the failure rate is 1.89 times the base rate (precision 0.603 [0.542; 0.658]), yet replacing length with structure changes the pooled area under the receiver operating characteristic curve (AUROC) by just +0.003 [−0.003; +0.009] when model identity is kept.»
- было: «For pairs of finished attempts, the interval includes chance in each setting (AUROC 0.510 [0.459; 0.557] for devstral-2512 under within-setting training) and excludes it across both settings only under pooled training.»
- было: «Overall, we detected success claims at similar rates across outcomes, while devstral-2512's stated probability gave a weak signal on all finished pairs (AUROC 0.551 [0.520; 0.584]) that pairs with only new answers did not confirm.»
- было: «We found no measurable loss in AUROC on held-out models using the same log format, but AUROC fell across formats, where the models also differed.»
- было: «Empirical comparisons cover both static and dynamic methods [wang2020apca].»
- было: «It neither runs additional tests nor uses a reference patch.»
- было: «The hidden tests provide the outcome against which we evaluate its score.»
- было: «Our pooled comparison also finds no measurable gain from replacing length with structure when model identity is kept (Section IV-A).»
- было: «Table I compares predictors on the 7 732 submissions with nonempty patches.»
- было: «[TABLE I] Predictors of unresolved outcomes among submitted nonempty patches.»
- было: «[TABLE I] D estimates task difficulty from other models' outcomes on that task.»
- было: «[TABLE I] M identifies the model, N is the log-transformed step count defined in Section III-B, LEN contains length features, and S describes trajectory structure.»
- было: «[TABLE I] Precision and recall use the highest-risk tenth.»
- было: «[TABLE I] Bootstrap intervals resample tasks.»
- было: «M+S, the main model, reaches a pooled AUROC of 0.678 [0.653; 0.701] (Table I).»
- было: «M+LEN gives similar precision (Table I), so the larger set of structural features is not needed to obtain this level of precision here.»
- было: «[Fig. 1] Within-unit AUROC for repeated attempts by devstral-2512 and Qwen3-32B on ASSERT-KTH.»
- было: «[Fig. 1] Finished pairs contain two attempts that ended with a final agent message and no tool call.»
- было: «[Fig. 1] Across both settings, structure alone gave an AUROC of 0.534 [0.503; 0.563] on finished pairs with pooled training and 0.503 [0.471; 0.533] with within-setting training.»
- было: «[Fig. 1] Intervals resample units and do not adjust for multiple comparisons.»
- было: «Once both attempts have finished, structure alone gives at most a weak indication of which one succeeded (Fig. 1).»
- было: «Within a model, claims were slightly more frequent in resolved runs (Table II).»
- было: «Claude proposed the message labels used to calculate the corrected estimates in Table II.»
- было: «[TABLE II] Detected claims, corrected estimates, and elicited confidence.»
- было: «[TABLE II] For detected claims, the table gives percentage-point differences in the main sample.»
- было: «[TABLE II] The corrected estimates are differences of proportions from the message audit, which included submissions with empty patches.»
- было: «[TABLE II] The strict definition requires an explicit statement about the result.»
- было: «[TABLE II] The broad definition also accepts approval of the agent's own work.»
- было: «[TABLE II] Rows for elicited confidence report within-unit AUROC or differences in AUROC for finished devstral-2512 pairs.»
- было: «The first author conceived the study, formulated the research questions, designed the experiments, and made the final decisions on data inclusion and interpretation.»
- было: «The first author carried out all human annotation for the success-claim audit.»
- было: «Section IV-C describes the labels used for the corrected estimates in Table II.»
- было: «The first author led the writing of the manuscript and determined how to present and interpret the findings.»
- было: «Claude (Anthropic) and GPT (OpenAI) helped develop experimental protocols, implement and run the analyses, and check reported values against script outputs.»
- было: «The first author used both tools to draft and revise passages in the Abstract, Introduction, Related Work, Methods, Results and Discussion, and Conclusion.»
- было: «The authors take full responsibility for the final text and results.»
- стало: «Table I lists the combinations, settings, and held-out models.»
- стало: «[TABLE I] Agent–model combinations and settings»
- стало: «For a log τ the predicted risk and the fitted coefficients are»
- стало: «equation aligned r()&=(w^ z()+b), (u)=(1+e^-u)^-1, ( w, b)&=_w,b12 w^ w-C_iT_i, _i&=y_i r(_i)+(1-y_i)(1- r(_i)), aligned»
- стало: «equation where z(τ) is the feature vector of τ standardized with the mean and standard deviation of the training fold \mathcalT, y_i marks an unresolved outcome of run i, and the intercept b is not penalized.»
- стало: «Fig. 1 summarizes the pipeline.»
- стало: «[Fig. 1] From the log of a submitted run to its risk score and the evaluation of that score.»
- стало: «For a run of combination m on task x,»
- стало: «equation D(x,m)=1|R|_i Ry_i,»
- стало: «equation where R=\i: x_i=x,\ b(m_i)\neq b(m)\ and b(m) is the model of m without the suffix @high, so the runs of that model in both scaffold generations are left out together with the run itself.»
- стало: «We measure ranking by the area under the receiver operating characteristic curve (AUROC).»
- стало: «For a set \mathcalP of pairs (i,j) in which run i is unresolved and run j resolved,»
- стало: «equation A(P)=1|P|_(i,j)P([ r_i> r_j]+12[ r_i= r_j]),»
- стало: «equation where [\cdot] is one if the condition holds and zero otherwise.»
- стало: «Pooled AUROC uses all such pairs, within-task AUROC those with x_i=x_j, and within-unit AUROC those with x_i=x_j and m_i=m_j, where m is the setting for repeated runs.»
- стало: «The pairs of all tasks or units form one pool, so each contributes in proportion to its number of pairs.»
- стало: «With n runs, budget K=\lceil qn\rceil, and v the K-th highest risk,»
- стало: «equation aligned h&=_i: r_i>vy_i+(K-n_>v) y_=v, P@q&=h/K, R@q=h/_i y_i, aligned»
- стало: «equation where n_>v counts runs with risk above v and \bar y_=v is the unresolved share among runs tied at v.»
- стало: «We report precision@10% and recall@10%, with q a tenth.»
- стало: «For units u\in U with subsets \mathcalS_u, the change against a random submitted attempt is»
- стало: «equation =1|U|_u U1|S_u|_SS_u( s(_i S^+ r_i)- s(S^+)),»
- стало: «equation where s_i marks a resolved attempt, S^+ holds the submitted attempts of S, and \bar s averages s over a set, over tied minima in the first term.»
- стало: «A subset without submitted attempts contributes zero.»
- стало: «For attempt \ell of setting m on task x,»
- стало: «equation gathered logit(y_xm=1)=_m+a_x+c_xm, a_xN(0,_a^2), c_xmN(0,_c^2), V=V_+_a^2+_c^2+^2/3, V_=_m w_m(_m-)^2, gathered»
- стало: «equation where w_m is the share of attempts from setting m, \bar\mu=\sum_m w_m\mu_m, and the last term of V is the variance of the standard logistic distribution, the attempt component.»
- стало: «A component's share is its variance divided by V.»
- стало: «We fit the model by maximum likelihood with Gauss–Hermite quadrature over a_x and c_xm.»
- стало: «Fitted to one setting, the model has a single task effect, and the attempt share is the logistic variance over its sum with the variance of that effect.»
- стало: «Table II compares predictors on the 7 732 submissions with nonempty patches.»
- стало: «[TABLE II] Predictors of unresolved outcomes among submitted nonempty patches.»
- стало: «[TABLE II] D estimates task difficulty from other models' outcomes on that task.»
- стало: «[TABLE II] M identifies the model, N is the log-transformed step count defined in Section III-B, LEN contains length features, and S describes trajectory structure.»
- стало: «[TABLE II] Precision and recall use the highest-risk tenth.»
- стало: «[TABLE II] Bootstrap intervals resample tasks.»
- стало: «M+S, the main model, reaches a pooled AUROC of 0.678 [0.653; 0.701] (Table II).»
- стало: «M+LEN gives similar precision (Table II), so the larger set of structural features is not needed to obtain this level of precision here.»
- стало: «[Fig. 2] Within-unit AUROC for repeated attempts by devstral-2512 and Qwen3-32B on ASSERT-KTH.»
- стало: «[Fig. 2] Finished pairs contain two attempts that ended with a final agent message and no tool call.»
- стало: «[Fig. 2] Across both settings, structure alone gave an AUROC of 0.534 [0.503; 0.563] on finished pairs with pooled training and 0.503 [0.471; 0.533] with within-setting training.»
- стало: «[Fig. 2] Intervals resample units and do not adjust for multiple comparisons.»
- стало: «Once both attempts have finished, structure alone gives at most a weak indication of which one succeeded (Fig. 2).»
- стало: «Within a model, claims were slightly more frequent in resolved runs (Table III).»
- стало: «Claude proposed the message labels used to calculate the corrected estimates in Table III.»
- стало: «[TABLE III] Detected claims, corrected estimates, and elicited confidence.»
- стало: «[TABLE III] For detected claims, the table gives percentage-point differences in the main sample.»
- стало: «[TABLE III] The corrected estimates are differences of proportions from the message audit, which included submissions with empty patches.»
- стало: «[TABLE III] The strict definition requires an explicit statement about the result.»
- стало: «[TABLE III] The broad definition also accepts approval of the agent's own work.»
- стало: «[TABLE III] Rows for elicited confidence report within-unit AUROC or differences in AUROC for finished devstral-2512 pairs.»
- стало: «The authors used Claude (Anthropic) and GPT (OpenAI) to assist with implementing the analysis scripts, checking reported values, and drafting and revising text in the Abstract, Introduction, Related Work, Methods, Results and Discussion, and Conclusion.»
- стало: «The authors conceived the study, verified all code and outputs, and take full responsibility for the final text and results.»
- TABLE I: ['Predictor', 'Pooled AUROC', 'Within-task AUROC', 'precision@10%', 'recall@10%'] → ['mini-SWE-agent v1.x', 'mini-SWE-agent v2.0.0']
- TABLE I: ['D (task difficulty)', '0.926 [0.912; 0.936]', '—', '0.972 [0.957; 0.983]', '0.305'] → ['gemini-2.5-pro (v1.0.0)', 'claude-haiku-4-5-20251001@high']
- TABLE I: ['M', '0.584 [0.572; 0.599]', '0.734 [0.707; 0.763]', '0.445 [0.410; 0.488]', '0.140'] → ['GLM-4.5 (v1.9.1)', 'claude-sonnet-4-5-20250929@high']
- TABLE I: ['M+N', '0.673 [0.649; 0.698]', '0.661 [0.636; 0.687]', '0.578 [0.522; 0.633]', '0.181'] → ['claude-sonnet-4-5-20250929 (v1.13.3)', 'deepseek-v3.2@high']
- TABLE I: ['M+LEN', '0.675 [0.652; 0.697]', '0.667 [0.641; 0.693]', '0.605 [0.545; 0.659]', '0.190'] → ['gemini-3-pro-preview (v1.15.0)', 'gemini-3-flash-preview@high']
- TABLE I: ['S', '0.654 [0.630; 0.676]', '0.602 [0.576; 0.629]', '0.561 [0.506; 0.614]', '0.176'] → ['minimax-m2 (v1.17.0)', 'gemini-3-pro-preview@high']
- TABLE I: ['M+S', '0.678 [0.653; 0.701]', '0.658 [0.632; 0.685]', '0.603 [0.542; 0.658]', '0.189'] → ['glm-4.6 (v1.17.1)', 'glm-5@high']
- TABLE II: ['Comparison or condition', 'Estimate [interval]'] → ['Predictor', 'Pooled AUROC', 'Within-task AUROC', 'precision@10%', 'recall@10%']
- TABLE II: ['Detected claims, resolved − unresolved (pp)', ''] → ['D (task difficulty)', '0.926 [0.912; 0.936]', '—', '0.972 [0.957; 0.983]', '0.305']
- TABLE II: ['Pooled', '−1.5 pp [−3.9; +0.9]'] → ['M', '0.584 [0.572; 0.599]', '0.734 [0.707; 0.763]', '0.445 [0.410; 0.488]', '0.140']
- TABLE II: ['Within model', '+3.1 pp [+0.9; +5.3]'] → ['M+N', '0.673 [0.649; 0.698]', '0.661 [0.636; 0.687]', '0.578 [0.522; 0.633]', '0.181']
- TABLE II: ['Corrected claims, resolved − unresolved (difference of proportions)', ''] → ['M+LEN', '0.675 [0.652; 0.697]', '0.667 [0.641; 0.693]', '0.605 [0.545; 0.659]', '0.190']
- TABLE II: ['Strict', '−0.157 [−0.321; +0.017]'] → ['S', '0.654 [0.630; 0.676]', '0.602 [0.576; 0.629]', '0.561 [0.506; 0.614]', '0.176']
- TABLE II: ['Broad', '−0.057 [−0.208; +0.094]'] → ['M+S', '0.678 [0.653; 0.701]', '0.658 [0.632; 0.685]', '0.603 [0.542; 0.658]', '0.189']
- TABLE I: строк → 7 → 13
- TABLE II: строк → 14 → 7
- TABLE III: строк → 0 → 14

## Литература (`paper/refs.bib`): название и авторы

| ключ | авторов | авторы | название было → стало |
|---|---|---|---|
| `advani2026confident` | 1 | без изменений | без изменений |
| `assertkth2026artifacts` | 1 | без изменений | без изменений |
| `bjarnason2026randomness` | 3 | без изменений | без изменений |
| `chen2026agenttests` | 7 | без изменений | без изменений |
| `cho2026automata` | 7 | без изменений | без изменений |
| `efron1979bootstrap` | 1 | без изменений | без изменений |
| `esfandyaridoulabi2026disentangling` | 7 | без изменений | без изменений |
| `fawcett2006roc` | 1 | без изменений | без изменений |
| `ge2026psychometrics` | 5 | без изменений | без изменений |
| `huang2026insecure` | 8 | без изменений | без изменений |
| `jain2025r2egym` | 6 | без изменений | без изменений |
| `jimenez2024swebench` | 7 | без изменений | без изменений |
| `kaddour2026agentic` | 6 | без изменений | без изменений |
| `khullar2026selfattribution` | 4 | без изменений | без изменений |
| `li2026laststep` | 6 | без изменений | без изменений |
| `mehta2026confident` | 1 | без изменений | без изменений |
| `mehtiyev2026beyond` | 2 | без изменений | без изменений |
| `minisweagent2025` | 1 | без изменений | без изменений |
| `nakagawa2013r2` | 2 | без изменений | без изменений |
| `openai2024sweverified` | 1 | без изменений | без изменений |
| `pan2025swegym` | 7 | без изменений | без изменений |
| `pedregosa2011sklearn` | 16 | без изменений | без изменений |
| `salton1988tfidf` | 2 | без изменений | без изменений |
| `shi2026earlyeval` | 6 | без изменений | без изменений |
| `shi2026hardissue` | 2 | без изменений | без изменений |
| `shu2026resolverate` | 9 | без изменений | без изменений |
| `shum2025swerm` | 9 | без изменений | без изменений |
| `smith2015cure` | 4 | без изменений | без изменений |
| `swebench2025issue484` | 1 | без изменений | без изменений |
| `swebench2026bashonly` | 1 | без изменений | без изменений |
| `tian2020representation` | 7 | без изменений | без изменений |
| `valsai2026swebench` | 1 | без изменений | без изменений |
| `wang2020apca` | 8 | без изменений | без изменений |
| `wang2026failfast` | 7 | без изменений | без изменений |
| `xiong2018patch` | 5 | без изменений | без изменений |
| `yang2024sweagent` | 7 | без изменений | без изменений |

Записей: было 36, стало 36; изменено названий: 0; изменено списков авторов: 0; неполных списков при числе авторов меньше шести: 0.

