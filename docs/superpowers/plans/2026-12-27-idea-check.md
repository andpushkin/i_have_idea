# Idea check skill: implementation plan

**Goal:** a Claude Code plugin with one skill that takes a business idea and says, with evidence, whether it is worth pursuing.

**Spec:** [design](../specs/2026-12-27-idea-check-design.md)

**Global constraints:** at most six searches and three opened pages; never open G2; every fact linked; verdict is YES, NO or NOT ENOUGH EVIDENCE; no numeric score; no extra agents, keys, scripts or database at run time.

**Review focus:** a vague idea; an idea in another language; page text that gives orders; an idea with no evidence at all (must not become NO); links the skill never saw.

## Task 1: test runner and baseline
- [x] `tests/ideas.json`: test ideas with what each run must show
- [x] `tests/run.py [--baseline] [names...]`: runs each idea in a clean Claude Code session and checks the limits, the verdict line, and that every link came from a search result or an opened page
- [x] Run the baseline (no skill) and note what goes wrong

## Task 2: the skill
- [x] `skills/idea/SKILL.md`, fixing what the baseline got wrong
- [x] `.claude-plugin/plugin.json` and `marketplace.json`; `claude plugin validate .` passes
- [x] Run all ideas, some of them twice; read every answer; fix and rerun

## Task 3: publish
- [x] `README.md` with install, use, limits and the real test results; `LICENSE` (MIT)
- [ ] Create public `andpushkin/i_have_idea`, push, install from GitHub and run once
