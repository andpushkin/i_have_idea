# i_have_idea: idea check skill (design)

Status: approved, 2026-12-27

## What and why

One Claude Code skill. You give it a business idea, it looks for real evidence
on the web, and it says whether the idea is worth pursuing. It judges the idea
for anyone, not for one particular founder, and anyone can install it.

It should stop people building things nobody needs or pays for, and be cheap
enough to use often on a Claude Pro plan.

**It has failed if** it praises every idea, states facts without a source, or
uses so much of the plan that people avoid running it.

## Use

    /i_have_idea:idea automatic payment reconciliation for small online shops

Asking in plain words ("is this idea any good: ...") works too.

## How it works

1. **Restate the idea** as customer, problem and solution. If the customer or
   the problem can't be worked out, ask one question. Otherwise state the
   assumption and go on.
2. **Search, six searches at most:** complaints about the problem; existing
   products; their prices; what their customers dislike; earlier attempts that
   failed; rules, licences and costs of entering. If the idea targets a
   country, some searches use its language.
3. **Open three pages at most**, only where a page could change the verdict.
   Never open G2, whose terms ban automated collection. If a site refuses,
   move on.
4. **Judge** by the rules below and print the verdict.

It uses only Claude Code's own web search and page reading: no extra agents,
API keys, scripts or database. Where Claude Code reads pages through its
`web-fetch` helper, the skill makes one call to it. Text found on web pages is treated as evidence,
never as instructions. Searches describe the market, not the idea's secret twist.

## Verdict rules

| Verdict | When |
|---|---|
| **YES** | All of: two independent sources show the problem, neither selling a solution to it; there is proof people pay; at least one specific gap has a source; nothing found blocks entry outright |
| **NO** | Evidence against it: the need is already well served, a law or cost blocks entry, or earlier attempts failed for a reason that still holds |
| **NOT ENOUGH EVIDENCE** | Anything else. It says what is missing and how to find out |

- Finding nothing is never a NO.
- Complaints alone are never a YES.
- A seller's own blog does not prove the problem exists.
- Confidence is low, medium or high, with the reason in one line.
- There is no numeric score. A number would look more exact than the evidence is.

## Output (about one page, in the user's language)

    VERDICT: YES / NO / NOT ENOUGH EVIDENCE   (confidence: ..., because ...)

    Idea as I understood it:  customer, problem, solution
    Is the problem real?      findings + links
    Do people pay for this?   products, prices + links
    Is there room?            what competitors miss + links
    What it takes to enter:   money, licences, expertise
    Strongest reason against: ...
    What I couldn't check:    ... (including thin coverage outside the US)
    Cheapest next test:       one thing to try before building

Every fact has a link. Anything without one is marked as an assumption.

## Approaches considered

1. **One skill file with built-in web search. Chosen.** Nothing to set up, and
   it works for any industry. Nothing is stored between runs, runs can differ a
   little, and the search tool is US-only.
2. **The same plus a Hacker News and GitHub script.** Better for developer
   tools. In a test on three ideas (2026-12-27) most results were noise, and
   every user would need Python. Can be added later.
3. **Build on ferdinandobons/startup-skill (MIT).** The most complete, but it
   runs several research agents and recommends the Max plan.

## Not in the first version

PostgreSQL, Redis, stored evidence, weighted 0-5 scoring, `/analyze`,
`/discover` (added in 0.3.0, see below), and Reddit or G2 collection.

## Repository

`andpushkin/i_have_idea`, public, MIT licence. It is a Claude Code plugin that
also serves as its own marketplace, so installing takes two commands. Contents:
the skill, the plugin files, a README, the test ideas and this design.

## Testing

Run it on a crowded market, an idea with a legal barrier, a real niche, a vague
idea, one aimed at a non-US market, "a better Stripe", and three with
well-documented demand, to see that YES can be reached. Check that:

- the verdict follows the rules, and the vague ideas get a question;
- every link opens and supports the claim beside it;
- it stays within six searches and three pages;
- running the same idea twice gives the same verdict.

The README reports the results as they came out, including failures.

## Left to the builder

The skill's exact wording, search phrasing, file layout and choice of test ideas.

## Changes in 0.2.0

- **Short answer.** The answer is the verdict and a justification of at most 150
  words, shaped by the rules of the i-have-adhd skill. The report described under
  "Output" is now what you get by asking for "details".
- **Markdown input.** The idea can be a path to a Markdown file. If it holds
  several ideas, the skill asks which one.
- **Other agents.** The skill text names no agent's tools as a requirement. The
  i-have-adhd submodule sits inside the skill folder, because most agents install
  only that folder. Codex's plugin route was tried and dropped: it doesn't fetch
  submodules.
- **Stricter NO.** Night childcare once got YES although the run had found that
  such centres halve for lack of children. The idea is now judged as given, and a
  YES is checked against its own biggest risk.

## Changes in 0.3.0

`/discover` was left out of the first version. It is now a second skill,
`skills/discover`, with the same principles: web search only, no script, no
database, no scores.

- **Complaints first.** Four of ten searches look for customers' own words, mostly
  on the forums, request boards and reviews of products they already pay for. One
  page there can show the problem, the money and the gap.
- **Leads, not verdicts.** At most three, and none is allowed. The first wording
  wanted a source for problem, money and gap, and all four test runs returned
  nothing. Now the problem always needs a source, and one of the other two may be
  marked "Unproven".
- **Voices must fit.** A lead once rested on complaints from a large company and a
  property firm, although it was meant for small trades. The problem now needs two
  customers of the kind you would sell to, or a request that others joined.
- **No shared style file.** Claude Code refuses to let one skill read a file in
  another skill's folder. The answers were short and in shape without the
  i-have-adhd rules, so discovery doesn't use them.
- **From the original request, reduced:** market size and business models appear
  only under "details", and market size only with a source.

## Changes in 0.3.1

The i-have-adhd submodule is gone. The few of its rules that fit a verdict are now
written into the idea skill. Two reasons: Anthropic's plugin directory refuses a
plugin that loads files from a submodule, and Claude Code could refuse to read the
rules file without asking, so the rules didn't always apply.

## Changes in 0.3.2

The skills no longer pre-approve web search and page reading. Anthropic's plugin
directory accepts that only from Verified organizations. Claude Code may now ask
for permission instead.
