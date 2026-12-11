# L002 — Uber: research (stage 2)

Working title: **Where Your $30 Uber Ride Actually Goes**
Status: research, awaiting approval. Visual style for this video: C "soft clay" (default unless changed).

Figure labels: **[FACT]** confirmed in a primary source · **[ESTIMATE]** analyst or researcher estimate · **[CALC]** our own calculation from facts · **[EXAMPLE]** illustrative numbers (must say "example" on screen and in voice-over).

## Main idea (one sentence)
Uber is not a taxi company. It is a pricing engine that sells every ride twice: one price to the rider, another to the driver, and since upfront pricing the gap between them is set by an algorithm trip by trip. That gap, multiplied by billions of trips, is how a company that lost over $30 billion turned into one that earns billions, while the driver carries the car, the fuel and the risk.

## Key facts — Uber company (primary: Form 10-K)

| Figure | Value | Type | Source |
|---|---|---|---|
| Gross Bookings 2025 (all segments) | $193.5B (2024: $162.8B) | FACT | 10-K FY2025, Item 7 highlights |
| Revenue 2025 | $52.0B (Mobility $29.7B, Delivery $17.2B, Freight $5.1B) | FACT | 10-K FY2025 |
| Mobility Gross Bookings 2025 | $97.5B (sum of quarters 21.2 + 23.8 + 25.1 + 27.4) | CALC from FACT | 10-K FY2025 quarterly table |
| Mobility revenue ÷ Mobility bookings | ≈ 30% (2024 ≈ 30%) | CALC | ↑ Not the same as "take rate": includes items that are passed through, varies by country rules |
| Trips 2025 (rides + deliveries) | 13.6B (2024: 11.3B) | FACT | 10-K FY2025 |
| Monthly active platform consumers | 202M (2024: 171M) | FACT | 10-K FY2025 |
| Income from operations | $5.6B in 2025 (2024: $2.8B) | FACT | 10-K FY2025 |
| Mobility segment adjusted EBITDA | $7.9B (2024: $6.5B) | FACT (non-GAAP) | 10-K FY2025 |
| Net income attributable to Uber | 2022: −$9.1B · 2023: +$1.9B · 2024: $9.9B · 2025: $10.1B | FACT | 10-K FY2023, FY2025 |
| …of which one-off tax accounting | 2024: $6.4B valuation-allowance release · 2025: $5.0B (Netherlands) | FACT | 10-K FY2025 |
| Accumulated deficit (all losses minus profits since founding) | end-2022: −$32.8B · 2023: −$30.6B · 2024: −$20.7B · 2025: −$10.6B | FACT | 10-K FY2023 / FY2025 balance sheets |
| Insurance expense growth 2025 | +$851M, "higher insurance rate per mile and miles driven" | FACT | 10-K FY2025 MD&A |
| Risk statement | "We have incurred significant losses since inception" (FY2023 10-K) | FACT | 10-K FY2023 |

**Hidden mechanic #1 (strong for the video):** of the ~$22B the deficit shrank in 2024–2025, $11.4B came from two tax-accounting releases, not from rides. Operating income (the business itself) was $2.8B + $5.6B. [CALC from FACT]

## The take-rate fight — how much of the fare does Uber keep?
Uber does not report a per-trip take rate in its 10-K. Three sources disagree, mostly because they define it differently:

| Who | Claim | Type | Caveats |
|---|---|---|---|
| Uber (blog, Jan 2026, as reported by press) | Kept ~21% of each fare on average in Q3 2025, after insurance and third-party costs | Company claim, **secondary** (blog page not readable from here) | Net of pass-through costs |
| Oxford University study (FAccT 2025, arXiv 2506.15278) | 258 UK drivers, 1.5M trips 2016–2024. Median take per driver rose from 25% to 29% after dynamic pricing (2023); some trips above 50%. Hourly pay (tribunal working-time definition, inflation-adjusted) £22.20 → £19.06 the year after | ESTIMATE (peer-reviewed research, primary paper) | UK only; drivers volunteered data; excludes car costs |
| Len Sherman, Columbia Business School | One driver: ~32% (2022, start of upfront pricing) → ~42% (end 2024). Later study (June 2026): 3 drivers, ~50,000 rides, Florida/Texas: above 50% in some cities | ESTIMATE, **secondary** (original pages not readable from here) | Very small sample; Uber calls the method flawed |

