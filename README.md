# Saurav Sharma

**World models, decision-making and finance**<br>
Independent researcher. BS student, IIT Madras.

I look for systems that pass the usual test and still lead to a wrong decision, and I try to work out why. Right now I'm working on world models that have to act before they know all the rules.

[Website](https://saurav0369.github.io) · [SSRN](https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=14078968) · [ORCID](https://orcid.org/0009-0009-7002-9865) · [Email](mailto:sauravsharma0369@gmail.com)

## Accepted papers

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/venues-narrow.svg">
  <img width="100%" alt="Three accepted papers: the IAFM workshop and the private-markets workshop at ICAIF '26 in Milan, November 2026, and the MATH4AI workshop at AAAI-27 in Montréal, February 2027." src="assets/venues.svg">
</picture>
</p>

**Reason-Code Shopping** · *IAFM, ICAIF '26* · [Paper](https://github.com/saurav0369/reason-code-shopping/blob/main/paper/reason-code-shopping.pdf) · [Code](https://github.com/saurav0369/reason-code-shopping)<br>
Same model, same score, same denial, but the reasons on the letter change depending on who the applicant is compared with.

**When Model Error Moves the Boundary** · *Private markets, ICAIF '26* · [Summary](https://saurav0369.github.io/research/private-credit.html)<br>
A planner can solve its model perfectly and still pick a plan that breaks the loan, if the model leaves out one way for cash to drain.

**Who Pays for Slow Learning?** · *MATH4AI, AAAI-27*<br>
Two agents learn to trade in a market simple enough to solve exactly. When one adapts too slowly, someone else covers the cost.

## Working papers

**LLM Analysts Versus a Data Model on Real Private-Credit Outcomes** · [Code and data](https://github.com/saurav0369/bdc-prediction-ledger)<br>
On 400 held-out cases from 2026, gradient boosting ranked upcoming markdowns at AUC 0.91. LLMs working as single analysts reached 0.64 to 0.81. Sorting loans by their current mark gets 0.85.

**Do J.Crew Blockers Block?** · [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7749158) · [Code and data](https://github.com/saurav0369/jcrew-blockers)<br>
A backtest of 91 credit agreements against 11 real deals.

## Forecasts on record

Sealed before the quarter closed, with the scoring rules fixed. I'll open and score them in public once the 2026Q4 filings are out.

| Sealed | Forecast | Size |
|:--|:--|--:|
| 27 Nov 2026 | Deep markdowns in private loans | 1,082 rows |
| 11 Dec 2026 | Change in each holding's mark | 24,326 holdings |

Run `python verify.py` in the [ledger](https://github.com/saurav0369/bdc-prediction-ledger) to check both files against their Bitcoin timestamps. Every test I set a pass mark for in advance is on the [scoreboard](https://github.com/saurav0369/bdc-prediction-ledger/blob/main/docs/SCOREBOARD.md), including the ones that failed.

## Service

Reviewer for the FinFM and MATH4AI workshops at AAAI-27.
