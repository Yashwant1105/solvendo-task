"""Brier score as the Problem B brief defines it, plus expected-score estimates.

The chosen verdict gets probability c; the other two verdicts get (1 - c) / 2
each. The score is the squared distance between those three probabilities and
the one-hot truth, averaged over claims. Lower is better.

    python -m tools.brier answers.json

prints the expected number correct and the expected Brier score, taking each
confidence as the probability that its verdict is right.
"""
import json
import sys

VERDICTS = ("supported", "contradicted", "unverifiable")


def probabilities(verdict, confidence):
    """The three-way forecast the brief reads from one answer."""
    if verdict not in VERDICTS:
        raise ValueError(f"unknown verdict {verdict!r}")
    if not 0.34 <= confidence <= 1.0:
        raise ValueError(f"confidence {confidence} outside 0.34 to 1.0")
    rest = (1.0 - confidence) / 2
    return {v: (confidence if v == verdict else rest) for v in VERDICTS}


def brier(verdict, confidence, truth):
    """Score of one answer against the true verdict."""
    forecast = probabilities(verdict, confidence)
    return sum((forecast[v] - (1.0 if v == truth else 0.0)) ** 2 for v in VERDICTS)


def expected_brier(confidence):
    """Expected score of one answer if it is right with probability `confidence`.

    When the answer is wrong, the truth is one of the other two verdicts, and
    both give the same score, so which one does not matter.
    """
    right = brier("supported", confidence, "supported")
    wrong = brier("supported", confidence, "contradicted")
    return confidence * right + (1 - confidence) * wrong


def summarise(answers):
    """Expected correct count and mean expected Brier over a list of answers."""
    confidences = [a["confidence"] for a in answers]
    for a in answers:
        probabilities(a["verdict"], a["confidence"])   # validates both fields
    return {"expected_correct": sum(confidences),
            "expected_brier": sum(map(expected_brier, confidences)) / len(confidences)}


def main(path):
    with open(path, encoding="utf-8") as f:
        answers = json.load(f)
    result = summarise(answers)
    print(f"{len(answers)} answers")
    print(f"expected_correct {result['expected_correct']:.2f}")
    print(f"expected_brier   {result['expected_brier']:.4f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
