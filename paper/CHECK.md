# Проверка статьи

Сгенерировано `python -m src.paper_check`. Индекс — `paper_kit/12_numbers_index.md`; текст — `paper/sections/*.tex`.

**Итог: всё сходится.**

- `\numsrc`: 127; ключ есть в индексе: 127; значение совпало с записью: 127 (текст точно — 117, числа точно, слова переведены — 10); не совпало: 0; неизвестных ключей: 0.
- Устаревших номеров строк индекса: 0.
- Чисел в тексте без `\numsrc`: 0.
- Ключей `\cite`: 26; нет в `paper/refs.bib`: 0; по `02_related_work.md` — только для диссертации: 0.
- Копии `refs.bib` и `figures/`: совпадают с paper_kit/.
- Открытых пометок [TODO]: 10.

Как сравнивается значение: LaTeX приводится к тексту (`$` убираются, `\,` и `~` — пробел, `\%` — %, `--` — «–», минусы одинаковы). «Текст точно» — строки совпали; «числа точно» — совпала последовательность чисел (те же числа, в том же порядке, с теми же знаками), а слова различаются: индекс на русском, статья на английском. Числа вне `\numsrc` ищутся в печатном тексте; не считаются номера разделов, рисунков и таблиц, годы, даты, идентификаторы arXiv и имена с цифрами (E15, T1, C3, Qwen3-32B, Opus 4.5).

## Открытые пометки [TODO]

- `paper/sections/00_front.tex:8`: [TODO: 1st author: given name surname]
- `paper/sections/00_front.tex:9`: [TODO: dept. name of organization]
- `paper/sections/00_front.tex:12`: [TODO: email address]
- `paper/sections/00_front.tex:13`: [TODO: ORCID]
- `paper/sections/00_front.tex:15`: [TODO: 2nd author: given name surname]
- `paper/sections/00_front.tex:16`: [TODO: dept. name of organization]
- `paper/sections/00_front.tex:19`: [TODO: email address]
- `paper/sections/00_front.tex:20`: [TODO: ORCID]
- `paper/sections/03_methods.tex:51`: [TODO: repository URL, anonymized if the review is double-blind]
- `paper/sections/05_conclusion.tex:13`: [TODO: align with the conference AI policy]

## Все `\numsrc`

