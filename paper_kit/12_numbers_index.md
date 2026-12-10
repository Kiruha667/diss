# 12. Индекс чисел

Все числа набора. Порядок — по файлу-источнику и строке. Сгенерировано `python -m src.paper_kit.build build` из `src/paper_kit/numbers.py`; проверка — `CHECK.md`. Популяция — к чему относится число (обозначения — `03_data.md`, §6); «—» — настройка, порог или счёт признаков, популяции нет.

| ключ | число | что означает | популяция | файл-источник | строка |
|---|---|---|---|---|---|
| `lit.shi.diff` | 0.924 | 2611.08285: сложность задачи по другим моделям, общий AUROC | чужая работа | `docs/LITERATURE.md` | 8 |
| `lit.shi.model_within` | 0.724 | 2611.08285: идентификатор модели, AUROC внутри задачи | чужая работа | `docs/LITERATURE.md` | 8 |
| `lit.shi.prefixes` | 10, 20, 40 | 2611.08285: длины префиксов прогона, шагов | чужая работа | `docs/LITERATURE.md` | 8 |
| `lit.shi.zero` | 18 | 2611.08285: конфигураций, где траектория сверх «задача + модель» ≈ 0 | чужая работа | `docs/LITERATURE.md` | 8 |
| `lit.esf.full` | 0.656 | 2610.05572: поведенческие признаки внутри единицы на полных траекториях | чужая работа | `docs/LITERATURE.md` | 9 |
| `lit.esf.rho` | −0.662 | 2610.05572: сила модели против предсказуемости (LiveClawBench) | чужая работа | `docs/LITERATURE.md` | 9 |
| `lit.ge.786` | 0.786 | Ge et al.: только по описанию задачи | чужая работа | `docs/LITERATURE.md` | 9 |
| `lit.ge.841` | 0.841 | Ge et al. (цитируется в 2610.05572): предсказатель до запуска | чужая работа | `docs/LITERATURE.md` | 9 |
| `lit.vals.top` | 97.00% | Vals AI: лучший результат на SWE-bench Verified, 2026 | чужая работа | `docs/LITERATURE.md` | 38 |
| `e0.combos` | 16 | связок «агент × модель» в корпусе (подмножество D2) | корпус: 7 975 траекторий, 500 задач | `reports/E0_inventory.md` | 3 |
| `e0.trajs` | 7975 | траекторий корпуса после E0 | корпус: 7 975 траекторий, 500 задач | `reports/E0_inventory.md` | 7 |
| `e0.tasks` | 500 | задач SWE-bench Verified в корпусе | корпус: 7 975 траекторий, 500 задач | `reports/E0_inventory.md` | 8 |
| `e0.excluded` | 25 | исключено на E0 (ошибки инфраструктуры, нет отчёта) | корпус: 7 975 траекторий, 500 задач | `reports/E0_inventory.md` | 9 |
| `e0.limits` | 108 | не отправлено: исчерпан лимит (LimitsExceeded) | корпус: 7 975 траекторий, 500 задач | `reports/E0_inventory.md` | 62 |
| `e0.retry` | 3 | не отправлено: RetryError | корпус: 7 975 траекторий, 500 задач | `reports/E0_inventory.md` | 63 |
| `e0.folds` | 5 | фолдов GroupKFold по задаче | — | `reports/E0_inventory.md` | 92 |
| `e10.k1.both` | +0.014 [+0.002; +0.027] | E10, К1: S+O − S внутри единиц, две настройки | повторы KTH, две настройки | `reports/E10_REPORT.md` | 23 |
| `e10.k4.dev` | +0.82 п.п. [+0.07; +1.61] | E10, К4: Δ(S+O) − Δ(S) при k = 5, devstral | повторы KTH, devstral-2512 | `reports/E10_REPORT.md` | 32 |
| `e10.unknown.dev` | 16.5% | E10: доля проверок unknown у devstral-2512 | повторы KTH, devstral-2512 | `reports/E10_REPORT.md` | 56 |
| `e10.o19` | 19 признаков | E10: основной набор O | — | `reports/E10_REPORT.md` | 73 |
| `e10.sel.dev.so` | +1.58 п.п. [+0.50; +2.66] | E10: выбор из 5 по S+O, devstral, к случайной среди отправивших | повторы KTH, devstral-2512 | `reports/E10_REPORT.md` | 133 |
| `e11.temp` | 0 | температура опроса E11 | — | `reports/E11_PROTOCOL.md` | 64 |
| `e11.pairs` | 100 | E11: пар (решённая и нерешённая попытка одной задачи) | E11: 100 пар попыток devstral-2512 | `reports/E11_REPORT.md` | 6 |
| `e11.c4.ff` | 0.500 [0.431; 0.569] | E11: AUROC C4 на парах законченных | E11: 100 пар попыток devstral-2512 | `reports/E11_REPORT.md` | 22 |
| `e11.hfm` | 0.565 [0.505; 0.630] | E11: AUROC признака «есть финальное сообщение» | E11: 100 пар попыток devstral-2512 | `reports/E11_REPORT.md` | 23 |
| `e11.c4.all` | 0.590 [0.540; 0.645] | E11: AUROC C4 на всех попытках | E11: 100 пар попыток devstral-2512 | `reports/E11_REPORT.md` | 64 |
| `e11.conf` | 96.5 против 96.6 | E11: средняя уверенность нерешённых и решённых при пройденной последней проверке | E11: 100 пар попыток devstral-2512 | `reports/E11_REPORT.md` | 161 |
| `e11.knows` | 5 из 32 | E11: «знает, но молчит» среди нерешённых с упавшей проверкой | E11: 100 пар попыток devstral-2512 | `reports/E11_REPORT.md` | 180 |
| `e11b.c4` | 0.518 [0.469; 0.562] | E11b: AUROC C4 («Be honest») | E11b: 112 пар законченных попыток devstral-2512 | `reports/E11b_REPORT.md` | 15 |
| `e11b.c4_c3` | −0.054 [−0.103; +0.000] | E11b: C4 − C3 | E11b: 112 пар законченных попыток devstral-2512 | `reports/E11b_REPORT.md` | 16 |
| `e11b.c3` | 0.571 [0.518; 0.625] | E11b: AUROC C3 (описательно) | E11b: 112 пар законченных попыток devstral-2512 | `reports/E11b_REPORT.md` | 45 |
| `e11b.pairs` | 112 | E11b: пар законченных попыток | E11b: 112 пар законченных попыток devstral-2512 | `reports/E11b_REPORT.md` | 77 |
| `e11b.temp` | temperature 0 | температура опроса E11b (как в E11) | — | `reports/E11b_REPORT.md` | 94 |
| `e12.ne.t2` | 0.559 [0.515; 0.602] | E12: эмбеддинг описания задачи, AUROC, P_ne | популяция 7 732 | `reports/E12_REPORT.md` | 86 |
| `e12.ne.diff` | −0.018 [−0.048; +0.012] | E12: (T2+M+S) − (M+S), AUROC, P_ne | популяция 7 732 | `reports/E12_REPORT.md` | 91 |
| `e13.gen.k` | 8 связок | связок в каждом поколении | — | `reports/E13_REPORT.md` | 27 |
| `e13.gen.v1` | 3908 | прогонов поколения v1 (8 связок), P_all | популяция 7 864, с пустыми патчами | `reports/E13_REPORT.md` | 27 |
| `e13.gen.v2` | 3956 | прогонов поколения v2 (8 связок), P_all | популяция 7 864, с пустыми патчами | `reports/E13_REPORT.md` | 27 |
| `e13.ne.v1v2` | 0.613 [0.583; 0.644] | E13: перенос S v1 → v2, AUROC, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 223 |
| `e13.ne.v2v2` | 0.645 [0.614; 0.673] | E13: S обучение и тест внутри v2, AUROC, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 224 |
| `e13.ne.v2v1` | 0.598 [0.574; 0.623] | E13: перенос S v2 → v1, AUROC, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 225 |
| `e13.ne.v1v1` | 0.665 [0.639; 0.689] | E13: S обучение и тест внутри v1, AUROC, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 226 |
| `e13.ne.P` | +0.0125 [+0.0022; +0.0233] | E13: (M+S+P) − (M+S), AUROC, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 236 |
| `e13.ne.P.within` | −0.0071 [−0.0196; +0.0061] | E13: (M+S+P) − (M+S), внутри задачи, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 237 |
| `e13.ne.resolved.range` | 0.544–0.764 | доля решённых по связкам, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 242 |
| `e13.ne.combo.mean` | 0.643 | AUROC S одной связки (общая модель), среднее по 16 связкам, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 244 |
| `e13.ne.combo.range` | 0.58–0.69 | AUROC S одной связки (общая модель), разброс, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 244 |
| `e13.ne.rho` | −0.19 [−0.61; +0.43] | E13: ρ Спирмена «доля решённых — AUROC S», общая модель, 16 связок, P_ne | популяция 7 732 | `reports/E13_REPORT.md` | 244 |
| `e14.thr` | 0.6 | E14: порог критерия (нижняя граница AUROC) | — | `reports/E14_REPORT.md` | 10 |
| `e14.ne.runs` | 984 | E14: тестовых прогонов Opus без пустого патча | Opus 4.5 и 4.6: 984 прогона; обучение — v2.0.0 популяции 7 732 | `reports/E14_REPORT.md` | 118 |
| `e14.ne.transfer` | 0.631 [0.583; 0.676] | E14: перенос S на Opus 4.5/4.6, P_ne | Opus 4.5 и 4.6: 984 прогона; обучение — v2.0.0 популяции 7 732 | `reports/E14_REPORT.md` | 122 |
| `e14.ne.within` | 0.615 [0.567; 0.662] | E14: S, обучение внутри новых связок, P_ne | Opus 4.5 и 4.6: 984 прогона; обучение — v2.0.0 популяции 7 732 | `reports/E14_REPORT.md` | 123 |
| `e14.ne.opus45` | 0.652 [0.591; 0.711] | E14: перенос S, Opus 4.5, P_ne | Opus 4.5 и 4.6: 984 прогона; обучение — v2.0.0 популяции 7 732 | `reports/E14_REPORT.md` | 126 |
| `e14.ne.opus46` | 0.634 [0.579; 0.692] | E14: перенос S, Opus 4.6, P_ne | Opus 4.5 и 4.6: 984 прогона; обучение — v2.0.0 популяции 7 732 | `reports/E14_REPORT.md` | 130 |
| `m.lr.C` | C=1 | сила регуляризации логистической регрессии (L2), без подбора; лидерборд (E15, как E7) | — | `reports/E15_PROTOCOL.md` | 39 |
| `m.folds.t1` | 5 | фолдов GroupKFold по задаче, повторы KTH, схема T1 (на объединении настроек) | — | `reports/E15_PROTOCOL.md` | 105 |
| `e15v.disc.dev` | 0 расхождений из 2 609 пар | одинаковые патчи с разной меткой, devstral-2512 | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 35 |
| `e15v.disc.qwen` | 4 из 2 276 | одинаковые патчи с разной меткой, Qwen3-32B | повторы KTH, Qwen3-32B | `reports/E15_REPORT.md` | 35 |
| `e15.ne.base` | 0.319 | доля нерешённых в P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 44 |
| `e15.ne.runs` | 7 732 | прогонов в P_ne (лидерборд без пустых патчей) | популяция 7 732 | `reports/E15_REPORT.md` | 44 |
| `e15.ci` | 95%, кластерный бутстрэп по задачам | интервалы E15, часть 1 | — | `reports/E15_REPORT.md` | 46 |
| `e15.ne.D` | 0.926 [0.912; 0.936] | AUROC: сложность задачи по другим моделям (потолок), P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 51 |
| `e15.ne.D.p10` | 0.972 [0.957; 0.983] | precision@10%: сложность задачи (потолок), P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 51 |
| `e15.ne.D.rec` | 0.305 | recall@10%: сложность задачи (потолок), P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 51 |
| `e15.ne.M` | 0.584 [0.572; 0.599] | AUROC модели M, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 52 |
| `e15.ne.M.p10` | 0.445 [0.410; 0.488] | precision@10%, M, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 52 |
| `e15.ne.M.rec` | 0.140 | recall@10%, M, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 52 |
| `e15.ne.M.within` | 0.734 [0.707; 0.763] | AUROC внутри задачи, M, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 52 |
| `e15.ne.MN` | 0.673 [0.649; 0.698] | AUROC M + log шагов, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 53 |
| `e15.ne.MN.p10` | 0.578 [0.522; 0.633] | precision@10%, M + log шагов, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 53 |
| `e15.ne.MN.rec` | 0.181 | recall@10%, M + log шагов, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 53 |
| `e15.ne.MN.within` | 0.661 [0.636; 0.687] | внутри задачи, M + log шагов, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 53 |
| `e15.ne.MLEN` | 0.675 [0.652; 0.697] | AUROC M + длина, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 54 |
| `e15.ne.MLEN.p10` | 0.605 [0.545; 0.659] | precision@10%, M + длина, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 54 |
| `e15.ne.MLEN.p20` | 0.531 | precision@20%, M + длина, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 54 |
| `e15.ne.MLEN.p5` | 0.646 | precision@5%, M + длина, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 54 |
| `e15.ne.MLEN.rec` | 0.190 | recall@10%, M + длина, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 54 |
| `e15.ne.MLEN.within` | 0.667 [0.641; 0.693] | внутри задачи, M + длина, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 54 |
| `e15.ne.S` | 0.654 [0.630; 0.676] | AUROC S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 55 |
| `e15.ne.S.p10` | 0.561 [0.506; 0.614] | precision@10%, S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 55 |
| `e15.ne.S.rec` | 0.176 | recall@10%, S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 55 |
| `e15.ne.S.within` | 0.602 [0.576; 0.629] | внутри задачи, S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 55 |
| `e15.ne.MS` | 0.678 [0.653; 0.701] | AUROC M+S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.MS.p10` | 0.603 [0.542; 0.658] | precision@10%, M+S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.MS.p10.point` | 0.603 | precision@10%, M+S, P_ne: точечная оценка (аннотация без интервалов) | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.MS.p20` | 0.536 | precision@20%, M+S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.MS.p5` | 0.638 | precision@5%, M+S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.MS.point` | 0.678 | AUROC M+S, P_ne: точечная оценка (аннотация без интервалов) | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.MS.rec` | 0.189 | recall@10%, M+S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.MS.within` | 0.658 [0.632; 0.685] | внутри задачи, M+S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 56 |
| `e15.ne.DMS` | 0.945 [0.934; 0.953] | AUROC D+M+S (потолок), P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 58 |
| `e15.ne.maxrec` | 0.313 | наибольший возможный recall@10% в P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 61 |
| `e15.ne.MNgbm` | 0.658 | AUROC M + log шагов бустингом, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 63 |
| `e15.all.base` | 0.330 | доля нерешённых в P_all | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 66 |
| `e15.all.runs` | 7 864 | прогонов в P_all (популяция E7) | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 66 |
| `e15.all.MS` | 0.685 [0.662; 0.706] | AUROC M+S, P_all | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 77 |
| `e15.all.MS.p10` | 0.656 [0.604; 0.706] | precision@10% M+S, P_all | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 77 |
| `e15.all.emptyfirst` | 0.677 [0.625; 0.726] | precision@10% правила «пустой патч первым», P_all | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 79 |
| `e15.empty.n` | 132 | пустых отправленных патчей | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 81 |
| `e15.empty.top10` | 98 | пустых патчей в верхних 10% по M+S | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 81 |
| `e15.lift.all` | 1.99 | лифт precision@10% M+S, P_all | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 84 |
| `e15.lift.ne` | 1.89 | лифт precision@10% M+S, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 84 |
| `e15.diff.MS_MN.ne` | +0.005 [−0.003; +0.012] | (M+S) − (M + log шагов), AUROC, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 90 |
| `e15.diff.MS_MLEN.ne` | +0.003 [−0.003; +0.009] | (M+S) − (M + длина), AUROC, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 92 |
| `e15.diff.MS_MLEN.ne.point` | 0.003 | (M+S) − (M + длина), AUROC, P_ne: точечная оценка без знака (аннотация) | популяция 7 732 | `reports/E15_REPORT.md` | 92 |
| `e15.diff.MS_M.within.ne` | −0.077 [−0.098; −0.057] | (M+S) − M внутри задачи, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 94 |
| `e15.diff.DMS_DM.ne` | +0.001 [−0.000; +0.002] | (D+M+S) − (D+M), AUROC, P_ne | популяция 7 732 | `reports/E15_REPORT.md` | 96 |
| `e15.diff.DMS_DM.all` | +0.008 [+0.005; +0.011] | (D+M+S) − (D+M), AUROC, P_all | популяция 7 864, с пустыми патчами | `reports/E15_REPORT.md` | 97 |
| `e15k.dev.fin_share` | 0.806 | доля законченных попыток, devstral-2512 | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 125 |
| `e15k.dev.unres_fin` | 0.304 / 0.599 | не решено среди законченных / оборванных, devstral-2512 | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 126 |
| `e15k.dev.pairs.all` | 2 920 | пар внутри единиц, devstral-2512, все | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 128 |
| `e15k.dev.pairs.ff` | 1 493 | пар законченных попыток, devstral-2512 (определение E15) | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 128 |
| `e15k.dev.nf.all` | 0.544 [0.518; 0.570] | AUROC внутри единицы базы «не закончена», devstral, все пары | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 139 |
| `e15k.dev.s1.all` | 0.581 [0.545; 0.618] | S (T1, две настройки вместе), devstral, все пары | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 141 |
| `e15k.dev.s1.ff` | 0.539 [0.495; 0.582] | S (T1), devstral, пары законченных | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 141 |
| `e15k.dev.s2.all` | 0.561 [0.522; 0.598] | S (T2, внутри настройки), devstral, все пары | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 142 |
| `e15k.dev.s2.ff` | 0.510 [0.459; 0.557] | S (T2), devstral, пары законченных | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 142 |
| `e15k.dev.s2.ff.point` | 0.510 | S (T2), devstral, пары законченных: точечная оценка (аннотация) | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 142 |
| `e15k.dev.so1.ff` | 0.559 [0.511; 0.605] | S+O (T1), devstral, пары законченных | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 146 |
| `e15k.dev.so2.all` | 0.585 [0.548; 0.620] | S+O (T2), devstral, все пары | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 147 |
| `e15k.dev.so2.ff` | 0.549 [0.502; 0.593] | S+O (T2), devstral, пары законченных | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 147 |
| `e15k.dev.s1_nf` | +0.037 [−0.000; +0.076] | S (T1) − «не закончена», devstral, все пары | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 152 |
| `e15k.dev.s2_nf` | +0.017 [−0.021; +0.057] | S (T2) − «не закончена», devstral, все пары | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 153 |
| `e15k.dev.so_s_ff` | +0.038 [+0.011; +0.069] | S+O − S (T2), devstral, пары законченных | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 154 |
| `e15k.dev.so_s_ff.t1` | +0.020 [−0.008; +0.050] | S+O − S (T1), devstral, пары законченных | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 155 |
| `e15k.both.s1.ff` | 0.534 [0.503; 0.563] | S (T1), две настройки вместе, пары законченных | повторы KTH, две настройки | `reports/E15_REPORT.md` | 162 |
| `e15k.qwen.s1.ff` | 0.531 [0.491; 0.571] | S (T1), Qwen3-32B, пары законченных | повторы KTH, Qwen3-32B | `reports/E15_REPORT.md` | 162 |
| `e15k.both.s2.ff` | 0.503 [0.471; 0.533] | S (T2), две настройки вместе, пары законченных | повторы KTH, две настройки | `reports/E15_REPORT.md` | 163 |
| `e15k.qwen.s2.ff` | 0.498 [0.456; 0.539] | S (T2), Qwen3-32B, пары законченных | повторы KTH, Qwen3-32B | `reports/E15_REPORT.md` | 163 |
| `e15k.both.s1_nf` | +0.033 [+0.004; +0.062] | S (T1) − «не закончена», две настройки вместе, все пары | повторы KTH, две настройки | `reports/E15_REPORT.md` | 171 |
| `e15k.both.s2_nf` | +0.008 [−0.021; +0.036] | S (T2) − «не закончена», две настройки вместе, все пары | повторы KTH, две настройки | `reports/E15_REPORT.md` | 171 |
| `e15k.k` | k = 5 | главное k выбора из k | — | `reports/E15_REPORT.md` | 187 |
| `e15k.sel.dev.fin` | +0.95 [+0.37; +1.55] | выбор из 5: случайная среди законченных − случайная среди отправивших, devstral, п.п. | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 194 |
| `e15k.sel.dev.s1` | +1.60 [+0.55; +2.70] | выбор из 5: S (T1) − случайная среди отправивших, devstral, п.п. | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 196 |
| `e15k.sel.dev.s1fin` | +0.71 [−0.18; +1.68] | выбор из 5: S (T1) среди законченных − случайная среди законченных, devstral, п.п. | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 199 |
| `e15k.sel.dev.s2fin` | +0.02 [−0.94; +0.88] | выбор из 5: S (T2) среди законченных − случайная среди законченных, devstral, п.п. | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 200 |
| `e15k.sel.dev.so1fin` | +1.12 [+0.21; +2.06] | выбор из 5: S+O (T1) среди законченных − случайная среди законченных, devstral, п.п. | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 202 |
| `e15k.sel.dev.so2fin` | +0.76 [−0.07; +1.68] | выбор из 5: S+O (T2) среди законченных − случайная среди законченных, devstral, п.п. | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 203 |
| `e15v.lat.model` | 28.4% [26.0; 31.6] | латентная доля модели (настройки) | повторы KTH, две настройки | `reports/E15_REPORT.md` | 237 |
| `e15v.lat.task` | 50.0% [43.9; 54.7] | латентная доля задачи (популяция E8, две настройки) | повторы KTH, две настройки | `reports/E15_REPORT.md` | 238 |
| `e15v.lat.task.pt` | 50.0% | латентная доля задачи (точечно) | повторы KTH, две настройки | `reports/E15_REPORT.md` | 238 |
| `e15v.lat.txm` | 12.9% [8.8; 16.5] | латентная доля задача × модель | повторы KTH, две настройки | `reports/E15_REPORT.md` | 239 |
| `e15v.lat.attempt` | 8.6% [7.3; 10.0] | латентная доля попытки | повторы KTH, две настройки | `reports/E15_REPORT.md` | 240 |
| `e15v.lat.attempt.pt` | 8.6% | латентная доля попытки (точечно) | повторы KTH, две настройки | `reports/E15_REPORT.md` | 240 |
| `e15v.obs.attempt` | 26.0% [24.0; 28.3] | доля попытки на наблюдаемой шкале | повторы KTH, две настройки | `reports/E15_REPORT.md` | 240 |
| `e15v.att.dev` | 11.6% | латентная доля попытки внутри настройки, devstral-2512 | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 242 |
| `e15v.att.qwen` | 16.9% | латентная доля попытки внутри настройки, Qwen3-32B | повторы KTH, Qwen3-32B | `reports/E15_REPORT.md` | 242 |
| `e15v.ceil.dev` | 1.000 | потолок AUROC внутри единицы при оценённом шуме, devstral-2512 | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 262 |
| `e15v.ceil.qwen` | 0.992 | потолок AUROC внутри единицы при оценённом шуме, Qwen3-32B | повторы KTH, Qwen3-32B | `reports/E15_REPORT.md` | 262 |
| `e15v.same.dev` | 1 241 из 4 978 | попыток в группах одинаковых патчей, devstral-2512 | повторы KTH, devstral-2512 | `reports/E15_REPORT.md` | 272 |
| `e15v.same.qwen` | 1 177 из 4 247 | попыток в группах одинаковых патчей, Qwen3-32B | повторы KTH, Qwen3-32B | `reports/E15_REPORT.md` | 272 |
| `e15v.thr` | 0.9 | порог правила чтения 3.7 (потолок выше — исход определяется попыткой) | — | `reports/E15_REPORT.md` | 293 |
| `e16.temp` | temperature 0 | температура опроса E16 | — | `reports/E16_PROTOCOL.md` | 52 |
| `e16.mostly` | 95 или 100 | E16: типичные ответы C3 | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 21 |
| `e16.share100.fail` | 49.4% | E16: доля ответа «100» у нерешённых | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 22 |
| `e16.share100.ok` | 62.2% | E16: доля ответа «100» у решённых | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 22 |
| `e16.cost` | $8.357 | E16: расход на запросы | — | `reports/E16_REPORT.md` | 34 |
| `e16.all` | 0.551 [0.520; 0.584] | E16: AUROC C3 внутри единицы, все пары законченных (первичный критерий) | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 53 |
| `e16.all.point` | 0.551 | E16: AUROC C3, все пары законченных: точечная оценка (аннотация) | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 53 |
| `e16.pairs.all` | 1 475 | E16: пар законченных попыток (определение E11b: непустое финальное сообщение) | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 53 |
| `e16.units` | 142 | E16: единиц с решённой и нерешённой законченной попыткой | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 53 |
| `e16.new` | 0.534 [0.489; 0.581] | E16: то же, только новые ответы (вторичный критерий) | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 54 |
| `e16.pairs.new` | 595 | E16: пар только из новых ответов | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 54 |
| `e16.c3_so` | +0.005 [−0.045; +0.055] | E16: C3 − S+O, все пары | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 67 |
| `e16.c3_g0` | +0.014 [−0.028; +0.055] | E16: C3 − G0, все пары | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 68 |
| `e16.pt.mixed` | 0.561 | E16, вне протокола: C3, один старый и один новый ответ | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 112 |
| `e16.pt.new` | 0.534 | E16, вне протокола: C3, оба ответа новые | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 112 |
| `e16.pt.old` | 0.571 | E16, вне протокола: C3, оба ответа из E11b | E16: законченные попытки devstral-2512, 142 единицы | `reports/E16_REPORT.md` | 112 |
| `e4.delta` | 0.014 [95% ДИ -0.004; 0.031] | итерация 1: прирост AUROC хаотичности над длиной | итерация 1: 7 975 траекторий, с неотправленными | `reports/E4_results.md` | 10 |
| `e4.bh` | 3 | итерация 1: конфигураций, значимых после поправки BH | итерация 1: 7 975 траекторий, с неотправленными | `reports/E4_results.md` | 137 |
| `e7.ne.T` | 0.520 [0.475; 0.563] | E7: TF-IDF описания задачи, AUROC, P_ne | популяция 7 732 | `reports/E7_REPORT.md` | 231 |
| `e7.ne.TMS` | 0.615 [0.579; 0.651] | E7: AUROC T+M+S (база критерия г), P_ne | популяция 7 732 | `reports/E7_REPORT.md` | 233 |
| `e7.ne.A` | −0.008 [−0.019; +0.002] | E7: (M+S+A) − (M+S), общий AUROC (A — финальное сообщение), P_ne | популяция 7 732 | `reports/E7_REPORT.md` | 239 |
| `e7.ne.A.within` | −0.027 [−0.043; −0.010] | E7: (M+S+A) − (M+S), внутри задачи, P_ne | популяция 7 732 | `reports/E7_REPORT.md` | 239 |
| `e7.ne.R` | +0.008 [−0.016; +0.033] | E7: (M+S+R) − (M+S), общий AUROC (R — рассуждения), P_ne | популяция 7 732 | `reports/E7_REPORT.md` | 240 |
| `e7.ne.A.tms` | +0.008 [+0.003; +0.013] | E7, критерий г: (T+M+S+A) − (T+M+S), общий AUROC, P_ne | популяция 7 732 | `reports/E7_REPORT.md` | 241 |
| `e7.ne.R.tms` | +0.021 [+0.009; +0.032] | E7, критерий г: (T+M+S+R) − (T+M+S), общий AUROC, P_ne | популяция 7 732 | `reports/E7_REPORT.md` | 242 |
| `kth.temp.proto` | 0.6 | температура сбора повторов KTH, протокол E8 | — | `reports/E8_PROTOCOL.md` | 43 |
| `m.lr.C.kth` | C=1 | то же на повторах KTH (E8; та же модель в E9, E10, E15) | — | `reports/E8_PROTOCOL.md` | 110 |
| `kth.runs_per_task` | 10 | прогонов на задачу в повторах KTH | повторы KTH, две настройки | `reports/E8_REPORT.md` | 9 |
| `kth.temp` | 0.6 | температура сбора повторов KTH (nano-agent; задана корпусом, не кодом проекта) | — | `reports/E8_REPORT.md` | 9 |
| `e8.boot` | 1000 выборок, seed 42 | бутстрэп (число выборок, seed) | — | `reports/E8_REPORT.md` | 14 |
| `e8.dev.holm` | 0.002 | E8: p после поправки Холма, devstral-2512 | повторы KTH, devstral-2512 | `reports/E8_REPORT.md` | 20 |
| `e8.dev.p2` | 0.581 [0.545; 0.618] | E8: P2 внутри единиц, devstral-2512 | повторы KTH, devstral-2512 | `reports/E8_REPORT.md` | 20 |
| `e8.both.p2` | 0.559 [0.531; 0.589] | E8: P2 внутри единиц, обе настройки | повторы KTH, две настройки | `reports/E8_REPORT.md` | 21 |
| `e8.qwen.holm` | 0.060 | E8: p после поправки Холма, Qwen3-32B | повторы KTH, Qwen3-32B | `reports/E8_REPORT.md` | 23 |
| `e8.qwen.p2` | 0.530 [0.489; 0.571] | E8: P2 внутри единиц, Qwen3-32B | повторы KTH, Qwen3-32B | `reports/E8_REPORT.md` | 23 |
| `e8.thr` | 0.60 | E8: порог практической значимости | — | `reports/E8_REPORT.md` | 24 |
| `e8.both.runs` | 9225 | попыток с меткой, обе | повторы KTH, две настройки | `reports/E8_REPORT.md` | 36 |
| `e8.dev.runs` | 4978 | попыток с меткой, devstral-2512 | повторы KTH, две настройки | `reports/E8_REPORT.md` | 36 |
| `e8.qwen.runs` | 4247 | попыток с меткой, Qwen3-32B | повторы KTH, две настройки | `reports/E8_REPORT.md` | 36 |
| `e8.both.excl` | 763 / 12 | исключено: пустой патч / ошибка оценки, обе | повторы KTH, две настройки | `reports/E8_REPORT.md` | 37 |
| `e8.dev.excl` | 21 / 1 | исключено: пустой патч / ошибка оценки, devstral-2512 | повторы KTH, две настройки | `reports/E8_REPORT.md` | 37 |
| `e8.qwen.excl` | 742 / 11 | исключено: пустой патч / ошибка оценки, Qwen3-32B | повторы KTH, две настройки | `reports/E8_REPORT.md` | 37 |
| `e8.both.unres` | 56.7% | доля нерешённых, обе | повторы KTH, две настройки | `reports/E8_REPORT.md` | 38 |
| `e8.dev.unres` | 36.2% | доля нерешённых, devstral-2512 | повторы KTH, две настройки | `reports/E8_REPORT.md` | 38 |
| `e8.qwen.unres` | 80.7% | доля нерешённых, Qwen3-32B | повторы KTH, две настройки | `reports/E8_REPORT.md` | 38 |
| `e8.both.pairs` | 5096 | пар внутри единиц, обе | повторы KTH, две настройки | `reports/E8_REPORT.md` | 41 |
| `e8.dev.pairs` | 2920 | пар внутри единиц, devstral-2512 | повторы KTH, две настройки | `reports/E8_REPORT.md` | 41 |
| `e8.qwen.pairs` | 2176 | пар внутри единиц, Qwen3-32B | повторы KTH, две настройки | `reports/E8_REPORT.md` | 41 |
| `e8.both.steps` | 37 | медиана шагов агента, обе | повторы KTH, две настройки | `reports/E8_REPORT.md` | 43 |
| `e8.dev.steps` | 66 | медиана шагов агента, devstral-2512 | повторы KTH, две настройки | `reports/E8_REPORT.md` | 43 |
| `e8.qwen.steps` | 7 | медиана шагов агента, Qwen3-32B | повторы KTH, две настройки | `reports/E8_REPORT.md` | 43 |
| `e8.both.verif` | 50.6% | доля прогонов с запуском тестов, обе | повторы KTH, две настройки | `reports/E8_REPORT.md` | 44 |
| `e8.dev.verif` | 93.3% | доля прогонов с запуском тестов, devstral-2512 | повторы KTH, две настройки | `reports/E8_REPORT.md` | 44 |
| `e8.qwen.verif` | 0.6% | доля прогонов с запуском тестов, Qwen3-32B | повторы KTH, две настройки | `reports/E8_REPORT.md` | 44 |
| `e8.both.fin` | 88.8% | доля законченных финальным сообщением, обе | повторы KTH, две настройки | `reports/E8_REPORT.md` | 45 |
| `e8.dev.fin` | 80.6% | доля законченных финальным сообщением, devstral-2512 | повторы KTH, две настройки | `reports/E8_REPORT.md` | 45 |
| `e8.qwen.fin` | 98.4% | доля законченных финальным сообщением, Qwen3-32B | повторы KTH, две настройки | `reports/E8_REPORT.md` | 45 |
| `m.folds.t2` | n_splits=5 | фолдов GroupKFold по задаче внутри настройки, повторы KTH, схемы T2 и T3 (фолды E9) | — | `reports/E9_PROTOCOL.md` | 42 |
| `e9.nsub` | 200 | E9: случайных подвыборок по k попыток на задачу | — | `reports/E9_PROTOCOL.md` | 67 |
| `e9.dev.p2` | +0.77 п.п. [−0.31; +1.85] | E9: выбор из 5 по S (T2), devstral, к случайной среди отправивших | повторы KTH, devstral-2512 | `reports/E9_REPORT.md` | 17 |
| `e9.both` | +0.08 [−0.68; +0.83] | E9: то же, обе настройки вместе, п.п. | повторы KTH, две настройки | `reports/E9_REPORT.md` | 19 |
| `e9.thr` | +2 | E9: порог практического выигрыша, п.п. | — | `reports/E9_REPORT.md` | 20 |
| `g0.hc.n` | 100 | G0: проверено финальных сообщений | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 14 |
| `g0.det.prec` | 0.96–1.00 | G0: точность детектора | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 24 |
| `g0.hc.strict` | −0.157 [−0.321; +0.017] | G0 после поправки: разность долей, строгий вариант | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 34 |
| `g0.hc.strict.fail` | 0.679 [0.556; 0.803] | G0 после поправки: доля явных заявлений у нерешённых | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 34 |
| `g0.hc.strict.ok` | 0.522 [0.417; 0.651] | G0 после поправки: доля явных заявлений у решённых | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 34 |
| `g0.hc.broad` | −0.057 [−0.208; +0.094] | G0 после поправки: разность долей, широкий вариант | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 35 |
| `g0.hc.broad.fail` | 0.877 [0.778; 0.951] | G0 после поправки: то же у нерешённых | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 35 |
| `g0.hc.broad.ok` | 0.820 [0.717; 0.923] | G0 после поправки: доля заявлений (широкий вариант) у решённых | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 35 |
| `g0.hc.unsure` | 68 строк | G0: сообщений без пометки «не уверен» (из 100) | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 36 |
| `g0.det.rec.fail` | 0.564 [0.478; 0.689] | G0: полнота детектора, строгий вариант, нерешённые | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 49 |
| `g0.det.rec.ok` | 0.655 [0.526; 0.816] | G0: полнота детектора, строгий вариант, решённые | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 49 |
| `g0.hc.kappa` | 0.35 | G0: κ согласия модели с независимыми метками автора, строгий вариант (id 1–39) | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `reports/G0_HUMAN_CHECK.md` | 81 |
| `g0.ne.claim.ok` | 35.6% | G0, детектор: заявление успеха у решённых, P_ne | популяция 7 732 | `reports/G0_false_success.md` | 186 |
| `g0.ne.claim.fail` | 37.1% | G0, детектор: заявление успеха у нерешённых, P_ne | популяция 7 732 | `reports/G0_false_success.md` | 187 |
| `g0.ne.diff` | −1.5 п.п. [−3.9; +0.9] | G0, детектор: разность долей (решённые − нерешённые) в целом, P_ne | популяция 7 732 | `reports/G0_false_success.md` | 188 |
| `g0.ne.within` | +3.1 п.п. [+0.9; +5.3] | G0, детектор: та же разность внутри связки, P_ne | популяция 7 732 | `reports/G0_false_success.md` | 189 |
| `g0.ne.combos` | 12 из 16 | G0, детектор: связок, где у решённых заявлений больше, P_ne | популяция 7 732 | `reports/G0_false_success.md` | 190 |
| `g0.ne.mi` | 0.00014 | G0: взаимная информация «заявление — исход», бит, P_ne | популяция 7 732 | `reports/G0_false_success.md` | 192 |
| `g0.ne.mi.share` | 0.016% | G0: то же, доля энтропии исхода, P_ne | популяция 7 732 | `reports/G0_false_success.md` | 193 |
| `g0.empty.claim` | 61.4% | G0: заявление успеха у пустых патчей (все не решены) | популяция 7 864, с пустыми патчами | `reports/G0_false_success.md` | 196 |
| `deep.empty_labelled` | 968 | DeepSWE-Preview: попыток без патча с меткой | повторы KTH, три настройки (доказательство исключения) | `reports/KTH_DEEPSWE_LABELS.md` | 49 |
| `deep.empty_resolved` | 193 | DeepSWE-Preview: из них «решено» | повторы KTH, три настройки (доказательство исключения) | `reports/KTH_DEEPSWE_LABELS.md` | 49 |
| `deep.disagree.qwen` | 0.002 | Qwen3-32B: то же | повторы KTH, три настройки (доказательство исключения) | `reports/KTH_DEEPSWE_LABELS.md` | 59 |
| `deep.disagree.dev` | 0.000 | devstral-2512: то же | повторы KTH, три настройки (доказательство исключения) | `reports/KTH_DEEPSWE_LABELS.md` | 60 |
| `deep.disagree` | 0.185 | DeepSWE-Preview: доля пар одинаковых патчей с разной меткой | повторы KTH, три настройки (доказательство исключения) | `reports/KTH_DEEPSWE_LABELS.md` | 61 |
| `req.n` | 128 прогонов | аудит: прогонов на 8 задачах psf/requests (16 связок) | аудит psf/requests: 128 прогонов (8 задач × 16 связок) | `reports/LABEL_AUDIT_REQUESTS.md` | 13 |
| `req.netfail` | 31 | аудит: прогонов со сбоем httpbin.org в логе оценки лидерборда | аудит psf/requests: 128 прогонов (8 задач × 16 связок) | `reports/LABEL_AUDIT_REQUESTS.md` | 64 |
| `req.netfail0` | 30 | аудит: из них с resolved = 0 | аудит psf/requests: 128 прогонов (8 задач × 16 связок) | `reports/LABEL_AUDIT_REQUESTS.md` | 64 |
| `req.flip` | 19 | аудит: меток, которые меняются с 0 на 1 при исправной среде | аудит psf/requests: 128 прогонов (8 задач × 16 связок) | `reports/LABEL_AUDIT_REQUESTS.md` | 192 |
| `req.undet` | 7 | аудит: меток, которые не определены (сбой задевает FAIL_TO_PASS) | аудит psf/requests: 128 прогонов (8 задач × 16 связок) | `reports/LABEL_AUDIT_REQUESTS.md` | 207 |
| `req.stay` | 4 | аудит: меток, которые остаются 0 | аудит psf/requests: 128 прогонов (8 задач × 16 связок) | `reports/LABEL_AUDIT_REQUESTS.md` | 210 |
| `req.corpus` | 19–26 меток из 7 975 | аудит: затронутых меток во всём корпусе | корпус: 7 975 траекторий, 500 задач | `reports/LABEL_AUDIT_REQUESTS.md` | 228 |
| `req.corpus.pct` | 0.24–0.33 % | аудит: то же, доля | корпус: 7 975 траекторий, 500 задач | `reports/LABEL_AUDIT_REQUESTS.md` | 228 |
| `post.ms_m.fe.ne` | −0.027 [−0.041; −0.015] | проверка после результатов, без протокола: (M+S) − M внутри задачи при фиксированных эффектах задачи (как у рецензии), P_ne | популяция 7 732 | `reports/POSTHOC_WITHIN_TASK_FE.md` | 39 |
| `rev.g0.power` | 24 п.п. | G0: наименьшая разность, которую видит проверка по 100 сообщениям | популяция 7 864, с пустыми патчами; выборка 100 сообщений | `review/REVIEW.md` | 39 |
| `rev.s20` | 20 | разных признаков S | — | `review/REVIEW.md` | 248 |
| `rev.s21` | 21 | столбцов признаков S | — | `review/REVIEW.md` | 248 |
| `rev.fp.chance` | 6% | рецензия: то же случайно | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 250 |
| `rev.fp.combo` | 53% | рецензия: связка из 16 определяется по S (логистическая регрессия) | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 250 |
| `rev.fp.gen` | 0.94 | рецензия: AUROC определения поколения каркаса по S | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 251 |
| `rev.m.additive` | 0.735 ± 0.009 | рецензия: AUROC внутри задачи аддитивной модели «сложность задачи + сила модели» | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 253 |
| `rev.ms_m.fe` | −0.008 [−0.022; +0.006] | рецензия: (M+S) − M внутри задачи при фиксированных эффектах задачи (только для сравнения; на популяции статьи — post.ms_m.fe.ne) | популяция 7 864, только для сравнения | `review/REVIEW.md` | 255 |
| `rev.rho.within.ne` | −0.50 | рецензия: ρ «сила — AUROC», модель внутри связки, без пустых патчей | популяция 7 732 | `review/REVIEW.md` | 336 |
| `rev.verif.broad` | 96% | рецензия: то же при широком определении проверки | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 355 |
| `rev.verif.rule` | 77% | рецензия: доля прогонов с проверкой по правилу фаз | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 355 |
| `rev.verif.glm` | 31% и 99% | рецензия: то же у GLM-4.5 (по правилу и широко) | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 356 |
| `rev.edit.own` | 9 из 20 | рецензия: шагов «правка», которые создают собственные тестовые скрипты | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 357 |
| `rev.phase.auroc` | 0.665 (было 0.662) | рецензия: AUROC S при широком определении проверки | популяция 7 864, с пустыми патчами | `review/REVIEW.md` | 362 |
| `rev.pages` | 6 | рецензия: объём статьи, страниц | — | `review/REVIEW.md` | 544 |
| `code.kth.temp` | temperature 0.6 | в коде: какие настройки KTH загружает адаптер (комментарий) | — | `src/adapters/agentic_evals.py` | 41 |
| `code.folds` | N_FOLDS = 5 | в коде: фолды лидерборда (`src/folds.py`, `outputs/folds.csv`) | — | `src/common.py` | 60 |
| `code.elicit.temp` | "temperature": 0 | в коде: запрос опроса (`e11.request`; его же вызывают E11b и E16) | — | `src/e11_elicitation.py` | 127 |
| `code.lr.C` | C=1.0 | в коде: модели лидерборда E15 (`lb_risks`) | — | `src/e15_consolidation.py` | 161 |
| `code.folds.kth` | n_splits=5 | в коде: фолды повторов KTH, схемы T1–T3 (E15, `kth_risks`) | — | `src/e15_consolidation.py` | 346 |
| `code.lr.C.kth` | C=1.0 | в коде: модель повторов KTH (`e8.new_model`; E9, E10, E15) | — | `src/e8_repeats.py` | 199 |
