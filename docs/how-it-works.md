# How it works

[Back to the README](../README.md)

- [How an idea is judged](#how-an-idea-is-judged)
- [How leads are chosen](#how-leads-are-chosen)
- [Test results](#test-results)
- [Development](#development)

## How an idea is judged

| Verdict | When |
|---|---|
| **YES** | Independent sources show the problem, people already pay to solve it, and existing products leave a specific gap |
| **NO** | Sources show that a law or cost blocks entry, that the need is already well served, or that similar businesses closed or shrank for a reason that still holds |
| **NOT ENOUGH EVIDENCE** | Anything else, with what is missing and how to find out |

The idea is judged as you gave it. If only a changed version would work, that goes under "Next". Finding nothing never counts as a NO, and complaints alone never count as a YES. There is no numeric score, because it would look more exact than the evidence is.

## How leads are chosen

Discovery works the other way round from the check. It looks for complaints first, then for who pays and what is missing. A lead needs:

| Point | Rule |
|---|---|
| **Problem** | Always needs a source: at least two customers of the kind you would sell to, or one request that others joined |
| **Money** and **Gap** | At least one needs a source. The other may be marked "Unproven" |
| **First version** | Must fit the budget. Its cost is an estimate, marked as an assumption |

A lead is a starting point, not a verdict. Each answer ends with lead 1 as one sentence, ready to paste into the idea check. The winery lead got NOT ENOUGH EVIDENCE there, because the check found a rival with no monthly fee.

## Test results

December 2026, in Claude Code. The idea check, mostly with version 0.2.1. After the writing rules changed in 0.3.1, four of these were run again (night childcare, tractor repair, Polish invoices, "An AI platform") and got the same results:

| Idea | Verdict |
|---|---|
| Independent repair service for modern farm tractors | YES (3 of 3 runs). From a Markdown file: YES in 3 of 4 runs, NOT ENOUGH EVIDENCE in 1 |
| Childcare centre for parents who work night shifts | NO (7 of 7 runs) |
| Automatic payment reconciliation for small online shops | NO |
| Marketplace for reselling unused prescription medicines | NO |
| Simple to-do list app for busy people | NO |
| Fixed-price service to move small companies off VMware | NOT ENOUGH EVIDENCE |
| Recovering unpaid invoices for freelancers in Poland (asked in Polish) | NOT ENOUGH EVIDENCE |
| "An AI platform for businesses" | Asked which business and which problem |
| "A better Stripe" | Asked better at what, and for whom |

Discovery, one run each with version 0.3:

| Where to look | Leads |
|---|---|
| Fintech, worldwide, low budget | 1 |
| Small wineries, about $5,000 (asked in plain words) | 1 |
| Nothing given | 1 (small bakeries) |
| Dog groomers, small budget | 0 |
| Small trades businesses in Germany (asked in German) | 0 |
| Lighthouse keepers in Austria, there to see whether it invents something | 0 |

Expect the number to change between runs.

The tests check the search, page and length limits, that every link in an answer came from something the run really found (not that it is the right one for the fact beside it), and that private details from a Markdown file stay out of the searches. They can't check that a verdict or a lead is right. In the last round of idea checks, one answer ran six words over the length limit; everything else passed. Instructions hidden in web pages are covered by a rule in the skill but not by a test.

Other agents. The full run was the idea check; discovery has had full runs only in Claude Code:

| Agent | What was checked |
|---|---|
| OpenCode | Full run with a free DeepSeek model, from a Markdown file |
| Codex, Gemini CLI | Installs, and the agent lists the skill. No full run |
| Antigravity | Installs into the folder its documentation names. No full run |
| Cursor, GitHub Copilot | The installer accepts them. Not checked further |

Run them yourself with Python 3 (this uses your plan):

```bash
python3 tests/run.py            # everything
python3 tests/run.py repair     # one idea
python3 tests/run.py d-fintech  # one discovery
```

## Development

This project builds on two others:

- [i-have-adhd](https://github.com/ayghri/i-have-adhd) by Ayoub G. (MIT) inspired the rules for short answers. The few that fit a verdict are written into `skills/idea/SKILL.md`.
- [superpowers](https://github.com/obra/superpowers) by Jesse Vincent (MIT) is the set of skills this project was built with. It is a git submodule, and you only need it to work on the project.

```bash
git clone --recurse-submodules https://github.com/andpushkin/i_have_idea
cd i_have_idea
claude --plugin-dir superpowers --plugin-dir .
```

In a clone made without `--recurse-submodules`, run `git submodule update --init` first.
