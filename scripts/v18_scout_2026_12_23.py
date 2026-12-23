"""v18 (23 Dec 2026): weekly new-tool scout. 15 new tools, each with at least 3 real data points.
Sources scouted (past 7 days, 16-23 Dec 2026): Show HN (HN Algolia API, points > 15), trending GitHub repos (GitHub search API: repos created
since 1 Dec 2026 with many stars, topic:llm / topic:ai-agents / alternative), Product Hunt & X posts ("open source / free / cheaper alternative to ...").
Every price/free claim is from the vendor's own page or repo (deterministic snapshot dated 2026-12-23); stars, licence and last commit from
the GitHub API (repos/{owner}/{repo} and its newest default-branch commit) on 23 Dec 2026 IST; licence evidence from scripts/licenses.ts.
Benchmarks and speed claims are labelled as the authors' own numbers. No new alternatives page (no anchor gained 5 solid new alternatives)."""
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
FM = ["freemium", "open source"]

tool(
    "deskdive",
    "DeskDive",
    "https://lymvista.github.io/DeskDive/",
    "AI agent",
    "Open-source Rust alternative to OpenAI Skydive for Linux, macOS and Windows: a single 10-14 MB binary that watches your screen, listens by voice and runs desktop actions with any model or stdio MCP.",
    "Developers and desktop users on Linux, Mac or Windows who want fast, lightweight Skydive-style voice and screen control with any model",
    F,
    free("https://github.com/lymvista/DeskDive"),
    "Free and open source (Apache-2.0); bring your own model key (DeepSeek, Gemini Live, OpenAI) or run locally with Ollama",
    oss("https://github.com/lymvista/DeskDive", "Apache-2.0"),
    "Repo created 15 Dec 2026 and past 5,500 GitHub stars; also on Show HN (37 points). The authors report sub-6 ms screen capture in a single 10-14 MB Rust binary with instant physical takeover and local confirmation prompts before actions.",
    local=True,
)

tool(
    "divemakeup",
    "DiveMakeup",
    "https://dive.makeup",
    "AI agent",
    "Open-source Go alternative to OpenAI Skydive for macOS 14+, Windows and Linux: real-time voice guidance, click-through screen annotation, read-only mode by default, BYOK and MCP support.",
    "People who want a read-only-by-default desktop tutor and voice agent that annotates their screen without taking over unless allowed",
    F,
    free("https://github.com/web-casa/divemakeup"),
    "Free and open source (Apache-2.0); bring your own API key (Qwen, Gemini Live, OpenAI) or run locally with Ollama",
    oss("https://github.com/web-casa/divemakeup", "Apache-2.0"),
    "Repo created 17 Dec 2026 and past 1,350 GitHub stars. Built in Go (~30 MB binary) with click-through screen annotations so you can follow visual pointers while keeping control of your mouse and keyboard.",
    local=True,
)

tool(
    "skyfall",
    "Skyfall",
    "https://skyfallmac.github.io/",
    "AI agent",
    "Local-first macOS computer-use agent powered by Gemma and Apple Core AI: it reads your screen, plans locally and proposes the next desktop action without sending your screen data to the cloud.",
    "Mac users on Apple silicon who want on-device screen understanding and action proposals with zero cloud uploads",
    F,
    free("https://github.com/PycKamil/skyfall"),
    "Free and open source (MIT); runs locally on Apple silicon (downloads a 3.2 GB model during setup)",
    oss("https://github.com/PycKamil/skyfall", "MIT"),
    "Repo created 19 Dec 2026 and over 400 GitHub stars. Targets Apple silicon Macs on macOS 27 or later; keeps screen reading and planning on-device by downloading a 3.2 GB local model.",
    local=True,
)

tool(
    "jiwa",
    "Jiwa",
    "https://github.com/AryaBandhu/jiwa",
    "AI agent",
    "Open-source voice desktop agent and Skydive alternative for Windows and macOS that lets you open apps, click buttons and arrange windows by voice in Hindi, English or Hinglish.",
    "Windows and Mac users who want hands-free desktop control in Hindi, English or Hinglish",
    F,
    free("https://github.com/AryaBandhu/jiwa"),
    "Free and open source (MIT); desktop releases for Windows and macOS",
    oss("https://github.com/AryaBandhu/jiwa", "MIT"),
    "Repo created 17 Dec 2026 and over 430 GitHub stars. Triggered with 'Hey Jiwa', supporting scripted commands and real desktop actions across Windows and macOS.",
    local=True,
)

tool(
    "anydive",
    "AnyDive",
    "https://github.com/jd-opensource/AnyDive",
    "AI agent",
    "Open-source Anything-Use Agent framework from Joy Future Academy for real-time, interruptible voice control of computers, phones and robots.",
    "Builders and researchers creating real-time voice agents that can be interrupted mid-task across desktops, phones and hardware",
    F,
    free("https://github.com/jd-opensource/AnyDive"),
    "Free and open source (Apache-2.0); self-hosted framework, bring your own model or compute",
    oss("https://github.com/jd-opensource/AnyDive", "Apache-2.0"),
    "Repo created 17 Dec 2026 and near 750 GitHub stars. Focuses on full-duplex, interruptible voice interaction across computers, mobile devices and robotics.",
)

