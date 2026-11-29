# Проверка статьи `paper/` перед передачей руководителю

Рецензент: Claude (Opus 5.5). Ветка `review-paper` от `origin/codex/results-packet-02-20261115` (`4d60a06`),
2026-11-29. Только чтение: статья, набор, код, `outputs/` и `reports/` не менялись; в ветку добавлен один этот файл.
`python -m src.paper_build` и `python -m src.paper_check` переписывают `paper/BUILD.md` и `paper/CHECK.md`; их
результаты записаны ниже, а сами файлы возвращены к версии ветки (`git checkout`). Все предложенные замены применены к
копии статьи вне репозитория и проверены там (раздел 7).

Обозначения: **[П]** — проверено мной (в скобках как); **[Г]** — предположение.

## Итог

**Вердикт: после правок.**

- **Числа.** Все 114 `\numsrc` совпадают с индексом набора. Независимая сверка до `outputs/` (98 вхождений, 86 ключей)
  расхождений не нашла: популяция, схема обучения (T1/T2), тип пар и шкала совпадают с тем, что сказано в тексте.
- **Сила утверждений.** Почти все утверждения дословно совпадают с допустимыми формулировками `01`. Сильнее статуса
  одно: подпись к рисунку. Одно объяснение противоречит проверенному выводу набора.
- **Первенство.** Заявки на первенство относительно arXiv 2611.08285 нет.
- **Что мешает отдать текст руководителю:**
  - рецензенту без репозитория непонятны несколько обозначений: что такое настройка, два формата логов, строгий и
    широкий вариант заявлений;
  - список литературы печатает служебные пометки;
  - `BUILD.md` и `CHECK.md` в ветке устарели;
  - не заполнены авторы.

### Обязательные правки

| № | что | где | раздел |
|---|---|---|---|
| Н1 | Подпись к рисунку: «on all pairs … close to the single flag» без оговорки, что на двух настройках при обучении на объединении `S` добавляет к флагу +0.033 [+0.004; +0.062]; число 0.549 подано как сигнал исходов проверок, хотя это AUROC `S+O` | `04_attempt_level.tex:14` | 2 |
| Н2 | «One untested explanation …» противоречит проверенному выводу набора (`05`, рецензия С2): при фиксированных эффектах задачи структура внутри задачи не вредит | `03_decomposition.tex:9` | 2 |
| Н3 | У18 и У19 по плану только в диссертации; во второй фразе «it» без антецедента и нет числа | `06_transfer.tex:4` | 2 |
| Н4 | Список литературы печатает служебные пометки и URL дважды | `src/paper_kit/templates/references.bib:227–281` → `paper/refs.bib` | 6 |
| Н5 | Два формата логов (старый и новый) нигде не определены, а §VI на них стоит; не сказано, сколько задач и связок; «population-sensitivity comparison» в статье нет | `02_data.tex:19` | 5 |
| Н6 | «setting» употребляется с аннотации и не определено | `00_front.tex:6`, `01_introduction.tex:6`, `02_data.tex:22` | 5 |
| Н8 | «Strict» и «Broad» в Table II не определены | `05_agent_words.tex:12` | 5 |
| Н10 | «the consolidation analysis» не определён; упомянуты перестановочные тесты с поправкой Холма, которых в статье нет | `02_data.tex:52` | 5 |
| Н14 | `[TODO: authors]` | `00_front.tex:2` | 6 |
| Н19 | `paper/BUILD.md` (3 страницы, 7 Underfull) и `paper/CHECK.md` (103 `\numsrc`, 7 TODO) не соответствуют тексту ветки (5 страниц, 17 Underfull; 114 `\numsrc`, 2 TODO) | `paper/BUILD.md`, `paper/CHECK.md` | 1 |

### Желательные правки

| № | что | где |
|---|---|---|
| Н7 | T1/T2/T3 определены, а дальше в тексте только «pooled / within-setting training»; T3 не используется; «21 columns with 20 distinct features» без объяснения | `02_data.tex:33`, `:35` |
| Н9 | «the earlier population» — внутреннее выражение | `05_agent_words.tex:8` |
| Н11 | У выбора из k не сказано, что измеряется (доля решённых выбранных, п.п.); «pp» не введено | `02_data.tex:41` |
| Н12 | «at temperature 0 in the first check and 0 in the confirmatory one» | `02_data.tex:49` |
| Н13 | Mehtiyev и Assunção: нет ответа на «structure discriminates consistently», которого требует `02`; «We add …» без указания, относительно чего | `07_related_conclusion.tex:4` |
| Н15 | «All reported numerical results were taken from the outputs of reproducible scripts» — три числа взяты из рецензии | `07_related_conclusion.tex:15` |
| Н16 | `\usepackage{microtype}`: Underfull 17 → 6 при тех же 5 страницах | `main.tex:14` |
| Н17 | «Opus 4.5 high» — «high» не объяснено | `02_data.tex:27` |
| Н18 | «(lift 1.89)» в аннотации без «над базовой долей» | `00_front.tex:6` |
| Н20 | `[TODO: align with the conference AI policy]` — заполнить после выбора конференции | `07_related_conclusion.tex:15` |

## 1. Сборка, проверка, сверка чисел до `outputs/`

**Сборка** [П] (`python -m src.paper_build`, TeX Live 2026, pdfTeX 1.40.29, latexmk 4.89):
- 5 страниц, 207 КБ;
- Overfull 0, Underfull 17;
- неразрешённых ссылок и цитат 0;
- BibTeX: 0 ошибок, 0 предупреждений;
- ошибок LaTeX 0.

**Проверка** [П] (`python -m src.paper_check --no-fix`):
- `\numsrc` 114: все ключи есть в индексе, все значения совпали (104 — текстом, 10 — числами при переведённых
  словах);
- устаревших номеров строк индекса 0;
- чисел без `\numsrc` 0;
- `\cite` 16 ключей, все есть в `refs.bib`, ни одного «только для диссертации»;
- копии `refs.bib` и `figures/` совпадают с `paper_kit/`;
- TODO 2.

С исправлением номеров строк проверка дала бы то же самое: устаревших строк нет.

**Н19.** `paper/BUILD.md` в ветке — от сборки под TeX Live 2025 (Debian) с 3 страницами и 7 Underfull. `paper/CHECK.md` —
от проверки с 103 `\numsrc`, 7 `\cite` и 7 TODO. Оба файла не описывают текст ветки. После правок выполнить из корня:

```
python -m src.paper_check
python -m src.paper_build
```

и закоммитить оба отчёта.

**Сверка до `outputs/` своим кодом** [П]. Сверены 98 вхождений `\numsrc` (86 ключей; больше 40 по заданию). Скрипт — в
приложении Б, таблица — в приложении А.

- **Выбор строки.** Для каждого ключа строка `outputs/` выбирается явными фильтрами по тому, что сказано в тексте:
  - популяция: P_ne 7 732, P_all 7 864, размеченные попытки KTH, E11b, E16, Opus 984;
  - схема: T1 — обучение на объединении, T2 — внутри настройки;
  - пары: все или законченные (FF);
  - шкала: AUROC, доля, п.п., латентная или наблюдаемая доля дисперсии.
- **Сравнение.** Печатное число и границы интервала сравниваются с точностью до половины единицы последнего
  напечатанного знака.
- **Итог: 98 из 98 совпали.**
  - Пограничный случай округления один: верхняя граница C4 0.5625 напечатана как 0.562 (правило «к чётному»).
  - Схемы в тексте указаны верно везде, где они указаны:
    - 0.581 и 0.530 на всех парах — обе T1 (`e8.qwen.p2` = `S-T1` E15, 0.530101);
    - 0.510 и 0.498 на парах законченных — T2;
    - 0.534 и 0.503 — T1 и T2 на двух настройках вместе;
    - +0.038 / +0.020 — T2 / T1;
    - выбор из k: правила «… | finished» против «finished-random».
  - Латентные доли дисперсии сходятся с популяцией `E8_labelled` (размеченные попытки, как в §II), а не с
    `all_attempts`.
- **Не сверены с `outputs/`** (15 ключей; в `outputs/` их нет):
  - параметры и пороги: `m.lr.C`, `m.folds.t1`, `m.folds.t2`, `e15k.k`, `e9.nsub`, `e8.boot`, `e15.ci`, `kth.temp`,
    `e11b.temp`, `e16.temp`;
  - числа рецензии: `rev.s20`, `rev.s21`, `rev.g0.power`;
  - `e10.o19`;
  - `e16.mostly`. Его я досчитал отдельно по `outputs/e16_parsed.csv` [П]: ответы 95 или 100 — у 85.9% решённых и 72.5%
    нерешённых попыток. Фраза «Answers concentrate at 95 or 100 percent for both outcomes» верна.
- Доля решённых выборов при T2 к случайной отправленной: +0.77 [−0.31; +1.85] п.п. [П]. Это подтверждает фразу «beats a
  random submitted attempt only with pooled training».

## 2. Утверждения статьи против У1–У21 (`paper_kit/01_thesis_and_claims.md`)

Каждая содержательная фраза печатного текста сопоставлена с утверждением набора [П]. Запрещённые формулировки из столбца
«недопустимые» и «Общих запретов» искал скриптом по печатному тексту [П]. Сработали:
- «close to the single flag» (Н1);
- «first» — везде в значении «first check»;
- «not distinguishable from chance» — везде с оговоркой «in either setting» и со схемой.

