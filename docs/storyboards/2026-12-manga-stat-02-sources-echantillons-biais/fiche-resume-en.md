# Summary sheet · Statistics path, video 2

**Where data come from: sources, samples and selection bias**

Prerequisite: video 1 "Describing a study" (population, sample, variable). Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. Recognise where a number comes from

| Source | Definition | Typical weak spot |
|---|---|---|
| Census | every unit of the population is observed | costly, slow, quickly outdated |
| Sample survey | a sample chosen by a rule written in advance | everything depends on who is asked |
| Administrative data | records produced to run something (policies, declarations), reused to count | only hold what was declared or recorded |
| Transaction data | traces left automatically by purchases, payments, usage | count acts, not people |

- **Example 1.1 (cost).** 10,000 customers at €5 per call: 10,000 × 5 = €50,000 (census). 400 calls: 400 × 5 = €2,000, i.e. 2,000/50,000 = 0.04 = 4% of the price (survey).
- **Example 1.2 (transactions).** 12,000 detectors sold to the 10,000 customers: 12,000/10,000 = 1.2 detectors per customer. "120% of customers equipped" is impossible: we count purchases, not homes.
- **Rule.** What is not collected does not exist in the data, and what is collected is not always what we are looking for. Before comparing two figures, compare their sources and definitions.

## 2. Draw at random and spot a selection bias

| Sample | Definition |
|---|---|
| Simple random sample of n units | drawn by lot from the list of the whole population: every group of n units has the same chance of being chosen |
| Convenience | the people who are easy to reach |
| Volunteer | the people who decide for themselves to answer |

- **Bias of a method** = average of its estimates (over all the samples it can produce) − true value. **Selection bias**: bias caused by the way the sample is chosen.
- **Chance or bias (the target).** Chance scatters the estimates around the true value; bias shifts them all to the same side.
- **Proof (4 customers, A and B equipped, true share 50%).** Draw 2 at random: 6 pairs AB, AC, AD, BC, BD, CD, with shares 100, 50, 50, 50, 50, 0%. Average 300/6 = 50%: zero bias. If D never comes (agency): AB, AC, BC, average (100 + 50 + 50)/3 = 200/3 ≈ 66.7%, bias ≈ 16.7 points, whatever the size.
- **Example 2.1 (agency).** 90 city dwellers (50% equipped) and 10 rural (25%): 90 × 0.5 = 45; 10 × 0.25 = 2.5; (45 + 2.5)/100 = 47.5%. With 1,000 customers (900 and 100): (450 + 25)/1,000 = 47.5% again.
- **Example 2.2 (random draw of 400).** 158/400 = 39.5%; then 164/400 = 41% and 161/400 = 40.25%: the estimates move but surround the same value.
- **Example 2.3 (website volunteers).** 300/500 = 60%: those who answer already care about fire safety.
- **True value.** (6,000 × 0.5 + 4,000 × 0.25)/10,000 = 4,000/10,000 = 40%. Errors: agency 47.5 − 40 = 7.5 points; volunteers 60 − 40 = 20 points; random draw 39.5 − 40 = −0.5 point.

## Common mistakes

- Thinking two different official figures must contradict each other: the same word does not mean the same measure.
- Thinking bigger is always more reliable: size reduces chance, never bias.
- Thinking a form open to everyone gives a random sample: random means drawn by lot by the surveyor.

## Exercises (answers)

1. **1.1** Reported claims: administrative, only claims that were reported. Population every 10 years: census, quickly outdated. Card payments: transaction, counts payments and misses cash.
2. **1.2 (exam style)** Share of residents who take the bus every week: the survey of 800 well-chosen residents. Validations count trips, the subscribers' file misses single tickets.
3. **2.1** Never asked: by e-mail, those with no address on file; at a gym exit, those who never go; at a shopping centre on Tuesday at 10 am, those at work.
4. **2.2** 300 policies drawn by software: simple random. Radio listeners calling in and "Rate us!": volunteers. Customers of one agency: convenience.
5. **2.3 (exam style)** 1,000 employees, 30% cyclists. (a) 120/200 = 60%, bias 60 − 30 = 30 points; (b) 240/400 = 60%: same bias; (c) 28/100 = 28%, error −2 points: chance.
6. **Summary exercise** Form filled in by 3,000 of 50,000 customers (3,000/50,000 = 6%), 85% satisfied: answer C, respondents chose themselves, a possible bias that more answers will not fix.

**Key takeaway.** Bias = average estimate − true value. A big sample badly chosen stays badly chosen: judge the way of choosing first.
