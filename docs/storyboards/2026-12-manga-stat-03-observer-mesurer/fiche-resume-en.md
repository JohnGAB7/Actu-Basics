# Summary sheet · Statistics path, video 3

**Observing or experimenting, measuring well and spotting data errors**

Prerequisites: videos 1 and 2 (population, sample, variable, frequency, mean, random sample). Actu-Basics Insurance is a fictional company.

## 1. Observing or experimenting

| Notion | Definition |
|---|---|
| Observational study | we observe without intervening: each unit ends up in its group without the investigator putting it there |
| Experiment | the investigator decides which units receive the treatment |
| Control group | the group that does not receive the treatment, the point of comparison |
| Randomized trial | an experiment where chance decides who receives the treatment |
| Confounding factor | a characteristic linked both to the group and to the outcome |

- **Example (safe-driving app).** With the app: 9/50 = 0.18 accident per driver-year. Without: 21/50 = 0.42. But for the same driving time (night: 5/10 = 20/40 = 0.5; day: 4/40 = 1/10 = 0.1), the app changes nothing. Night driving, more common without the app, made the gap.
- **Random assignment.** It does not guarantee identical groups in every trial (a small trial can end up with 1 night driver against 3), but no factor systematically pushes one group. Always publish the **baseline characteristics table** (for example, mean ages 150/4 = 37.5 and 152/4 = 38 years).
- **Rule.** A gap between self-selected groups is never, on its own, proof of a cause.

## 2. Missing data, errors and series breaks

- **Response rate** = respondents / units surveyed. Example: 400/1,000 = 0.4.
- **Non-response linked to the variable**: not answering depends on what is measured. Example: customers paid quickly, 300/500 = 0.6 answered, score 4.6; paid slowly, 100/500 = 0.2, score 3. Mean of respondents: (300 × 4.6 + 100 × 3)/400 = 1,680/400 = 4.2. If each group looks like its respondents: (500 × 4.6 + 500 × 3)/1,000 = 3,800/1,000 = 3.8.
- **Series break**: a change of definition or method over time. Reported thefts 120, 125, 130, then 310, 320 after reporting moved into the app. Same method: 130/125 = 1.04 and 320/310 ≈ 1.03, about 3 to 4% a year.
- **File errors**: inconsistent unit (180 instead of 180,000 F), impossible value (270 years old), duplicate. Raw mean 595,180/4 = 148,795 F; after cleaning 525,000/3 = 175,000 F.

## 3. Measuring well: noise, bias, reliability, validity

- **Measurement error** = measured value − true value. **Noise**: changes from one measurement to the next. **Bias**: always the same direction and size.
- **Model**: xᵢ = v + b + eᵢ (true value, bias, noise).
- **Reliable**: same result when measuring the same thing twice. **Valid**: really measures what we want to measure.
- **Example.** Five weighings of Awa (true mass 60 kg): 310/5 = 62 kg, bias 62 − 60 = 2 kg; noise +0.3, −0.2, +0.1, −0.1, −0.1 (sum zero). Reliable, not accurate.
- **Proof.** The mean of n measurements is v + b + (e₁ + … + eₙ)/n. The mean noise tends to 0 as n grows; b does not move. **More data reduces noise, never bias.** To correct a bias, calibrate the instrument.

## Common mistakes

- Concluding a cause from self-selected groups.
- Believing random assignment gives identical groups every time.
- Applying the respondents' mean to everyone.
- Comparing a series before and after a change of method.
- Believing a huge sample fixes everything; confusing precision and accuracy.

## Exercises (answers)

1. **1.1** Classify: (a) people who exercise vs others, (c) homes with or without bars: observational; (b) randomly assigned reminder text, (d) randomly assigned price: experiments. Only (b) and (d) support a causal conclusion.
2. **1.2** Trial of 8: app 1/4, controls 3/4, but 3 night drivers out of 4 among controls. Answer: chance imbalance, the trial is too small to conclude.
3. **1.3 (exam style)** 60 drivers assigned at random, 6 accidents out of 30 with the app, 9 out of 30 controls. (a) 0.2 and 0.3; (b) gap 0.1; (c) yes, after checking the baseline table.
4. **2.1** 150 answers out of 600: rate 0.25; non-response may depend on how customers were treated.
5. **2.2** Active customers from 8,000 to 9,500 after a definition change: a definition break, recount with the same definition.
6. **2.3 (exam style)** North 240/400 = 0.6, score 4; South 80/400 = 0.2, score 2. Mean of respondents 1,120/320 = 3.5; corrected mean 2,400/800 = 3.
7. **3.1** 50 kg bag: 206/4 = 51.5 kg, bias 1.5 kg, noise −0.1, +0.2, 0, −0.1.
8. **3.2** Hard braking 4, 4, 5: fairly reliable, validity to check against accidents.
9. **3.3 (exam style)** 2 million online answers, stable mean: noise is small, the (selection) bias remains.
10. **Summary exercise** "Prevention" option chosen by customers, 35% response, method changed: no causal conclusion.

**Key takeaway.** Before believing a number, ask who chose the groups, who is missing from the data, and whether the instrument measures well.
