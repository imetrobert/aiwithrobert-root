<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Year view: transfers between accounts
- In `yearCardsHtml`, the account that gives money to another account shows a blue `.yp-xfer.out` line ("➜ Moved into TFSA, part of this withdrawal") per destination, and the receiving account (TFSA or Non-registered) shows a green `.yp-xfer.in` line ("⬅ Transfer in from RRSP / RRIF") per source, including "QPP / OAS / pension" when income is moved. Amounts split a source's transfer across destinations in proportion to what each destination received. Styles are at the start of the `autoAgeCss` style block. Quebec French fragments sit next to "Also receives".
