# i_have_idea

An AI agent skill that takes a business idea, looks for real evidence on the web, and tells you whether it is worth pursuing. It works in [Claude Code](https://claude.com/claude-code), Codex, Antigravity, Gemini CLI, Cursor, OpenCode and other agents that support skills.

It answers **YES**, **NO** or **NOT ENOUGH EVIDENCE** with a short justification: at most five points with links, and one small next step. If the idea is too vague to check, it asks one question instead.

## Install

**Claude Code**

```bash
claude plugin marketplace add andpushkin/i_have_idea
claude plugin install i_have_idea@i_have_idea
```

**Codex, Antigravity, Gemini CLI, Cursor, OpenCode, GitHub Copilot and others** (needs [Node.js](https://nodejs.org) 22.20 or newer)

```bash
npx skills add andpushkin/i_have_idea -g
```

It asks which agents to install for. To name one yourself, add for example `-a codex` or `-a antigravity`.

**Without Node.js:** copy the skill to the folder that most of these agents read.

```bash
git clone --recurse-submodules https://github.com/andpushkin/i_have_idea
mkdir -p ~/.agents/skills && cp -r i_have_idea/skills/idea ~/.agents/skills/
```

Then start a new session. There are no API keys to set up, but your agent needs a web search tool.

## Use

| Agent | Command |
|---|---|
| Claude Code | `/i_have_idea:idea <idea>` |
| Codex | `$idea <idea>` |
| Antigravity | `/idea <idea>` |
| Any of them | *"is this idea any good: ..."* |

`<idea>` can be:

- **a description:** `independent repair service for modern farm tractors`
- **a path to a Markdown file:** `notes/my-idea.md`

Write in any language and the answer comes back in it. Say **"details"** afterwards for the full report. It uses the evidence already found, so it needs no new searches.

## Example

A real answer from December 2026, unedited. Prices and facts may have changed since.

> **VERDICT: YES** (confidence: medium)
> Farmers face repair backlogs and already pay for this work, and independents can now buy some of the software they need.
>
> 1. **Problem:** Repairs can take [a week or even a month](https://www.kcur.org/environment-agriculture/2026-11-30/technician-shortages-farmers-equipment-repairs). In 2022, one farmer's only nearby independent quoted [three weeks](https://sg.finance.yahoo.com/news/fewer-u-tractor-dealerships-raise-101314105.html).
> 2. **Money:** Labor runs about [$75-$150 an hour](https://swivl.tech/cost-guide/farm-equipment-repair).
> 3. **Gap:** Speed and price. A small advocacy survey found dealers charge [$58.90 more an hour](https://pirg.org/edfund/resources/out-to-pasture/) than independents.
> 4. **Biggest risk:** Hiring: the US is short [about 10,000 diesel technicians a year](https://www.kcur.org/environment-agriculture/2026-11-30/technician-shortages-farmers-equipment-repairs). Deere (a seller) also charges shops [$5,995 a year](https://www.deere.com/en/technology-products/operations-center-pro-service/) for software.
> 5. **Not checked:** Independent shops' profits, other brands' tool access, and court approval of the [FTC-Deere settlement](https://www.ftc.gov/news-events/news/press-releases/2026/07/ftc-states-secure-settlement-deere-company-advancing-farmers-right-repair). I assumed a US business with an experienced technician.
>
> Say "details" for the full report.
>
> **Next:** Call one local farmer and ask about their last tractor breakdown: brand, wait and bill (about 15 minutes).

## How it decides

| Verdict | When |
|---|---|
| **YES** | Independent sources show the problem, people already pay to solve it, and existing products leave a specific gap |
| **NO** | Sources show that a law or cost blocks entry, that the need is already well served, or that similar businesses closed or shrank for a reason that still holds |
| **NOT ENOUGH EVIDENCE** | Anything else, with what is missing and how to find out |

The idea is judged as you gave it. If only a changed version would work, that goes under "Next". Finding nothing never counts as a NO, and complaints alone never count as a YES. There is no numeric score, because it would look more exact than the evidence is.

## Limits

- **It is a first filter, not a decision.** Evidence comes from one short round of searching. Open the links that matter to you.
- **It judges the idea for anyone.** It doesn't know your skills, budget or contacts. The "what it takes to enter" part of the full report is there for you to judge that.
- **In Claude Code it knows the US best**, because the search tool there does.
- **Close calls can change between runs.** While the skill was being built, the to-do app moved between NO and NOT ENOUGH EVIDENCE.
- **Your idea goes to web search.** The skill is told to search for the market and to leave out names, figures and whatever makes the idea special. That is an instruction, not a guarantee, so keep real secrets out.

Each check makes at most six searches and opens at most three pages. In Claude Code it took about a minute and used roughly $0.30 to $0.40 worth of tokens at API prices. On a Claude subscription it counts against your plan's usage limits instead.

## Test results

December 2026, in Claude Code, with the current skill:

| Idea | Verdict |
|---|---|
| Independent repair service for modern farm tractors | YES (2 of 2 runs, and once from a Markdown file) |
| Childcare centre for parents who work night shifts | NO (5 of 5 runs) |
| Automatic payment reconciliation for small online shops | NO |
| Marketplace for reselling unused prescription medicines | NO |
| Simple to-do list app for busy people | NO |
| Fixed-price service to move small companies off VMware | NOT ENOUGH EVIDENCE |
| Recovering unpaid invoices for freelancers in Poland (asked in Polish) | NOT ENOUGH EVIDENCE |
| "An AI platform for businesses" | Asked which business and which problem |
| "A better Stripe" | Asked better at what, and for whom |

The tests check the search, page and length limits, that every link in an answer came from something the run really found, and that private details from a Markdown file stay out of the searches. They can't check that a verdict is right. Instructions hidden in web pages are covered by a rule in the skill but not by a test.

Other agents:

| Agent | What was checked |
|---|---|
| OpenCode | Full run with a free DeepSeek model, from a Markdown file |
| Codex, Gemini CLI | Installs, and the agent lists the skill. No full run |
| Antigravity | Installs into the folder its documentation names. No full run |
| Cursor, GitHub Copilot | The installer accepts them. Not checked further |

Run them yourself with Python 3 (this uses your plan):

```bash
python3 tests/run.py            # every idea
python3 tests/run.py repair     # one idea
```

## Development

Two other projects are included as git submodules:

- [i-have-adhd](https://github.com/ayghri/i-have-adhd) by Ayoub G. (MIT) has the writing rules that keep the justification short. The skill reads them on every check.
- [superpowers](https://github.com/obra/superpowers) by Jesse Vincent (MIT) is the set of skills this project was built with. You only need it to work on the project.

```bash
git clone --recurse-submodules https://github.com/andpushkin/i_have_idea
cd i_have_idea
claude --plugin-dir superpowers --plugin-dir .
```

In a clone made without `--recurse-submodules`, run `git submodule update --init` first.

## Licence

[MIT](LICENSE)
