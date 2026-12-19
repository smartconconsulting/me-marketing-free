# Give the agent a decision

Start with the customer’s situation, the last thing they said, what you can actually offer and the decision you want to make. Specify language and length. Remove names, contact details and private terms.

## Three fictional requests

**Short message**

> A gallery asked for our framing options. We can supply a sample corner in oak or walnut. Write a short formal British English reply asking which they prefer.

**Türkçe**

> İlk kez görüşeceğimiz bir tasarım ofisine numune kataloğumuzu tanıtan iki cümlelik bir mesaj yaz. Samimi ama profesyonel olsun. Sadece İngilizce karakter kullan.

**Strategy memo**

> We sell refillable pens to office buyers. Show the trade-offs between selling a starter kit and offering a replenishment plan. Give one recommendation, the first practical test and a metric for a six-week trial.

## Reading the calculator

Use counts in chronological order from the same group. A person can advance at most once per stage. The script accepts two or more arguments of the form `name=count`. Use distinct names of up to 64 letters, digits or underscores. A hyphen is also allowed after the first character. Counts must be non-negative integers of at most 15 digits and cannot increase.

```sh
python3 skills/me-marketing-free/scripts/funnel.py leads=100 replies=12 meetings=5 sales=2
```

The root contains `initial`, `steps` and `overall`. Each step gives the labels, entered and advanced counts, lost count, step rate and cumulative rate. Rates are percentages rounded to six decimal places. Each `wilson_95` pair contains lower and upper bounds in the same units. With zero exposure, both fields are JSON null. Incorrect input exits with code 2 and a diagnostic on standard error.

A rate can change because the audience changed. Read the [measurement guide](../skills/me-marketing-free/references/measurement.md) before drawing a conclusion.