tool(
    "opentv",
    "OpenTV",
    "https://github.com/nexu-io/opentv",
    "AI video",
    "Open-source alternative to Higgsfield and LibTV: 200+ short drama and motion comic templates with 1-click remixable workflows built for coding agents like Claude Code, Codex and DeepSeek.",
    "Creators and agent builders producing short-form video dramas and motion comics without pricey closed-source video subscriptions",
    F,
    free("https://github.com/nexu-io/opentv"),
    "Free and open source (Apache-2.0); works with free local models or pay-as-you-go video model APIs",
    oss("https://github.com/nexu-io/opentv", "Apache-2.0"),
    "Repo created 14 Dec 2026 and over 2,200 GitHub stars. Requires Node.js 22.19+ and ships 200+ remixable short-drama and motion-comic templates designed to be driven by 20+ coding agents.",
)

tool(
    "explainer-video",
    "Explainer Video",
    "https://doorlessai.github.io/explainer-video/",
    "AI video",
    "Open-source agent skill for Claude Code, Codex, Antigravity and Cursor that recreates 100+ 3D and 2D animation styles (such as Vox, Kurzgesagt and 3Blue1Brown) in pure Three.js and Canvas code.",
    "Creators, educators and developers who want polished explainer animations rendered in code at zero AI video generation cost",
    F,
    free("https://github.com/doorlessai/explainer-video"),
    "Free and open source (MIT); renders Three.js and Canvas code locally at zero AI video cost",
    oss("https://github.com/doorlessai/explainer-video", "MIT"),
    "Over 5,400 GitHub stars; repo created 6 Dec 2026. Instead of paying per second for diffusion video, it equips coding agents to write deterministic Three.js and HTML5 Canvas scenes.",
    local=True,
)

tool(
    "omega",
    "Omega",
    "https://github.com/future-agi/omega",
    "AI agent",
    "Open-source framework from Future AGI for long-running, self-improving autonomous AI agents and coordinated agent teams.",
    "Engineering teams building multi-agent workflows that need to run long tasks and improve over time without vendor lock-in",
    F,
    free("https://github.com/future-agi/omega"),
    "Free and open source (Apache-2.0); bring your own model API keys or local endpoints",
    oss("https://github.com/future-agi/omega", "Apache-2.0"),
    "Over 2,800 GitHub stars; repo created 10 Dec 2026. Built to orchestrate long-horizon autonomous agents and multi-agent teams under an Apache-2.0 licence.",
)

tool(
    "all-uncensored-ai",
    "All Uncensored AI",
    "https://0xcodila.com/uncensored-ai/",
    "Local AI",
    "Free, open-source one-command installer that checks your computer or phone hardware, picks the best ranked uncensored local model, and installs and tunes it in Ollama for offline private chat.",
    "People who want an offline, private local AI on their own hardware without manually hunting for model quants or tuning Ollama flags",
    F,
    free("https://github.com/51bodila/all-uncensored-ai"),
    "Free and open source (MIT); runs offline on your own hardware via Ollama",
    oss("https://github.com/51bodila/all-uncensored-ai", "MIT"),
    "Over 8,400 GitHub stars; repo created 10 Dec 2026. Automatically benchmarks your device memory and GPU, selects a matching model, and configures Ollama in one command.",
    local=True,
)

tool(
    "bob",
    "Bob",
    "https://github.com/Bndrwe/bob",
    "Design",
    "Single-binary 1.16 MB 3D modeling, lighting and rendering engine built for AI agents, with zero external dependencies.",
    "Agent builders and developers who want AI agents to generate and render 3D scenes fast without installing heavy tools like Blender",
    F,
    free("https://github.com/Bndrwe/bob"),
    "Free and open source (MIT); single 1.16 MB binary with no dependencies",
    oss("https://github.com/Bndrwe/bob", "MIT"),
    "Repo created 18 Dec 2026 and over 3,100 GitHub stars. The author's own benchmarks report it runs 192x faster than Blender on average and up to 2.5x faster than Sculta, building a 384x192 sphere with 268 crater cuts in about 2 seconds.",
    local=True,
)

tool(
    "ontology-anything",
    "Ontology Anything",
    "https://goyodrive.com/",
    "Data analysis",
    "Open-source stateless Rust CLI, HTTP and gRPC engine that turns text, PDFs, Office docs, tables, images, audio and video into verified, schema-grounded ontologies with provenance for every fact.",
    "Teams and data engineers turning messy multimodal files into structured knowledge graphs (JSON-LD, Turtle, Neo4j, GraphML) with source citations",
    F,
    free("https://github.com/gogoymh/ontology-anything"),
    "Free and open source (Apache-2.0); stateless Rust CLI, HTTP and gRPC engine (bring your own LLM for extraction)",
    oss("https://github.com/gogoymh/ontology-anything", "Apache-2.0"),
    "Over 1,800 GitHub stars; repo created 6 Dec 2026. Extracts what it can deterministically with zero model calls, sends the remainder to an LLM, and ships 17 built-in strategies scored by the authors on 200 annotated documents across 7 languages.",
)

