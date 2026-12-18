# ASI — Artificial Superintelligence research

Research goal: improve measurable intellectual capabilities, not verbosity. This is a research proposal, not demonstrated AGI or ASI.

## Current experiment: meaning before words

```mermaid
flowchart TD
 A[Human request] --> B[Meaning encoder]
 B --> C[Concept prediction and decision core]
 C --> D[Sentence / block / document representation]
 D --> E[Language renderer or verified tool]
 E --> F[Independent evaluation]
```

[Semantic generation experiment](SEMANTIC-GENERATION.md) · [CPU demonstration](experiments/semantic_units.py) · [Existing capability and methodology map](https://github.com/denis-linux/AGI/blob/main/ASI-RESEARCH.md)

```bash
python3 experiments/semantic_units.py
```

The first script compares known dictionary units, not neural prediction. Full neural benchmarks and training remain pending. A binary decision interface is a separate research hypothesis; it does not eliminate internal computation.

## Search before creation
Mandatory project workflow: find existing results, architectures, algorithms and implementations matching requirements before writing new code. Reuse or adapt suitable work; implement only verified gaps. [AI methodology](https://github.com/denis-linux/methodology/blob/main/reuse-first-research.md).

## Local model benchmark
[Hierarchical generation workflow benchmark](experiments/semantic_workflows.py): compare direct generation with keyword, sentence, block and document planning plus rendering. See [protocol](SEMANTIC-GENERATION.md). Not native concept prediction; execution pending.

## Decision intelligence core
[Decision Core (DIC/1)](DECISION-CORE.md): binary predicate interface, selective prediction, independent verification, algorithmic curriculum, bounded error-driven training and regression tests. Research specification; no model training or benchmark yet.

## Random intelligence optimization
[RIO/1 — Random Intelligence Optimization](RANDOM-INTELLIGENCE.md): bypass unnecessary model calls, test random/fixed/skip internal replacements, and benchmark decision quality against computation cost. Research specification, not measured acceleration.

## Ideas incubator / Инкубатор идей
[Ideas](ideas/README.md) — hypotheses about improving intelligence, separate from validated results and architecture. Promote only after independent tests.
