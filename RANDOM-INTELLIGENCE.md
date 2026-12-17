# Random Intelligence Optimization (RIO/1)

Research hypothesis, 2026-12-17. Extend [Decision Intelligence Core](DECISION-CORE.md): intelligence should be invoked only when its incremental benefit justifies its cost. Binary output alone does not make a decision predictable or cheap. No demonstrated ASI or measured acceleration yet.

## Two distinct mechanisms
1. Decision-level bypass: replace an expensive model call with a random choice among already validated, equally acceptable options, a deterministic algorithm, a template or an existing tool.
2. Model-level ablation: replace or omit expensive internal computations, measure actual runtime savings and quality. Random weights alone do not eliminate matrix multiplication.

## Practical requests and execution
| Request | Steps | Replacement |
|---|---|---|
| Generate 10,000 random bits | Validate length; call PRNG; return bytes | Entire token generation |
| Choose one of two equivalent available workers | Check availability and constraints; random index; dispatch | LLM comparison |
| Which independent experiment first? | Check dependencies, equal priority and budget; random order | Planning call |
| Find fastest thread count | Generate valid candidate; run benchmark; retain measured best; repeat within budget | Speculative reasoning, not evaluation |
| Give a generic greeting | Select approved template | Language generation |
| Predict next independent fair coin | Random guess or explicitly report uncertainty | Futile prediction |
| Should I attend a meeting? | Check goals, costs, commitments and evidence; if genuinely indifferent and low stakes, offer random tie-break | Only unresolved tie, not informed judgment |
| Is this code correct? | Run tests or formal verifier; escalate unknown | LLM guessing, not verification |

Random choice is not generally more accurate than intelligence. A fair random binary predictor has expected 50% accuracy; 7/11 correct is not evidence of stable superiority. Unequal priors, costs and useful evidence invalidate the equal-choice assumption. Unknown must not authorize consequential actions.

## Architecture
```mermaid
flowchart TD
 A[Typed request and constraints] --> B[Cheap gate]
 B --> C[Exact algorithm or template]
 B --> D[Validated equivalent options: PRNG]
 B --> E[Evidence-based model]
 B --> F[Abstain or ask]
 C --> G[Independent check and audit]
 D --> G
 E --> G
```
Gate uses typed task contracts and cheap checks before any LLM call; include its cost in measurements. Record route, seed where reproducibility matters, candidate set, result, verifier, latency and resource costs. Use secure randomness only when security requires it. Do not bypass DIC validity and authorization rules.

## Internal model candidates
- Attention: fixed random or structured attention scores instead of Q/K interactions; retain necessary value aggregation and masking.
- FFN: compare skip, identity, cheap fixed transformation and random approximation; do not assume arbitrary random outputs preserve semantics.
- MoE: random routing among eligible experts versus learned router; measure load balance, quality and total expert cost.
- Layers, heads and neurons: compare deterministic and random pruning or skipping at 1/5/10/25/50%; actual sparse kernels or skipped operations required for savings.
- Compare pretrained ablation and separately retrained variants. Measure prefill and decode, tokens/s, CPU/GPU time, RAM/VRAM, energy and task quality. A random dense matrix may cost as much as a learned one.

## Reuse-first research
- [Synthesizer, ICML 2021](https://proceedings.mlr.press/v139/tay21a.html): random/fixed attention scores, closest candidate for computation replacement.
- [Fixed Self-Attention](https://arxiv.org/abs/2002.10260): fixed attention patterns.
- [Algorithmic Capabilities of Random Transformers](https://proceedings.neurips.cc/paper_files/paper/2024/file/bccdd196d798a51a4961989984a9ed4a-Paper-Conference.pdf): frozen random internal weights; training savings do not imply inference savings.
- [Random Attention](https://openreview.net/pdf?id=ja17bFS8Z3): frozen random Q/K, not necessarily fewer operations.
- [Random Search and Reproducibility for NAS](https://proceedings.mlr.press/v115/li20c.html): search baseline, distinct from inference.
- [NGINX random load balancing](https://nginx.org/en/docs/http/ngx_http_upstream_module.html#random): existing random and two-choice routing.
- [Optuna](https://github.com/optuna/optuna): reuse random sampler for measured optimization.
References are candidates from discussion; exact reported performance and implementation compatibility need primary-source verification before reproduction.

## Decision Benchmark: first implementation milestone
Create 1,000 or more independently checkable cases, stratified by balanced IID prediction, biased IID prediction, deterministic logic, evidence-dependent decisions, equivalent safe choices, measurable optimization and insufficient evidence. Use existing datasets/solvers first. Compare PRNG, majority/constant, exact algorithm, small LLM, large LLM and hybrid gate. Use same inputs and matched budgets, multiple seeds, frozen test families, independently verified labels. Equivalent choices use utility/constraint satisfaction rather than arbitrary correct labels. Unknown cases measure appropriate abstention. Report accuracy, utility, coverage, critical errors, latency, CPU/GPU, memory, energy and model calls avoided. Accept replacement only with predeclared quality tolerance and measured net savings; rollback otherwise.

Motivation: earlier binary prediction experiments did not establish superiority over simple baselines; see [research](https://github.com/denis-linux/research/tree/main/studies/binary-sequence-prediction). No claim that random predictions outperform all models.

## Generalization: goal navigator
Represent actions as a tree of choices (binary encoding possible). Generate feasible alternatives cheaply, simulate outcomes, evaluate against goal and constraints, execute verified action, observe and update. Reuse MCTS, MPC, Expert Iteration and evolutionary search where appropriate. Random exploration does not supply missing knowledge; evaluator fidelity matters. Treat life-as-stepwise-game as an abstraction, not evidence about the nature of reality.

Status: specification only. No benchmark or model modifications executed. Next: implement typed decision gate and benchmark, then reproduce Random Synthesizer on CPU before adapting Qwen/Gemma.
