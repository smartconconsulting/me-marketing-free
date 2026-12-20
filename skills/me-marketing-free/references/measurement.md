# Marketing measurement

## When to use

You have counts, acquisition spend or a proposed experiment and need a decision.

## Required information

Ask for a time window, the unit counted, the same starting group, a clear success event and sufficient time for each stage to mature. Separate new customers from repeat orders.

## Decision framework

1. Check that each stage is a subset of the preceding stage. Deduplicate people or accounts. For unrelated totals report them separately.
2. Divide the number advancing by those entering a step. For overall conversion divide the final count by the starting count. Lost means the difference at the cutoff, not permanently lost business.
3. For a matching period and attribution rule, divide included acquisition costs by new customers. List excluded costs. If no customers were acquired, cost per acquisition is undefined.
4. Compare both percentage and count. Pick a plausible barrier to investigate. Define one change, comparable groups, random allocation where feasible, a primary outcome, a guardrail and a stopping window before looking at results.
5. For aggregate counts run `python3 scripts/funnel.py leads=100 replies=12 meetings=5 sales=2` from the skill directory. The JSON gives percentages and two-sided 95% Wilson intervals. A null rate means there was no denominator.

## Fictional example

To test a [request for advice](attention.md), randomly assign eligible recipients to two groups if practical. Keep the preview, timing and topic fixed. Change only the question. Compare “What do you think of the current order?” with “What order would you suggest?” while the order is still open. Over a fixed period, count distinct buyers attending a review per buyer assigned to each group. Track revision time and paid orders separately. A reply alone cannot establish sales impact.

For a fictional group of 100 leads, 12 replied, five met and two bought. Step rates are 12%, 41.67% and 40%. Overall conversion is 2%. With only five meetings, a single additional sale would shift the last rate by 20 percentage points. Review the relevance of the first message before drawing conclusions about closing skill.

## Common mistakes

Mixing dates, counting multiple clicks per buyer, calling the largest numerical drop the cause, or stopping a test at the first favourable result.

## Recommended output

Show counts and rates, flag uncertainty, and recommend one comparison. For example, compare two opening lines over four weeks on qualified replies per delivered message and watch opt-outs.

## Limitations

Wilson intervals describe binomial uncertainty under independent trials. They cannot account for biased targeting, repeated contacts or seasonal changes. Before-and-after differences alone do not establish causation.
