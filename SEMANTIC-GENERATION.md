# Semantic generation experiment (HSI extension)

Goal: compare next-token, word, sentence, semantic-block and document-level prediction. A whole article is not necessarily one indivisible meaning: preserve separate facts, dependencies, qualifiers and contradictions.

## Ready-made research
- Meta Large Concept Models (2024): https://github.com/facebookresearch/large_concept_model — sentence embeddings and next-concept prediction with a separate decoder.
- Block Diffusion (ICLR 2025): https://m-arriola.com/bd3lms/ — parallel token sampling within blocks; not identical to semantic prediction.
- Sequential Diffusion Language Models: https://arxiv.org/abs/2509.24007 — adaptive generation length; inspect implementation and resource needs before adoption.

## Experiment stages
1. Run `python3 experiments/semantic_units.py` on CPU. This is a fixed dictionary demonstration, not learned prediction. Count selection units and lookup/render time for identical text. Dictionary preparation is excluded and explicitly reported.
2. Use existing local llama.cpp model as token baseline; measure input/output tokens, full prefill/decode, time, RAM/VRAM, energy and correctness.
3. Compare retrieval of known words, sentences, blocks and documents; include retrieval, dictionary storage, misses, adaptation and rendering. Hold out entire task families; distinguish known content from novel combinations. Use independent factual and constraint tests.
4. Evaluate ready LCM sentence prediction and decoder on supported hardware; do not assume weights fit. Compare matched quality and total compute. For larger concept units investigate hierarchical representations and variable-size blocks, with frozen tests and smaller trainable predictors if necessary.
5. For unseen content, compare concept planning plus text decoder against ordinary generation. Measure encoder, predictor, decoder, correction and communication separately. No claim that selecting one article ID generates a new article, or that fewer conceptual steps implies proportionate speedup.

Binary core: separate typed yes/no predicates from language rendering. A validity flag handles unknown; multiple decisions, context and external state carry complex meaning. Never equate binary output with binary weights or internal reasoning cost.

Target: personal Linux CPU/GPU, validate available RAM and VRAM first. No remote hardware run or training yet.

Canonical related specification: https://github.com/denis-linux/AGI/blob/main/SEMANTIC-INTELLIGENCE.md

## Hierarchical generation workflow benchmark
Use the existing local llama-server (OpenAI-compatible endpoint). Run:
```bash
python3 experiments/semantic_workflows.py --model YOUR_LOADED_MODEL --repeats 3 --output semantic_workflows.jsonl
```
Direct token generation versus keyword, sentence, block and document-plan then rendering. The same model still predicts tokens in every arm; this isolates orchestration, not native concept prediction. All calls and prompt/completion tokens are counted when reported by server; missing usage is null. Use the same model, hardware, context configuration, sampling and output requirements. Warm-up excluded, rotate order, record raw outputs and finish reasons. Review anonymized outputs against frozen task rubrics (four required facts, factual errors, consistency, readability and length); compare speed only among acceptable results. Record hardware resource measurements separately. The script does not automatically establish factual quality or measure power/RAM. File creation is exclusive to avoid overwriting prior results.

Native follow-up: [SONAR-LLM](https://arxiv.org/abs/2508.05305), [Apple PLANNER](https://machinelearning.apple.com/research/planner), [Meta LCM](https://arxiv.org/abs/2412.08821). Check existing implementations, weights, licenses and memory requirements before writing a new predictor. Compare encoder + concept prediction + decoder end-to-end, including novel held-out tasks. No remote run yet.
