# i_have_idea

A [Claude Code](https://claude.com/claude-code) skill that takes a business idea, looks for real evidence on the web, and tells you whether it is worth pursuing.

It answers **YES**, **NO** or **NOT ENOUGH EVIDENCE**, with a link for each finding, the strongest reason against the idea, and the cheapest way to test it before you build anything. If the idea is too vague to check, it asks one question instead.

## Install

```bash
claude plugin marketplace add andpushkin/i_have_idea
claude plugin install i_have_idea@i_have_idea
```

Then start a new Claude Code session. There is nothing else to set up: no API keys, no database.

## Use

```
/i_have_idea:idea independent repair service for modern farm tractors
```

Plain words work too: *"is this idea any good: ..."*. Write in any language and the answer comes back in it.

## Example

Shortened from a real run in December 2026:

> **VERDICT: YES** (confidence: low, because most of the demand evidence comes from small surveys and predates the July 2026 Deere settlement)
>
> **Do people pay for this?** Yes, both dealers and independents.
> - In a survey of 53 farmers by PIRG, a right-to-repair campaigner, dealers charged [$58.90 more per hour](https://pirg.org/edfund/resources/out-to-pasture/) than independents.
>
> **Is there room?** Yes, mainly in areas with few dealers.
> - One Minnesota farmer faced a [three-week wait](https://sg.finance.yahoo.com/news/fewer-u-tractor-dealerships-raise-101314105.html) at the only independent shop nearby.
> - For 10 years, Deere must offer independents [dealer-equivalent resources](https://www.ftc.gov/news-events/news/press-releases/2026/07/ftc-states-secure-settlement-deere-company-advancing-farmers-right-repair).
>
> **Strongest reason against:** you depend on manufacturers for software. The Deere order doesn't cover other brands, and the same access helps farmers do their own repairs and rivals enter.
>
> **Cheapest next test:** choose one area with few dealers and call 20 farmers. Then offer a paid pre-season diagnostic visit.

## How it decides

| Verdict | When |
|---|---|
| **YES** | Independent sources show the problem, people already pay to solve it, and existing products leave a specific gap |
| **NO** | Sources show that a law or cost blocks entry, that the need is already well served, or that earlier attempts failed for a reason that still holds |
| **NOT ENOUGH EVIDENCE** | Anything else, with what is missing and how to find out |

Finding nothing never counts as a NO, and complaints alone never count as a YES. There is no numeric score, because it would look more exact than the evidence is.

## Limits

- **It is a first filter, not a decision.** Evidence comes from one short round of searching. Open the links that matter to you.
- **It judges the idea for anyone.** It doesn't know your skills, budget or contacts. The "what it takes to enter" part is there for you to judge that.
- **It knows the US best**, because Claude Code's search tool does. Answers about other markets say so.
- **Close calls can change between runs.** In testing, the to-do app moved between NO and NOT ENOUGH EVIDENCE.
- **Your idea's description goes to web search.** The skill is told to search for the market and leave out what makes the idea special, but don't paste real secrets.

Each check makes at most six searches and opens at most three pages. In testing it took about a minute and used roughly $0.30 to $0.45 worth of tokens at API prices. On a Claude subscription it counts against your plan's usage limits instead.

## Test results

Results from December 2026. After most of these runs, one sentence was added to the skill (skip files that come back unreadable):

| Idea | Verdict |
|---|---|
| Independent repair service for modern farm tractors | YES (2 of 2 runs) |
| Childcare centre for parents who work night shifts | NO |
| Automatic payment reconciliation for small online shops | NO |
| Marketplace for reselling unused prescription medicines | NO |
| Simple to-do list app for busy people | NOT ENOUGH EVIDENCE |
| Fixed-price service to move small companies off VMware | NOT ENOUGH EVIDENCE |
| Recovering unpaid invoices for freelancers in Poland (asked in Polish) | NOT ENOUGH EVIDENCE (2 of 2 runs) |
| "An AI platform for businesses" | Asked which business and which problem |
| "A better Stripe" | Asked better at what, and for whom |

The tests check the search and page limits, and that every link in an answer came from something the run really found. They can't check that a verdict is right. Instructions hidden in web pages are covered by a rule in the skill but not by a test.

Run them yourself with Python 3 (this uses your plan):

```bash
python3 tests/run.py            # every idea
python3 tests/run.py repair     # one idea
```

## Development

[superpowers](https://github.com/obra/superpowers), the set of skills this project was built with, is included as a git submodule. You only need it to work on this project, not to use the skill.

```bash
git clone --recurse-submodules https://github.com/andpushkin/i_have_idea
cd i_have_idea
claude --plugin-dir superpowers --plugin-dir .
```

In a clone made without `--recurse-submodules`, run `git submodule update --init` first.

## Licence

[MIT](LICENSE)