| где | утверждение статьи | У | статус в `01` | вывод |
|---|---|---|---|---|
| `00_front.tex:6` | task difficulty, model identity and trajectory length account for nearly all the pooled signal | У2, У3 | подтверждено | соответствует |
| `00_front.tex:6` | precision 0.603 [0.542; 0.658] in the highest-risk tenth (lift 1.89) | У1 | подтверждено | соответствует (Н18 — ясность) |
| `00_front.tex:6` | replacing length with structure … changes AUROC by only +0.003 | У2 | подтверждено | соответствует |
| `00_front.tex:6` | finished attempts: 0.510 within each setting, chance inside each setting's interval, combined clears chance only under pooled training | У6 | подтверждено по настройке; вместе — на границе | соответствует |
| `00_front.tex:6`, `05_agent_words.tex:8` | detected claims similarly frequent; within a model resolved runs carry slightly more | У12 | подтверждено по детектору | соответствует (допустимая формулировка) |
| `00_front.tex:6`, `05_agent_words.tex:38` | C3 0.551, weak, not confirmed on new pairs, no stronger than `S+O` | У14 | на границе | соответствует |
| `02_data.tex:22` | DeepSWE-Preview excluded: labels do not belong to these trajectories | У20 | подтверждено | соответствует; чисел DeepSWE нет |
| `02_data.tex:38`, `03_decomposition.tex:9` | `D` is a ceiling, not a deployable predictor | У3 | подтверждено | соответствует (дословно) |
| `03_decomposition.tex:9` | within a task `M` ranks better; «one untested explanation … may add noise» | — (набор `05`, рецензия С2) | — | **противоречит набору** — Н2 |
| `03_decomposition.tex:30` | beyond difficulty and model +0.001; not distinguishable from model plus length or steps | У4, У2 | подтверждено | соответствует (дословно) |
| `03_decomposition.tex:32` | useful for triage, about twice the base rate, lift 1.89; similar precision of `M+LEN` | У1, У2 | подтверждено | соответствует (дословно) |
| `03_decomposition.tex:35` | final message or reasoning does not improve `M+S` | У21 | подтверждено | соответствует (дословно) |
| `04_attempt_level.tex:8` | only modestly above chance on all pairs, in one of the settings | У5 | подтверждено | соответствует (дословно) |
| `04_attempt_level.tex:8` | devstral not distinguishable from the flag; both settings +0.033 [+0.004; +0.062] with pooled training | У7 | на границе | соответствует данным и допустимой формулировке; расходится с самой формулировкой У7 — раздел 3 |
| `04_attempt_level.tex:14` | «On all pairs the structure model is close to the single flag» | У7 | на границе | **сильнее статуса**: вывод devstral перенесён на обе панели; набор запрещает «сигнал — только законченность» без оговорки о двух настройках — Н1 |
| `04_attempt_level.tex:14` | finished pairs: not distinguishable from chance in either setting; 0.534 (pooled), 0.503 (within) | У6 | см. выше | соответствует |
| `04_attempt_level.tex:14` | «own check outcomes keep a small signal (0.549 …)» | У8 | на границе | по силе соответствует, но 0.549 — AUROC `S+O`, а не вклад исходов проверок — Н1 |
| `04_attempt_level.tex:18` | at most a very weak signal …; own test runs keep a small signal, +0.038 / +0.020, not corrected | У6, У8 | см. выше | соответствует (дословно) |
| `04_attempt_level.tex:21` | half of latent variance between tasks; attempt 8.6% (11.6%, 16.9%), 26.0% observed | У11 | подтверждено | соответствует |
| `04_attempt_level.tex:21` | ceilings 1.000 and 0.992; not explained by evaluation noise; non-random groups | У10 | подтверждено | соответствует (дословно) |
| `04_attempt_level.tex:24` | `S` beats a random submitted attempt only with pooled training; nothing beyond «pick a finished attempt»; `S+O` T1 borderline | У9 | подтверждено для `S`; `S+O` — на границе | соответствует |
| `05_agent_words.tex:8` | audit of 100 messages detects only differences > 24 pp; corrected association unestablished | У12 | после поправки — не установлено | соответствует |
| `05_agent_words.tex:38` | «Be honest» does not improve discrimination; 112 pairs; C4 not repeated | У13 | подтверждено | соответствует (дословно) |
| `06_transfer.tex:4` | transferred to held-out Opus models with no measurable loss (0.631 vs 0.615) | У16 | подтверждено (описательно) | соответствует; «критерий выполнен» не сказано |
| `06_transfer.tex:4` | across formats lower in both directions; model sets differ | У17 | подтверждено (описательно) | соответствует |
| `06_transfer.tex:4` | strength–predictability association unestablished | У18 | не установлено; **только диссертация** | по силе соответствует, но вне плана — Н3 |
| `06_transfer.tex:4` | «In our representation of the issue text, it adds nothing to M+S» | У19 | подтверждено; **только диссертация** | вне плана; «it» без антецедента; без числа — Н3 |
| `06_transfer.tex:6` | limitations: saturation, selection by visible reasoning, two settings, one model, phase rules, external service, model labels, multiplicity | `08` | — | соответствует |
| `07_related_conclusion.tex:4–6` | related work | `02` | — | соответствует описаниям `02`; см. раздел 4 и Н13 |
| `07_related_conclusion.tex:11` | conclusion | У2, У3, У6, У12–У14, У16, У17 | — | соответствует |
| `07_related_conclusion.tex:15` | all numerical results from outputs of reproducible scripts | — | — | сильнее фактов — Н15 |

У15 в статье нет (как в плане). Общие запреты соблюдены:
- нет чисел «три вместе» и чисел DeepSWE;
- нет «парадокса Симпсона» и «меняет знак»;
- нет «сигнал только у агентов с самопроверкой» и «на новых моделях качество не сохраняется»;
- нет заявки на первенство.

### Н1. `04_attempt_level.tex:14` — подпись к рисунку

Было:

```latex
On all pairs the structure model is close to the single flag `attempt not finished'.
```

Стало:

```latex
On all pairs the structure model is not distinguishable from the single flag `attempt not finished' for devstral-2512; pooled over both settings it adds a little beyond the flag only with pooled training.
```

Было:

```latex
The agent's own check outcomes keep a small signal for devstral-2512 (\numsrc{e15k.dev.so2.ff@L123}{$0.549\,[0.502;\,0.593]$} on finished pairs; no correction for multiple comparisons).
```

Стало:

```latex
Adding the outcomes of the agent's own checks keeps a small signal for devstral-2512 ($S+O$: \numsrc{e15k.dev.so2.ff@L123}{$0.549\,[0.502;\,0.593]$} on finished pairs with within-setting training; no correction for multiple comparisons).
```

### Н2. `03_decomposition.tex:9` — объяснение ранжирования внутри задачи

Набор (`05_results_decomposition.md`, рецензия С2):
- модель, обученная на общей функции потерь, внутри задачи ранжирует хуже;
- при фиксированных эффектах задачи разность (`M+S`) − `M` внутри задачи равна −0.008 [−0.022; +0.006], на всех
  7 864 отправленных.

Значит, структура внутри задачи не вредит. «Untested explanation … may add noise» этому противоречит.

Было:

```latex
Within a task, model identity alone ranks runs better than the trajectory models. One untested explanation is that trajectory features mainly distinguish easy from hard tasks and may add noise when task difficulty is fixed.
```

Стало:

```latex
Within a task, model identity alone ranks runs better than the trajectory models: adding structure to $M$ changes within-task AUROC by \numsrc{e15.diff.MS_M.within.ne@L109}{$-0.077\,[-0.098;\,-0.057]$}. This is explained by fitting one model to the pooled loss rather than by the trajectories: with task fixed effects, on all \numsrc{e15.all.runs@L99}{$7\,864$} submitted runs, the within-task difference is \numsrc{rev.ms_m.fe@L256}{$-0.008\,[-0.022;\,+0.006]$}, so structure neither harms nor helps ranking within a task.
```

### Н3. `06_transfer.tex:4` — утверждения только для диссертации

По `11_paper_outline.md` и `01` У18 и У19 в статью не входят. Вторая фраза к тому же не читается: «it» относится к
«association». Удалить.

Было (конец абзаца):

```latex
 The association between model strength and predictability depends on how the predictor is trained and remains unestablished. In our representation of the issue text, it adds nothing to $M+S$.
```

Стало: пусто.

Если автор оставит У19, то так:

```latex
 The issue text, embedded as one vector per task, adds nothing to $M+S$ (\numsrc{e12.ne.diff@L41}{$-0.018\,[-0.048;\,+0.012]$}).
```

## 3. У7: новая формулировка для набора (не правлю)

**Расхождение.** Статья (`04_attempt_level.tex:8`) пишет:
- у devstral `S` на всех парах от флага «попытка не закончена» не отличается;
- на двух настройках вместе при обучении на объединении `S` добавляет +0.033 [+0.004; +0.062] — интервал нуля не
  включает.

Строка У7 в `01` с этим не сходится:
- утверждение «сигнал попытки на всех парах — в основном законченность попытки» читается как общее, хотя для двух
  настроек при T1 это не так;
- статус «на границе» дан одному утверждению сразу: и отсутствию различия у devstral, и приросту на двух настройках;
- в столбце чисел стоят числа выбора из k (+1.60, +0.71), а это доказательства У9, не У7.

Допустимая формулировка (EN) уже совпадает со статьёй. Править нужно утверждение, статус, числа и запреты.

Предлагаемая строка (шаблон `src/paper_kit/templates/01_thesis_and_claims.md`; числа — через существующие ключи):

