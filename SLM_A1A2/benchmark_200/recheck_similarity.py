"""Check the frozen final bank at the development similarity thresholds."""

from difflib import SequenceMatcher
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import re


LAB = Path(__file__).resolve().parent.parent
THRESHOLDS = {
    "sequence_matcher": 0.60,
    "trigram_jaccard": 0.30,
    "trigram_containment": 0.55,
}


def load_texts(filename, expected_count):
    raw = (LAB / filename).read_bytes()
    cases = json.loads(raw)["cases"]
    if len(cases) != expected_count:
        raise ValueError(f"{filename} has {len(cases)} cases, expected {expected_count}")

    texts = []
    for case in cases:
        words = re.findall(r"[\w']+", case["student_text"].casefold())
        texts.append((" ".join(words), set(zip(words, words[1:], words[2:]))))
    return texts, {"cases": len(cases), "sha256": sha256(raw).hexdigest()}


def scan(pairs):
    maxima = dict.fromkeys(THRESHOLDS, 0.0)
    count = flagged = 0
    for (left, left_trigrams), (right, right_trigrams) in pairs:
        count += 1
        common = len(left_trigrams & right_trigrams)
        scores = {
            "sequence_matcher": SequenceMatcher(None, left, right, autojunk=False).ratio(),
            "trigram_jaccard": common / (len(left_trigrams | right_trigrams) or 1),
            "trigram_containment": common / (min(len(left_trigrams), len(right_trigrams)) or 1),
        }
        for metric, score in scores.items():
            maxima[metric] = max(maxima[metric], score)
        if left == right or any(scores[metric] >= threshold for metric, threshold in THRESHOLDS.items()):
            flagged += 1
    return {"pairs": count, "flagged": flagged, "maxima": maxima}


def main():
    inputs = (
        ("benchmark_finalists_200_v1.json", 200),
        ("benchmark_development_120_v1.json", 120),
        ("benchmark_smoke_test_v2.json", 40),
    )
    benchmarks = {}
    banks = []
    for filename, count in inputs:
        texts, benchmarks[filename] = load_texts(filename, count)
        banks.append(texts)
    final, development, exploratory = banks

    # Match the original validator's later-first order for SequenceMatcher.
    internal = ((later, earlier) for earlier, later in combinations(final, 2))
    report = {
        "benchmarks": benchmarks,
        "thresholds": THRESHOLDS,
        "internal": scan(internal),
        "previous_160": scan(product(final, development + exploratory)),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