tool(
    "rust-blender-mcp",
    "Rust Blender MCP",
    "https://github.com/EL4CTEO/rust-blender-mcp",
    "Design",
    "Open-source Blender MCP server rewritten in Rust for fast AI-agent 3D scene control.",
    "3D artists and developers using coding or desktop agents to control Blender via Model Context Protocol without Python bridge lag",
    F,
    free("https://github.com/EL4CTEO/rust-blender-mcp"),
    "Free and open source (Apache-2.0); runs locally alongside Blender",
    oss("https://github.com/EL4CTEO/rust-blender-mcp", "Apache-2.0"),
    "Over 1,700 GitHub stars; repo created 3 Dec 2026. The author claims up to 20x-30x faster MCP tool calls into Blender compared with standard Python bridges.",
    local=True,
)

tool(
    "paperdraw",
    "PaperDraw",
    "https://github.com/xzx34/PaperDraw",
    "Design",
    "Open-source harness for drawing publication-ready research paper figures and tables, operated directly by coding agents such as Claude Code and Codex.",
    "Researchers and students using Claude Code or Codex to generate clean academic diagrams and tables",
    F,
    free("https://github.com/xzx34/PaperDraw"),
    "Free and open source (Apache-2.0); Python 3.10+ harness driven by your existing coding agent",
    oss("https://github.com/xzx34/PaperDraw", "Apache-2.0"),
    "Repo created 16 Dec 2026 and over 1,090 GitHub stars. Requires Python 3.10+ and includes native interfaces for Claude Code and Codex.",
)

tool(
    "chonk-cpp",
    "Chonk.cpp",
    "https://github.com/V3sr/chonk.cpp",
    "Local AI",
    "Open-source CUDA extensions for llama.cpp that cache active Mixture-of-Experts (MoE) weights in VRAM and overlap PCIe transfers with inference, letting large MoE models run on a single 12-32 GB GPU.",
    "Local LLM builders with a single consumer NVIDIA GPU who want fast inference on large MoE models without multi-GPU rigs",
    F,
    free("https://github.com/V3sr/chonk.cpp"),
    "Free and open source (MIT); runs locally on NVIDIA CUDA GPUs with Python 3.10+",
    oss("https://github.com/V3sr/chonk.cpp", "MIT"),
    "Repo created 18 Dec 2026, over 330 GitHub stars and 424 points on Show HN. The author reports 107.9 tok/s on a single RTX 3090 with Mistral 5 Nano (95B) by keeping hot experts in VRAM and streaming cold ones from system RAM.",
    local=True,
)

tool(
    "kilo-code",
    "Kilo Code",
    "https://kilo.ai/",
    "AI coding agent",
    "Open-source agentic engineering platform for VS Code, JetBrains, the CLI and Kilo Desktop: build and ship with 500+ models, BYOK or local inference, plus optional team governance.",
    "Developers and engineering teams wanting an open-source alternative to Cursor or Claude Code across VS Code, JetBrains and desktop",
    FM,
    paid("https://kilo.ai/pricing", 15, "monthly", has_free=True),
    "Free ($0/mo, BYOK, local or free models); Teams $15/user/mo (14-day Enterprise trial); Enterprise custom",
    oss("https://github.com/Kilo-Org/kilocode", "MIT"),
    "Over 28,300 GitHub stars; Kilo Desktop launched to general availability in Dec 2026. Supports 500+ models across 60+ providers at exact provider rates with no markup on the free plan.",
)

# ---- placements on existing anchors ----
A = {a["slug"]: a for a in db["anchors"]}


def add(rec, *slugs):
    cur = [x if isinstance(x, str) else x["slug"] for x in rec["alternatives"]]
    for s in slugs:
        assert s in T, s
        if s not in cur:
            rec["alternatives"].append(s)
    rec["contentUpdatedAt"] = D


placements = {
    "claude": ["deskdive", "divemakeup", "skyfall"],
    "manus": ["deskdive", "divemakeup", "jiwa", "anydive", "omega"],
    "runway": ["opentv", "explainer-video"],
    "kling": ["opentv"],
    "chatgpt": ["all-uncensored-ai"],
    "figma": ["bob", "rust-blender-mcp"],
    "perplexity": ["ontology-anything"],
    "claude-code": ["explainer-video", "paperdraw", "kilo-code"],
    "cursor": ["kilo-code"],
    "deepseek": ["chonk-cpp"],
}
for k, v in placements.items():
    add(A[k], *v)

json.dump(db, open("src/data/db.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(db["tools"]), "tools,", len(db["anchors"]), "anchors")
