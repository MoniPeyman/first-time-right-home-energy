# Check every house, or only the risky ones?

![100 houses: second visits without a check, with every house checked, and with only risky houses checked](assets/houses.gif)

**First-Time-Right:** how a growing home-energy installer in Germany can improve quality without letting after-sales cost run away.

In this example, checking **every** job loses **€1,130 a month**. Checking **only the risky jobs** gains **€309**. The catch: you have to recognise a risky house before you visit it.

**[Open the live demo](https://monipeyman.github.io/first-time-right-home-energy/)** and switch between the three options.

## The problem

A growing installer wants fewer second visits. Extra checks prevent some of them, but they also use crew hours.

## Method

1. Map where errors start, from first call to handover.
2. Compare no extra check, a check on every job and a check on risky jobs only.
3. Put a cost and crew hours on each option, with every assumption written down.
4. Turn the answer into a checklist and a 90-day test.

## Result with the example numbers

Checking only risky jobs pays off. Checking every job pays off only if it prevents at least 51% of second visits; the example assumes 30%.

## Limits

The numbers are assumptions until a real company measures them. The result depends on spotting risky jobs early.

## My role

I chose the question, the scope and the decisions. AI (Claude) did the research, writing and code.

## Where to look

- [Report](report.md) and [where errors start](docs/journey.md)
- [Checklist](docs/checklist.md) and [first 90 days](docs/90-day-plan.md)
- [Assumptions](data/inputs.csv) and [reuse with other data](HOW-TO-REUSE.md)

## Run

```
python3 scripts/build.py
```

---
<sub>Fictional company and illustrative numbers, not measured results. Independent work, not connected to any company.</sub>
