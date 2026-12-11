# Long #002 — Where Your $30 Uber Ride Actually Goes

- Channel: Side Hustle Autopsy · 16:9 · faceless voiceover (piper Ryan, length_scale 1.15) · Coroner mascot · style C "soft clay" (see `style/2026-12-style-test/`)
- Target runtime: 8:15–8:45 (voice ≈ 7:50 + gaps + 15 s end screen). Calibrated on L001: ≈ 2.98 spoken words per second at 1.15.
- Research and sources: `scripts/L002-uber-research.md`
- Figure labels used below: [FACT] primary source · [ESTIMATE] researcher estimate · [CALC] our maths · [EXAMPLE] illustrative, said out loud and shown as EXAMPLE NUMBERS
- Production note: write numbers out in words in `lines.txt` for piper ("thirty dollars", "thirty-two point eight billion").

## Hooks (hookscore.py)

| # | Hook | Score | Formula |
|---|---|---|---|
| A | You pay $30 for an Uber ride. Your driver never gets $30. Uber piled up $32 billion in losses before that gap started paying off. | 67 WORKABLE | The Impossible Claim |
| B ✅ | You pay $30 for an Uber. Your driver never sees $30, but nobody shows you where the rest goes. | 72 STRONG | The Impossible Claim |
| C | Your Uber costs $30. Your driver never sees $30. How the gap works is why Uber stopped losing billions. | 73 STRONG | The Impossible Claim |

Winner B: shortest, speaks to the rider, and the gap is a true open question (riders never see the split). The $32B loss line from A moves into the turn. A variant of A ("…before it learned how to keep the gap") scored 78 but claimed more cause than the sources show, so it was dropped.

## Script

### 0:00 — HOOK
> You pay $30 for an Uber. Your driver never sees $30, but nobody shows you where the rest goes.

