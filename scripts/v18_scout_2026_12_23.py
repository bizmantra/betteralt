"""v18b (23 Dec 2026): add 10 unique new tools (deduplicated against cda5433) to src/data/db.json.
Snapshots and GitHub licence files for all 10 tools are already saved under data/snapshots/{slug}/2026-12-23.txt."""
import json

D = "2026-12-23"
db = json.load(open("src/data/db.json"))
T = {t["slug"]: t for t in db["tools"]}
R = {r["repo"].lower(): r for r in json.load(open("data/scout/2026-12-23-github-repos.json"))}


def oss(repo, lic, note=None, diff=None, spdx=None, kind="open-source"):
    r = R[repo.lower()]
    assert r["spdx"] == (spdx or lic) and not r["archived"], (repo, r)
    o = {
        "repo": repo,
        "stars": r["stars"],
        "license": lic,
        "licenseType": kind,
        "archived": False,
        "lastPush": r["lastCommit"][:10],
        "setupDifficulty": diff,
    }
    if note:
        o["licenseNote"] = note
    return o


def free(src):
    return {
        "summary": None,
        "fromUsdMonthly": None,
        "hasFreePlan": True,
        "verified": True,
        "sourceUrl": src,
        "lastChecked": D,
        "currency": None,
        "lastChangedAt": D,
    }


def paid(src, frm, billing, has_free=True):
    return {
        "summary": None,
        "fromUsdMonthly": frm,
        "hasFreePlan": has_free,
        "verified": True,
        "sourceUrl": src,
        "lastChecked": D,
        "currency": "USD",
        "lastChangedAt": D,
        "fromBilling": billing,
    }


def tool(slug, name, url, cat, desc, who, tags, pricing, summary, os_, note=None, local=False):
    assert slug not in T, slug
    p = dict(pricing)
    p["summary"] = summary
    t = {
        "slug": slug,
        "name": name,
        "url": url,
        "category": cat,
        "description": desc,
        "whoFor": who,
        "tags": tags,
        "pricing": p,
        "openSource": os_,
        "status": "active",
    }
    if local:
        t["runsLocally"] = True
    t.update({"firstPublished": D, "contentUpdatedAt": D, "notes": ({"summary": note} if note else {})})
    db["tools"].append(t)
    T[slug] = t


F = ["free", "open source"]
FS = F + ["self-hostable"]
FM = ["open source", "freemium"]

tool(
    "gstack",
    "gstack",
    "https://github.com/garrytan/gstack",
    "AI coding agent",
    "Free, open-source engineering workflow for Claude Code, Codex CLI and other coding agents that adds slash-command roles for planning, code review, real-browser QA and shipping PRs.",
    "Developers using Claude Code or Codex CLI who want structured review, browser QA and safety guards before shipping agent-written code",
    F,
    free("https://github.com/garrytan/gstack"),
    "Free and open source (MIT); runs inside Claude Code, Codex CLI or compatible coding agents with your own plan",
    oss("https://github.com/garrytan/gstack", "MIT"),
    "Built by Y Combinator President & CEO Garry Tan; over 145,000 GitHub stars and widely shared on X this week. Adds slash-command roles including /office-hours (pushes back on specs), /review (catches production bugs in local diffs), /qa (tests in a real browser) and /gstack-ship (runs the review panel, tests and opens the PR). Includes a guard against destructive commands and publishes public evals comparing models with and without gstack (author's evals).",
)

tool(
    "graphify",
    "Graphify",
    "https://graphify.com",
    "AI coding assistant",
    "Open-source codebase knowledge graph for coding agents and developers: maps code, docs and wikis into a queryable graph so Claude, Cursor and other agents trace dependencies without re-reading raw files every turn.",
    "Developers and engineering teams whose coding agents waste tokens or miss cross-repo dependencies on larger codebases",
    FM,
    paid("https://graphify.com/pricing", 10, "annual"),
    "Free ($0/mo for 1 developer: 3 repos, up to 25,000 nodes, 10 PR reviews/mo); Pro $10/mo billed yearly (unlimited repos and context, 400 PR reviews/day, 14-day free trial); Teams $20/seat/mo billed yearly (shared context, 700 PR reviews/day); Enterprise custom; open-source engine is Apache-2.0",
    oss("https://github.com/Graphify-Labs/graphify", "Apache-2.0"),
    "Over 164,000 GitHub stars; vendor reports 14.2M PyPI downloads and 15.2M repositories indexed (vendor claims). Works with Claude, Cursor, ChatGPT, Devin, VS Code and 15+ tools. Every answer links to a traceable path through code, docs and wikis rather than flat vector search. Surfaced in X coding-agent discussions this week.",
)

