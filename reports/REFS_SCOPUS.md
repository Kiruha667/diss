# Индексируемые ссылки для статьи

Ветка `refs-scopus` от `a784cd5`, 03.12.2026. Задание автора: найти DOI десяти работ через Crossref, сверить метаданные
и аннотации, проверить в коде методы, на которые ссылаемся, добавить записи в набор (`src/paper_kit/templates/
references.bib`, `02_related_work.md`, `04_methods.md`).

**Источники.**
- Crossref REST API: поиск `query.bibliographic` и запись по DOI.
- Semantic Scholar Graph API: запись по DOI.
- Страницы издателей — только ради аннотаций, которых не было в Crossref и Semantic Scholar:
  - ACM Digital Library и ScienceDirect ответили `HTTP 403`;
  - страница Curran Associates (proceedings.com) дала метаданные NeurIPS, но без аннотации.

Других API не вызывали; в запросах нет контактных данных автора.

## 1. Итог

- **Добавлено 9 записей с DOI.** Восемь из них новые:
  - четыре работы об оценке корректности патчей (APCA);
  - четыре работы по методам.

  Девятая — `yang2024sweagent`: ключ прежний, но запись теперь ведёт на сборник трудов NeurIPS 2024, а не на arXiv.
- **Не добавлено:** Pedregosa et al., scikit-learn (JMLR 2011). DOI в Crossref нет (§3). Задание требует DOI, поэтому
  записи нет; решать автору.
- **Аннотации:**
  - получены для Xiong et al., Wang et al. и Tian et al. (Semantic Scholar), Efron и Nakagawa, Schielzeth (Crossref);
  - не получены для Smith et al., Fawcett и Salton, Buckley: их нет ни в Crossref, ни в Semantic Scholar, а страницы
    издателей ответили `HTTP 403`;
  - для SWE-agent в версии NeurIPS аннотации нет ни в Crossref, ни в Semantic Scholar. Описание в наборе прежнее: оно
    сверено с аннотацией arXiv при проверке набора.
- **Методы в коде** используются так, как описаны в работах (§5). Есть две оговорки:
  - кластерный бутстрэп и процентильные интервалы — наше применение метода Efron;
  - формула idf в scikit-learn сглажена.
- **Сборка набора.** `python -m src.paper_kit.build build` и `check` проходят: 263 записи индекса из 263, чисел вне
  индекса 0. `paper/refs.bib` — копия `paper_kit/references.bib`. Тесты: 45 из 45.
- **Статья.** `python -m src.paper_check`: 126 `\numsrc`, все совпали; 0 отсутствующих ключей `\cite`; копии совпадают;
  `paper/CHECK.md` не изменился. Текст статьи не менялся: новые ключи в `paper/sections/` пока не цитируются.
- **Пробная сборка.** Копию статьи собрал с `\nocite` девяти новых ключей. BibTeX: 0 ошибок, 0 предупреждений;
  статья по-прежнему 5 страниц. Стиль IEEEtran не печатает поле `doi` (§7).

## 2. Таблица ссылок

| ключ | DOI | площадка | тип | где использовать | код (для методов) |
|---|---|---|---|---|---|
| `yang2024sweagent` | 10.52202/079017-1601 | Advances in Neural Information Processing Systems 37 (NeurIPS 2024), pp. 50528–50652 | конференция | §2 Data: одна ссылка рядом с `minisweagent2025` — проект, из которого mini-SWE-agent | — |
| `smith2015cure` | 10.1145/2786805.2786825 | ESEC/FSE 2015 (Proc. 10th Joint Meeting on Foundations of Software Engineering), ACM, pp. 532–543 | конференция | §7 Related work или §1: только в общей ссылке на APCA, без пересказа | — |
| `xiong2018patch` | 10.1145/3180155.3180182 | ICSE 2018 (Proc. 40th Int. Conf. on Software Engineering), ACM, pp. 789–799 | конференция | §7 или §1, APCA | — |
| `wang2020apca` | 10.1145/3324884.3416590 | ASE 2020 (Proc. 35th IEEE/ACM Int. Conf. on Automated Software Engineering), ACM, pp. 968–980 | конференция | §7 или §1, APCA | — |
| `tian2020representation` | 10.1145/3324884.3416532 | ASE 2020, ACM, pp. 981–992 | конференция | §7 или §1, APCA | — |
| `fawcett2006roc` | 10.1016/j.patrec.2005.10.010 | Pattern Recognition Letters 27(8), pp. 861–874 | журнал | §2, «Decomposition and evaluation» (AUROC) | `src/e7_sources.py:180-184`, `:192-200`; `src/e15_consolidation.py:169-176`, `:366-380` |
| `efron1979bootstrap` | 10.1214/aos/1176344552 | The Annals of Statistics 7(1), pp. 1–26 | журнал | §2, «Uncertainty and protocol»; подпись Table I | `src/e15_consolidation.py:72-74`, `:188-197`, `:397-401`, `:640-645` |
| `salton1988tfidf` | 10.1016/0306-4573(88)90021-0 | Information Processing & Management 24(5), pp. 513–523 | журнал | §3, тексты агента (TF-IDF) к `M+S` (`03_decomposition.tex:35`) | `src/e7_sources.py:121-124`, `:155-160`; `src/paper_population.py:152` |
| `nakagawa2013r2` | 10.1111/j.2041-210x.2012.00261.x | Methods in Ecology and Evolution 4(2), pp. 133–142 | журнал | §2, «Applications and diagnostics»; §4 (латентная шкала) | `src/e15_consolidation.py:581-588`, `:636-638` |
| *(не добавлено)* Pedregosa et al., scikit-learn | нет в Crossref | Journal of Machine Learning Research, 2011 | журнал | — | `LogisticRegression`: `src/e15_consolidation.py:161`, `src/e7_sources.py:169`, `src/e8_repeats.py:194-199`; `GroupKFold`: `src/e7_sources.py:111-118`, `src/e15_consolidation.py:346-348`; `StandardScaler`: `src/e15_consolidation.py:158` |

