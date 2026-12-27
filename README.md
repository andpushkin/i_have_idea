# i_have_idea

Two AI agent skills for business ideas, both working from real evidence on the web:

- **idea** checks an idea you have and tells you whether it is worth pursuing.
- **discover** finds ideas for you, starting from problems that customers complain about.

They work in [Claude Code](https://claude.com/claude-code), Codex, Antigravity, Gemini CLI, Cursor, OpenCode and other agents that support skills.

The check answers **YES**, **NO** or **NOT ENOUGH EVIDENCE** with a short justification: at most five points with links, and one small next step. If the idea is too vague to check, it asks one question instead. Discovery returns up to three leads, or none if it finds no real problem.

## Install

**Claude Code**

```bash
claude plugin marketplace add andpushkin/i_have_idea
claude plugin install i_have_idea@i_have_idea
```

**Codex, Antigravity, Gemini CLI, Cursor, OpenCode, GitHub Copilot and others** (needs [Node.js](https://nodejs.org) 22.20 or newer)

```bash
npx skills add andpushkin/i_have_idea -g --skill '*'
```

It asks which agents to install for. To name one yourself, add for example `-a codex` or `-a antigravity`.

**Without Node.js:** copy the skills to the folder that most of these agents read.

```bash
git clone --recurse-submodules https://github.com/andpushkin/i_have_idea
mkdir -p ~/.agents/skills && cp -r i_have_idea/skills/* ~/.agents/skills/
```

Then start a new session. There are no API keys to set up, but your agent needs a web search tool.

## Use

| Agent | Check an idea | Find ideas |
|---|---|---|
| Claude Code | `/i_have_idea:idea <idea>` | `/i_have_idea:discover <where to look>` |
| Codex | `$idea <idea>` | `$discover <where to look>` |
| Antigravity | `/idea <idea>` | `/discover <where to look>` |
| Any of them | *"is this idea any good: ..."* | *"find me a business idea for small wineries"* |

`<idea>` can be:

- **a description:** `independent repair service for modern farm tractors`
- **a path to a Markdown file:** `notes/my-idea.md`

`<where to look>` is a sector or a kind of customer, with a region and a budget if you like. Plain words and options both work:

- `small wineries, about $5,000`
- `--sector=fintech --region=Poland --budget=low`
- nothing at all: it then picks three kinds of small business itself

Without a region it looks worldwide. Without a budget it assumes a low one: one or two people and up to about $10,000.

Write in any language and the answer comes back in it. Say **"details"** afterwards for the full report. It uses the evidence already found, so it needs no new searches.

## Examples

| You ask | You get |
|---|---|
| A childcare centre for parents who work night shifts | **NO.** Few children stay overnight, and fees don't seem to cover the staffing |
| Moving small companies off VMware for a fixed price | **NOT ENOUGH EVIDENCE.** The pain is real, but others already do this and no gap was found |
| A Markdown file about a tractor repair service | **YES.** Long waits, paying customers, too few technicians |
| "An AI platform for businesses" | A question: which business, and which problem? |

This is a whole answer, unedited, from December 2026:

> **VERDICT: YES** (confidence: medium)  
> Farmers face long repair waits, already pay independents, and there aren't enough technicians.
>
> 1. **Problem:** Real for US farmers (country assumed). [MPR](https://www.mprnews.org/story/2026/12/02/lack-of-workers-to-fix-complex-farm-machines-causes-shortage-backlog) reports a technician shortage and backlog.
> 2. **Money:** Farmers pay both dealers and independents. One [cost guide](https://swivl.tech/cost-guide/farm-equipment-repair/conroe-tx) estimates $110-$160 per hour for field work in Conroe, Texas.
> 3. **Gap:** Capacity. [Reuters](https://sg.finance.yahoo.com/news/fewer-u-tractor-dealerships-raise-101314105.html) describes a farmer whose only nearby independent shop quoted a three-week wait.
> 4. **Biggest risk:** Locked software. An [FTC settlement](https://www.dtnpf.com/agriculture/web/AG/equipment/article/2026/07/08/ftc-orders-deere-open-repair-tools) opens Deere's tools to independents, but some engine-computer functions await third-party approval. Deere's shop licence reportedly costs $5,995 a year (page unknown).
> 5. **Not checked:** Local demand, other brands' tool costs, and whether the court approved the settlement.
>
> Say "details" for the full report.
>
> **Next:** Call one crop farmer with an out-of-warranty tractor and ask what their last breakdown cost in days and dollars (about 15 minutes).

And this is what discovery gives:

| You ask | You get |
|---|---|
| Small wineries, about $5,000 | **1 lead.** A pay-per-shipment wine club tool for tiny wineries on Square |
| `--global --sector=fintech --budget=low` | **1 lead.** Clean QuickBooks entries for Wise currency conversions |
| Lighthouse keepers in Austria | **0 leads.** Nobody describes a problem, and hardly anyone does the job |

**[See all the examples](EXAMPLES.md)**, including the winery search from first question to final check, and the full reports you get by saying "details".

## How it decides

| Verdict | When |
|---|---|
| **YES** | Independent sources show the problem, people already pay to solve it, and existing products leave a specific gap |
| **NO** | Sources show that a law or cost blocks entry, that the need is already well served, or that similar businesses closed or shrank for a reason that still holds |
| **NOT ENOUGH EVIDENCE** | Anything else, with what is missing and how to find out |

The idea is judged as you gave it. If only a changed version would work, that goes under "Next". Finding nothing never counts as a NO, and complaints alone never count as a YES. There is no numeric score, because it would look more exact than the evidence is.

Discovery works the other way round. It looks for complaints first, then for who pays and what is missing. A lead needs:

| Point | Rule |
|---|---|
| **Problem** | Always needs a source: at least two customers of the kind you would sell to, or one request that others joined |
| **Money** and **Gap** | At least one needs a source. The other may be marked "Unproven" |
| **First version** | Must fit the budget. Its cost is an estimate, marked as an assumption |

A lead is a starting point, not a verdict. Each answer ends with lead 1 as one sentence, ready to paste into the idea check. The winery lead got NOT ENOUGH EVIDENCE there, because the check found a rival with no monthly fee.

## Limits

- **It is a first filter, not a decision.** Evidence comes from one short round of searching. Open the links that matter to you.
- **It judges the idea for anyone.** It doesn't know your skills, budget or contacts. The "what it takes to enter" part of the full report is there for you to judge that.
- **In Claude Code it knows the US best**, because the search tool there does.
- **Close calls can change between runs.** In testing, one idea got YES in three runs and NOT ENOUGH EVIDENCE in a fourth. If a decision matters, run it again.
- **A link can be wrong.** One test answer credited a true fact to the wrong article. The skill now has a rule against that, but open the links you rely on.
- **Discovery often finds little.** Reddit rarely shows up in the results, and review sites such as Capterra often refuse to open. Narrow or non-English searches can end with no leads. That doesn't prove there is no opportunity.
- **Complaints can be old.** Some leads rest on threads from years ago. The answer should say so under "Not checked".
- **Your idea goes to web search.** The skill is told to search for the market and to leave out names, figures and whatever makes the idea special. That is an instruction, not a guarantee, so keep real secrets out.

A check makes at most six searches and opens at most three pages. In Claude Code it took about a minute and used roughly $0.30 to $0.40 worth of tokens at API prices. Discovery makes at most ten searches and opens at most four pages: one to three minutes, and roughly $0.40 to $0.55. On a Claude subscription it counts against your plan's usage limits instead.

## Test results

December 2026, in Claude Code. The idea check, last changed in version 0.2.1:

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

Two other projects are included as git submodules:

- [i-have-adhd](https://github.com/ayghri/i-have-adhd) by Ayoub G. (MIT) has the writing rules that keep the justification short. The idea check reads them every time.
- [superpowers](https://github.com/obra/superpowers) by Jesse Vincent (MIT) is the set of skills this project was built with. You only need it to work on the project.

```bash
git clone --recurse-submodules https://github.com/andpushkin/i_have_idea
cd i_have_idea
claude --plugin-dir superpowers --plugin-dir .
```

In a clone made without `--recurse-submodules`, run `git submodule update --init` first.

## Licence

[MIT](LICENSE)
