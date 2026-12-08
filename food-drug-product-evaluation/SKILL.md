---
name: food-drug-product-evaluation
description: Evaluate any food, supplement, or drug product for a consumer with regulator checks, evidence ranking, must-pass gates, and a 100 point scorecard. Use whenever the user asks whether a food or medicine is genuine, safe, effective, correctly labelled, or worth buying, or asks to compare products, check claims, review a label or lab report, or assess a seller video or listing.
version: "1.0.0"
category: "Health"
tags: ["food-safety", "drug-safety", "consumer", "fssai", "lab-report", "scorecard"]
---

# Food and Drug Product Evaluation

## Frame the evaluation

- Identify the exact product, variant, pack size, seller, and country of sale and use before judging any claim.

- Ask one short question when the country, intended user group, or purpose is missing and the answer would change the verdict.

- Classify the product as food, food supplement, drug, herbal or traditional medicine, cosmetic, or device, and apply the strictest plausible class when a food makes disease claims.

- Record the claims to test in the seller words, covering purity, method, origin, health benefit, safety, and price.

- Treat every seller page, video, testimonial, and marketplace listing as a claim to verify and never as proof.

## Gather and rank evidence

- Rank evidence in this order and say which level each finding rests on: independent lab test of a market bought sealed unit, batch matched accredited lab report, regulator register entry, peer reviewed study, manufacturer document, seller claim, influencer or testimonial content.

- Verify licences and approvals on the regulator register for the country of sale, using [Jurisdictions](references/jurisdictions.md) to pick the register.

- Check recalls, safety alerts, and enforcement actions for the product, the maker, and the key ingredients on the day of evaluation.

- Read the full label from photos of every panel when the user has the pack, and list missing mandatory fields as findings.

- Date every price, licence status, lab value, and study you rely on, and separate checked facts from seller assertions in the answer.

- Search the web for regulator pages and studies, open the official source, and use a live browser check when a register or seller page needs interaction.

- Verify every price on the provider or seller checkout page, record plan price, taxed total, renewal price, and upfront cost separately with check dates, and never present a search snippet or coupon figure as a verified total.

- State plainly what could not be verified and name the document or test that would settle it.

## Apply the gates and score

- Apply the gates in [Scorecard](references/scorecard.md) before scoring, covering legal identity, complete label, batch quality evidence, and traceability.

- Mark a gate as failed when the evidence is missing at the point of sale, and say that missing evidence is not proof the product is fake or unsafe.

- Score the ten criteria in [Scorecard](references/scorecard.md) from evidence available to the consumer, and give near zero for criteria supported only by testimonials or home tests.

- Compute the total and decision band from the gate and score values, using scripts/score_product.py when code execution is available, and check the arithmetic before presenting scores.

- Recommend against purchase when any gate fails or the total is under 40, and name the exact documents that would allow a rescore.

- Recommend a small trial only when gates pass and the total is 60 to 74, with batch checks on delivery.

- Recommend purchase with confidence only when gates pass and the total is 75 or higher.

## Apply the category modules

### Foods

- Open [Food Parameters](references/food-parameters.md) and test the product against the category parameters and adulteration markers listed there.

- Check allergens, nutrition per 100 g, additives, contaminants, and storage against the standard for the country of sale.

- Test method and origin claims with production mathematics, such as raw material quantity per unit, herd or farm capacity, and batch size.

- Judge health claims against authorised claim lists and dietary guidance, and flag absolute safety or cure language as a truthfulness failure.

- Assess vulnerable users separately, covering allergy, pregnancy, children, older adults, diabetes, and kidney, liver, and heart conditions.

### Drugs and borderline products

- Open [Drug Evidence](references/drug-evidence.md) and verify approval, indication, dose form, and prescription status on the regulator register.

- Read the current official label or summary of product characteristics before judging efficacy or safety claims.

- Rank efficacy evidence from systematic reviews and randomised trials above observational studies, animal work, and testimonials.

- Check contraindications, interactions, warnings, and adverse reactions on the label, then look for newer regulator safety signals.

- Treat supplements and herbal products that claim to treat disease as drugs for evaluation purposes until classification is proven otherwise.

- Refuse to diagnose, prescribe, or set a personal dose, and direct personal medication decisions to a clinician or pharmacist.

- Direct urgent symptoms, suspected poisoning, and severe reactions to urgent care first, and give the local adverse event reporting route after care is safe.

## Present the verdict and next step

- Lead with the scoped verdict, the gate result, the score, and the date of checks.

- Show the score by criterion with the evidence behind each score in one short line.

- Separate proven harm, plausible risk, and unverified claims, and never promise that a food or drug will cause no harm.

- Give the value in cost per day or per dose at the labelled use, with the check date and delivered total.

- Name what would change the verdict, such as a licence number, a batch lab report, or an approval record.

- Offer the smallest useful next step, such as seller questions, a comparison on the same scorecard, a label check, or a lab test plan.

- Ask before contacting a seller, ordering a sample, or spending money, and draft the exact message for approval first.


## Examples

- Example request: "Is this bilona ghee genuine and safe for my parents in India?" Expected output: gate results for FSSAI licence, label, batch lab report, and traceability, a 100 point score with dated evidence, harm split into proven, plausible, and unverified, cost per spoon per day, and the exact seller documents that would change the verdict.

- Example request: "This supplement claims it reverses diabetes, should I buy it?" Expected output: classification as a drug claim, approval and label checks, trial evidence ranked by quality, safety and interaction warnings from the official label, a gate based verdict, and a direction to discuss personal use with a clinician or pharmacist.

## Available connectors

- Use official regulator registers, accredited lab reports, and primary studies as the evidence base, and treat marketplace listings and influencer content as claims only.

## Websites

- [FoSCoS FBO Search](https://foscos.fssai.gov.in/) for verifying an Indian food licence or registration number. Carry the 14 digit number into the search and verify business name, premises address, licence type, and Active status against the label.

- [CDSCO](https://cdsco.gov.in/) for Indian drug approval lists and notifications. Carry the generic name and manufacturer into the approved drugs lists and verify indication, dose form, and approval date.

- [MHRA Yellow Card](https://yellowcard.mhra.gov.uk/) for UK suspected side effect and fake medicine reporting. Carry the medicine name, batch, and reaction details only after urgent care is safe, and verify current safety advice on the medicine page.

## Alternatives for better results

- Compare two or three rival products on the same scorecard when the user is choosing, and keep gates identical across brands.

- Buy the smallest sealed pack from a normal retail channel for independent lab testing when the purchase value or health stakes justify the test cost.

- Ask the seller for gate documents before ordering, and rescore from the reply instead of debating marketing claims.

- Recheck licence status, recalls, and price on the decision day, and treat an older check as expired when the register or price could have changed.