| файл:строка | ключ | в статье | в индексе | совпадение |
|---|---|---|---|---|
| `paper/sections/00_front.tex:24` | `e15.ne.MS.point` | 0.678 | 0.678 | текст точно |
| `paper/sections/00_front.tex:24` | `e15.ne.MS.p10.point` | 0.603 | 0.603 | текст точно |
| `paper/sections/00_front.tex:24` | `e15.lift.ne` | 1.89 | 1.89 | текст точно |
| `paper/sections/00_front.tex:24` | `e15.diff.MS_MLEN.ne.point` | 0.003 | 0.003 | текст точно |
| `paper/sections/00_front.tex:24` | `e15k.dev.s2.ff.point` | 0.510 | 0.510 | текст точно |
| `paper/sections/00_front.tex:24` | `e16.all.point` | 0.551 | 0.551 | текст точно |
| `paper/sections/01_introduction.tex:24` | `e15.lift.ne` | $1.89$ | 1.89 | текст точно |
| `paper/sections/01_introduction.tex:24` | `e15.ne.MS.p10` | $0.603\,[0.542;\,0.658]$ | 0.603 [0.542; 0.658] | текст точно |
| `paper/sections/01_introduction.tex:24` | `e15.diff.MS_MLEN.ne` | $+0.003\,[-0.003;\,+0.009]$ | +0.003 [−0.003; +0.009] | текст точно |
| `paper/sections/01_introduction.tex:24` | `e15k.dev.s2.ff` | $0.510\,[0.459;\,0.557]$ | 0.510 [0.459; 0.557] | текст точно |
| `paper/sections/01_introduction.tex:24` | `e16.all` | $0.551\,[0.520;\,0.584]$ | 0.551 [0.520; 0.584] | текст точно |
| `paper/sections/03_methods.tex:18` | `e15.ne.runs` | 7\,732 | 7 732 | текст точно |
| `paper/sections/03_methods.tex:18` | `e0.tasks` | 500 | 500 | текст точно |
| `paper/sections/03_methods.tex:18` | `e15.ne.base` | 0.319 | 0.319 | текст точно |
| `paper/sections/03_methods.tex:18` | `e0.combos` | 16 | 16 | текст точно |
| `paper/sections/03_methods.tex:18` | `e13.gen.k` | 8 | 8 связок | числа точно |
| `paper/sections/03_methods.tex:18` | `e15.empty.n` | 132 | 132 | текст точно |
| `paper/sections/03_methods.tex:18` | `e15.all.runs` | 7\,864 | 7 864 | текст точно |
| `paper/sections/03_methods.tex:21` | `kth.runs_per_task` | 10 | 10 | текст точно |
| `paper/sections/03_methods.tex:21` | `e8.qwen.runs` | 4247 | 4247 | текст точно |
| `paper/sections/03_methods.tex:21` | `e8.dev.runs` | 4978 | 4978 | текст точно |
| `paper/sections/03_methods.tex:24` | `e14.ne.runs` | 984 | 984 | текст точно |
| `paper/sections/03_methods.tex:31` | `rev.s20` | 20 | 20 | текст точно |
| `paper/sections/03_methods.tex:31` | `rev.s21` | 21 | 21 | текст точно |
| `paper/sections/03_methods.tex:31` | `e10.o19` | 19 | 19 признаков | числа точно |
| `paper/sections/03_methods.tex:31` | `m.lr.C` | $C = 1$ | C=1 | текст точно |
| `paper/sections/03_methods.tex:31` | `e0.folds` | 5 | 5 | текст точно |
| `paper/sections/03_methods.tex:31` | `m.folds.t1` | 5 | 5 | текст точно |
| `paper/sections/03_methods.tex:31` | `m.folds.t2` | 5 | n_splits=5 | числа точно |
| `paper/sections/03_methods.tex:40` | `e15k.k` | $k = 5$ | k = 5 | текст точно |
| `paper/sections/03_methods.tex:40` | `e9.nsub` | 200 | 200 | текст точно |
| `paper/sections/03_methods.tex:44` | `e16.pairs.all` | 1\,475 | 1 475 | текст точно |
| `paper/sections/03_methods.tex:44` | `e16.pairs.new` | 595 | 595 | текст точно |
| `paper/sections/03_methods.tex:44` | `kth.temp` | 0.6 | 0.6 | текст точно |
| `paper/sections/03_methods.tex:44` | `e16.temp` | 0 | temperature 0 | числа точно |
| `paper/sections/03_methods.tex:48` | `e15.ci` | 95\% | 95%, кластерный бутстрэп по задачам | числа точно |
| `paper/sections/03_methods.tex:48` | `e8.boot` | 1000 resamples with seed 42 | 1000 выборок, seed 42 | числа точно |
| `paper/sections/04a_pooled_signal.tex:11` | `e15.ne.runs` | $7\,732$ | 7 732 | текст точно |
| `paper/sections/04a_pooled_signal.tex:11` | `e15.ne.D` | $0.926\,[0.912;\,0.936]$ | 0.926 [0.912; 0.936] | текст точно |
| `paper/sections/04a_pooled_signal.tex:11` | `e15.diff.MS_M.within.ne` | $-0.077\,[-0.098;\,-0.057]$ | −0.077 [−0.098; −0.057] | текст точно |
| `paper/sections/04a_pooled_signal.tex:11` | `post.ms_m.fe.ne` | $-0.027\,[-0.041;\,-0.015]$ | −0.027 [−0.041; −0.015] | текст точно |
| `paper/sections/04a_pooled_signal.tex:22` | `e15.ne.D` | $0.926\,[0.912;\,0.936]$ | 0.926 [0.912; 0.936] | текст точно |
| `paper/sections/04a_pooled_signal.tex:22` | `e15.ne.D.p10` | $0.972\,[0.957;\,0.983]$ | 0.972 [0.957; 0.983] | текст точно |
| `paper/sections/04a_pooled_signal.tex:22` | `e15.ne.D.rec` | $0.305$ | 0.305 | текст точно |
| `paper/sections/04a_pooled_signal.tex:23` | `e15.ne.M` | $0.584\,[0.572;\,0.599]$ | 0.584 [0.572; 0.599] | текст точно |
| `paper/sections/04a_pooled_signal.tex:23` | `e15.ne.M.within` | $0.734\,[0.707;\,0.763]$ | 0.734 [0.707; 0.763] | текст точно |
| `paper/sections/04a_pooled_signal.tex:23` | `e15.ne.M.p10` | $0.445\,[0.410;\,0.488]$ | 0.445 [0.410; 0.488] | текст точно |
| `paper/sections/04a_pooled_signal.tex:23` | `e15.ne.M.rec` | $0.140$ | 0.140 | текст точно |
| `paper/sections/04a_pooled_signal.tex:24` | `e15.ne.MN` | $0.673\,[0.649;\,0.698]$ | 0.673 [0.649; 0.698] | текст точно |
| `paper/sections/04a_pooled_signal.tex:24` | `e15.ne.MN.within` | $0.661\,[0.636;\,0.687]$ | 0.661 [0.636; 0.687] | текст точно |
| `paper/sections/04a_pooled_signal.tex:24` | `e15.ne.MN.p10` | $0.578\,[0.522;\,0.633]$ | 0.578 [0.522; 0.633] | текст точно |
| `paper/sections/04a_pooled_signal.tex:24` | `e15.ne.MN.rec` | $0.181$ | 0.181 | текст точно |
| `paper/sections/04a_pooled_signal.tex:25` | `e15.ne.MLEN` | $0.675\,[0.652;\,0.697]$ | 0.675 [0.652; 0.697] | текст точно |
| `paper/sections/04a_pooled_signal.tex:25` | `e15.ne.MLEN.within` | $0.667\,[0.641;\,0.693]$ | 0.667 [0.641; 0.693] | текст точно |
| `paper/sections/04a_pooled_signal.tex:25` | `e15.ne.MLEN.p10` | $0.605\,[0.545;\,0.659]$ | 0.605 [0.545; 0.659] | текст точно |
| `paper/sections/04a_pooled_signal.tex:25` | `e15.ne.MLEN.rec` | $0.190$ | 0.190 | текст точно |
| `paper/sections/04a_pooled_signal.tex:26` | `e15.ne.S` | $0.654\,[0.630;\,0.676]$ | 0.654 [0.630; 0.676] | текст точно |
| `paper/sections/04a_pooled_signal.tex:26` | `e15.ne.S.within` | $0.602\,[0.576;\,0.629]$ | 0.602 [0.576; 0.629] | текст точно |
| `paper/sections/04a_pooled_signal.tex:26` | `e15.ne.S.p10` | $0.561\,[0.506;\,0.614]$ | 0.561 [0.506; 0.614] | текст точно |
| `paper/sections/04a_pooled_signal.tex:26` | `e15.ne.S.rec` | $0.176$ | 0.176 | текст точно |
| `paper/sections/04a_pooled_signal.tex:27` | `e15.ne.MS` | $0.678\,[0.653;\,0.701]$ | 0.678 [0.653; 0.701] | текст точно |
| `paper/sections/04a_pooled_signal.tex:27` | `e15.ne.MS.within` | $0.658\,[0.632;\,0.685]$ | 0.658 [0.632; 0.685] | текст точно |
| `paper/sections/04a_pooled_signal.tex:27` | `e15.ne.MS.p10` | $0.603\,[0.542;\,0.658]$ | 0.603 [0.542; 0.658] | текст точно |
| `paper/sections/04a_pooled_signal.tex:27` | `e15.ne.MS.rec` | $0.189$ | 0.189 | текст точно |
| `paper/sections/04a_pooled_signal.tex:32` | `e15.diff.DMS_DM.ne` | $+0.001\,[-0.000;\,+0.002]$ | +0.001 [−0.000; +0.002] | текст точно |
| `paper/sections/04a_pooled_signal.tex:32` | `e15.diff.MS_MLEN.ne` | $+0.003\,[-0.003;\,+0.009]$ | +0.003 [−0.003; +0.009] | текст точно |
| `paper/sections/04a_pooled_signal.tex:32` | `e15.diff.MS_MN.ne` | $+0.005\,[-0.003;\,+0.012]$ | +0.005 [−0.003; +0.012] | текст точно |
| `paper/sections/04a_pooled_signal.tex:34` | `e15.ne.MS` | $0.678\,[0.653;\,0.701]$ | 0.678 [0.653; 0.701] | текст точно |
| `paper/sections/04a_pooled_signal.tex:34` | `e15.lift.ne` | $1.89$ | 1.89 | текст точно |
| `paper/sections/04a_pooled_signal.tex:34` | `e15.ne.base` | $0.319$ | 0.319 | текст точно |
| `paper/sections/04a_pooled_signal.tex:34` | `e15.ne.MS.rec` | $0.189$ | 0.189 | текст точно |
| `paper/sections/04a_pooled_signal.tex:34` | `e15.ne.maxrec` | $0.313$ | 0.313 | текст точно |
| `paper/sections/04a_pooled_signal.tex:37` | `e7.ne.A` | $-0.008\,[-0.019;\,+0.002]$ | −0.008 [−0.019; +0.002] | текст точно |
| `paper/sections/04a_pooled_signal.tex:37` | `e7.ne.R` | $+0.008\,[-0.016;\,+0.033]$ | +0.008 [−0.016; +0.033] | текст точно |
| `paper/sections/04b_attempt_level.tex:8` | `e15k.dev.s1.all` | $0.581\,[0.545;\,0.618]$ | 0.581 [0.545; 0.618] | текст точно |
| `paper/sections/04b_attempt_level.tex:8` | `e8.qwen.p2` | $0.530\,[0.489;\,0.571]$ | 0.530 [0.489; 0.571] | текст точно |
| `paper/sections/04b_attempt_level.tex:8` | `e15k.dev.s1_nf` | $+0.037\,[-0.000;\,+0.076]$ | +0.037 [−0.000; +0.076] | текст точно |
| `paper/sections/04b_attempt_level.tex:8` | `e15k.dev.s2_nf` | $+0.017\,[-0.021;\,+0.057]$ | +0.017 [−0.021; +0.057] | текст точно |
| `paper/sections/04b_attempt_level.tex:8` | `e15k.both.s1_nf` | $+0.033\,[+0.004;\,+0.062]$ | +0.033 [+0.004; +0.062] | текст точно |
| `paper/sections/04b_attempt_level.tex:8` | `e15k.both.s2_nf` | $+0.008\,[-0.021;\,+0.036]$ | +0.008 [−0.021; +0.036] | текст точно |
| `paper/sections/04b_attempt_level.tex:13` | `e15k.dev.s2.ff` | $0.510\,[0.459;\,0.557]$ | 0.510 [0.459; 0.557] | текст точно |
| `paper/sections/04b_attempt_level.tex:13` | `e15k.both.s1.ff` | $0.534\,[0.503;\,0.563]$ | 0.534 [0.503; 0.563] | текст точно |
| `paper/sections/04b_attempt_level.tex:13` | `e15k.both.s2.ff` | $0.503\,[0.471;\,0.533]$ | 0.503 [0.471; 0.533] | текст точно |
| `paper/sections/04b_attempt_level.tex:13` | `e15k.dev.so2.ff` | $0.549\,[0.502;\,0.593]$ | 0.549 [0.502; 0.593] | текст точно |
| `paper/sections/04b_attempt_level.tex:17` | `e15k.qwen.s2.ff` | $0.498\,[0.456;\,0.539]$ | 0.498 [0.456; 0.539] | текст точно |
| `paper/sections/04b_attempt_level.tex:17` | `e15k.dev.so_s_ff` | $+0.038\,[+0.011;\,+0.069]$ | +0.038 [+0.011; +0.069] | текст точно |
| `paper/sections/04b_attempt_level.tex:17` | `e15k.dev.so_s_ff.t1` | $+0.020\,[-0.008;\,+0.050]$ | +0.020 [−0.008; +0.050] | текст точно |
| `paper/sections/04b_attempt_level.tex:20` | `e15v.lat.task.pt` | $50.0\%$ | 50.0% | текст точно |
| `paper/sections/04b_attempt_level.tex:20` | `e15v.lat.attempt.pt` | $8.6\%$ | 8.6% | текст точно |
| `paper/sections/04b_attempt_level.tex:20` | `e15v.att.dev` | $11.6\%$ | 11.6% | текст точно |
| `paper/sections/04b_attempt_level.tex:20` | `e15v.att.qwen` | $16.9\%$ | 16.9% | текст точно |
| `paper/sections/04b_attempt_level.tex:20` | `e15v.obs.attempt` | $26.0\%\,[24.0;\,28.3]$ | 26.0% [24.0; 28.3] | текст точно |
| `paper/sections/04b_attempt_level.tex:20` | `e15v.ceil.dev` | $1.000$ | 1.000 | текст точно |
| `paper/sections/04b_attempt_level.tex:20` | `e15v.ceil.qwen` | $0.992$ | 0.992 | текст точно |
| `paper/sections/04b_attempt_level.tex:23` | `e15k.k` | $k = 5$ | k = 5 | текст точно |
| `paper/sections/04b_attempt_level.tex:23` | `e15k.sel.dev.s1` | $+1.60\,[+0.55;\,+2.70]$ | +1.60 [+0.55; +2.70] | текст точно |
| `paper/sections/04b_attempt_level.tex:23` | `e15k.sel.dev.s1fin` | $+0.71\,[-0.18;\,+1.68]$ | +0.71 [−0.18; +1.68] | текст точно |
| `paper/sections/04b_attempt_level.tex:23` | `e15k.sel.dev.s2fin` | $+0.02\,[-0.94;\,+0.88]$ | +0.02 [−0.94; +0.88] | текст точно |
| `paper/sections/04b_attempt_level.tex:23` | `e15k.sel.dev.so1fin` | $+1.12\,[+0.21;\,+2.06]$ | +1.12 [+0.21; +2.06] | текст точно |
| `paper/sections/04b_attempt_level.tex:23` | `e15k.sel.dev.so2fin` | $+0.76\,[-0.07;\,+1.68]$ | +0.76 [−0.07; +1.68] | текст точно |
| `paper/sections/04c_agent_words.tex:7` | `g0.ne.claim.fail` | $37.1\%$ | 37.1% | текст точно |
| `paper/sections/04c_agent_words.tex:7` | `g0.ne.claim.ok` | $35.6\%$ | 35.6% | текст точно |
| `paper/sections/04c_agent_words.tex:7` | `g0.hc.n` | $100$ | 100 | текст точно |
| `paper/sections/04c_agent_words.tex:7` | `e15.all.runs` | $7\,864$ | 7 864 | текст точно |
| `paper/sections/04c_agent_words.tex:7` | `rev.g0.power` | $24\,\mathrm{pp}$ | 24 п.п. | числа точно |
| `paper/sections/04c_agent_words.tex:19` | `g0.ne.diff` | $-1.5\,\mathrm{pp}\,[-3.9;\,+0.9]$ | −1.5 п.п. [−3.9; +0.9] | числа точно |
| `paper/sections/04c_agent_words.tex:20` | `g0.ne.within` | $+3.1\,\mathrm{pp}\,[+0.9;\,+5.3]$ | +3.1 п.п. [+0.9; +5.3] | числа точно |
| `paper/sections/04c_agent_words.tex:23` | `g0.hc.strict` | $-0.157\,[-0.321;\,+0.017]$ | −0.157 [−0.321; +0.017] | текст точно |
| `paper/sections/04c_agent_words.tex:24` | `g0.hc.broad` | $-0.057\,[-0.208;\,+0.094]$ | −0.057 [−0.208; +0.094] | текст точно |
| `paper/sections/04c_agent_words.tex:27` | `e11b.c4` | $0.518\,[0.469;\,0.562]$ | 0.518 [0.469; 0.562] | текст точно |
| `paper/sections/04c_agent_words.tex:28` | `e11b.c4_c3` | $-0.054\,[-0.103;\,+0.000]$ | −0.054 [−0.103; +0.000] | текст точно |
| `paper/sections/04c_agent_words.tex:29` | `e16.all` | $0.551\,[0.520;\,0.584]$ | 0.551 [0.520; 0.584] | текст точно |
| `paper/sections/04c_agent_words.tex:30` | `e16.new` | $0.534\,[0.489;\,0.581]$ | 0.534 [0.489; 0.581] | текст точно |
| `paper/sections/04c_agent_words.tex:31` | `e16.c3_so` | $+0.005\,[-0.045;\,+0.055]$ | +0.005 [−0.045; +0.055] | текст точно |
| `paper/sections/04c_agent_words.tex:32` | `e16.c3_g0` | $+0.014\,[-0.028;\,+0.055]$ | +0.014 [−0.028; +0.055] | текст точно |
| `paper/sections/04c_agent_words.tex:37` | `e11b.pairs` | $112$ | 112 | текст точно |
| `paper/sections/04c_agent_words.tex:37` | `e16.pairs.all` | $1\,475$ | 1 475 | текст точно |
| `paper/sections/04c_agent_words.tex:37` | `e16.pairs.all` | $1\,475$ | 1 475 | текст точно |
| `paper/sections/04c_agent_words.tex:37` | `e15k.dev.pairs.ff` | $1\,493$ | 1 493 | текст точно |
| `paper/sections/04c_agent_words.tex:37` | `e16.pairs.new` | $595$ | 595 | текст точно |
| `paper/sections/04c_agent_words.tex:37` | `e16.mostly` | $95\,\mathrm{or}\,100$ | 95 или 100 | числа точно |
| `paper/sections/04d_transfer.tex:6` | `e14.ne.transfer` | $0.631\,[0.583;\,0.676]$ | 0.631 [0.583; 0.676] | текст точно |
| `paper/sections/04d_transfer.tex:6` | `e14.ne.within` | $0.615\,[0.567;\,0.662]$ | 0.615 [0.567; 0.662] | текст точно |
| `paper/sections/04d_transfer.tex:6` | `e13.ne.v1v2` | $0.613\,[0.583;\,0.644]$ | 0.613 [0.583; 0.644] | текст точно |
| `paper/sections/04d_transfer.tex:6` | `e13.ne.v2v2` | $0.645\,[0.614;\,0.673]$ | 0.645 [0.614; 0.673] | текст точно |
| `paper/sections/04d_transfer.tex:6` | `e13.ne.v2v1` | $0.598\,[0.574;\,0.623]$ | 0.598 [0.574; 0.623] | текст точно |
| `paper/sections/04d_transfer.tex:6` | `e13.ne.v1v1` | $0.665\,[0.639;\,0.689]$ | 0.665 [0.639; 0.689] | текст точно |
