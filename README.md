# Saurav Sharma

**World models, decision-making and finance**<br>
Independent researcher. BS student, IIT Madras.

I look for systems that pass the usual test and still lead to a wrong decision, and I try to work out why. Most of my test cases come from credit and markets, where what happened next is on record. Right now I'm working on world models that have to act before they know all the rules.

Where I can, I write down what would count as failure before I run a test. [The ones that failed](https://github.com/saurav0369/bdc-prediction-ledger/blob/main/docs/SCOREBOARD.md) stay public.

[Website](https://saurav0369.github.io) · [SSRN](https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=14078968) · [ORCID](https://orcid.org/0009-0009-7002-9865) · [Email](mailto:sauravsharma0369@gmail.com)

## Accepted papers

**Reason-Code Shopping**<br>
*IAFM workshop at ACM ICAIF '26, Milan* · [Paper](https://github.com/saurav0369/reason-code-shopping/blob/main/paper/reason-code-shopping.pdf) · [Code](https://github.com/saurav0369/reason-code-shopping)

A lender can keep the same model, the same score and the same denial, and still change the reasons it gives, just by changing who the applicant is compared with. In simulated credit data, picking that group on purpose cut how often postcode was cited by about half.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reasons-dark.svg">
  <img width="100%" alt="One denied applicant explained against three comparison groups. Against all applicants the two reasons are utilization and postcode risk. Against approved applicants they are income and postcode risk. Against applicants with few delinquencies they are utilization and delinquencies, and postcode drops out." src="assets/reasons-light.svg">
</picture>

<sub>One simulated applicant, one score, one denial. Blue marks the two reasons the letter would give.</sub>

**When Model Error Moves the Boundary**<br>
*Private-markets workshop at ACM ICAIF '26, Milan* · [Summary](https://saurav0369.github.io/research/private-credit.html)

A planner can solve its model perfectly and still pick a plan that breaks the loan, if the model leaves out one way for cash to drain.

**Who Pays for Slow Learning?**<br>
*MATH4AI workshop at AAAI-27, Montréal*

Two agents learn to trade with each other in a market simple enough to solve exactly. When one adapts too slowly, someone else covers the cost. The paper works out who, and how much.

## Working papers

**LLM Analysts Versus a Data Model on Real Private-Credit Outcomes**<br>
*Draft, December 2026* · [Code and data](https://github.com/saurav0369/bdc-prediction-ledger)

On 400 held-out cases from 2026, gradient boosting ranked upcoming markdowns at AUC 0.91. LLMs working as single analysts reached 0.64 to 0.81. Sorting loans by their current mark gets 0.85.

**Do J.Crew Blockers Block?**<br>
*SSRN, November 2026* · [Paper](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7749158) · [Code and data](https://github.com/saurav0369/jcrew-blockers)

A backtest of 91 credit agreements against 11 real deals.

## Forecasts on record

Sealed before the quarter closed, with the scoring rules fixed. I'll open and score them in public once the 2026Q4 filings are out.

| Sealed | Forecast | Size |
|:--|:--|--:|
| 27 Nov 2026 | Deep markdowns in private loans | 1,082 rows |
| 11 Dec 2026 | Change in each holding's mark | 24,326 holdings |

Run `python verify.py` in the [ledger](https://github.com/saurav0369/bdc-prediction-ledger) to check both files against their Bitcoin timestamps.

## Service

Reviewer for the FinFM and MATH4AI workshops at AAAI-27.
