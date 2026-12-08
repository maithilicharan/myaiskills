#!/usr/bin/env python3
"""Compute a gate plus 100 point consumer product evaluation score.

Input JSON shape:
{
  "gates": {
    "legal_identity": true,
    "complete_label": true,
    "batch_quality_evidence": true,
    "traceability": true
  },
  "scores": {
    "safety_regulatory": 20,
    "purity_authenticity": 16,
    "process_quality": 12,
    "claim_truthfulness": 8,
    "traceability_freshness": 8,
    "benefit_risk_honesty": 4,
    "sensory_usability": 4,
    "value": 3,
    "redress": 2,
    "ethics_sustainability": 1
  }
}

Read from a file argument, or from stdin when no argument is given.
Print one JSON object with the total, gate result, band, and per criterion scores.
"""

import json
import sys

WEIGHTS = {
    "safety_regulatory": 25,
    "purity_authenticity": 20,
    "process_quality": 15,
    "claim_truthfulness": 10,
    "traceability_freshness": 10,
    "benefit_risk_honesty": 5,
    "sensory_usability": 5,
    "value": 5,
    "redress": 3,
    "ethics_sustainability": 2,
}

GATES = [
    "legal_identity",
    "complete_label",
    "batch_quality_evidence",
    "traceability",
]


def load_input(argv):
    if len(argv) > 1:
        with open(argv[1], "r", encoding="utf-8") as handle:
            return json.load(handle)
    return json.load(sys.stdin)


def main(argv):
    data = load_input(argv)
    gates_in = data.get("gates", {})
    scores_in = data.get("scores", {})

    errors = []
    gates = {}
    for gate in GATES:
        value = gates_in.get(gate)
        if not isinstance(value, bool):
            errors.append(f"gate {gate} must be true or false")
            value = False
        gates[gate] = value

    scores = {}
    for key, maximum in WEIGHTS.items():
        value = scores_in.get(key)
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            errors.append(f"score {key} must be a number from 0 to {maximum}")
            value = 0
        elif value < 0 or value > maximum:
            errors.append(f"score {key} is {value}, outside 0 to {maximum}")
            value = max(0, min(maximum, value))
        scores[key] = value

    extra_gates = sorted(set(gates_in) - set(GATES))
    extra_scores = sorted(set(scores_in) - set(WEIGHTS))
    if extra_gates:
        errors.append("unknown gates: " + ", ".join(extra_gates))
    if extra_scores:
        errors.append("unknown scores: " + ", ".join(extra_scores))

    total = sum(scores.values())
    gates_passed = all(gates.values())

    if not gates_passed:
        band = "reject_or_defer_gate_fail"
    elif total >= 75:
        band = "buy_with_confidence"
    elif total >= 60:
        band = "small_trial_with_batch_checks"
    elif total >= 40:
        band = "documents_required_before_purchase"
    else:
        band = "reject"

    result = {
        "total": total,
        "maximum": sum(WEIGHTS.values()),
        "gates_passed": gates_passed,
        "gates": gates,
        "scores": scores,
        "band": band,
        "errors": errors,
    }
    print(json.dumps(result, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
