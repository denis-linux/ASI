# Randomizer baseline — reasoning necessity
## Hypothesis
A binary decision system should use the cheapest validated method that meets its accuracy requirements. Random guessing may outperform a reasoning model on a finite sample or when the model is systematically misled. It is not intrinsically more intelligent and cannot reliably predict independent fair bits.
## Prior observations (historical chat reports, not independently reproduced)
Barušs Algorithm Lab: search up to 20,000 seeds and five rules. Reported 7/11 (63.64%); exact seed for this run unavailable. Separate candidate seed 4053414785, rule 3: 11/11 tuning, 1047/2000 (52.35%) reported on new questions. Separate NBA parity experiment: 12023/24340 (49.40%), baseline 51.02%; no matched reasoning-model comparison established.
For a fixed fair random predictor, P(X>=7 | n=11)=562/2048=27.4414%. Selecting a seed after observing answers invalidates a naive significance test.
## Experiment
Compare fixed fair PRNG (many preregistered seeds, report distribution), majority baseline fit on past only, simple statistical model, direct binary LLM, reasoning LLM and exact solver when applicable. Same questions, cutoff and independent labels. Separate tuning from untouched chronological or prospective test. For paired predictions use McNemar or block bootstrap when dependencies exist; report accuracy, Brier/log loss for probability outputs, confidence intervals, latency, token and energy cost. No retrospective selection of winning seeds on test. Keep unknown separate from no. For formal questions use exact verification, not randomness.
## Integration with Decision Core
Route to cheapest validated predictor per task family and risk constraints. Escalate when evidence is insufficient, distribution shifts or accuracy target is unmet. Randomizer is a negative control and a search/exploration tool, not a default authority for consequential decisions. Search random feature subsets and model configurations only on training/validation, then freeze and test. Log predictions before outcomes; update on resolved labels, preserve regression tests.
## Status
Research hypothesis and protocol; original 7/11 generator not recovered exactly, no new empirical model comparison conducted.