Подробно, что допустимо писать о работах APCA и о методах и где именно: `paper_kit/02_related_work.md`, §3, и
`paper_kit/04_methods.md`, §7.

## 3. Сверка метаданных

Метаданные каждой работы сверены с формулировкой задания и с записью Semantic Scholar.

| работа | найдено в Crossref | расхождения и как решено |
|---|---|---|
| Smith, Barr, Le Goues, Brun | proceedings-article. Event «ESEC/FSE'15», Bergamo, 30.08.2015. Четыре автора, страницы 532–543 | В Crossref после «?» стоит строчная «overfitting». В записи — «Overfitting», как в задании. Фамилия записана как `Le Goues, Claire`, иначе BibTeX разбил бы её |
| Xiong et al. | ICSE '18, Gothenburg, 27.05.2018. Пять авторов, страницы 789–799 | У Semantic Scholar год 2017 — год препринта arXiv 1706.09120. В записи год издания — 2018 |
| Wang et al. | ASE '20, 21.12.2020 (онлайн 27.01.2021). Восемь авторов, страницы 968–980 | В Crossref название разбито на title «Automated patch correctness assessment» и subtitle «how far are we?». В записи они соединены, как в задании |
| Tian et al. | ASE '20. Семь авторов, страницы 981–992 | нет |
| Yang et al. | Advances in Neural Information Processing Systems 37, NeurIPS 2024, Vancouver. Семь авторов, страницы 50528–50652. Издатель — Neural Information Processing Systems Foundation | Crossref пишет «Carlos Jimenez», без «E.», как в arXiv; в записи — как в Crossref. Поля arXiv убраны: нужна версия из сборника трудов. Страница Curran Associates подтверждает DOI, авторов и страницы |
| Fawcett | Pattern Recognition Letters 27(8), июнь 2006, страницы 861–874 | нет |
| Efron | The Annals of Statistics 7(1), 1979, страницы 1–26; автор «B. Efron» | нет |
| Salton, Buckley | Information Processing & Management 24(5), 1988, страницы 513–523 | нет |
| Nakagawa, Schielzeth | Methods in Ecology and Evolution 4(2), страницы 133–142. Онлайн — 03.12.2012, выпуск — февраль 2013 | Поле Crossref `issued` = 2012: это дата онлайн-публикации. В записи год выпуска 2013, как в задании. Разметку R² из названия Crossref заменили на `$R^2$` |
| Pedregosa et al. | **не найдено.** Два поиска (по библиографической строке и по названию с автором) дали только книги и главы о scikit-learn | Semantic Scholar указывает DOI `10.5555/1953048.2078195`. Это внутренний идентификатор ACM Digital Library: Crossref по нему отвечает 404. Том и страницы JMLR Semantic Scholar не даёт. **Запись не добавлена** |

## 4. Аннотации