| № | утверждение | статус | число с ДИ | источник | допустимая формулировка (EN) | недопустимые формулировки |
|---|---|---|---|---|---|---|
| У7 | На всех парах `S` у devstral от одного флага «попытка не закончена» не отличается; на двух настройках вместе `S` добавляет к флагу немного только при обучении на объединении настроек | devstral — подтверждено как отсутствие различия при обеих схемах (при T1 нижняя граница −0.000 — на границе); две настройки вместе — на границе: зависит от схемы обучения | база «попытка не закончена», devstral, все пары: 0.544 [0.518; 0.570] (`e15k.dev.nf.all`); `S` − флаг, devstral: +0.037 [−0.000; +0.076] (T1, `e15k.dev.s1_nf`), +0.017 [−0.021; +0.057] (T2, `e15k.dev.s2_nf`); две настройки вместе: +0.033 [+0.004; +0.062] (T1, `e15k.both.s1_nf`), +0.008 [−0.021; +0.036] (T2, `e15k.both.s2_nf`) | E15, §2.2–2.3 | "For devstral-2512, on all pairs the structure model is not distinguishable from the single flag 'attempt not finished' (+0.037 [−0.000; +0.076] with pooled training, +0.017 [−0.021; +0.057] with within-setting training). Pooled over both settings it adds +0.033 [+0.004; +0.062] beyond the flag with pooled training, but not with within-setting training (+0.008 [−0.021; +0.036])." | "the attempt-level signal is only whether the attempt finished" и "structure adds nothing beyond finishing" (неверно для двух настроек при T1); "structure captures how the agent works"; числа выбора из k как доказательство У7 (они относятся к У9) |

Числа в предложенной строке взяты из индекса набора (ключи указаны) и совпадают с `outputs/` [П, приложение А; база
0.544 — `outputs/e15_kth_within.csv`, `not finished`, devstral, `all`]. После правки шаблона:

```
python -m src.paper_kit.build build
python -m src.paper_kit.build check
python -m src.paper_check
```

## 4. Позиционирование относительно arXiv 2611.08285

Заявки на первенство нет [П: поиск по печатному тексту слов first, novel, to our knowledge, for the first time, unlike
prior, pioneer, state of the art; «first» встречается только как «first check»].

- **Введение** (`01_introduction.tex:8`) описывает работу Shi и Assunção нейтрально: префиксы идущих прогонов,
  разделение эффектов задачи, модели и прогона.
- **Список вкладов** без «first».
- **Related Work** (`07_related_conclusion.tex:4`) следует `02_related_work.md`, §1, «Как писать»: «Concurrent work
  reaches the same decomposition on the same benchmark».

Две желательные правки (Н13):

- «We add post-submission assessment … within-unit evaluation on repeated runs …» стоит сразу после фразы о 2611.08285.
  Рецензент может прочитать это как новизну вообще, а внутри единицы уже оценивает 2610.05572 (следующая фраза). Указать,
  относительно чего.

  Было:

  ```latex
  We add post-submission assessment on full trajectories,
  ```

  Стало:

  ```latex
  Relative to that work, we add post-submission assessment on full trajectories,
  ```

- `02_related_work.md` требует ответить на «trajectory structure discriminates consistently» (Mehtiyev и Assunção). Сейчас
  в статье только вопрос, без нашего результата.

  Было:

  ```latex
  We ask what structure adds beyond model and length, then compare outcomes within a task and within a model--task unit.
  ```

  Стало:

  ```latex
  In our data, structure adds nothing measurable beyond model identity and length (Section~\ref{sec:decomposition}), and within a task or a unit its signal is weak.
  ```

## 5. Понятность без репозитория: обозначения до первого употребления

| обозначение | первое употребление | где определено | вывод |
|---|---|---|---|
| AUROC, C3 | аннотация | аннотация | есть |
| setting (настройка) | аннотация `00:6`, введение `01:6` | нигде | **Н6** |
| unit | введение `01:6` (словами) | `02:22` | есть |
| finished / cut-off | аннотация (словами) | `02:22` | есть |
| lift | аннотация `00:6` | `03:32` (словами) | Н18 |
| агент–модель, связка | `02:14` | `02:14` | есть; но сколько связок и задач — не сказано (Н5) |
| старый / новый формат логов | `02:27`, `06:4` | нигде | **Н5** |
| `S`, `M`, `LEN`, `N`, `O`, `D` | `02:33`, `02:38` | там же | есть (до Table I) |
| T1, T2, T3 | `02:33` | `02:33` | дальше в тексте только «pooled / within-setting training»; T3 не используется — Н7 |
| pooled / within-task / within-unit AUROC | `02:38` | `02:38` | есть |
| precision@10%, recall@10% | Table I | подпись Table I | есть |
| что измеряет выбор из k; «pp» | `04:24`, `05:8` | нигде | Н11 |
| first check, confirmatory check | `02:46` | `02:46` | есть |
| strict, broad | Table II | нигде | **Н8** |
| article population / earlier population | `03:9` / `05:8` | `03:9` / нигде | Н9 |
| consolidation analysis; permutation tests, Holm | `02:52` | нигде; в результатах не встречаются | **Н10** |
| Opus 4.5 high | `02:27` | нигде | Н17 |
| «21 columns with 20 distinct features» | `02:33` | нигде | Н7 |

### Н5. `02_data.tex:19` — состав корпуса, два формата, пустые патчи

Было:

```latex
\numsrc{e15.ne.runs@L66}{7\,732} submitted runs with non-empty patches and an unresolved proportion of \numsrc{e15.ne.base@L65}{0.319}. Non-submitted runs are excluded; submitted empty patches enter only a population-sensitivity comparison.
```

Стало:

```latex
\numsrc{e15.ne.runs@L66}{7\,732} submitted runs with non-empty patches on \numsrc{e0.tasks@L18}{500} tasks, with an unresolved proportion of \numsrc{e15.ne.base@L65}{0.319}. The runs come from \numsrc{e0.combos@L16}{16} agent--model combinations, \numsrc{e13.gen.k@L42}{8} for each of two scaffold generations (v1.x and v2.0.0) whose trajectory logs differ in format. Runs that were not submitted are excluded, as are the \numsrc{e15.empty.n@L103}{132} submitted empty patches, all of them unresolved; only the audit of success claims in Section~\ref{sec:words} uses all \numsrc{e15.all.runs@L99}{7\,864} submitted runs.
```

(«All of them unresolved» — `reports/E15_REPORT.md`, стр. 81; `outputs/e15_summary.json`: `empty_unresolved` 132 [П].)

### Н6. «setting»

`02_data.tex:22`. Было:

```latex
Repeated runs come from ASSERT-KTH's nano-agent corpus~\cite{bjarnason2026randomness}, collected with \numsrc{kth.runs_per_task@L181}{10} runs per task.
```

Стало:

```latex
Repeated runs come from ASSERT-KTH's nano-agent corpus~\cite{bjarnason2026randomness,assertkth2026artifacts}. A \emph{setting} is the nano-agent scaffold with one model; each setting was run \numsrc{kth.runs_per_task@L181}{10} times per task.
```

`01_introduction.tex:6`. Было:

```latex
A within-unit ranking compares attempts by the same model in the same setting on the same task.
```

Стало:

```latex
A within-unit ranking compares repeated attempts by the same model and scaffold configuration (a \emph{setting}) on the same task.
```

`00_front.tex:6`. Было:

```latex
the structure model trained within each setting yields AUROC
```

Стало:

```latex
the structure model trained separately for each model yields AUROC
```

### Н7. `02_data.tex:33`, `:35` — схемы обучения и число признаков

Было:

```latex
T1 pools settings; T2 fits each setting separately; T3 fits within-setting models on finished attempts only.
```

Стало:

```latex
On repeated runs, \emph{pooled training} fits one model on both settings and \emph{within-setting training} fits one model per setting.
```

Было:

```latex
on the repeated runs, \numsrc{m.folds.t1@L62}{5} folds over the pooled settings for T1 and \numsrc{m.folds.t2@L211}{5} within each setting for T2 and T3.
```

Стало:

```latex
on the repeated runs, \numsrc{m.folds.t1@L62}{5} folds for pooled training and \numsrc{m.folds.t2@L211}{5} within each setting for within-setting training.
```

Было:

```latex
\numsrc{rev.s21@L251}{21} columns with \numsrc{rev.s20@L250}{20} distinct features.
```

Стало (рецензия, стр. 248: `seg_len_steps` и `n_steps_after_last_edit` совпадают):

```latex
\numsrc{rev.s20@L250}{20} distinct features (\numsrc{rev.s21@L251}{21} columns, two of which coincide).
```

### Н8. `05_agent_words.tex:12` — подпись Table II

Определения взяты из `reports/G0_HUMAN_CHECK.md`, стр. 29–30. В подписи нужны кавычки, а не `\emph`: подписи таблиц
IEEEtran набираются капителью, и `\emph` даёт предупреждение о шрифте `T1/ptm/m/scit` [П].

Было:

```latex
Corrected claims are compared as differences of proportions in the earlier audit including empty patches.
```

Стало:

```latex
Corrected claims are differences of proportions in the audit of messages drawn from all submitted runs, including empty patches; ``strict'' counts only explicit statements of the result, ``broad'' also counts approval of one's own work.
```

### Н9. `05_agent_words.tex:8`

Было:

```latex
from the earlier population of \numsrc{e15.all.runs@L99}{$7\,864$} submitted runs including empty patches
```

Стало:

```latex
drawn from all \numsrc{e15.all.runs@L99}{$7\,864$} submitted runs, including those with empty patches
```

Метки аудита автор после анализа просмотрел целиком (`reports/G0_HUMAN_CHECK.md`, дополнение 2026-11-10, стр.
106–108). Поэтому «model-assisted labels reviewed by the author» и фраза в ограничениях (`06_transfer.tex:6`) верны [П].

### Н10. `02_data.tex:52`

Было:

```latex
Within-unit permutation tests use Holm correction across settings where specified. Protocols precede the corresponding analyses in the commit sequence; the consolidation analysis covers partly known results, whereas the C3 check is confirmatory. Commit ordering does not independently certify when analyses occurred.
```