How to present it honestly: "Uber says about one-fifth. Independent researchers, using real driver records, found a quarter to a third in the UK, and one US analysis found half. They measure different things, and that is the point: the driver can't see the split."

## Driver economics — example (to be labelled EXAMPLE on screen)
- IRS standard mileage rate (cost of running a car for business, incl. depreciation, insurance, fuel): **70¢/mile in 2025; 72.5¢ Jan–Jun 2026; 76¢ Jul–Dec 2026** [FACT, irs.gov].
- Example ride: rider pays **$30**, trip 10 miles + 4 miles driving to the pickup. [EXAMPLE]
  - If Uber keeps 21% → driver gets $23.70; if 42% → $17.40. [CALC on EXAMPLE]
  - Car cost: 14 miles × $0.76 = $10.64. [CALC]
  - Driver keeps **$13.06** or **$6.76** before tax, for roughly half an hour including the wait. [CALC on EXAMPLE]
- Message: the driver is the one paying for the car — Uber owns no cars, so Uber's costs stay light while the asset, fuel, depreciation and idle time sit with the driver.

## The 7 viewer questions
1. **Problem solved:** getting a ride fast without owning/hailing a taxi; for drivers, flexible work with no boss.
2. **Customer acquisition:** network effect — more riders → more drivers → shorter waits → more riders. Historically paid for with huge rider discounts and driver bonuses (losses).
3. **What people pay for:** the ride (rider) and access to riders (driver pays a service fee, i.e. the take).
4. **Main revenue:** the gap between rider price and driver pay, on billions of trips; Mobility is ~57% of revenue ($29.7B of $52.0B) and the biggest segment profit. [CALC from FACT]
5. **Costs & risks:** insurance (+$851M in 2025), incentives, regulation (drivers reclassified as employees in some countries — 10-K cites Mexico, New Zealand), lawsuits, and robotaxis (Uber both partners with and invests in autonomous companies; the 10-K shows an $802M unrealised loss on its Aurora stake in 2025).
6. **Why it works now:** scale + upfront/dynamic pricing let Uber set each side's price separately; no fleet on the balance sheet.
7. **Can it be copied in another niche:** the model "own the app, not the asset; price both sides" — food delivery, freelancers, cleaning, tutoring. The hard part is the network: a copy with 1,000 users has no network effect.

## Possible structure (for stage 3)
Hook ($30 vs what the driver sees) → Setup (Uber lost $32.8B) → Business model (two-sided marketplace, price twice) → Money flow ($30 ride split, with the 21% vs 42% range) → Real-world example (driver's car-cost math, IRS rate) → Hidden mechanics (upfront pricing; tax releases inflating "profit"; network effect) → Conclusion (who really wins; robotaxi threat; copy-in-another-niche).

## Still to verify before the script
- Uber's January 2026 blog (21%) — find a readable copy or the Uber newsroom original.
- Sherman's original articles (dates, exact wording).
- Upfront pricing US launch date (2022) from an Uber primary source.
- Loss history 2019–2021 by year (10-K FY2021) if we show a loss chart.

## Sources
- Uber Form 10-K FY2025: https://www.sec.gov/Archives/edgar/data/1543151/000154315126000015/uber-20251231.htm
- Uber Form 10-K FY2023: https://www.sec.gov/Archives/edgar/data/1543151/000154315124000012/uber-20231231.htm
- IRS standard mileage rates: https://www.irs.gov/tax-professionals/standard-mileage-rates
- Binns et al., "Not Even Nice Work If You Can Get It", FAccT 2025: https://arxiv.org/abs/2506.15278 · Oxford news: https://www.ox.ac.uk/news/2025-06-23-new-oxford-research-reveals-uber-s-algorithmic-pricing-leaves-drivers-and-passengers
- Len Sherman (secondary coverage): https://len-sherman.medium.com/ubers-long-and-winding-road-to-50-take-rates-1aaf4a574ae0 · https://business.columbia.edu/faculty/press/ubers-upfront-pricing-system · https://www.businessinsider.nl/uber-made-a-big-change-to-how-it-prices-trips-it-might-be-the-real-secret-to-the-companys-turnaround/
- Uber 21% claim (secondary): https://consumerwatchdog.org/in-the-news/insurance-business-ubers-insurance-story-has-a-5-8-billion-problem/
- NELP take-rate report (advocacy, context only): https://www.nelp.org/insights-research/unpacking-uber-and-lyfts-predatory-take-rates/