| работа | откуда | замечание |
|---|---|---|
| Xiong et al. | Semantic Scholar | Запись связана с arXiv 1706.09120; текст может быть аннотацией препринта |
| Wang et al. | Semantic Scholar | — |
| Tian et al. | Semantic Scholar | Запись связана с arXiv 2008.02944; текст может быть аннотацией препринта |
| Efron | Crossref | — |
| Nakagawa, Schielzeth | Crossref | `π²/3` в аннотации нет (§5) |
| Pedregosa et al. | Semantic Scholar | Работа не добавлена |
| Smith et al. | **не получена** | Нет в Crossref и Semantic Scholar; ACM Digital Library — `HTTP 403`. В наборе описан только предмет работы по названию, с пометкой «сверить» |
| Fawcett | **не получена** | Нет в Crossref и Semantic Scholar; ScienceDirect — `HTTP 403` |
| Salton, Buckley | **не получена** | Нет в Crossref и Semantic Scholar; ScienceDirect — `HTTP 403` |
| Yang et al. (NeurIPS) | **не получена** | Нет у записи сборника трудов ни в Crossref, ни в Semantic Scholar; на странице Curran Associates тоже нет |

Описания работ APCA в `02_related_work.md`, §3, написаны только по аннотациям, без чисел из них. Для Fawcett, Salton,
Buckley и для `π²/3` у Nakagawa, Schielzeth аннотации не хватает. Соответствие коду там проверено по общеизвестному
содержанию работ и в `04_methods.md`, §7, помечено «сверить».

## 5. Методы в коде

| метод | где в коде | как используется | соответствие работе | решение |
|---|---|---|---|---|
| TF-IDF в E7 | `src/e7_sources.py:121-124`: `TfidfVectorizer(ngram_range=(1, 2), max_features=5000)`. `src/e7_sources.py:155-160`: словари T, A и R обучаются на обучающем фолде. Популяция статьи: `src/paper_population.py:152` вызывает `e7.oof_risks` | Веса tf × idf, строки нормированы по L2. Блоки A (финальное сообщение) и R (рассуждения) добавляются к `M+S`; в статье — `03_decomposition.tex:35` | Схема Salton, Buckley: частота термина × обратная документная частота, нормировка длины. Отличие: idf в scikit-learn сглажен | добавлено (`salton1988tfidf`) |
| `LogisticRegression` и `GroupKFold` (scikit-learn) | `src/e15_consolidation.py:158-161`: `StandardScaler` и `LogisticRegression(C=1.0, max_iter=5000)`. `src/e7_sources.py:111-118`: `GroupKFold(n_splits=5, shuffle=True, random_state=SEED)` по задаче; фолды лидерборда, их берёт E15, `src/e15_consolidation.py:217`. Фолды повторов: `src/e15_consolidation.py:346-348`. Модель повторов: `src/e8_repeats.py:194-199` | L2-регрессия без подбора; риск каждого прогона вне фолда его задачи | Используется как библиотека | **не добавлено**: у статьи о scikit-learn нет DOI в Crossref (§3) |
| Кластерный бутстрэп | `src/e15_consolidation.py:188-197`: задачи с возвращением, `default_rng(42)`, 1000 повторов. `:397-401`: по единицам «настройка × задача». `:640-645`: по задачам для разложения дисперсии. `:72-74`: процентильный интервал 2.5–97.5 | Разности считаются на тех же повторных выборках | По аннотации Efron, бутстрэп оценивает выборочное распределение статистики повторной выборкой из наблюдённых данных. У нас единица такой выборки — кластер. Кластеры и процентильный интервал в аннотации не описаны; в наборе они помечены как наше применение | добавлено (`efron1979bootstrap`) |
| Латентная шкала через `π²/3` в E15 | `src/e15_consolidation.py:581-588`, функция `latent_shares`. Дисперсия фиксированных эффектов настройки (взвешенная по числу попыток), дисперсии задачи и «задача × настройка» и `np.pi ** 2 / 3` для попытки; доля — компонента к сумме. `:636-638` — доля попытки внутри одной настройки | Доли дисперсии исхода на латентной шкале (`04_attempt_level.tex:21`) | У Nakagawa, Schielzeth `π²/3` — дисперсия уровня наблюдения на латентной шкале для логит-связи; знаменатель — сумма компонент. Это в тексте работы, не в аннотации: сверить | добавлено (`nakagawa2013r2`) |
| AUROC (в задании не было; нужно для Fawcett) | `src/e7_sources.py:180-184`: ранговая формула, равные риски получают средний ранг. `src/e7_sources.py:192-200` и `src/e15_consolidation.py:366-380`: согласованные пары внутри задачи или единицы, равные — ½. `src/e15_consolidation.py:169-176` | Три уровня AUROC | Fawcett: AUC — вероятность, что случайный положительный пример ранжирован выше случайного отрицательного. Ограничение пар группой — наше | добавлено (`fawcett2006roc`) |

## 6. Доля ссылок статьи, которые, вероятно, индексируются в Scopus или WoS