Стало:

```latex
Protocols precede the corresponding analyses in the project's commit history. Most reported results come from a consolidating analysis that revisits partly known results, whereas the C3 check was confirmatory. Commit order does not independently certify when analyses occurred.
```

### Н11. `02_data.tex:41` — что измеряет выбор из k

Метрика взята из `reports/E15_PROTOCOL.md`, стр. 92 и 134: доля решённых выбранных попыток, разность в п.п.

Было:

```latex
random subsets per task, comparing the lowest-risk attempt with random selection among submitted or finished attempts.
```

Стало:

```latex
random subsets per task: we pick the lowest-risk attempt and report the change in the share of resolved picks, in percentage points (pp), against a random submitted or a random finished attempt.
```

### Н12. `02_data.tex:49`

Было:

```latex
the questions are asked at temperature \numsrc{e11b.temp@L39}{0} in the first check and \numsrc{e16.temp@L155}{0} in the confirmatory one.
```

Стало:

```latex
both checks ask their questions at temperature \numsrc{e16.temp@L155}{0}.
% The first check (E11b) used the same temperature: key e11b.temp.
```

### Н15. `07_related_conclusion.tex:15`

`rev.s20`, `rev.s21` и `rev.g0.power` (24 pp) взяты из `review/REVIEW.md`, а не из выходов скриптов проекта [П:
этих чисел нет в `outputs/`].

Было:

```latex
All reported numerical results were taken from the outputs of reproducible scripts in the project repository.
```

Стало:

```latex
All reported numerical results come from the project's analysis reports, generated by reproducible scripts; three design figures (the feature counts and the audit's detectable difference) come from an independent review of the code.
```

### Н17, Н18

`02_data.tex:27`. Было:

```latex
from Opus 4.5 high and Opus 4.6,
```

Стало:

```latex
from Claude Opus 4.5 (high reasoning effort) and Claude Opus 4.6,
```

`00_front.tex:6`. Было:

```latex
(lift \numsrc{e15.lift.ne@L106}{$1.89$})
```

Стало:

```latex
(lift \numsrc{e15.lift.ne@L106}{$1.89$} over the base rate)
```

## 6. Страницы, TODO, недозаполненные строки

**Страницы** [П]:
- PDF ветки — 5 страниц при плане 6.0 с. вместе с заголовком, аннотацией и литературой;
- на 5-й странице только литература [5]–[16] (левая колонка, около половины);
- запас — около страницы, правки Н5–Н11 в него помещаются: после всех правок по-прежнему 5 страниц (раздел 7).

**TODO** (печатаются):
- `00_front.tex:2` — `[TODO: authors]` (Н14). Замена — данные автора:

  ```latex
  \author{\IEEEauthorblockN{<Name>}\IEEEauthorblockA{<Affiliation>\\<e-mail>}}
  ```

- `07_related_conclusion.tex:15` — `[TODO: align with the conference AI policy]` (Н20). Заполнить по правилам
  выбранной конференции; руководителю можно отдать и с ним.

**Недозаполненные строки** [П]: 17 Underfull (badness 1 360–10 000), Overfull нет. Расположение по журналу:

| файл, строки | число | что там |
|---|---|---|
| `00_front.tex:9–11` | 1 (5652) | ключевые слова |
| `02_data.tex:33–36` | 1 (4765) | «Features and models» |
| `03_decomposition.tex:30–31` | 3 (10000, 6842, 10000) | три интервала подряд: «Beyond task difficulty …» — заметно разреженные строки |
| `04_attempt_level.tex:8–9` | 3 (1688–2951) | интервалы S − флаг |
| `05_agent_words.tex` | 1 `\vbox` (10000) при выводе страницы | разрыв колонки рядом с Table II и сноской |
| `06_transfer.tex:4–5` | 7 (1360–7722) | абзац переноса: шесть интервалов подряд |
| `main.bbl:50–52` | 1 (2088) | ссылка [10], длинный заголовок issue |

**Н16** (`main.tex:14`). Добавить после `\usepackage{cite}`:

```latex
\usepackage{microtype}
```

Проверено на копии статьи [П]: Underfull 17 → 6, страниц по-прежнему 5, Overfull 0. Со всеми правками этого файла
остаётся 5 Underfull:
- `00_front:9–11`;
- `02:33–36`;
- два в `03:30–31`;
- `04:8–9`.

Пакет `microtype` в TeX Live этой машины доустановлен (`tlmgr install microtype`; на окружение Codex с Debian TeX Live
не проверялось [Г]).

### Н4. Список литературы печатает служебные пометки

В PDF у [2], [5], [6], [7], [9], [10] печатаются:
- «the page refused automated access; URL and release month as linked from the Vals AI … page»;
- «1.0.0 not checked»;
- «downloaded 2026-09-23/24 (16 runs) and 2026-11-08 (4 runs)»;
- «opened 2025-10-16 by user wentinghome»;
- URL дважды: из `howpublished` и из `url`.

Правка — в шаблоне набора, `refs.bib` статьи — его копия (`paper_check` требует совпадения):
`src/paper_kit/templates/references.bib`, записи `@misc` в строках 227–281.

В каждой из шести записей:
1. удалить строку `howpublished = {\url{…}},`;
2. переименовать нынешнее поле `note` в `annote` (IEEEtran.bst его не печатает, сведения сохраняются);
3. добавить новое поле `note` (по записи):

```bibtex
% openai2024sweverified
  note         = {Accessed 2026-11-13}
% minisweagent2025
  note         = {{GitHub} repository; scaffold versions 1.0.0 to 2.0.0. Accessed 2026-11-13}
% swebench2026bashonly
  note         = {Leaderboard tab ``Bash Only''; trajectories and evaluation logs from the public submissions bucket. Accessed 2026-11-13}
% assertkth2026artifacts
  note         = {{Hugging Face} dataset, revision 5db0c4b. Accessed 2026-11-13}
% swebench2025issue484
  note         = {{GitHub} issue \#484. Accessed 2026-11-13}
% valsai2026swebench
  note         = {Archived benchmark: ``performance on this benchmark has saturated''. Accessed 2026-11-13}
```

Фигурные скобки вокруг «GitHub» и «Hugging Face» обязательны: иначе IEEEtran печатает «gitHub», «hugging Face» [П]. Затем:

```
python -m src.paper_kit.build build
copy paper_kit\references.bib paper\refs.bib
```

## 7. Как проверены предложенные замены

Все замены Н1–Н18, кроме Н14 (там нужны данные автора), применены к копии `paper/` и нужных файлов `paper_kit/`
вне репозитория [П]. Результат:
- `src.paper_check.check` на копии: 121 `\numsrc`, все ключи в индексе, все значения совпали, устаревших строк 0, чисел
  без `\numsrc` 0, `\cite` все в `refs.bib`, ни одного «только для диссертации», копии совпадают, TODO 2;
- `latexmk -pdf`: 5 страниц, Overfull 0, Underfull 5, неразрешённых ссылок 0;
- BibTeX: 0 ошибок и предупреждений;
- предупреждений LaTeX нет (после замены `\emph` на кавычки в Н8);
- в списке литературы служебных пометок и двойных URL нет.

Номера строк индекса в заменах (`@L…`) — текущие для `4d60a06`. Если набор пересоберут, `python -m src.paper_check`
поправит их сам.

## Приложение А. Сверка `\numsrc` до `outputs/` (98 вхождений, 86 ключей)

Столбец «популяция / схема / пары / шкала» — фильтры строки `outputs/`, выбранные по тексту статьи; «—» — фильтр не нужен. Значения `outputs/` умножены на 100 там, где шкала — проценты или п.п.