tool(
    "openultron",
    "OpenUltron",
    "https://github.com/codeWithNitish01/OpenUltron",
    "AI agent",
    "Free, open-source voice AI assistant for Windows and Android: ask questions out loud or turn on Pilot mode so it controls your PC mouse or phone touchscreen for you.",
    "Windows and Android users who want a $0 voice assistant that can both answer questions and operate apps on their PC or phone",
    F,
    free("https://github.com/codeWithNitish01/OpenUltron"),
    "Free and open source (Apache-2.0); bring your own model keys or run locally",
    oss("https://github.com/codeWithNitish01/OpenUltron", "Apache-2.0"),
    "Over 3,100 GitHub stars and actively updated through December 2026. Covers both Windows PCs and Android (Android APK v1.0.4-test available on GitHub Releases). Pilot mode lets the voice assistant click, type and navigate native desktop or mobile interfaces.",
    local=True,
)

tool(
    "sleepytoken",
    "sleepytoken",
    "https://github.com/erkamyaman/sleepytoken",
    "AI coding agent",
    "Free, open-source overnight builder that mines your notes, TODOs and past agent sessions and uses your leftover Claude, Codex or Gemini token quota to prototype ideas while you sleep.",
    "Developers on fixed AI coding subscriptions who leave unused quota on the table before reset and want overnight prototypes",
    F,
    free("https://github.com/erkamyaman/sleepytoken"),
    "Free and open source (MIT); spends the remaining quota of your existing Claude, Codex or Gemini plans",
    oss("https://github.com/erkamyaman/sleepytoken", "MIT"),
    "Over 2,500 GitHub stars. Reads your Claude, Codex and Gemini sessions alongside notes, TODO comments and issues, ranks recurring ideas and dispatches your coding agents overnight before your quota resets. Includes 'sleepytoken replay' to review what was built step by step.",
)

tool(
    "shift",
    "Shift",
    "https://github.com/chen9965/shift",
    "AI coding agent",
    "Open-source coding agent harness for Claude Code, Codex and local workspaces that runs competing patches in parallel and verifies them with independent contract tests.",
    "Engineers who want higher-confidence bug fixes from coding agents by pitting parallel patches against independent tests",
    F,
    free("https://github.com/chen9965/shift"),
    "Free and open source (MIT); works with your existing Claude Code, Codex or local model setup",
    oss("https://github.com/chen9965/shift", "MIT"),
    "Over 1,400 GitHub stars (v0.4.0 release with CLI, MCP server and Windows x64 build). Its Fast Arena runs three parallel jobs on the same bug so competing patches are separated by tests written from the specification alone, catching edge-case bugs that pass naive unit tests.",
)

tool(
    "owlr",
    "owlr",
    "https://open-vsx.org/extension/JJordan0C/owlr",
    "AI coding assistant",
    "Free, open-source editor extension for VS Code, Cursor and Antigravity IDE that lets you watch Claude Code, Codex and Gemini read files, type edits live and map what they build.",
    "Developers running autonomous coding agents who want live visibility into every file read, edit and shell command inside their IDE",
    F,
    free("https://github.com/JJordan0C/owlr-ai"),
    "Free and open source (MIT); installs from Open VSX or source in VS Code, Cursor and Antigravity IDE",
    oss("https://github.com/JJordan0C/owlr-ai", "MIT"),
    "Over 1,200 GitHub stars. Opens files at the exact lines your agent reads, replays its edits live behind a named cursor, streams shell commands in a visible terminal tab and maintains a live map of the project as the agent changes it.",
)

tool(
    "pdfctx",
    "pdfctx",
    "https://stanislavv01.github.io/pdfctx/",
    "AI agent",
    "Free, open-source MCP document retrieval server for PDF, Word, PowerPoint, HTML and Markdown that builds a section tree with page numbers and bounding boxes — with no LLM required at indexing time.",
    "Builders connecting Claude, Cursor or MCP agents to financial filings, slide decks and long documents without vector-DB indexing costs",
    FS,
    free("https://github.com/StanislavV01/pdfctx"),
    "Free and open source (MIT); local document indexing and search require no API key",
    oss("https://github.com/StanislavV01/pdfctx", "MIT"),
    "Over 1,100 GitHub stars. Parses PDF, Word, PowerPoint, HTML and Markdown into a structured section tree of paragraphs and tables with page and bounding-box coordinates. Authors report 97% accuracy on held-out FinanceBench questions in ~2 tool calls and 12k tokens per question, and ~50 ms local search finding the evidence page in top 10 for 84% of questions (authors' benchmarks).",
    local=True,
)

