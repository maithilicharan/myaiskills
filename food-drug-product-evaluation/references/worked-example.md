# Worked Example (Fictional): Brand M Cold-Pressed Mustard Oil

This example is entirely fictional. Brand M, the seller, the licence, the lab report, and every number below are invented to show how the gates, scores, and bands behave. Any resemblance to a real product or business is coincidental. Real evaluations belong in the consumer's own purchase records, never inside this generic skill.

Product scope (fictional): 500 ml bottle of cold-pressed mustard oil sold online in India, checked for a household buying decision on (fictional) 1 March 2026.

## Stage 1: first pass, batch evidence missing

### Gates

- Legal identity: PASS. The label carries a 14-digit FSSAI licence number, and the (fictional) FoSCoS entry matches the seller name, premises, and active status.

- Complete label: PASS. Ingredients, allergen note, net quantity, batch, manufacture and expiry dates, storage, and consumer-care contact all present on label photos.

- Batch quality evidence: FAIL. No accredited lab report is published for the batch on sale. The seller page claims "lab tested" without a report, sample identity, or date.

- Traceability: PASS. One batch identity from pressing date to dispatched bottle, with a recall contact.

### Scores

- Safety and regulatory evidence, 15 of 25. Licence verified and hygiene claims stated; no contaminant testing evidence for this batch.

- Purity and authenticity, 8 of 20. Identity values for mustard oil (allyl isothiocyanate content, saponification value, argemone oil absence) are claimed but untested in any document provided.

- Process and quality control, 9 of 15. Cold-press temperatures and filtration described; no batch records shown.

- Claim truthfulness, 6 of 10. "Cold-pressed" and origin claims are plausible and internally consistent; "lab tested" is unsupported as published.

- Traceability and freshness, 6 of 10. Batch and dates clear; seed source region stated without supplier evidence.

- Benefit and risk honesty, 3 of 5. Nutrition panel complete; erucic acid content not stated.

- Sensory and usability evidence, 3 of 5. Pungency described consistently across dated buyer reports; no blind comparison.

- Value, 4 of 5. Price per litre sits above the seed-cost floor for genuine cold-pressed oil and in line with two rival brands that publish lab reports.

- Redress, 2 of 3. Invoice and defect returns offered; grievance response times unstated.

- Ethics and sustainability, 2 of 2. Seed sourcing and worker safety statements specific and checkable.

Total: 58 of 100. Band: reject or defer, gate fail. The score sits in the documents-required range, but the failed batch gate decides first: do not buy yet, and ask the seller for the batch lab report.

## Stage 2: after the seller supplies documents

The seller sends a recent (fictional) NABL-accredited lab report matching the batch on sale: identity values inside the standard's limits, argemone oil absent, moisture and free fatty acids within limits, sample identity and dates clear. The batch gate turns to pass. Scores move only where the new evidence lands: safety and regulatory 20, purity and authenticity 16, process and quality control 11, claim truthfulness 7, traceability and freshness 8. Benefit and risk honesty, sensory, value, redress, and ethics are unchanged because the report says nothing about them.

Total: 76 of 100, gates passed. Band: buy with confidence within label directions, checking the batch number on delivery matches the report.

## What this example teaches

- Gates before scores: 58 points with a failed gate meant defer; the same product at 76 with documents meant buy. The document, not persuasion, moved the verdict.

- Rescore from documents, not replies: only criteria the lab report actually evidences gained points.

- Every deduction names its remedy, so the seller questions write themselves.

## Score script input, stage 2

```json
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
    "process_quality": 11,
    "claim_truthfulness": 7,
    "traceability_freshness": 8,
    "benefit_risk_honesty": 3,
    "sensory_usability": 3,
    "value": 4,
    "redress": 2,
    "ethics_sustainability": 2
  }
}
```
