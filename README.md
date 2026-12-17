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
