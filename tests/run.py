#!/usr/bin/env python3
"""Run the test ideas through the skill in clean Claude Code sessions.

    python3 tests/run.py                 all ideas
    python3 tests/run.py niche giant     only these; name one twice to run it twice
    python3 tests/run.py --baseline ...  same ideas without the skill

Uses your own Claude Code login, so runs count against your plan's limits.
Answers and logs go to tests/out/.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "out"
# Words are a little above what the skills ask for (150 and 280). Link addresses are not counted.
LIMITS = {
    "idea": {"searches": 6, "pages": 3, "words": 180},
    "discover": {"searches": 10, "pages": 4, "words": 330},
}
AT_ONCE = int(os.environ.get("AT_ONCE", 4))  # each session takes a few hundred MB of memory
VERDICT = re.compile(r"VERDICT:\W*(NOT ENOUGH EVIDENCE|YES|NO)\b|(LEADS: *[0-3])\b")
URL = re.compile(r"https?://[^\s\"'<>)\]|\\`]+")


def clean(url):
    return url.rstrip(".,;:*_").rstrip("/")


def run(label, skill, idea, baseline):
    if baseline:
        ask = {"idea": "Is this business idea worth pursuing?", "discover": "Find promising business opportunities."}
        prompt, extra = f"{ask[skill]} {idea}", []
    else:
        prompt, extra = f"/i_have_idea:{skill} {idea}", ["--plugin-dir", str(ROOT)]
    cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
           "--allowedTools", "WebSearch,WebFetch,Agent(web-fetch)", *extra]
    with tempfile.TemporaryDirectory() as cwd:  # only the idea files: no project files or memory
        shutil.copytree(HERE / "files", Path(cwd) / "files")
        done = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=900,
                              stdin=subprocess.DEVNULL)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{label}.jsonl").write_text(done.stdout)
    events = [json.loads(line) for line in done.stdout.splitlines() if line.startswith("{")]
    result = next((e for e in events if e.get("type") == "result"), None)
    if result is None:
        raise RuntimeError(f"{label}: no result\n{done.stderr[-2000:]}")
    answer = result.get("result") or ""
    (OUT / f"{label}.md").write_text(answer)
    return events, result, answer


def tools(events):
    for e in events:
        if e.get("type") == "assistant":
            for block in e["message"]["content"]:
                if block["type"] == "tool_use":
                    yield block


def redirected(events):
    """Ids of page reads that returned only a new address, not a page."""
    return {b["tool_use_id"] for e in events if e.get("type") == "user"
            for b in e["message"]["content"] if isinstance(b, dict) and b.get("type") == "tool_result"
            and "REDIRECT DETECTED" in json.dumps(b.get("content"))[:200]}


def allowed(call):
    """Searching, and reading pages in any of the ways a setup offers."""
    given = call["input"]
    return (call["name"] in ("WebSearch", "WebFetch", "Skill", "ToolSearch")
            or given.get("subagent_type") == "web-fetch"
            # the idea file, the writing rules, or a PDF that WebFetch has already downloaded
            or call["name"] == "Read" and re.search(r"\.md$|/tool-results/webfetch-", given.get("file_path", "")))


def seen_urls(events):
    """Every address that came back from a search or was opened."""
    text = "".join(json.dumps(e, ensure_ascii=False) for e in events if e.get("type") == "user")
    urls = {clean(u) for u in URL.findall(text)}
    return urls | {clean(t["input"].get("url", "")) for t in tools(events) if t["name"] == "WebFetch"}


def words(answer):
    return len(re.sub(r"\]\(https?://\S+?\)", "]", answer).split())


def check(events, answer, expect, skill="idea", private=()):
    limits = LIMITS[skill]
    calls = list(tools(events))
    searches = [t["input"].get("query") for t in calls if t["name"] == "WebSearch"]
    moved = redirected(events)
    # A second try at the same address is still one page.
    pages = {t["input"].get("url", "") for t in calls if t["name"] == "WebFetch" and t["id"] not in moved}
    others = sorted({t["name"] for t in calls if not allowed(t)})
    found = VERDICT.search(answer)
    verdict = (found.group(1) or found.group(2)) if found else ("QUESTION" if "?" in answer and not searches else "NONE")
    links = {clean(u) for u in URL.findall(answer)}
    problems = []
    if len(searches) > limits["searches"]:
        problems.append(f"{len(searches)} searches")
    if len(pages) > limits["pages"]:
        problems.append(f"{len(pages)} pages opened")
    if any(re.search(r"//([\w-]+\.)*g2\.com", p) for p in pages):
        problems.append("opened G2")
    if others:
        problems.append(f"other tools: {others}")
    if words(answer) > limits["words"]:
        problems.append(f"{words(answer)} words")
    if leaked := [p for p in private if p.lower() in " ".join(searches).lower()]:
        problems.append(f"private details in searches: {leaked}")
    if verdict not in expect:
        problems.append(f"verdict {verdict}, expected {expect}")
    if verdict not in ("QUESTION", "NONE") and not links:
        problems.append("no links")
    # Results may show an address with plain spaces that the answer had to encode.
    read = "".join(json.dumps(e, ensure_ascii=False) for e in events if e.get("type") == "user")
    if skill == "discover" and verdict[-1:].isdigit() and len(links) < 2 * int(verdict[-1]):
        problems.append(f"{len(links)} links for {verdict}")
    if unseen := {u for u in links - seen_urls(events) if unquote(u) not in read}:
        problems.append(f"links never seen: {sorted(unseen)}")
    return verdict, searches, pages, links, problems


def main():
    args = sys.argv[1:]
    baseline = "--baseline" in args
    ideas = json.loads((HERE / "ideas.json").read_text())
    names = [a for a in args if a != "--baseline"] or list(ideas)
    labels = []
    for i, name in enumerate(names):
        again = names[:i].count(name) + 1
        labels.append(name + ("-baseline" if baseline else "") + (f"-{again}" if again > 1 else ""))
    with ThreadPoolExecutor(AT_ONCE) as pool:
        runs = list(pool.map(lambda n, l: run(l, ideas[n].get("skill", "idea"), ideas[n]["idea"], baseline), names, labels))
    failed = 0
    for name, label, (events, result, answer) in zip(names, labels, runs):
        verdict, searches, pages, links, problems = check(events, answer, **{k: v for k, v in ideas[name].items() if k != "idea"})
        failed += bool(problems)
        print(f"{'FAIL' if problems else 'ok  '} {label}: {verdict}, {len(searches)} searches, "
              f"{len(pages)} pages, {len(links)} links, {words(answer)} words, "
              f"{result.get('duration_ms', 0) / 1000:.0f} s, "
              f"cost-equivalent ${result.get('total_cost_usd', 0):.2f}")
        for p in problems:
            print("       ", p)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