**Индексацию проверит автор** (Scopus Sources, Web of Science Master Journal List). Ниже — оценка по типу площадки, а
не проверка по базам. Список — 25 ключей из «В статье» (`paper_kit/02_related_work.md`, §4) после добавления.

| ключ | что это | вероятно в Scopus или WoS |
|---|---|---|
| `yang2024sweagent` | NeurIPS 2024, сборник трудов | да |
| `smith2015cure` | ESEC/FSE 2015, ACM | да |
| `xiong2018patch` | ICSE 2018, ACM | да |
| `wang2020apca` | ASE 2020, ACM | да |
| `tian2020representation` | ASE 2020, ACM | да |
| `fawcett2006roc` | Pattern Recognition Letters | да |
| `efron1979bootstrap` | The Annals of Statistics | да (статья 1979 г.; глубину архива базы проверить) |
| `salton1988tfidf` | Information Processing & Management | да (статья 1988 г.; глубину архива проверить) |
| `nakagawa2013r2` | Methods in Ecology and Evolution | да |
| `jimenez2024swebench` | ICLR 2024 (OpenReview) | неясно |
| `shi2026hardissue`, `esfandyaridoulabi2026disentangling`, `bjarnason2026randomness`, `mehtiyev2026beyond`, `kaddour2026agentic`, `khullar2026selfattribution`, `huang2026insecure`, `chen2026agenttests`, `jain2025r2egym` | препринты arXiv (9) | нет, пока не вышли в журнале или сборнике трудов |
| `openai2024sweverified`, `minisweagent2025`, `swebench2026bashonly`, `assertkth2026artifacts`, `swebench2025issue484`, `valsai2026swebench` | веб-страницы, репозиторий, набор данных, issue (6) | нет |

- **После добавления:** вероятно индексируются 9 из 25 ссылок — **36%**; с ICLR — до 10 из 25 (40%).
- **До добавления:** 0 из 16 (с ICLR — до 1 из 16, 6%).
- **Сейчас в тексте статьи:** цитируются 16 старых ключей. Новые ключи появятся в списке литературы, только когда их
  процитируют в `paper/sections/`. Текст статьи по заданию не менялся.

## 7. Что изменено и что осталось автору

**Изменено.**
- `src/paper_kit/templates/references.bib`:
  - восемь новых записей и запись `yang2024sweagent` в версии NeurIPS, все с полем `doi`;
  - в шапке — откуда метаданные.
- `src/paper_kit/templates/02_related_work.md`:
  - в шапке — источники метаданных и аннотаций;
  - строка SWE-agent: версия NeurIPS, в статье — §2;
  - новый §3 «Оценка корректности патчей (APCA)»: по аннотации, что допустимо в статье и чего не писать;
  - §4 (бывший §3), список «В статье»: 25 ключей. `yang2024sweagent` перенесён туда из «Только диссертация»;
  - бывший §4 стал §5.
- `src/paper_kit/templates/04_methods.md`:
  - строка блоков `A` и `R` (TF-IDF);
  - ключи в §3, §5 и §6;
  - новый §7 «Ссылки на методы» с файлами и строками кода.
- Для согласованности набора, сверх задания:
  - `src/paper_kit/templates/00_README.md`, правило 5: в литературе теперь есть статьи с DOI;
  - `src/paper_kit/templates/11_paper_outline.md`: 25 записей вместо 16; SWE-agent больше не только в диссертации.
- Собранные `paper_kit/` и копия `paper/refs.bib`.

**Не менялось:** текст статьи, `paper_kit/WRITER_PROMPT.md`, данные, `outputs/`, код расчётов.

**Осталось автору.**
1. Сверить аннотацию Smith et al. (ACM Digital Library) до того, как ссылаться на неё не только в общей ссылке.
2. Сверить с текстами работ три соответствия: AUC как вероятность верного ранжирования пары (Fawcett), схему tf × idf
   с нормировкой (Salton, Buckley) и `π²/3` на латентной шкале (Nakagawa, Schielzeth).
3. scikit-learn: если ссылка на библиотеку нужна, её можно добавить без DOI. Задание требует DOI, поэтому записи нет.
4. `paper_kit/WRITER_PROMPT.md`, правило 3, перечисляет только статьи arXiv и записи `@misc`. Это формулировка автора,
   её не трогал; новые записи она не запрещает («Cite only works in references.bib»).
5. IEEEtran.bst не печатает DOI. Если DOI нужны в списке литературы (для сопоставления ссылок в Scopus), это отдельное
   решение о стиле.
6. Процитировать новые ключи в тексте: формулировка для APCA — `02_related_work.md`, §3; места для методов —
   `04_methods.md`, §7. По пробной сборке статья остаётся в пределах 5 страниц.
