# Evaluations

Six offline scenarios on de-identified demo data (`demo/`), no Qonto account needed. Each item of `evals.json` is one
scenario: `{id, skills, query, files, expected_behavior}`. `files` maps each Qonto tool to the JSON file that stands
for its response; give the skill that file whenever it calls the tool.

The demo company has one account, a client payment, one 120 EUR supplier invoice dated 10 October paid in four 30 EUR
instalments (two in October, two in November), and a software subscription bought from a German supplier with no VAT
on the invoice. Only the client invoices change between scenarios, which sets the buyer's VAT position.

| id | What it checks |
|---|---|
| instalments-october | the export of the invoice's month books the purchase once; 60 EUR stays owed |
| instalments-november | the next month books the two payments only, and says where the purchase is |
| instalments-two-months | across both exports: one purchase entry, four payments, supplier balance at zero |
| reverse-charge-liable | liable buyer: 445660 and 445200 pair; Qonto's VAT estimate ignored |
| reverse-charge-franchise | franchise en base: VAT owed on 445200, no deduction, the VAT goes to the expense |
| reverse-charge-unknown | position unknown: 445200 owed, 471000 instead of 445660, question asked |

There is no built-in runner: run the skill on each `query` with its `files`, then check every `expected_behavior`.
`demo/` is generated; amounts and running balances tie out (opening 3,650.00, closing 4,630.00).
