#!/usr/bin/env python3
"""CPU-only controlled demonstration of semantic unit reuse, not a neural LCM benchmark."""
import argparse
import json
import re
import time
from statistics import median

# A fixed meaning represented at several granularities. All outputs are identical.
ARTICLE = (
    ("An index reduces the search space.", "Binary search needs sorted data."),
    ("Check the input assumptions before selecting an algorithm.", "Measure the cost and verify the result."),
)
def units(mode):
    sentences = [s for block in ARTICLE for s in block]
    full = " ".join(sentences)
    if mode == "words":
        return re.findall(r"\S+", full)
    if mode == "sentences":
        return sentences
    if mode == "blocks":
        return [" ".join(b) for b in ARTICLE]
    if mode == "article":
        return [full]
    raise ValueError(mode)

def run(mode, repeat):
    data = units(mode)
    # The dictionary is already available on both sides. Encoding and decoding
    # are included; dictionary construction and model training are not.
    dictionary = dict(enumerate(data))
    expected = " ".join(s for b in ARTICLE for s in b)
    times = []
    for _ in range(repeat):
        start = time.perf_counter_ns()
        ids = list(dictionary)
        result = " ".join(dictionary[i] for i in ids)
        times.append(time.perf_counter_ns() - start)
        assert result == expected
    return {"mode": mode, "selection_units": len(data),
            "output_words": len(expected.split()),
            "lookup_render_median_ns": median(times),
            "correct": True}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeat", type=int, default=1000)
    args = parser.parse_args()
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    print(json.dumps({"scope": "known dictionary; no learned prediction or tokenizer benchmark",
        "results": [run(m, args.repeat) for m in ("words", "sentences", "blocks", "article")]}, indent=2))

if __name__ == "__main__":
    main()
