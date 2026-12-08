# Scorecard

## Gates

- Legal identity gate: the maker or importer holds a valid licence or approval for this product class in the country of sale, verified on the regulator register with name, address, scope, and Active status matching the label and seller.

- Complete label gate: the pack carries every mandatory field for the country of sale, including maker name and address, licence or approval number, ingredients or composition, allergens or warnings, net quantity, batch, manufacture and expiry dates, storage, and consumer care contact.

- Batch quality gate: a recent accredited lab report or pharmacopoeial quality record matches the batch on sale and covers the identity and purity parameters for the category, or the drug approval and batch quality system covers the exact product and batch.

- Traceability gate: one batch identity runs from production to the unit sold, with recall contact, and no undisclosed mixing of batches or relabelling.

- Drug extra gate: the product is approved for the claimed indication and dose form, sold through an authorised source, and supplied with prescription control where the law requires it.

- Mark each gate pass or fail from evidence available to the consumer before purchase. A fail means do not buy yet. A fail is not proof of adulteration, fakery, or harm.

## Scored criteria

- Safety and regulatory evidence, 25 points. Licence scope, hygiene or good manufacturing practice system, recall history, contaminant and adverse event controls.

- Purity and authenticity, 20 points. Category lab identity values, repeated batch results, independent market sample testing, counterfeit controls.

- Process and quality control, 15 points. Controlled temperatures, times, pH or dose uniformity, cleaning, straining or sterile controls, packaging integrity, cold chain where needed.

- Claim truthfulness, 10 points. Method, origin, breed, organic, A2, potency, and benefit claims each matched to documents or authorised wording. Absolute safety and cure claims lose points.

- Traceability and freshness, 10 points. Batch records, manufacture date, shelf life, storage, transport conditions, production capacity mathematics.

- Benefit and risk honesty, 5 points. For foods, nutrition and portion guidance. For drugs, absolute benefit and harm rates, limits of evidence, and who should not use the product.

- Sensory and usability evidence, 5 points. For foods, aroma, taste, texture, and batch consistency judged blind where possible. For drugs, dose form usability, adherence burden, and pack clarity.

- Value, 5 points. Cost per day or per dose at labelled use against the production cost floor and rival products that pass the same gates.

- Redress, 3 points. Invoice, returns for defective or rancid units, grievance contact, regulator complaint route, seller responsiveness.

- Ethics and sustainability, 2 points. Animal welfare, worker safety, honest sourcing, packaging waste, and religious or vegetarian integrity where relevant.

## Decision bands

- Any gate fail: reject or defer, and list the documents that would allow a rescore.

- Total 75 to 100 with gates passed: buy or use with confidence within label directions and personal clinical advice where relevant.

- Total 60 to 74 with gates passed: small trial only, with label and batch checks on delivery and a stop rule for defects or adverse effects.

- Total 40 to 59: documents required before purchase. Rescore from documents, not from marketing replies.

- Total under 40: reject.

## Score script input

- Save one JSON object with a gates object of true or false values and a scores object using the criterion keys in the script.

- Run the script and present its total and band only after checking that each score sits inside its maximum.

## Output shape

- Verdict first, with product scope, country, user group, gate result, score, and check date.

- Evidence table in prose, criterion by criterion, with source level and date for each material claim.

- Harm section split into proven harm, plausible risk, and unverified claim.

- Value section with cost per day or per dose, delivered total, and the cost floor or rival comparison.

- Change conditions naming the exact licence, report, approval, or test result that would move the verdict.

- Next step options the user can accept in one tap, with seller contact or spending held for approval.

## Seller and manufacturer questions

- Send the licence or approval number and the register entry that covers this exact product and premises.

- Send the latest accredited lab report for the batch on sale, with sample identity, dates, methods, limits, and results.

- Send clear photos of every label panel for the unit that will be dispatched.

- State batch size, manufacture date, shelf life, storage, and transport conditions.

- State raw material source and quantity per unit, and production capacity per day.

- Explain any method, origin, breed, organic, potency, or benefit claim with its supporting document.

- State the return and refund route for a defective, rancid, recalled, or mislabelled unit.