﻿<!-- uses checked: 98; distinct keys: 86; match: 98; mismatch: 0 -->
| файл:строка | ключ | в статье | популяция / схема / пары / шкала | outputs/ (точка; ДИ) | совпало |
|---|---|---|---|---|---|
| `00_front.tex:6` | `e15.ne.MS.p10` | $0.603\,[0.542;\,0.658]$ | P_ne (7 732) · — · — · precision@10% of M+S | 0.6034; 0.5419; 0.6580 | да |
| `00_front.tex:6` | `e15.lift.ne` | $1.89$ | P_ne (7 732) · — · — · lift = p@10(M+S) / unresolved share | 1.8918 | да |
| `00_front.tex:6` | `e15.diff.MS_MLEN.ne` | $+0.003\,[-0.003;\,+0.009]$ | P_ne (7 732) · — · — · AUROC difference, M+S − M+LEN | 0.0029; -0.0033; 0.0090 | да |
| `00_front.tex:6` | `e15k.dev.s2.ff` | $0.510\,[0.459;\,0.557]$ | KTH devstral · T2 (within setting) · finished pairs · within-unit AUROC | 0.5104; 0.4593; 0.5573 | да |
| `00_front.tex:6` | `e16.all` | $0.551\,[0.520;\,0.584]$ | E16, devstral · — · all finished pairs (1 475), unparsed = tie · within-unit AUROC | 0.5512; 0.5203; 0.5843 | да |
| `02_data.tex:19` | `e15.ne.runs` | 7\,732 | P_ne (7 732) · — · — · count | 7732 | да |
| `02_data.tex:19` | `e15.ne.base` | 0.319 | P_ne (7 732) · — · — · share | 0.3189 | да |
| `02_data.tex:22` | `kth.runs_per_task` | 10 | KTH both settings · — · — · distinct runs per setting | 10 | да |
| `02_data.tex:22` | `e8.qwen.runs` | 4247 | KTH Qwen3-32B labelled attempts · — · — · count | 4247 | да |
| `02_data.tex:22` | `e8.dev.runs` | 4978 | KTH devstral labelled attempts · — · — · count | 4978 | да |
| `02_data.tex:27` | `e14.ne.runs` | 984 | Opus 4.5/4.6 without empty patch · — · — · count | 984 | да |
| `02_data.tex:35` | `e0.folds` | 5 | leaderboard · — · — · distinct folds in outputs/folds.csv | 5 | да |
| `02_data.tex:46` | `e16.pairs.all` | 1\,475 | E16 · — · all finished pairs · count | 1475 | да |
| `02_data.tex:46` | `e16.pairs.new` | 595 | E16 · — · new-answer pairs · count | 595 | да |
| `03_decomposition.tex:9` | `e15.ne.runs` | $7\,732$ | P_ne (7 732) · — · — · count | 7732 | да |
| `03_decomposition.tex:9` | `e15.ne.D` | $0.926\,[0.912;\,0.936]$ | P_ne (7 732) · — · — · pooled AUROC of D | 0.9263; 0.9122; 0.9361 | да |
| `03_decomposition.tex:20` | `e15.ne.D` | $0.926\,[0.912;\,0.936]$ | P_ne (7 732) · — · — · pooled AUROC of D | 0.9263; 0.9122; 0.9361 | да |
| `03_decomposition.tex:20` | `e15.ne.D.p10` | $0.972\,[0.957;\,0.983]$ | P_ne (7 732) · — · — · precision@10% of D | 0.9718; 0.9570; 0.9829 | да |
| `03_decomposition.tex:20` | `e15.ne.D.rec` | $0.305$ | P_ne (7 732) · — · — · recall@10% of D | 0.3050 | да |
| `03_decomposition.tex:21` | `e15.ne.M` | $0.584\,[0.572;\,0.599]$ | P_ne (7 732) · — · — · pooled AUROC of M | 0.5842; 0.5715; 0.5991 | да |
| `03_decomposition.tex:21` | `e15.ne.M.within` | $0.734\,[0.707;\,0.763]$ | P_ne (7 732) · — · — · within-task AUROC of M | 0.7344; 0.7070; 0.7629 | да |
| `03_decomposition.tex:21` | `e15.ne.M.p10` | $0.445\,[0.410;\,0.488]$ | P_ne (7 732) · — · — · precision@10% of M | 0.4447; 0.4099; 0.4880 | да |
| `03_decomposition.tex:21` | `e15.ne.M.rec` | $0.140$ | P_ne (7 732) · — · — · recall@10% of M | 0.1396 | да |
| `03_decomposition.tex:22` | `e15.ne.MN` | $0.673\,[0.649;\,0.698]$ | P_ne (7 732) · — · — · pooled AUROC of M+N | 0.6729; 0.6489; 0.6976 | да |
| `03_decomposition.tex:22` | `e15.ne.MN.within` | $0.661\,[0.636;\,0.687]$ | P_ne (7 732) · — · — · within-task AUROC of M+N | 0.6606; 0.6355; 0.6871 | да |
| `03_decomposition.tex:22` | `e15.ne.MN.p10` | $0.578\,[0.522;\,0.633]$ | P_ne (7 732) · — · — · precision@10% of M+N | 0.5775; 0.5220; 0.6329 | да |
| `03_decomposition.tex:22` | `e15.ne.MN.rec` | $0.181$ | P_ne (7 732) · — · — · recall@10% of M+N | 0.1813 | да |
| `03_decomposition.tex:23` | `e15.ne.MLEN` | $0.675\,[0.652;\,0.697]$ | P_ne (7 732) · — · — · pooled AUROC of M+LEN | 0.6749; 0.6517; 0.6972 | да |
| `03_decomposition.tex:23` | `e15.ne.MLEN.within` | $0.667\,[0.641;\,0.693]$ | P_ne (7 732) · — · — · within-task AUROC of M+LEN | 0.6671; 0.6406; 0.6930 | да |
| `03_decomposition.tex:23` | `e15.ne.MLEN.p10` | $0.605\,[0.545;\,0.659]$ | P_ne (7 732) · — · — · precision@10% of M+LEN | 0.6047; 0.5446; 0.6585 | да |
| `03_decomposition.tex:23` | `e15.ne.MLEN.rec` | $0.190$ | P_ne (7 732) · — · — · recall@10% of M+LEN | 0.1898 | да |
| `03_decomposition.tex:24` | `e15.ne.S` | $0.654\,[0.630;\,0.676]$ | P_ne (7 732) · — · — · pooled AUROC of S | 0.6539; 0.6299; 0.6756 | да |
| `03_decomposition.tex:24` | `e15.ne.S.within` | $0.602\,[0.576;\,0.629]$ | P_ne (7 732) · — · — · within-task AUROC of S | 0.6022; 0.5762; 0.6288 | да |
| `03_decomposition.tex:24` | `e15.ne.S.p10` | $0.561\,[0.506;\,0.614]$ | P_ne (7 732) · — · — · precision@10% of S | 0.5607; 0.5058; 0.6137 | да |
| `03_decomposition.tex:24` | `e15.ne.S.rec` | $0.176$ | P_ne (7 732) · — · — · recall@10% of S | 0.1760 | да |
| `03_decomposition.tex:25` | `e15.ne.MS` | $0.678\,[0.653;\,0.701]$ | P_ne (7 732) · — · — · pooled AUROC of M+S | 0.6779; 0.6533; 0.7008 | да |
| `03_decomposition.tex:25` | `e15.ne.MS.within` | $0.658\,[0.632;\,0.685]$ | P_ne (7 732) · — · — · within-task AUROC of M+S | 0.6577; 0.6321; 0.6852 | да |
| `03_decomposition.tex:25` | `e15.ne.MS.p10` | $0.603\,[0.542;\,0.658]$ | P_ne (7 732) · — · — · precision@10% of M+S | 0.6034; 0.5419; 0.6580 | да |
| `03_decomposition.tex:25` | `e15.ne.MS.rec` | $0.189$ | P_ne (7 732) · — · — · recall@10% of M+S | 0.1894 | да |
| `03_decomposition.tex:30` | `e15.diff.DMS_DM.ne` | $+0.001\,[-0.000;\,+0.002]$ | P_ne (7 732) · — · — · AUROC difference, D+M+S − D+M | 0.0008; -0.0004; 0.0019 | да |
| `03_decomposition.tex:30` | `e15.diff.MS_MLEN.ne` | $+0.003\,[-0.003;\,+0.009]$ | P_ne (7 732) · — · — · AUROC difference, M+S − M+LEN | 0.0029; -0.0033; 0.0090 | да |
| `03_decomposition.tex:30` | `e15.diff.MS_MN.ne` | $+0.005\,[-0.003;\,+0.012]$ | P_ne (7 732) · — · — · AUROC difference, M+S − M+N | 0.0049; -0.0034; 0.0124 | да |
| `03_decomposition.tex:32` | `e15.lift.ne` | $1.89$ | P_ne (7 732) · — · — · lift = p@10(M+S) / unresolved share | 1.8918 | да |
| `03_decomposition.tex:32` | `e15.ne.base` | $0.319$ | P_ne (7 732) · — · — · share | 0.3189 | да |
| `03_decomposition.tex:32` | `e15.ne.MS.rec` | $0.189$ | P_ne (7 732) · — · — · recall@10% of M+S | 0.1894 | да |
| `03_decomposition.tex:32` | `e15.ne.maxrec` | $0.313$ | P_ne (7 732) · — · — · recall@10%, max = 10% of runs / unresolved | 0.3135 | да |
| `03_decomposition.tex:35` | `e7.ne.A` | $-0.008\,[-0.019;\,+0.002]$ | P_ne (7 732) · — · — · pooled AUROC difference, M+S+A − M+S | -0.0084; -0.0188; 0.0020 | да |
| `03_decomposition.tex:35` | `e7.ne.R` | $+0.008\,[-0.016;\,+0.033]$ | P_ne (7 732) · — · — · pooled AUROC difference, M+S+R − M+S | 0.0081; -0.0157; 0.0329 | да |
| `04_attempt_level.tex:8` | `e15k.dev.s1.all` | $0.581\,[0.545;\,0.618]$ | KTH devstral · T1 (pooled) · all pairs · within-unit AUROC | 0.5812; 0.5447; 0.6182 | да |
| `04_attempt_level.tex:8` | `e8.qwen.p2` | $0.530\,[0.489;\,0.571]$ | KTH Qwen3-32B · T1 (E8 P2 = pooled) · all pairs · within-unit AUROC | 0.5301; 0.4890; 0.5706 | да |
| `04_attempt_level.tex:8` | `e15k.dev.s1_nf` | $+0.037\,[-0.000;\,+0.076]$ | KTH devstral · T1 · all pairs · AUROC diff S − «not finished» | 0.0375; -0.0000; 0.0757 | да |
| `04_attempt_level.tex:8` | `e15k.dev.s2_nf` | $+0.017\,[-0.021;\,+0.057]$ | KTH devstral · T2 · all pairs · AUROC diff S − «not finished» | 0.0170; -0.0213; 0.0571 | да |
| `04_attempt_level.tex:8` | `e15k.both.s1_nf` | $+0.033\,[+0.004;\,+0.062]$ | KTH both settings · T1 · all pairs · AUROC diff S − «not finished» | 0.0334; 0.0037; 0.0615 | да |
| `04_attempt_level.tex:8` | `e15k.both.s2_nf` | $+0.008\,[-0.021;\,+0.036]$ | KTH both settings · T2 · all pairs · AUROC diff S − «not finished» | 0.0082; -0.0214; 0.0358 | да |
| `04_attempt_level.tex:14` | `e15k.dev.s2.ff` | $0.510\,[0.459;\,0.557]$ | KTH devstral · T2 (within setting) · finished pairs · within-unit AUROC | 0.5104; 0.4593; 0.5573 | да |
| `04_attempt_level.tex:14` | `e15k.both.s1.ff` | $0.534\,[0.503;\,0.563]$ | KTH both settings · T1 · finished pairs · within-unit AUROC | 0.5339; 0.5028; 0.5629 | да |
| `04_attempt_level.tex:14` | `e15k.both.s2.ff` | $0.503\,[0.471;\,0.533]$ | KTH both settings · T2 · finished pairs · within-unit AUROC | 0.5033; 0.4711; 0.5333 | да |
| `04_attempt_level.tex:14` | `e15k.dev.so2.ff` | $0.549\,[0.502;\,0.593]$ | KTH devstral · T2 · finished pairs · within-unit AUROC of S+O | 0.5486; 0.5024; 0.5931 | да |
| `04_attempt_level.tex:18` | `e15k.qwen.s2.ff` | $0.498\,[0.456;\,0.539]$ | KTH Qwen3-32B · T2 · finished pairs · within-unit AUROC | 0.4984; 0.4564; 0.5387 | да |
| `04_attempt_level.tex:18` | `e15k.dev.so_s_ff` | $+0.038\,[+0.011;\,+0.069]$ | KTH devstral · T2 · finished pairs · AUROC diff S+O − S | 0.0382; 0.0110; 0.0693 | да |
| `04_attempt_level.tex:18` | `e15k.dev.so_s_ff.t1` | $+0.020\,[-0.008;\,+0.050]$ | KTH devstral · T1 · finished pairs · AUROC diff S+O − S | 0.0201; -0.0083; 0.0500 | да |
| `04_attempt_level.tex:21` | `e15v.lat.task.pt` | $50.0\%$ | KTH labelled attempts, both settings · — · — · latent share, % | 49.9978 | да |
| `04_attempt_level.tex:21` | `e15v.lat.attempt.pt` | $8.6\%$ | KTH labelled attempts, both settings · — · — · latent share, % | 8.6320 | да |
| `04_attempt_level.tex:21` | `e15v.att.dev` | $11.6\%$ | KTH labelled attempts, devstral · — · — · latent share within setting, % | 11.6007 | да |
| `04_attempt_level.tex:21` | `e15v.att.qwen` | $16.9\%$ | KTH labelled attempts, Qwen3-32B · — · — · latent share within setting, % | 16.9222 | да |
| `04_attempt_level.tex:21` | `e15v.obs.attempt` | $26.0\%\,[24.0;\,28.3]$ | KTH labelled attempts, both settings · — · — · observed share, % | 25.9582; 23.9991; 28.2784 | да |
| `04_attempt_level.tex:21` | `e15v.ceil.dev` | $1.000$ | KTH devstral · — · all pairs · within-unit AUROC ceiling (joint model, estimated noise) | 1 | да |
| `04_attempt_level.tex:21` | `e15v.ceil.qwen` | $0.992$ | KTH Qwen3-32B · — · all pairs · within-unit AUROC ceiling (joint model, estimated noise) | 0.9921 | да |
| `04_attempt_level.tex:24` | `e15k.sel.dev.s1` | $+1.60\,[+0.55;\,+2.70]$ | KTH devstral, k = 5 · T1 · lowest S risk vs random submitted · pp of resolved picks | 1.6047; 0.5454; 2.6955 | да |
| `04_attempt_level.tex:24` | `e15k.sel.dev.s1fin` | $+0.71\,[-0.18;\,+1.68]$ | KTH devstral, k = 5 · T1 · among finished vs random finished · pp | 0.7068; -0.1770; 1.6763 | да |
| `04_attempt_level.tex:24` | `e15k.sel.dev.s2fin` | $+0.02\,[-0.94;\,+0.88]$ | KTH devstral, k = 5 · T2 · among finished vs random finished · pp | 0.0188; -0.9392; 0.8794 | да |
| `04_attempt_level.tex:24` | `e15k.sel.dev.so1fin` | $+1.12\,[+0.21;\,+2.06]$ | KTH devstral, k = 5 · T1 · S+O among finished vs random finished · pp | 1.1228; 0.2140; 2.0608 | да |
| `04_attempt_level.tex:24` | `e15k.sel.dev.so2fin` | $+0.76\,[-0.07;\,+1.68]$ | KTH devstral, k = 5 · T2 · S+O among finished vs random finished · pp | 0.7638; -0.0671; 1.6848 | да |
| `05_agent_words.tex:8` | `g0.ne.claim.fail` | $37.1\%$ | P_ne (7 732) · — · — · detector claim share among unresolved, % | 37.1046 | да |
| `05_agent_words.tex:8` | `g0.ne.claim.ok` | $35.6\%$ | P_ne (7 732) · — · — · detector claim share among resolved, % | 35.6438 | да |
| `05_agent_words.tex:8` | `g0.hc.n` | $100$ | P_all audit sample · — · — · messages | 100 | да |
| `05_agent_words.tex:8` | `e15.all.runs` | $7\,864$ | P_all (7 864) · — · — · count | 7864 | да |
| `05_agent_words.tex:20` | `g0.ne.diff` | $-1.5\,\mathrm{pp}\,[-3.9;\,+0.9]$ | P_ne (7 732) · — · — · pooled difference resolved − unresolved, pp | -1.4609; -3.8917; 0.8820 | да |
| `05_agent_words.tex:21` | `g0.ne.within` | $+3.1\,\mathrm{pp}\,[+0.9;\,+5.3]$ | P_ne (7 732) · — · — · within-combination difference, pp | 3.0835; 0.9406; 5.2834 | да |
| `05_agent_words.tex:24` | `g0.hc.strict` | $-0.157\,[-0.321;\,+0.017]$ | P_all audit (100 msgs) · — · — · difference of proportions, strict | -0.1570; -0.3214; 0.0172 | да |
| `05_agent_words.tex:25` | `g0.hc.broad` | $-0.057\,[-0.208;\,+0.094]$ | P_all audit (100 msgs) · — · — · difference of proportions, broad | -0.0569; -0.2081; 0.0944 | да |
| `05_agent_words.tex:28` | `e11b.c4` | $0.518\,[0.469;\,0.562]$ | E11b, 112 finished devstral pairs · — · finished pairs (non-empty final msg) · within-unit AUROC | 0.5179; 0.4688; 0.5625 | да |
| `05_agent_words.tex:29` | `e11b.c4_c3` | $-0.054\,[-0.103;\,+0.000]$ | E11b, 112 pairs · — · finished pairs · AUROC diff C4 − C3 | -0.0536; -0.1027; 0.0000 | да |
| `05_agent_words.tex:30` | `e16.all` | $0.551\,[0.520;\,0.584]$ | E16, devstral · — · all finished pairs (1 475), unparsed = tie · within-unit AUROC | 0.5512; 0.5203; 0.5843 | да |
| `05_agent_words.tex:31` | `e16.new` | $0.534\,[0.489;\,0.581]$ | E16, devstral · — · new-answer pairs (595) · within-unit AUROC | 0.5345; 0.4892; 0.5811 | да |
| `05_agent_words.tex:32` | `e16.c3_so` | $+0.005\,[-0.045;\,+0.055]$ | E16, devstral · S+O within setting · all finished pairs · AUROC diff C3 − S+O | 0.0054; -0.0450; 0.0551 | да |
| `05_agent_words.tex:33` | `e16.c3_g0` | $+0.014\,[-0.028;\,+0.055]$ | E16, devstral · — · all finished pairs · AUROC diff C3 − G0 | 0.0139; -0.0284; 0.0553 | да |
| `05_agent_words.tex:38` | `e11b.pairs` | $112$ | E11b · — · finished pairs · count | 112 | да |
| `05_agent_words.tex:38` | `e16.pairs.all` | $1\,475$ | E16 · — · all finished pairs · count | 1475 | да |
| `05_agent_words.tex:38` | `e16.pairs.all` | $1\,475$ | E16 · — · all finished pairs · count | 1475 | да |
| `05_agent_words.tex:38` | `e15k.dev.pairs.ff` | $1\,493$ | KTH devstral · — · finished pairs (last message without tool call) · count | 1493 | да |
| `05_agent_words.tex:38` | `e16.pairs.new` | $595$ | E16 · — · new-answer pairs · count | 595 | да |
| `06_transfer.tex:4` | `e14.ne.transfer` | $0.631\,[0.583;\,0.676]$ | Opus test, 984 · trained on v2 of P_ne · — · pooled AUROC of S | 0.6309; 0.5832; 0.6762 | да |
| `06_transfer.tex:4` | `e14.ne.within` | $0.615\,[0.567;\,0.662]$ | Opus test, 984 · trained on the new combinations · — · pooled AUROC of S | 0.6146; 0.5674; 0.6624 | да |
| `06_transfer.tex:4` | `e13.ne.v1v2` | $0.613\,[0.583;\,0.644]$ | P_ne v2 test runs · trained on v1 · — · pooled AUROC of S | 0.6127; 0.5825; 0.6444 | да |
| `06_transfer.tex:4` | `e13.ne.v2v2` | $0.645\,[0.614;\,0.673]$ | P_ne v2 test runs · trained on v2 · — · pooled AUROC of S | 0.6449; 0.6138; 0.6732 | да |
| `06_transfer.tex:4` | `e13.ne.v2v1` | $0.598\,[0.574;\,0.623]$ | P_ne v1 test runs · trained on v2 · — · pooled AUROC of S | 0.5984; 0.5737; 0.6228 | да |
| `06_transfer.tex:4` | `e13.ne.v1v1` | $0.665\,[0.639;\,0.689]$ | P_ne v1 test runs · trained on v1 · — · pooled AUROC of S | 0.6651; 0.6388; 0.6894 | да |

