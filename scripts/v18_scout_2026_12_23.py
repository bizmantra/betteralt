"""v18 (23 Dec 2026): weekly new-tool scout. 15 new tools, each with at least 3 real data points.
Sources scouted (past 7 days, 16-23 Dec 2026): Show HN (HN Algolia API, points > 10), trending GitHub repos (GitHub search API: repos created
since late Nov / mid Dec with high stars, topic:ai-agents, topic:llm, topic:mcp, "alternative" in description), public X posts via connectors/x
("open source / free / cheaper alternative to ...", "just launched / open sourced / I built ..."), and Product Hunt feed. Reddit JSON
(r/LocalLLaMA, r/selfhosted) returned HTTP 403 from our network, so no Reddit content is used.
Every price/free claim is from the vendor's own page or repo (deterministic snapshot taken today, data/snapshots/{slug}/2026-12-23.txt);
stars, licence and last commit from the GitHub API on 23 Dec 2026 IST; licence evidence from scripts/licenses.ts. Benchmarks and usage numbers
are labelled as the authors' or vendor's own claims.
gstack and Graphify are not week-old launches: both surged in X discussions this week and were missing from the catalogue. DeskDive (rejected
last week as a 1-day-old clone) is now 8 days old with 5,500+ stars, v0.4.0, Show HN coverage and active commits.
No new alternatives page this week: no unbuilt anchor reached 5 solid alternatives; new tools are placed on existing pages where they fit."""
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
    "deskdive",
    "DeskDive",
    "https://lymvista.github.io/DeskDive/",
    "AI agent",
    "Lightweight, open-source Rust alternative to OpenAI Skydive for Linux, macOS and Windows: gives any AI model or coding agent low-latency screen observation and mouse/keyboard control in one ~10–14 MB binary.",
    "Linux, macOS and Windows users who want a tiny native desktop-control agent with instant physical takeover and no Electron overhead",
    F,
    free("https://github.com/lymvista/DeskDive"),
    "Free and open source (Apache-2.0); bring your own model API key or local model",
    oss("https://github.com/lymvista/DeskDive", "Apache-2.0"),
    "Passed 5,500 GitHub stars (v0.4.0) with Show HN coverage and viral X threads this week. Runs as a single ~10–14 MB native Rust binary with no Electron shell and no CUDA requirement. Moving the physical mouse or pressing a key pauses execution immediately, and risky actions wait for a local Confirm click that external MCP clients cannot bypass. Authors report <6 ms screen capture and 10.74 ms Stop ack on X11 (authors' measurements).",
    local=True,
)

tool(
    "explainer-video",
    "Explainer Video",
    "https://doorlessai.github.io/explainer-video/",
    "AI video",
    "Free, open-source AI video generator that recreates the visual styles of 100+ popular YouTube 3D and animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown) in pure code, outputting 1080p MP4 with voice, captions and sound.",
    "Creators, educators and marketers who want polished animated explainer videos without paying per-minute AI video generation fees",
    F,
    free("https://github.com/doorlessai/explainer-video"),
    "Free and open source (MIT); renders scenes in pure code with no AI video API fees (uses your own coding agent or LLM)",
    oss("https://github.com/doorlessai/explainer-video", "MIT"),
    "Over 5,400 GitHub stars. Takes a single prompt, lets you choose from 100+ YouTube explainer visual styles and generates a finished 1080p MP4 with voiceover, captions and sound effects by writing scene code rather than calling pixel-diffusion video APIs.",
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
    "bob-3d",
    "Bob",
    "https://github.com/Bndrwe/bob",
    "Design",
    "Free, open-source 3D modeling, lighting and rendering engine built specifically for AI agents in a single 1.16 MB binary with no dependencies.",
    "Builders and designers who want AI agents to generate editable 3D models, renders and animations that also open cleanly in Blender",
    F,
    free("https://github.com/Bndrwe/bob"),
    "Free and open source (MIT); single 1.16 MB standalone binary with no external dependencies",
    oss("https://github.com/Bndrwe/bob", "MIT"),
    "Repo created 18 Dec 2026 and already past 3,100 GitHub stars. Designed for an agent loop: your coding agent writes a short Bob script, reads structured geometry and render checks that Bob sends back, fixes its own mistakes and outputs a 3D model, image or video. Files can be opened in Blender or other 3D tools for hand editing.",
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
    "opentv",
    "OpenTV",
    "https://github.com/nexu-io/opentv",
    "AI video",
    "Open-source, local-first alternative to Higgsfield and LibTV with 200+ templates and multi-agent workflows for creating short dramas and motion comics.",
    "Video creators and indie studios making vertical short dramas or motion comics who want local-first templates instead of locked SaaS credits",
    FS,
    free("https://github.com/nexu-io/opentv"),
    "Free and open source (Apache-2.0); local-first workspace using your own model API keys or local video models",
    oss("https://github.com/nexu-io/opentv", "Apache-2.0"),
    "Repo created 14 Dec 2026 and past 2,200 GitHub stars. Ships 200+ short drama and motion comic templates aimed at vertical formats (ReelShort, DramaBox, PineDrama, Hongguo), with MCP support and multi-agent story-to-video pipelines. Authors claim up to 10x lower AI video production costs compared to hosted platforms (authors' claim).",
    local=True,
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
    "chonk-cpp",
    "chonk.cpp",
    "https://github.com/V3sr/chonk.cpp",
    "Local AI",
    "Free, open-source local LLM inference engine for running 95B-parameter MoE models on a single 12–32 GB NVIDIA GPU by keeping hot experts in VRAM and the rest in system RAM.",
    "Local AI enthusiasts with a single consumer NVIDIA GPU who want fast inference on large Mixture-of-Experts models like Mistral 5 Nano (95B)",
    F,
    free("https://github.com/V3sr/chonk.cpp"),
    "Free and open source (MIT); runs locally on Windows or Linux with a CUDA-compatible NVIDIA GPU",
    oss("https://github.com/V3sr/chonk.cpp", "MIT"),
    "Hit Show HN this week (424 points, 122 comments); repo created 18 Dec 2026 with 335+ GitHub stars and v2.1.0 release. Author reports 107.9 tokens/sec on a single RTX 3090 running Mistral 5 Nano / NemoChonk 95B by caching hot MoE experts in VRAM and streaming the rest from system RAM (author's benchmark). Also supports Qwen4-35B-A3B.",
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
    "runway": ["explainer-video", "opentv", "lumreels"],
    "synthesia": ["explainer-video"],
    "kling": ["opentv"],
    "pika": ["opentv"],
    "opus-clip": ["lumreels"],
    "elevenlabs": ["caramel-2"],
    "murf": ["caramel-2"],
    "speechify": ["caramel-2"],
}.items():
    add(A[k], *v)

json.dump(db, open("src/data/db.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(db["tools"]), "tools,", len(db["anchors"]), "anchors")