[ON SCREEN: Clay city at dusk. A phone shows "$30.00 · CONFIRM". Camera follows the coin out of the phone: it splits in two mid-air, one part to the driver's car, one part flies up into a glowing Uber-agnostic "app" tower. Counter in the corner ticks down to −$32.8B in red. Title slams: WHERE YOUR $30 GOES.]
[Facts: $30 = EXAMPLE (badge). $32B ≈ accumulated deficit end-2022 $32.8B = FACT, 10-K FY2023.]

### 0:10 — THE TURN
> And that gap matters more than it looks. Uber piled up thirty-two billion dollars in losses before the business started paying off. So let's cut one ride open. One trip, thirty dollars, an example, not a real receipt. We'll follow every dollar: what you pay, what Uber keeps, what the driver gets, and what the car quietly eats. By the end, you'll know why Uber finally makes money, and why the driver might not.

[ON SCREEN: Morgue table in clay. A small clay car with X eyes, toe tag "TRIP #1 · $30 · EXAMPLE". Three cards: THE PATIENT · THE CUT · THE VERDICT. Coroner pulls on gloves.]

### 0:28 — THE PATIENT
> First, what Uber actually is. Uber owns almost none of the cars you ride in, and the drivers are not its employees in most markets. It's an app that matches two people: someone who needs a ride, and someone with a car and spare hours. In 2025, about two hundred and two million people used Uber every month, and the platform handled thirteen and a half billion trips, rides and deliveries together. It's one of the biggest transport businesses on Earth, and its core asset is software.

[ON SCREEN: Clay city map. Tiny riders light up on the left, tiny cars on the right; an app icon in the middle draws a line between each pair. Counters: 202M MONTHLY USERS · 13.6B TRIPS (2025) with a small "10-K" source tag.]
[Facts: 202M MAPCs Q4 2025, 13,567M trips 2025 = FACT, 10-K FY2025.]

### 0:58 — THE LOSSES
> For most of its life, this business lost money. A lot of it. Uber paid riders to try it with discounts, and paid drivers to stay with bonuses, because whoever has the most riders and drivers in a city wins the city. By the end of 2022, Uber's own balance sheet showed thirty-two point eight billion dollars of accumulated losses. Its annual report said it plainly: we have incurred significant losses since inception. Then the line turned. A profit of one point nine billion in 2023. Ten point one billion in 2025. So what changed?

[ON SCREEN: A clay bank vault draining: red coins pour out labelled RIDER DISCOUNTS and DRIVER BONUSES. A red bar sinks to −$32.8B (END OF 2022). The 10-K sentence appears as a typed quote card. Then the bar climbs: +$1.9B (2023) … +$10.1B (2025). Coroner squints: "?"]
[Facts: −$32.8B accumulated deficit end-2022; quote "We have incurred significant losses since inception" (10-K FY2023); net income $1,887M 2023, $10,053M 2025 = FACT.]

### 1:32 — TWO PRICES
> The answer starts with one sentence, buried in the revenue section of Uber's annual report. Depending on the market, Uber's fee is either a fixed percentage of the fare, or, quote, the difference between the amount paid by an end-user and the amount earned by drivers. Read that again. In those markets, you're quoted a fixed price up front. The driver is paid on time and distance. Uber keeps whatever is left in between. That's not a commission. That's two prices for one ride.

[ON SCREEN: Clay document "FORM 10-K" opens; the sentence highlights line by line in green. Split screen: rider phone shows "$30.00", driver phone shows a different offer. Between them a gap opens like a drawer; Uber's coin drops into it.]
[Fact: quote from 10-K FY2025, revenue recognition note.]

### 2:05 — THE OLD SPLIT
> It didn't always work like this. When Uber launched in the UK, it took a fixed twenty percent of each fare, later twenty-five. Simple. Everyone could do the math. Then, from 2022 in the US and 2023 in the UK, the fixed split was replaced by upfront and dynamic pricing. Now the algorithm sets what you pay and what the driver gets, trip by trip. Researchers at Oxford put it in one line: Uber's cut is no longer stable, it varies trip by trip.

[ON SCREEN: A clay pie chart, 80/20, then 75/25, steady. Then the pie wobbles: each new trip spawns a pie with a different slice size, scrolling past like a conveyor. Small date tags: UK · 2023, US · 2022.]
[Facts: UK 20% → 25% and "varies trip-by-trip" = Oxford paper (FAccT 2025). UK dynamic pricing 2023 = paper. US upfront fares 2022 = Uber's own driver blog "2022 upfront fares" (uber.com/blog/2022-upfront-fares; piloted in select US cities in 2021).]

### 2:40 — THE CUT
> So how much of our thirty dollars does Uber keep? Here's the uncomfortable part: nobody outside Uber knows exactly, and the people who've tried disagree. Uber says that in the third quarter of 2025 it kept about twenty-one percent of each fare on average, after insurance and other third-party costs. The Oxford team studied one and a half million trips from two hundred and fifty-eight UK drivers. They found Uber's typical cut per driver rose from twenty-five to twenty-nine percent, and on some trips it took more than half. In the US, a Columbia Business School lecturer analysed the records of a single driver and estimated forty-two percent by the end of 2024. A later look at three drivers found over fifty percent in some cities. Uber says those samples are far too small, and that's a fair point. But notice why the numbers can be so far apart. The driver sees an offer. The rider sees a price. Neither sees the split.

[ON SCREEN: The $30 clay coin sits on a scale. Three cards drop in, each with its source logo-free tag: UBER · ~21% (Q3 2025, after insurance) / OXFORD · 25% → 29% median, UK, 1.5M trips / COLUMBIA LECTURER · ~42% (1 driver) → 50%+ (3 drivers). Each card slices the coin differently. A red bracket marks "DIFFERENT DEFINITIONS · SMALL SAMPLES".]
[Facts: 21% = Uber claim via press (secondary). Oxford 25→29%, >50% some trips = ESTIMATE, primary paper. Sherman 42% / 50%+ = ESTIMATE, secondary coverage. Wording "lecturer" safe for "executive in residence and adjunct professor".]

### 3:42 — THE DRIVER'S MATH
> Let's run our example both ways. If Uber keeps twenty-one percent, the driver gets twenty-three dollars seventy. If it keeps forty-two percent, seventeen dollars forty. But that's not what the driver takes home, because the driver brings the car. Our example trip is ten miles, plus four miles driving to pick you up. The IRS, America's tax agency, puts the cost of running a car for business at seventy-six cents a mile in the second half of 2026: fuel, wear, insurance, and the car slowly losing value. Fourteen miles is ten dollars sixty-four. So the driver keeps about thirteen dollars, or about six seventy-six, before tax, for roughly half an hour of work including the wait. Same ride. Same thirty dollars. Two very different jobs.

[ON SCREEN: Clay driver at the wheel. Two lanes on the road, A (21%) and B (42%). In each lane, coins stack on the passenger seat: $23.70 / $17.40. Then a clay fuel pump, a tyre and a dripping "value" meter eat coins: −$10.64 each. Final stacks glow: $13.06 and $6.76 (amber for the low one). Badge: EXAMPLE NUMBERS · IRS RATE 76¢/MILE (JUL–DEC 2026).]
[Calc: 30 × 0.79 = 23.70; 30 × 0.58 = 17.40; 14 × 0.76 = 10.64; 23.70 − 10.64 = 13.06; 17.40 − 10.64 = 6.76. IRS rate = FACT irs.gov.]

### 4:32 — THE HOURLY VIEW
> Zoom out from one trip to a whole shift, and the Oxford data shows the same direction. Counting all the time a driver is working, average pay in the year after dynamic pricing fell from twenty-two pounds twenty an hour to nineteen pounds and six pence, adjusted for inflation, and that's before the car's costs. Uber says it now shows drivers a weekly breakdown of where fares went, which is a step. But a weekly average can't tell a driver whether this trip, right now, is worth taking.

[ON SCREEN: A clay clock with a coin pile in each hour; piles shrink from £22.20 to £19.06. Small tag: UK · OXFORD 2025 · INFLATION-ADJUSTED · BEFORE CAR COSTS. Then a phone shows a weekly report card; a single-trip offer pops over it with a "?" — the driver hesitates.]
[Facts: £22.20 → £19.06 = ESTIMATE, Oxford paper (tribunal working-time definition). Weekly breakdown = Uber claim via press (secondary).]

### 5:05 — HIDDEN MECHANIC #1: THE NETWORK
> So why does this machine work at all? Because of a loop. More riders mean shorter waits for drivers between trips. Shorter waits attract more drivers. More drivers mean shorter waits for riders, which brings even more riders. And when demand spikes, after a concert or in the rain, the price rises to pull more cars onto the road, so the wait stays short. Once a city reaches that point, it's very hard for a newcomer to break in, because the newcomer's app is slow and empty. That's what the billions in losses were buying: not cars, not offices, but the loop.

[ON SCREEN: A clay roundabout. Riders and cars circle it; each lap the roundabout grows and spins faster. A tiny rival app on the side has one car and one rider staring at each other.]

### 5:35 — HIDDEN MECHANIC #2: THE HEADLINE PROFIT
> And here's the detail most headlines skip. Uber's ten point one billion dollar profit for 2025 includes a five billion dollar tax accounting benefit. The year before, a similar item added six point four billion. These are real under the accounting rules, but they don't come from rides. Look at operating income instead, the money the business itself makes: two point eight billion in 2024, five point six billion in 2025. Still big. Still growing fast. And rides are the engine: they brought in nearly thirty billion of Uber's fifty-two billion in revenue.

[ON SCREEN: The $10.1B clay trophy. The Coroner taps it with a scalpel: it splits into a $5.0B "TAX ACCOUNTING" half (grey) and the rest. Next: two clean bars, OPERATING INCOME $2.8B (2024) → $5.6B (2025). Then a revenue pie: RIDES $29.7B of $52.0B.]
[Facts: $5.0B, $6.4B valuation-allowance releases; operating income $2,799M / $5,565M; Mobility revenue $29,670M of $52,017M = FACT, 10-K FY2025.]

### 6:15 — THE RISKS
> The risks are written into the same report. Insurance: Uber's insurance bill rose by eight hundred and fifty-one million dollars in 2025 alone. Regulation: Mexico's Congress passed a bill in 2024 to treat many drivers as employees, and in 2025 New Zealand's Supreme Court ruled that four drivers were employees while logged in. Rulings like that can push the driver's costs back toward Uber. And robotaxis. Uber names Waymo, Zoox and Tesla as companies that may compete with it, and it booked an eight hundred and two million dollar paper loss on its stake in Aurora, a self-driving company. A robotaxi removes the driver's share. But then someone has to own the cars, and today, that's the one cost Uber doesn't carry.

[ON SCREEN: Three clay warning lamps light up one by one: INSURANCE +$851M · DRIVERS = EMPLOYEES? (MX 2024 · NZ 2025) · ROBOTAXIS. A driverless clay car rolls in; the driver's coin stack disappears, but a huge "CAR COST" block lands on Uber's side.]
[Facts: +$851M insurance; Mexico law; NZ Supreme Court Nov 2025; Waymo/Zoox/Tesla; $802M unrealised Aurora loss = FACT, 10-K FY2025.]

### 6:55 — IF YOU DRIVE
> If you drive for Uber, or you're thinking about it as a side hustle, here's the practical part. Treat it like what it is: a small business that owns one car. Judge each offer by pay per mile and per minute, not by the big number on the screen. Count every mile, including the drive to the pickup and the drive home. And know your own cost per mile. The IRS rate is a useful benchmark, but a paid-off, fuel-efficient car can cost less, and a new car on a loan can cost more. The app knows its numbers. You should know yours.

[ON SCREEN: A clay dashboard with two dials: $/MILE and $/MINUTE. An offer card "$11.50 · 9 MI · 24 MIN · EXAMPLE" slides in; the dials compute and turn green or amber. A checklist ticks: ☐ pickup miles ☐ miles home ☐ my cost per mile.]
[No new figures; offer card is EXAMPLE.]

### 7:35 — THE VERDICT
> So, the autopsy. The problem Uber solves is real: a ride in minutes, and work without a boss. It wins customers with a loop that took billions to start. The rider pays for the ride, the driver pays for access to riders, and Uber's real product is the gap between those two prices. The model works because Uber holds the software and the pricing, while the driver holds the car, the fuel and the empty miles. Can you copy it? The idea, yes: own the app, not the asset, and price both sides. Cleaners, tutors, repair people. But you'd be copying the hardest part last, because without the loop, an app with two prices is just an app nobody opens.

[ON SCREEN: The morgue table again. The Coroner places three tags on the clay car: WHO PAYS: BOTH SIDES · WHO KEEPS THE GAP: UBER · WHO OWNS THE CAR: THE DRIVER. Then a quick grid of other clay "apps" (cleaning bucket, book, wrench) with an empty roundabout behind each.]

### 8:15 — CLOSE
> Next time you see thirty dollars on that screen, remember there's a second number you'll never see. Next on the table: Duolingo, an app most people use for free, and the small group of users who pay for everyone else.

[ON SCREEN: The rider's phone "$30.00" with a ghost second number blurred behind it. Cut to black. Coroner points to the end-screen slot. End screen 15 s: L001 video + subscribe.]

## Chapters (estimated, recompute after voice)
0:00 The $30 gap · 0:28 What Uber is · 0:58 $32.8B of losses · 1:32 Two prices · 2:05 The old split · 2:40 How much Uber keeps · 3:42 The driver's math · 4:32 Pay per hour · 5:05 The network loop · 5:35 The real profit · 6:15 Risks · 6:55 If you drive · 7:35 Verdict

## Shorts candidates (stage 7)
1. "Uber's annual report admits it" — the two-prices sentence (1:32–2:05).
2. "Same ride, two jobs" — $13.06 vs $6.76 driver math (3:42–4:32).
3. "Half of Uber's profit isn't from rides" — the tax-accounting split (5:35–6:15).
4. "21% or 50%?" — the take-rate fight (2:40–3:42).

## Pre-production checks
| Check | Status |
|---|---|
| Every number labelled fact / estimate / calc / example | ✅ in brackets under each scene |
| Example numbers said out loud | ✅ 0:10 "an example, not a real receipt"; 3:42 "our example" |
| No invented figures | ✅ all from 10-K, IRS, Oxford paper; Uber 21% and Sherman via press (marked secondary) |
| US upfront pricing year (2022) | ✅ Uber blog "2022 upfront fares" (pilot 2021) |
| Uber logo | not used; generic app icon (education, not financial advice) |
| Runtime | estimate below; confirm with real piper durations |