tool(
    "lumreels",
    "LumReels",
    "https://reels.lumtek.net",
    "AI video",
    "Free, open-source text-to-video generator in 160+ styles: AI codes animated HTML/SVG/WebGL scenes for your script and renders 9:16, 16:9, 4:3 or 3:4 MP4s with local voice-over and copyright-free music.",
    "Short-form video creators who want stylized vertical reels with zero copyright claims and local voice/music synthesis",
    F,
    free("https://github.com/lumtekvn/lumreels"),
    "Free and open source (MIT); voice-over and music synthesize locally on your machine",
    oss("https://github.com/lumtekvn/lumreels", "MIT"),
    "Nearly 1,000 GitHub stars. Generates code-driven animated scenes across 160+ visual styles (such as risograph poster, PS1 low-poly and long-exposure light trails) and renders directly to MP4. Synthesizes 8 music styles and ~30 sound effects locally with no licensed audio, plus local Kokoro voice-over for English and Vietnamese.",
    local=True,
)

tool(
    "caramel-2",
    "Caramel-2",
    "https://github.com/naklecha/caramel-2",
    "AI voice",
    "Free, open-source 1.1B-parameter text-to-speech model that runs completely offline on Apple Silicon Macs, producing natural speech with laughter, hesitation and stutters.",
    "Mac users and indie builders who want expressive, human-sounding voice generation offline with commercial-use rights and no ElevenLabs bill",
    F,
    free("https://github.com/naklecha/caramel-2"),
    "Free and open source (Apache-2.0, commercial use allowed); runs offline on Apple Silicon Macs",
    oss("https://github.com/naklecha/caramel-2", "Apache-2.0"),
    "Released 16 Dec 2026 and already past 840 GitHub stars. 1.1B-parameter TTS model weights are hosted on Hugging Face (naklecha/caramel-2) with two English voices (male and female) and 16 demo clips on cloudy.so/caramel. Designed to run locally on a MacBook with Apple Silicon.",
    local=True,
)

tool(
    "whiteboard",
    "Whiteboard",
    "https://whiteboard.build/",
    "AI coding assistant",
    "AI code review for 10,000-line pull requests: turns large PRs into visual, interactive RFCs with architecture diagrams, semantic diffs and auditable coding-agent session traces.",
    "Engineering teams reviewing large AI-generated pull requests who need architecture maps and agent-prompt evidence instead of raw diffs",
    ["freemium", "mcp"],
    paid("https://whiteboard.build/pricing", 20, "monthly"),
    "Free ($0 for organizations under 5 people: up to 4 seats, 100 Devbot reviews/mo, unlimited MCP reviews with your own agent); Team $20/user/mo (free until Jan 31; unlimited seats, 100 Devbot reviews/mo or bring your own Anthropic/Gemini/OpenAI-compatible key); Open source $0 forever for public open-source repos",
    None,
    "YC W26; launched on Show HN this week (69 points, 38 comments). Turns pull requests into clickable architecture diagrams and visual walkthroughs that zoom down to code diffs, links design decisions back to the coding agent's prompts/traces and syncs comments with GitHub via its GitHub App or MCP.",
)

# ---- placements ----------------------------------------------------------------------------------------------
A = {a["slug"]: a for a in db["anchors"]}


def add(rec, *slugs):
    cur = [x if isinstance(x, str) else x["slug"] for x in rec["alternatives"]]
    for s in slugs:
        assert s in T, s
        if s not in cur:
            rec["alternatives"].append(s)
    rec["contentUpdatedAt"] = D


for k, v in {
    "claude-code": ["gstack", "graphify", "sleepytoken", "shift", "owlr"],
    "cursor": ["graphify", "owlr", "whiteboard"],
    "github-copilot": ["whiteboard"],
    "devin": ["shift"],
    "runway": ["lumreels"],
    "opus-clip": ["lumreels"],
    "elevenlabs": ["caramel-2"],
    "murf": ["caramel-2"],
    "speechify": ["caramel-2"],
}.items():
    add(A[k], *v)

json.dump(db, open("src/data/db.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(db["tools"]), "tools,", len(db["anchors"]), "anchors")
