<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change a price (Proposal builder and quotes)
`FX_PRICE` (assessSmall 900, assessLarge 1800, workflow 2000, partialAdd 500, training 1500, trainingIncluded 10, trainingExtra 100, bundleOff 0.1).
Must equal the Business website Pricing section (+ `llms.txt`, `ba-math-text`) and `BUSINESS_SERVICES` in the invoicing app. The weekly Maintain run fails if
a number is missing from the website's pricing text.
No code reading needed: each price is written once in that line as `name: number,`, so one block does it. Example,
Workflow Setup $2,000 to $2,500 (keep the comma; write the number with no `$` and no thousands comma):
```
@@@ FILE: index.html
@@@ FIND
workflow: 2000,
@@@ REPLACE
workflow: 2500,
@@@ END
```
Names: assessSmall (Assessment up to 5 people), assessLarge (6-20 people), workflow (Workflow Setup), partialAdd (+ per
condition), training (Team Training), trainingExtra (+ per extra person). The Starter Bundle is computed (bundleOff = 10% off).
