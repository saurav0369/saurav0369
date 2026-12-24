# Saurav Sharma

**Machine learning and finance**<br>
Independent researcher. BS student, IIT Madras.

I test whether the things finance relies on do what they are supposed to. So far: the reasons lenders give when they turn someone down, the contract clauses meant to protect a loan, and language models hired as credit analysts.

[Website](https://saurav0369.github.io) · [SSRN](https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=14078968) · [ORCID](https://orcid.org/0009-0009-7002-9865) · [Email](mailto:sauravsharma0369@gmail.com)

<a href="https://github.com/saurav0369/jcrew-blockers">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/blockers-dark.svg">
  <img width="100%" alt="Grid of 91 credit agreements against 11 real deals. Every agreement would have stopped J.Crew and Travelport. Far fewer would have stopped the rest: Revlon and Pluralsight 28, Del Monte 14, Xerox 13, Neiman Marcus, Bausch Health and Envision 12, PetSmart 11, Trinseo 4." src="assets/blockers-light.svg">
</picture>
</a>

<sub>Each column is one of 91 credit agreements. Each row is a real deal in which a borrower moved assets out of its lenders' reach. Blue means the contract, read as written, would have stopped it. Lenders added this protection after J.Crew, and mostly it stops J.Crew. From [Do J.Crew Blockers Block?](https://github.com/saurav0369/jcrew-blockers)</sub>

## Accepted papers

**Reason-Code Shopping: Reference-Choice Instability in Credit Adverse-Action Explanations**<br>
*IAFM workshop at ACM ICAIF '26, Milan*

Keep the model, the score and the denial fixed, and the reasons on the denial letter can still change. In simulated credit data, choosing whom applicants are compared with cut how often postcode was given as a reason from 24.7% to 12.0% for a logistic model, and from 23.9% to 13.5% for boosted trees.<br>
[Paper](https://github.com/saurav0369/reason-code-shopping/blob/main/paper/reason-code-shopping.pdf) · [Code](https://github.com/saurav0369/reason-code-shopping)

**When Model Error Moves the Boundary: Stress Testing Private-Credit Decision Systems**<br>
*Private-markets workshop at ACM ICAIF '26, Milan*

A planner can solve its model perfectly and still pick a plan that breaks the loan, if the model leaves out one way for cash to drain.<br>
[Summary](https://saurav0369.github.io/research/private-credit.html)

**Who Pays for Slow Learning? Relative Adaptation Speed in a Solvable Leader–Follower Market**<br>
*MATH4AI workshop at AAAI-27, Montréal, February 2027*

Two agents learn to trade with each other in a market simple enough to solve exactly. When one of them adapts too slowly, someone else covers the cost. The paper works out who, and how much.

## Working papers

**Do J.Crew Blockers Block? A Backtest of 91 Credit Agreements Against Eleven Real Dropdowns**<br>
*SSRN, November 2026*

The median agreement stops two of the eleven deals. 52 of the 91 stop none of the nine that didn't follow the J.Crew pattern. One script recomputes every number in the paper.<br>
[Paper](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7749158) · [Code and data](https://github.com/saurav0369/jcrew-blockers) · [DOI](https://doi.org/10.5281/zenodo.24480033)

**LLM Analysts Versus a Data Model on Real Private-Credit Outcomes**<br>
*Draft, December 2026*

On 400 held-out cases from 2026, gradient boosting ranked the next quarter's deep markdowns at AUC 0.91. Two open LLMs, each working as a single analyst, reached 0.64 to 0.81. Sorting loans by their current mark gets 0.85.<br>
[Code and data](https://github.com/saurav0369/bdc-prediction-ledger) · [Every test, including the failed ones](https://github.com/saurav0369/bdc-prediction-ledger/blob/main/docs/SCOREBOARD.md)

## On the record

My forecasts for private loans in 2026Q4 are already sealed: deep markdowns for 1,082 borrower rows in November, and mark changes for 24,326 holdings in December. Each file was hashed and timestamped in Bitcoin, and the scoring rules are fixed. I'll open and score them once the filings are out in early 2027. If I'm wrong, that will be public too.

```bash
git clone https://github.com/saurav0369/bdc-prediction-ledger
cd bdc-prediction-ledger
python verify.py    # checks each sealed file against its timestamp proof
```

Think one of these results is wrong? Open an issue on the repo or [write to me](mailto:sauravsharma0369@gmail.com).

## Service

Reviewer for the FinFM and MATH4AI workshops at AAAI-27.
