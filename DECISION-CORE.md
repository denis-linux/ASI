# Decision Intelligence Core (DIC/1)
Research proposal: a binary decision interface optimized for correctness and generalization, not verbosity. No guarantee of error-free arbitrary decisions, no trained model yet.

## Contract
Input: typed predicate, observations, assumptions, candidate action or statement, constraints, evidence and budget. Output: valid bit + decision bit (1 true/accept, 0 false/reject); if validity is false the decision is absent, not a negative prediction. Keep evidence, confidence, version and verifier results in a separate audit channel. A binary output does not imply binary weights or zero reasoning cost. For action authorization, unknown must not authorize execution. The language interface proposes predicates and renders results; independent checks enforce permissions.

## Search-first foundations
- SelectiveNet, https://proceedings.mlr.press/v97/geifman19a.html — selective prediction and risk/coverage tradeoff.
- Let's Verify Step by Step, https://arxiv.org/abs/2305.20050 — process supervision of mathematical reasoning.
- DeepSeek-Prover-V2, https://github.com/deepseek-ai/DeepSeek-Prover-V2 — Lean formal theorem proving; verify resource requirements before use.
- Existing internal foundations: https://github.com/denis-linux/AGI/blob/main/ASI-RESEARCH.md (capability map), https://github.com/denis-linux/AGI/blob/main/ALGORITHMIC-INTELLIGENCE-TRAINING.md (AID), https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0027.json (calibration), ALG-0008 validation and ALG-0042 recursive improvement. Reuse rather than duplicate.

## Curriculum
Train with independently checkable predicates from logic/SAT, arithmetic, algorithms, program invariants, planning in deterministic environments, causal models with interventions, constraint satisfaction, counterexamples and novel compositions. Include true/false balanced cases, hard near-misses, negation, distribution shifts, ambiguous and insufficient-information cases. Learn rules and transfer rather than memorizing labels. Keep language comprehension where useful; omit stylistic dialogue optimization as an objective. Record source, license, predicate, inputs, assumptions, label, independent oracle, family, difficulty, split. Split by problem families and generators, not random near-duplicates. Use intermediate verifiable steps where available, not invented rationales. For open-ended real-world decisions, distinguish evidence-based judgment from formal proof.

## Minimal architecture and experiment
1. Define one bounded domain with exact oracle, e.g. propositional logic or small graph reachability. Start with existing deterministic solver; never replace it with a fallible classifier when direct exact computation is cheaper and sufficient.
2. Compare existing local LLM constrained output 0/1, frozen encoder + two-class head, small trained classifier and hybrid solver-backed verifier. Add a validity/reject head or calibrated gate. Compare no reasoning vs intermediate supervised steps vs tool verification with matched resources. Test actual tokenizer and runtime; don't assume one character equals one token.
3. For each proposal verify premises and constraints; use deterministic checks, SAT/SMT, tests, or proof checker as appropriate. Reject unknown or escalate within budget. Formal guarantee applies only to specified verified properties and trusted assumptions, not all real-world correctness.
4. Measure false positives, false negatives, accepted-answer error, coverage, calibration, robustness, transfer, time to verified decision, RAM/VRAM, energy and all model/tool costs. Risk thresholds fixed before testing, report confidence intervals and separate critical failure counts. Zero errors on finite test is not zero population risk (with independent representative trials, approximate 95% upper bound 3/N if zero observed errors).
5. Error loop: capture failure and expected label from independent oracle; classify missing data, translation, algorithm, model, verifier or distribution shift; repair minimal cause; generate related counterexamples; replay prior training examples to reduce forgetting; train candidate offline using permitted data; evaluate frozen regression and held-out transfer; approve/version or rollback. Never auto-train on unverified feedback or change acceptance criteria to pass. No automatic deployment or permission expansion.
6. Hardware: begin on available personal Linux CPU/GPU, verify live resources; tiny models/classifiers before expensive training. Use existing runtime and compare total end-to-end costs. QLoRA is a candidate only if supported by model/backend/memory; do not assume quantized inference file is trainable.

Next milestone: a reproducible binary decision task suite with independent oracle and zero observed critical errors at nontrivial coverage under specified test conditions. Then test transfer. No ASI claim.

## Optional low-cost decision routing
See [RIO/1](RANDOM-INTELLIGENCE.md) for random tie-breaking, exact algorithm bypass, internal ablations and Decision Benchmark. The validity bit, independent verification and authorization contract remain mandatory; random guessing must not authorize unknown actions.
