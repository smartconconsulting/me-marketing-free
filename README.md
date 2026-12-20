![ME Marketing · Free edition by Smartcon](assets/banner.svg)

# ME Marketing Free

**Cut the fluff. Make better marketing decisions.**\
v1.1.0-dev · [MIT licence](LICENSE) · [Türkçe](README.tr.md)

A free marketing and sales skill for AI agents. Use **15 practical principles, 6 workflows and 6 worked examples** to sharpen your positioning, write B2B and international sales messages and analyse conversion.

**Installation** · Run this in your project with Node.js and npm. Choose project scope if prompted.

```sh
npx skills add smartconconsulting/me-marketing-free --skill me-marketing-free -a codex
```

**Quick start** · Open a new Codex session and call the skill by name.

> $me-marketing-free A customer thinks our £450 workshop is expensive. It includes a live session and a workbook. Draft a two-sentence reply. Keep the price.

[Installation and removal](docs/installation.md) · [Usage](docs/usage.md) · [FAQ](docs/faq.md) · [Changes](CHANGELOG.md)

## A useful reply gives the buyer a choice

All examples are fictional.

**Before**\
Our competitive price reflects our commitment to excellence.

**After**\
The £450 covers the live workshop and a workbook your team can use afterwards. Is the main question how the session fits your needs, or how much you have set aside?

The second version explains the fee and invites a specific answer. The seller can decide what to do once the buyer responds.

## What changes on a homepage?

| Before | After |
| --- | --- |
| Equipment solutions for every occasion | Rent a portable oven for a busy catering weekend. |

The new line names a product, a buyer and a reason to rent it.

## Six ways to use it

| Decision | Worked example |
| --- | --- |
| Positioning and value proposition | [Explain a useful difference on a homepage](examples/positioning.md) |
| Sales messaging and outreach | [Follow up on a quiet conversation](examples/sales-outreach.md) |
| Offers and pricing | [Handle a price objection without promising a discount](examples/pricing-objections.md) |
| B2B and international marketing | [Compare a local distributor with direct sales](examples/international-sales.md) |
| Customer journey and conversion | [Find a barrier on a booking page](examples/landing-page-review.md) |
| Marketing measurement | [Choose an experiment from small counts](examples/funnel-analysis.md) |

The [15 marketing principles](skills/me-marketing-free/references/principles.md) cover relevance, evidence, choice, commercial constraints and clear writing. The agent uses five buyer questions internally so a short DM can stay short.

## What should the buyer see first?

The [Pre-Suasion guide](skills/me-marketing-free/references/attention.md) helps you choose between showing a feature and learning whether someone can find it. For a tour, show a teacher where the meeting point appears in the timetable. For a first visit, open the home page and ask where the class should meet. Run that test before the tour.

> $me-marketing-free A museum can still change the order of details on its workshop page. Ask a teacher for one suggestion in a short email.

## When does a deadline matter?

The [six persuasion checks](skills/me-marketing-free/references/persuasion.md) apply Robert Cialdini’s *Influence* to sales conversations. A buyer likes a sample and asks for the price. If only the preview link expires on Friday, the answer can be as simple as “The full set of 80 printed invitations costs £120 including delivery.”

Try it with a real production constraint.

> $me-marketing-free A buyer asks about 80 invitations. The total is £120 including delivery. Approval by Friday secures Monday dispatch. Write a two-sentence reply.

## What happened to 100 leads?

Run the optional calculator with Python 3 from the repository root. After a CLI installation, replace `skills/` with `.agents/skills/` in the command. It uses only the standard library.

```sh
python3 skills/me-marketing-free/scripts/funnel.py leads=100 replies=12 meetings=5 sales=2
```

| Transition | Advanced | Lost | Step conversion |
| --- | ---: | ---: | ---: |
| Leads → replies | 12 | 88 | 12% |
| Replies → meetings | 5 | 7 | 41.67% |
| Meetings → sales | 2 | 3 | 40% |

**Overall conversion is 2%.** The JSON includes 95% Wilson intervals. With five meetings, one additional sale would move the closing rate by 20 percentage points. Check the conversations before changing the offer.

## Languages and compatibility

Request British English, natural Turkish or Turkish with English characters. Specify the reader, channel, tone and length. You can ask for a two-line message or a decision memo.

| Environment | Review status |
| --- | --- |
| Codex CLI | Local project installation and session checks. In one local Codex CLI 0.179.0 review, automatic selection missed 4 of 10 marketing requests. Use the explicit name for consistent access. |
| Vercel Skills CLI | Project installation with Skills CLI 1.7.0. See the [installation guide](docs/installation.md). |
| Claude Code and Cursor | Setup notes provided. Runtime behaviour untested. |
| Other Agent Skills hosts | Check support for relative files and optional scripts. Untested. |
| Python 3 | Calculator runs without an agent, login or third-party package. |

## Privacy and limits

Use anonymised inputs. The skill has no telemetry, network client, background process or account requirement of its own. Your agent and installation tools have separate policies. Read [Security](SECURITY.md) before using business data.

Recommendations depend on the brief. The skill cannot verify market demand, establish causation from a funnel or guarantee sales. Check terms, claims and permissions before sending anything.

## About

Created by **Mert Ergörün, MCIM** · Smartcon. The project draws on an international sales and marketing perspective.

[Feedback and contribution guidelines](CONTRIBUTING.md) · [Behaviour scenarios](tests/scenarios.md)

Released under the [MIT licence](LICENSE). Copyright (c) 2026 Mert Ergörün.