Не сверены с outputs/ (параметр, протокол или рецензия): e10.o19, e11b.temp, e15.ci, e15k.k, e16.mostly, e16.temp, e8.boot, e9.nsub, kth.temp, m.folds.t1, m.folds.t2, m.lr.C, rev.g0.power, rev.s20, rev.s21

## Приложение Б. Скрипт сверки

Запуск из корня репозитория: `python verify_outputs.py > verify.md`. Скрипт только читает `outputs/` и `paper/sections/`.

```python
"""Independent check of \\numsrc values in paper/sections/*.tex against outputs/ (not against the kit index).

For each key: the row of outputs/ chosen by explicit filters (population, training scheme T1/T2, pairs all/FF, scale),
the printed numbers (point, CI) compared after the stated scale factor, to the printed number of decimals
(|printed - output| <= half a unit of the last printed digit). Run from the repository root:
    python verify_outputs.py > verify.md
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

O = Path("outputs")
LB = pd.read_csv(O / "e15_leaderboard.csv")
LBD = pd.read_csv(O / "e15_leaderboard_diffs.csv")
KW = pd.read_csv(O / "e15_kth_within.csv")
KWD = pd.read_csv(O / "e15_kth_within_diffs.csv")
VAR = pd.read_csv(O / "e15_variance.csv")
CEIL = pd.read_csv(O / "e15_ceiling.csv")
SEL = pd.read_csv(O / "e15_kth_selection.csv")
E8M = pd.read_csv(O / "e8_metrics.csv")
E16M = pd.read_csv(O / "e16_metrics.csv")
E11M = pd.read_csv(O / "e11b_metrics.csv")
PPM = pd.read_csv(O / "paper_population_metrics.csv")
PPD = pd.read_csv(O / "paper_population_diffs.csv")
E15S = json.load(open(O / "e15_summary.json", encoding="utf-8"))
PP = json.load(open(O / "paper_population.json", encoding="utf-8"))
HC = json.load(open(O / "g0_human_results.json", encoding="utf-8"))
E8S = json.load(open(O / "e8_summary.json", encoding="utf-8"))
DEV, QWEN = "nano-agent-mistral_devstral-2512", "nano-agent-Qwen_Qwen3-32B"


def one(d, **kw):
    for k, v in kw.items():
        d = d[d[k].astype(str) == str(v)]
    assert len(d) == 1, (kw, len(d))
    return d.iloc[0]


def tri(r, a="value", b="ci_lo", c="ci_hi"):
    return [r[a], r[b], r[c]]


lb = lambda m, met: tri(one(LB, population="P_ne", model=m, metric=met))
lbd = lambda m, b, met: tri(one(LBD, population="P_ne", model=m, baseline=b, metric=met), "diff")
kw = lambda s, p, pr: tri(one(KW, scope=s, predictor=p, pairs=pr))
kwd = lambda s, p, b, pr: tri(one(KWD, scope=s, predictor=p, baseline=b, pairs=pr), "diff")
sel = lambda r, b: tri(one(SEL, scope=DEV, k=5, rule=r, baseline=b), "delta_pp")
ppm = lambda part, sc, m, met: tri(one(PPM, part=part, scope=sc, model=m, metric=met))
ppd = lambda part, sc, m, b, met: tri(one(PPD, part=part, scope=sc, model=m, baseline=b, metric=met), "diff")
e16 = lambda sc, p: tri(one(E16M, scope=sc, predictor=p, missing="ties"), "auroc")
g0 = PP["g0"]["P_ne"]
ne = E15S["leaderboard"]["P_ne"]

# key -> (population | scheme | pairs | scale as the paper's text states it, getter, factor)
L = "P_ne (7 732) | — | — | "
SPEC = {
    "e15.ne.runs": (L + "count", lambda: [ne["runs"]], 1),
    "e15.ne.base": (L + "share", lambda: [ne["unresolved_share"]], 1),
    "e15.all.runs": ("P_all (7 864) | — | — | count", lambda: [E15S["leaderboard"]["P_all"]["runs"]], 1),
    "e15.ne.maxrec": (L + "recall@10%, max = 10% of runs / unresolved",
                      lambda: [round(0.1 * ne["runs"]) / round(ne["runs"] * ne["unresolved_share"])], 1),
    "e15.lift.ne": (L + "lift = p@10(M+S) / unresolved share",
                    lambda: [lb("M+S", "p@10")[0] / ne["unresolved_share"]], 1),
    "e15.diff.DMS_DM.ne": (L + "AUROC difference, D+M+S − D+M", lambda: lbd("D+M+S", "D+M", "auroc"), 1),
    "e15.diff.MS_MLEN.ne": (L + "AUROC difference, M+S − M+LEN", lambda: lbd("M+S", "M+LEN", "auroc"), 1),
    "e15.diff.MS_MN.ne": (L + "AUROC difference, M+S − M+N", lambda: lbd("M+S", "M+N", "auroc"), 1),
    "e7.ne.A": (L + "pooled AUROC difference, M+S+A − M+S", lambda: ppd("e7", "P_ne", "M+S+A", "M+S", "auroc"), 1),
    "e7.ne.R": (L + "pooled AUROC difference, M+S+R − M+S", lambda: ppd("e7", "P_ne", "M+S+R", "M+S", "auroc"), 1),
    "e15k.dev.s1.all": ("KTH devstral | T1 (pooled) | all pairs | within-unit AUROC", lambda: kw(DEV, "S-T1", "all"), 1),
    "e8.qwen.p2": ("KTH Qwen3-32B | T1 (E8 P2 = pooled) | all pairs | within-unit AUROC",
                   lambda: tri(one(E8M, scope=QWEN, predictor="P2", metric="within_unit_auroc")), 1),
    "e15k.dev.s1_nf": ("KTH devstral | T1 | all pairs | AUROC diff S − «not finished»",
                       lambda: kwd(DEV, "S-T1", "not finished", "all"), 1),
    "e15k.dev.s2_nf": ("KTH devstral | T2 | all pairs | AUROC diff S − «not finished»",
                       lambda: kwd(DEV, "S-T2", "not finished", "all"), 1),
    "e15k.both.s1_nf": ("KTH both settings | T1 | all pairs | AUROC diff S − «not finished»",
                        lambda: kwd("all", "S-T1", "not finished", "all"), 1),
    "e15k.both.s2_nf": ("KTH both settings | T2 | all pairs | AUROC diff S − «not finished»",
                        lambda: kwd("all", "S-T2", "not finished", "all"), 1),
    "e15k.dev.s2.ff": ("KTH devstral | T2 (within setting) | finished pairs | within-unit AUROC",
                       lambda: kw(DEV, "S-T2", "FF"), 1),
    "e15k.both.s1.ff": ("KTH both settings | T1 | finished pairs | within-unit AUROC", lambda: kw("all", "S-T1", "FF"), 1),
    "e15k.both.s2.ff": ("KTH both settings | T2 | finished pairs | within-unit AUROC", lambda: kw("all", "S-T2", "FF"), 1),
    "e15k.dev.so2.ff": ("KTH devstral | T2 | finished pairs | within-unit AUROC of S+O", lambda: kw(DEV, "S+O-T2", "FF"), 1),
    "e15k.qwen.s2.ff": ("KTH Qwen3-32B | T2 | finished pairs | within-unit AUROC", lambda: kw(QWEN, "S-T2", "FF"), 1),
    "e15k.dev.so_s_ff": ("KTH devstral | T2 | finished pairs | AUROC diff S+O − S", lambda: kwd(DEV, "S+O-T2", "S-T2", "FF"), 1),
    "e15k.dev.so_s_ff.t1": ("KTH devstral | T1 | finished pairs | AUROC diff S+O − S",
                            lambda: kwd(DEV, "S+O-T1", "S-T1", "FF"), 1),
    "e15k.dev.pairs.ff": ("KTH devstral | — | finished pairs (last message without tool call) | count",
                          lambda: [one(KW, scope=DEV, predictor="S-T2", pairs="FF")["n_pairs"]], 1),
    "e15v.lat.task.pt": ("KTH labelled attempts, both settings | — | — | latent share, %",
                         lambda: [one(VAR, population="E8_labelled", scale="latent", component="share_task")["value"]], 100),
    "e15v.lat.attempt.pt": ("KTH labelled attempts, both settings | — | — | latent share, %",
                            lambda: [one(VAR, population="E8_labelled", scale="latent", component="share_attempt")["value"]], 100),
    "e15v.att.dev": ("KTH labelled attempts, devstral | — | — | latent share within setting, %",
                     lambda: [one(VAR, population="E8_labelled", scale="latent_per_setting",
                                  component="share_attempt|devstral-2512")["value"]], 100),
    "e15v.att.qwen": ("KTH labelled attempts, Qwen3-32B | — | — | latent share within setting, %",
                      lambda: [one(VAR, population="E8_labelled", scale="latent_per_setting",
                                   component="share_attempt|Qwen3-32B")["value"]], 100),
    "e15v.obs.attempt": ("KTH labelled attempts, both settings | — | — | observed share, %",
                         lambda: tri(one(VAR, population="E8_labelled", scale="observed", component="share_attempt")), 100),
    "e15v.ceil.dev": ("KTH devstral | — | all pairs | within-unit AUROC ceiling (joint model, estimated noise)",
                      lambda: [one(CEIL, scope=DEV, model="joint (3.2)", eps_kind="eps_hat")["within_ceiling"]], 1),
    "e15v.ceil.qwen": ("KTH Qwen3-32B | — | all pairs | within-unit AUROC ceiling (joint model, estimated noise)",
                       lambda: [one(CEIL, scope=QWEN, model="joint (3.2)", eps_kind="eps_hat")["within_ceiling"]], 1),
    "e15k.sel.dev.s1": ("KTH devstral, k = 5 | T1 | lowest S risk vs random submitted | pp of resolved picks",
                        lambda: sel("S-T1", "submitted-random"), 1),
    "e15k.sel.dev.s1fin": ("KTH devstral, k = 5 | T1 | among finished vs random finished | pp",
                           lambda: sel("S-T1 | finished", "finished-random"), 1),
    "e15k.sel.dev.s2fin": ("KTH devstral, k = 5 | T2 | among finished vs random finished | pp",
                           lambda: sel("S-T2 | finished", "finished-random"), 1),
    "e15k.sel.dev.so1fin": ("KTH devstral, k = 5 | T1 | S+O among finished vs random finished | pp",
                            lambda: sel("S+O-T1 | finished", "finished-random"), 1),
    "e15k.sel.dev.so2fin": ("KTH devstral, k = 5 | T2 | S+O among finished vs random finished | pp",
                            lambda: sel("S+O-T2 | finished", "finished-random"), 1),
    "g0.ne.claim.fail": (L + "detector claim share among unresolved, %", lambda: [g0["claim_unresolved"]], 100),
    "g0.ne.claim.ok": (L + "detector claim share among resolved, %", lambda: [g0["claim_resolved"]], 100),
    "g0.ne.diff": (L + "pooled difference resolved − unresolved, pp", lambda: g0["diff_pooled"], 100),
    "g0.ne.within": (L + "within-combination difference, pp", lambda: g0["diff_within_combo"], 100),
    "g0.hc.n": ("P_all audit sample | — | — | messages", lambda: [HC["rows_with_claim_level"]], 1),
    "g0.hc.strict": ("P_all audit (100 msgs) | — | — | difference of proportions, strict",
                     lambda: [HC["claim_strict_all"]["point"]["diff_true_share_resolved_minus_unresolved"],
                              HC["claim_strict_all"]["ci"]["diff"]["ci_lo"], HC["claim_strict_all"]["ci"]["diff"]["ci_hi"]], 1),
    "g0.hc.broad": ("P_all audit (100 msgs) | — | — | difference of proportions, broad",
                    lambda: [HC["claim_broad_all"]["point"]["diff_true_share_resolved_minus_unresolved"],
                             HC["claim_broad_all"]["ci"]["diff"]["ci_lo"], HC["claim_broad_all"]["ci"]["diff"]["ci_hi"]], 1),
    "e11b.c4": ("E11b, 112 finished devstral pairs | — | finished pairs (non-empty final msg) | within-unit AUROC",
                lambda: tri(one(E11M, scope="all_finished", missing="ties", metric="within_auroc", name="C4")), 1),
    "e11b.c4_c3": ("E11b, 112 pairs | — | finished pairs | AUROC diff C4 − C3",
                   lambda: tri(one(E11M, scope="all_finished", missing="ties", metric="within_auroc_diff",
                                   name="K1': C4 - C3")), 1),
    "e11b.pairs": ("E11b | — | finished pairs | count",
                   lambda: [one(E11M, scope="all_finished", missing="ties", metric="within_auroc", name="C4")["n_pairs"]], 1),
    "e16.all": ("E16, devstral | — | all finished pairs (1 475), unparsed = tie | within-unit AUROC", lambda: e16("all_pairs", "C3"), 1),
    "e16.new": ("E16, devstral | — | new-answer pairs (595) | within-unit AUROC", lambda: e16("new_pairs", "C3"), 1),
    "e16.c3_so": ("E16, devstral | S+O within setting | all finished pairs | AUROC diff C3 − S+O", lambda: e16("all_pairs", "C3 - S+O"), 1),
    "e16.c3_g0": ("E16, devstral | — | all finished pairs | AUROC diff C3 − G0", lambda: e16("all_pairs", "C3 - G0"), 1),
    "e16.pairs.all": ("E16 | — | all finished pairs | count", lambda: [one(E16M, scope="all_pairs", predictor="C3", missing="ties")["pairs"]], 1),
    "e16.pairs.new": ("E16 | — | new-answer pairs | count", lambda: [one(E16M, scope="new_pairs", predictor="C3", missing="ties")["pairs"]], 1),
    "e14.ne.runs": ("Opus 4.5/4.6 without empty patch | — | — | count", lambda: [PP["e14"]["new_runs"]], 1),
    "e14.ne.transfer": ("Opus test, 984 | trained on v2 of P_ne | — | pooled AUROC of S",
                        lambda: ppm("e14", "new combos together", "S transfer", "auroc"), 1),
    "e14.ne.within": ("Opus test, 984 | trained on the new combinations | — | pooled AUROC of S",
                      lambda: ppm("e14", "new combos together", "S upper", "auroc"), 1),
    "e13.ne.v1v2": ("P_ne v2 test runs | trained on v1 | — | pooled AUROC of S", lambda: ppm("e13", "test v2", "S v1->v2", "auroc"), 1),
    "e13.ne.v2v2": ("P_ne v2 test runs | trained on v2 | — | pooled AUROC of S", lambda: ppm("e13", "test v2", "S v2->v2", "auroc"), 1),
    "e13.ne.v2v1": ("P_ne v1 test runs | trained on v2 | — | pooled AUROC of S", lambda: ppm("e13", "test v1", "S v2->v1", "auroc"), 1),
    "e13.ne.v1v1": ("P_ne v1 test runs | trained on v1 | — | pooled AUROC of S", lambda: ppm("e13", "test v1", "S v1->v1", "auroc"), 1),
    "e8.qwen.runs": ("KTH Qwen3-32B labelled attempts | — | — | count", lambda: [E8S["descriptives"][QWEN]["runs"]], 1),
    "e8.dev.runs": ("KTH devstral labelled attempts | — | — | count", lambda: [E8S["descriptives"][DEV]["runs"]], 1),
    "kth.runs_per_task": ("KTH both settings | — | — | distinct runs per setting",
                          lambda: [pd.read_csv(O / "e8_runs.csv.gz", usecols=["setting", "run"]).groupby("setting").run.nunique().max()], 1),
    "e0.folds": ("leaderboard | — | — | distinct folds in outputs/folds.csv", lambda: [pd.read_csv(O / "folds.csv").fold.nunique()], 1),
    "e15.ci": ("leaderboard | — | — | interval level, % (from the CI columns: not stored; see note)", None, 1),
}
del SPEC["e15.ci"]
for m, pre in (("D", "D"), ("M", "M"), ("M+N", "MN"), ("M+LEN", "MLEN"), ("S", "S"), ("M+S", "MS")):
    SPEC[f"e15.ne.{pre}"] = (L + f"pooled AUROC of {m}", (lambda m=m: lb(m, "auroc")), 1)
    SPEC[f"e15.ne.{pre}.p10"] = (L + f"precision@10% of {m}", (lambda m=m: lb(m, "p@10")), 1)
    SPEC[f"e15.ne.{pre}.rec"] = (L + f"recall@10% of {m}", (lambda m=m: [one(LB, population="P_ne", model=m, metric="recall@10")["value"]]), 1)
    if m != "D":
        SPEC[f"e15.ne.{pre}.within"] = (L + f"within-task AUROC of {m}", (lambda m=m: lb(m, "within")), 1)


def printed_numbers(v: str) -> list[tuple[float, int]]:
    s = v.replace("$", "").replace("\\,", "").replace("\\%", "%").replace("\\mathrm{pp}", "").replace("−", "-")
    s = re.sub(r"\\mathrm\{[^}]*\}", " ", s)
    s = s.replace("k=5", "").replace("k\\,=\\,5", "")
    out = []
    for m in re.finditer(r"[-+]?\d+(?:\.\d+)?", s):
        t = m.group(0)
        out.append((float(t), len(t.split(".")[1]) if "." in t else 0))
    return out


uses = []
for f in sorted(Path("paper/sections").glob("*.tex")):
    text = f.read_text(encoding="utf-8")
    for m in re.finditer(r"\\numsrc\{([^@}]+)@L\d+\}\{((?:[^{}]|\{[^{}]*\})*)\}", text):
        if re.search(r"(?<!\\)%", text[text.rfind("\n", 0, m.start()) + 1:m.start()]):
            continue  # commented out (an escaped \% is not a comment)
        uses.append((f.name, text.count("\n", 0, m.start()) + 1, m.group(1), m.group(2)))

rows, ok, bad, seen = [], 0, 0, set()
for fname, line, key, val in uses:
    if key not in SPEC:
        continue
    desc, get, factor = SPEC[key]
    outs = [x * factor for x in get()]
    pr = printed_numbers(val)
    nums = pr[:len(outs)]
    good = len(nums) == len(outs) and all(abs(p - o) <= 0.5 * 10 ** -d + 1e-9 for (p, d), o in zip(nums, outs))
    ok += good
    bad += not good
    seen.add(key)
    shown = "; ".join(str(int(o)) if float(o).is_integer() and abs(o) >= 1 else f"{o:.4f}" for o in outs)
    desc2 = desc.replace(" | ", " · ")
    rows.append(f"| `{fname}:{line}` | `{key}` | {val.replace('|', '/')} | {desc2} | {shown} | {'да' if good else '**НЕТ**'} |")

print(f"<!-- uses checked: {len(rows)}; distinct keys: {len(seen)}; match: {ok}; mismatch: {bad} -->")
print("| файл:строка | ключ | в статье | популяция / схема / пары / шкала | outputs/ (точка; ДИ) | совпало |")
print("|---|---|---|---|---|---|")
print("\n".join(rows))
not_checked = sorted({k for _, _, k, _ in uses} - seen)
print(f"\nНе сверены с outputs/ (параметр, протокол или рецензия): {', '.join(not_checked)}")
print(f"uses {len(rows)} keys {len(seen)} ok {ok} bad {bad}", file=sys.stderr)
```
