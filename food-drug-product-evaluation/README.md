# Food and Drug Product Evaluation

A consumer evaluation skill for any food, supplement or drug product. It checks licences and approvals, ranks evidence from independent lab tests down to seller claims, applies four must-pass gates, scores the product out of 100, and names the exact document or test that would change the verdict.

Version 1.1, 8 December 2026. Worked example included: a fictional mustard-oil brand scored 58/100 with a failed batch-evidence gate, rising to 76/100 when the seller supplies an accredited batch lab report — showing how documents, not persuasion, move the verdict. The skill is fully generic; real evaluations stay in the consumer's own purchase records.

## How it works

Four gates come before any score: verifiable legal identity, a complete label, batch-matched accredited lab evidence, and traceability. Fail a gate and the advice is do not buy yet. Missing evidence is not proof of faking, but the seller carries the burden of proof.

Then a 100-point scorecard: safety and regulatory evidence 25, purity and authenticity 20, process and hygiene 15, claim truthfulness 10, traceability and freshness 10, nutrition honesty 5, sensory evidence 5, value 5, redress 3, ethics 2.

- 75 to 100 with gates passed: buy with confidence
- 60 to 74: small trial with batch checks
- 40 to 59: only after the missing documents arrive
- Under 40, or any gate failed: reject or defer

## Files

- `SKILL.md` — the skill itself, with frontmatter for Agentman and Claude-style skill libraries
- `skill.yaml` — descriptor for Muse custom skills
- `references/scorecard.md` — gates, criteria and decision bands
- `references/food-parameters.md` — category checks and lab parameters for foods
- `references/drug-evidence.md` — evidence hierarchy for medicines and supplements
- `references/jurisdictions.md` — regulator and reporting routes for India, the UK, the US and the EU
- `references/worked-example.md` — a fictional calibration case ("Brand M" mustard oil, 58/100 gate-fail then 76/100 with documents) showing how gates and bands behave. No real product or business appears in this skill; real evaluations stay in the consumer's own purchase records
- `scripts/score_product.py` — scores a product from a JSON input and returns the total, gate result and band

## Install

Muse: copy this folder to `~/workspace/custom-skills/food_drug_product_evaluation/`, then ask Muse to evaluate a product.

Agentman: import the folder as a zip, or use the published skill `food-drug-product-evaluation`.

Another AI assistant: paste `SKILL.md` and the reference files into a project or custom instructions.

Scoring script: `python3 scripts/score_product.py input.json` where the JSON carries the ten criterion scores and the four gate results.

## Boundaries

This skill evaluates products and claims. It does not diagnose, prescribe, or set, start, stop or change a personal dose. Personal medication decisions belong with a clinician or pharmacist. Urgent symptoms, poisoning, allergic reaction or severe adverse effects need urgent care first, then the local reporting route in `references/jurisdictions.md`.

Licence status, recalls, alerts and prices change, so every evaluation rechecks live registers on the day and dates each price and metric. Review the files before installing: a skill is instructions your assistant will follow.

## Try it

- "Evaluate this honey for buying in India" with a product link
- "Is this medicine's claim genuine?" with the medicine name and country
- "Score this protein powder from its label" with photos of every label panel
