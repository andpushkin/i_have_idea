# i_have_idea

**Find out if your business idea is worth pursuing, in about a minute.** No idea yet? It can find some for you.

It adds two skills to your AI agent. Both search the web and link to what they find.

## Start here

**1. Install it.** In Claude Code:

```bash
claude plugin marketplace add andpushkin/i_have_idea
claude plugin install i_have_idea@i_have_idea
```

Using Codex, Antigravity, Gemini CLI or Cursor? See [other agents](#other-agents).

**2. Start a new session, then paste this:**

```
/i_have_idea:idea a childcare centre for parents who work night shifts
```

If it asks for permission to search the web or open pages, allow it.

**3. Read the first line.** It says YES, NO or NOT ENOUGH EVIDENCE. The last line gives you one small next step.

## Use

| You want to | Type this |
|---|---|
| Check an idea | `/i_have_idea:idea <your idea>` |
| Check an idea from a file | `/i_have_idea:idea notes/my-idea.md` |
| Find ideas | `/i_have_idea:discover small wineries, about $5,000` |
| See the full report | `details` |

Plain words work too: *"is this idea any good: ..."* or *"find me a business idea for small wineries"*. Any language is fine.

To find ideas, name a sector or a kind of customer. A region and a budget are optional. Without them it looks worldwide and assumes a budget of up to about $10,000.

## What you get

**When you check an idea**

| Idea | Answer |
|---|---|
| Childcare for parents on night shifts | **NO.** Few children stay overnight, and fees don't seem to cover the staff |
| Moving small companies off VMware | **NOT ENOUGH EVIDENCE.** The pain is real, but others already do this |
| Independent tractor repair | **YES.** Long waits, paying customers, too few technicians |
| "An AI platform for businesses" | A question: which business, and which problem? |

<details>
<summary>See one whole answer</summary>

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

</details>

**When you look for ideas**

You get up to three leads. A lead is a starting point, not a proven idea, so check it next.

| Where to look | Answer |
|---|---|
| Small wineries, about $5,000 | **1 lead.** A pay-per-shipment wine club tool |
| Fintech, worldwide, low budget | **1 lead.** Clean QuickBooks entries for Wise currency conversions |
| Lighthouse keepers in Austria | **0 leads.** Nobody describes a problem |

[See all the examples](EXAMPLES.md)

## Before you trust it

- **It is a first filter, not a decision.** It does one short round of searching and doesn't know your skills or contacts. Open the links that matter: one test answer linked a true fact to the wrong article.
- **Answers can change.** Run close calls twice. One test idea got YES three times and NOT ENOUGH EVIDENCE once.
- **It misses things.** In Claude Code it knows the US best. Reddit rarely shows up, review sites often refuse to open, and some complaints are years old. Zero leads doesn't prove there is no opportunity.
- **Your idea goes to web search.** The skill is told to leave out names, figures and what makes the idea special, but that isn't guaranteed. Keep real secrets out.

## Time and cost

| | Time | Tokens, at API prices |
|---|---|---|
| Check an idea | about 1 minute | $0.30 to $0.40 |
| Find ideas | 1 to 3 minutes | $0.40 to $0.55 |

Measured in Claude Code. On a Claude subscription, this counts against your plan's usage limits instead.

## Other agents

Your agent needs a web search tool. No API keys to set up.

**1. Install it.** This needs [Node.js](https://nodejs.org) 22.20 or newer, and asks which agents to install for:

```bash
npx skills add andpushkin/i_have_idea -g --skill '*'
```

<details>
<summary>No Node.js? Copy the files instead</summary>

Most of these agents read this folder:

```bash
git clone https://github.com/andpushkin/i_have_idea
mkdir -p ~/.agents/skills && cp -r i_have_idea/skills/* ~/.agents/skills/
```

</details>

**2. Start a new session, then type:**

| Agent | Check an idea | Find ideas |
|---|---|---|
| Codex | `$idea <your idea>` | `$discover <where to look>` |
| Antigravity | `/idea <your idea>` | `/discover <where to look>` |
| Any other | *"is this idea any good: ..."* | *"find me a business idea for ..."* |

Outside Claude Code, the only full run so far was an idea check in OpenCode. For most others, only the install was tested. [Details](docs/how-it-works.md#test-results)

## More

- [How it decides, test results and development](docs/how-it-works.md)
- [MIT licence](LICENSE)

The short answers, and this page, use ideas from [i-have-adhd](https://github.com/ayghri/i-have-adhd) by Ayoub G.
