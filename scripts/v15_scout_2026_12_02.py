"""v15 (2 Dec 2026): weekly new-tool scout. 15 new tools, each with at least 3 real data points.
Sources scouted (past 7 days, 25 Nov - 2 Dec 2026): Show HN (HN Algolia API, points > 30), trending GitHub repos (GitHub search API,
created since 10-18 Nov with AI/agent/LLM terms, plus lookups of repos named in this week's X posts and Show HN), public X posts
("open source / cheaper / free alternative to ...", "I built ... open source"), Product Hunt feed. Reddit JSON for r/LocalLLaMA and
r/selfhosted returned 403 from our network, so no Reddit content is used.
Every price/free claim is from the vendor's own page or repo (deterministic snapshot taken today, data/snapshots/{slug}/2026-12-02.txt);
stars, licence and last push from the GitHub API (repos/{owner}/{repo}) on 2 Dec 2026 IST; licence evidence from scripts/licenses.ts.
AutoClip, Paca, Doop, GoModel, Kokon, WebBrain and kwant are not new launches: they surfaced on X or Show HN this week and were missing
from the catalogue.
No new alternatives page this week: no anchor gained 5 solid alternatives (GoModel's nearest anchor, OpenRouter/LiteLLM, has too few on
the site). New tools are placed on existing pages where they fit."""
import json
D = "2026-12-02"
db = json.load(open("src/data/db.json")); T = {t["slug"]: t for t in db["tools"]}
R = {r["repo"].lower(): r for r in json.load(open("data/scout/2026-12-02-github-repos.json"))}

def oss(repo, lic, note=None, diff=None, spdx=None):
    r = R[repo.lower()]
    assert r["spdx"] == (spdx or lic) and not r["archived"], (repo, r)
    o = {"repo": repo, "stars": r["stars"], "license": lic, "licenseType": "open-source", "archived": False, "lastPush": r["pushed"][:10], "setupDifficulty": diff}
    if note: o["licenseNote"] = note
    return o

def free(src):
    return {"summary": None, "fromUsdMonthly": None, "hasFreePlan": True, "verified": True, "sourceUrl": src, "lastChecked": D, "currency": None, "lastChangedAt": D}

def paid(src, frm, billing, has_free=True):
    return {"summary": None, "fromUsdMonthly": frm, "hasFreePlan": has_free, "verified": True, "sourceUrl": src, "lastChecked": D, "currency": "USD", "lastChangedAt": D, "fromBilling": billing}

def tool(slug, name, url, cat, desc, who, tags, pricing, summary, os_, note=None, local=False):
    assert slug not in T, slug
    p = dict(pricing); p["summary"] = summary
    t = {"slug": slug, "name": name, "url": url, "category": cat, "description": desc, "whoFor": who, "tags": tags, "pricing": p,
         "openSource": os_, "status": "active"}
    if local: t["runsLocally"] = True
    t.update({"firstPublished": D, "contentUpdatedAt": D, "notes": ({"summary": note} if note else {})})
    db["tools"].append(t); T[slug] = t

F = ["free", "open source"]; FS = F + ["self-hostable"]; FM = ["open source", "freemium", "self-hostable"]

tool("autoclip", "AutoClip", "https://zhouxiaoka.github.io/autoclip_intro/", "AI video editing",
     "Free, open-source alternative to OpusClip: drop in a link, a local video or a live-stream replay and it finds the best moments, follows the speaker, burns in captions, makes covers and exports vertical clips, all on your own computer.",
     "Podcasters, streamers and creators who want short clips for TikTok, Shorts and Reels without a clipping subscription", F,
     free("https://github.com/zhouxiaoka/autoclip"),
     "Free and open source (MIT); no subscription; bring your own AI key or run fully offline with Ollama or LM Studio",
     oss("https://github.com/zhouxiaoka/autoclip", "MIT"),
     "Over 20,000 GitHub stars. Desktop installers for Apple silicon Macs and Windows 10/11 with Python and FFmpeg bundled. Live Replay tab takes recordings from OBS, Twitch, YouTube, Kick and Discord; v1.6 adds an AI Style Cloner that copies a reference Short's captions and motion into a reusable template. Also runs as an MCP server for AI agents. Surfaced in X posts this week as a free OpusClip alternative.", local=True)
tool("paca", "Paca", "https://paca-ai.org", "Project management",
     "Free, self-hosted alternative to Jira, Trello, ClickUp and Monday where AI agents join the team as Scrum teammates: they sit on the board, pick up tasks and help write specs next to people.",
     "Teams who want a project board their AI agents can work on too, on their own server, with no per-seat fee", FS,
     free("https://github.com/Paca-AI/paca"),
     "Free forever and open source (Apache-2.0); every feature, no paid tiers; self-hosted",
     oss("https://github.com/Paca-AI/paca", "Apache-2.0"),
     "A non-profit, community-owned project: the README promises no Pro, Team or Enterprise edition and no features moved behind a paywall; sponsors cover infrastructure. Over 2,100 GitHub stars. Agents are assigned to sprints and update task status in real time; a plugin marketplace installs from the UI. Self-hosts on Docker Compose or Kubernetes. Surfaced in X posts this week.")
tool("doop", "Doop", "https://doop.design", "Design",
     "Open-source, multiplayer design canvas where people and AI agents design together live: Claude Code, Codex, Cursor, ChatGPT or any MCP client draws real HTML frames on the canvas while you watch.",
     "Designers, founders and product teams who want an agent-driven design canvas on the AI subscription they already pay for", FM,
     paid("https://doop.design/pricing", 20, "monthly"),
     "Doop Cloud free (every feature, unlimited canvases, bring your own agent, no AI credits to buy); Organization $20 per editor/mo; self-hosted Community free (AGPL-3.0); Enterprise licence custom; viewers, commenters and agents free",
     oss("https://github.com/doop-design/doop", "AGPL-3.0"),
     "Pitched as the open-source alternative to Paper.design. Has pages, clickable prototypes, live cursors, comments and a built-in Doop Agent that runs on each user's own ChatGPT subscription or API key. Imports Figma, Canva, PSD and websites, and exports or opens a GitHub pull request. Self-hosts with one docker compose command. About 2,500 GitHub stars; surfaced on X this week.")
tool("clipy", "Clipy", "https://clipy.online", "Screen recording",
     "Open-source, AI-native screen recorder and Loom alternative: record your screen and voice once, and people get a video while Claude Code, Codex or Cursor get the transcript, clicks and key frames they can act on.",
     "Developers, designers and support teams who send screen recordings to colleagues and want their AI agents to understand them too", FM,
     paid("https://clipy.online/pricing", 6, "annual"),
     "Clipy Local desktop app free (Apache-2.0); hosted: 7-day free trial (no card), Pro $72/yr ($9/mo billed monthly), Teams $72 per seat/yr (only people who record need a seat), Enterprise custom",
     oss("https://github.com/clipy-recorder/clipy", "Apache-2.0"),
     "Repo created 22 Nov 2026 and past 1,800 GitHub stars. A Claude Code plugin lets the agent watch a YouTube or Loom link or a local video and answer with timestamps; transcripts are made on your machine. Recordings are saved in AREC, an open Markdown-based format. Can migrate a whole Loom library on Pro. Apps for Mac, Windows, Chrome, iPhone and Android. Also on Product Hunt.")
tool("gomodel", "GoModel", "https://gomodel.enterpilot.io", "AI model access",
     "Open-source AI gateway written in Go and a LiteLLM alternative: one OpenAI- and Anthropic-compatible API in front of 30+ model providers, with caching, failover, budgets, rate limits and cost tracking.",
     "Developers and platform teams who route app traffic to several AI providers and want one self-hosted place to control spend and keys", FM,
     free("https://gomodel.enterpilot.io/pro"),
     "Free and open source (MIT), with no caps on requests, seats or nodes; GoModel Pro (prompt compression, OIDC SSO, founder support) is priced per company on a call, with a 21-day free trial",
     oss("https://github.com/ENTERPILOT/GoModel", "MIT"),
     "On Show HN this week (60 points). The author reports 145K+ Docker pulls and 45+ contributors since its April launch. Runs as one binary with a built-in admin dashboard; providers include OpenAI, Anthropic, Gemini, xAI, DeepSeek, Mistral, OpenRouter, Amazon Bedrock, Azure OpenAI and local Ollama or vLLM. The vendor claims 34x lower latency than LiteLLM in its own published benchmark.")
tool("opengame", "OpenGame", "https://github.com/nexu-io/opengame", "AI agent",
     "Free, open-source game agent that turns Claude Code, Codex, DeepSeek or another local coding agent into a game studio: start from a prompt or one of 25 playable templates and get code, art, music, voice and trailers.",
     "Indie developers, marketers and hobbyists who want to build and publish mini-games or playable ads with the coding agent they already use", F,
     free("https://github.com/nexu-io/opengame"),
     "Free and open source (Apache-2.0); bring your own agent and API keys; OpenDesign's hosted model plans are billed separately",
     oss("https://github.com/nexu-io/opengame", "Apache-2.0"),
     "By OpenDesign (nexu-io), the team behind OpenMotion. Repo created 25 Nov 2026 and past 4,600 GitHub stars within a week. Works with 22 local agents. Can publish to itch.io, Telegram and Chinese mini-game platforms, or export 9:16 playable ads for networks such as AppLovin, Google Ads, Unity, Meta and TikTok. Includes automated logic checks and headless playtesting.")
tool("kokon", "Kokon", "https://kokon.app", "Image editing",
     "Free, open-source alternative to Nano Banana and Photoshop's Generative Fill that runs on your own graphics card: brush an area, type the change, get the edit, and your photos never leave your computer.",
     "Photographers, designers and anyone who edits photos with AI but doesn't want to upload them or pay per edit", F,
     free("https://github.com/GabrieleLozupone/kokon"),
     "Free and open source (AGPL-3.0); runs on your own hardware, no account; about 12 GB of models downloaded on first run",
     oss("https://github.com/GabrieleLozupone/kokon", "AGPL-3.0"),
     "One installer for Windows, Mac and Linux picks an open model for your hardware. Needs an NVIDIA card with 8 GB of VRAM or more (AMD, Intel Arc and Apple silicon with 16 GB are in beta). Version 0.12 splits an image into layers you can move and exports a PSD. Can serve your phone over your own network, with no cloud. Every image is marked as AI-made in its file and with an invisible watermark.", local=True)
tool("open-artifact", "Open Artifact", "https://openartifact.net", "AI presentations",
     "Free, open-source way for any coding agent to make slide decks, UI designs, whiteboards, spreadsheets, dashboards and docs that open in a real local editor, where you can edit, comment and export.",
     "People who already use Claude Code, Codex, Cursor or Copilot and want them to produce editable decks and documents instead of loose files", F,
     free("https://github.com/JimLiu/open-artifact"),
     "Free and open source (Apache-2.0); runs on your machine with no account; uses your own agent or API key",
     oss("https://github.com/JimLiu/open-artifact", "Apache-2.0"),
     "By Jim Liu, formerly baoyu-design; the repo was created 17 Nov 2026 and has about 870 GitHub stars. Nine artifact types; slides export to PDF, PPTX, HTML and PNG. A 'Send to agent' button sends your comments back into the agent's session. Everything runs locally with no upload. Surfaced on X and GitHub trending this week.", local=True)
tool("open-net-worth", "Open Net Worth", "https://opennetworth.ai", "AI agent",
     "Free, self-hosted personal finance app with an AI agent that can actually work your books: a multi-currency ledger, budgets and investments it can update, with each change shown for your approval first.",
     "People who want an AI money manager for any country and currency, with their financial data kept on their own machine", FS,
     free("https://github.com/open-net-worth-ai/open-net-worth"),
     "Free and open source (AGPL-3.0); self-hosted; bring your Claude Code or Codex subscription, an API key or a local model",
     oss("https://github.com/open-net-worth-ai/open-net-worth", "AGPL-3.0"),
     "Positions itself as a self-hosted alternative to Claude and ChatGPT Personal Finance (both US-only through Plaid), Monarch Money and YNAB, with a YNAB import. Every agent tool has a permission level, and approval is the default. Sends daily briefings and Telegram alerts, and can place trades through your broker once you approve. No telemetry. Apps for macOS, Windows and Linux, or Docker. About 780 GitHub stars.")
tool("draftmux", "Draftmux", "https://draftmux.raine.dev", "AI writing assistant",
     "Free, open-source desktop editor for polishing the text your coding agent writes, such as pull request descriptions, issues and Slack updates, next to a live preview of how it will look.",
     "Developers who let Claude Code or pi draft their messages and want to edit them comfortably before they go out", F,
     free("https://github.com/raine/draftmux"),
     "Free and open source (MIT)",
     oss("https://github.com/raine/draftmux", "MIT"),
     "On Show HN this week (200 points). The first draft is written by a fork of your Claude Code or pi session, so it knows the context. Select a passage for rewordings, ask the agent for changes in chat, then tell your original agent 'done' and it uses the text as you left it. Previews for GitHub, Slack, rich text and plain text. Apple silicon Mac, Linux and Windows installers.")
tool("webbrain", "WebBrain", "https://webbrain.one", "AI agent",
     "Free, open-source browser extension that puts an AI agent beside your tabs: ask about the page, pull out data, or let it click, type and fill forms, using its default model, your own API key or a local model.",
     "People who want an AI helper in Chrome, Firefox or Edge, including those who want to keep browsing data on their own machine with a local model", F,
     free("https://github.com/webbrain-one/webbrain"),
     "Free and open source (GPL-3.0-or-later); default WebBrain Compass model needs no API key; or use your own key or a local model",
     oss("https://github.com/webbrain-one/webbrain", "GPL-3.0-or-later", "GPL-3.0-or-later (LICENSE file notice, WebBrain 33.0.0 and later); GitHub reports NOASSERTION because of the added notice", spdx="NOASSERTION"),
     "On Show HN this week (32 points) as a browser agent for local LLMs; about 1,800 GitHub stars. Works with Ollama, llama.cpp, LM Studio and vLLM, or OpenAI, Claude, Gemini, Grok and others. Three modes: Ask (read-only, the default), Act (clicks, types, fills forms) and Dev. Asks before consequential actions. Listed in the Chrome Web Store, Firefox Add-ons and Edge Add-ons.")
tool("openset-llm", "openset-llm", "https://github.com/opensetlabs/openset-llm", "Local AI",
     "Free, open-source engine that runs a 27B AI model on an ordinary CPU with 8 GB of RAM and no GPU, with an OpenAI-compatible server and a chat page.",
     "Developers and tinkerers who want a capable local model on hardware they already own, with no per-token fee", F,
     free("https://github.com/opensetlabs/openset-llm"),
     "Free and open source (MIT); runs on your own computer",
     oss("https://github.com/opensetlabs/openset-llm", "MIT"),
     "Repo created 13 Nov 2026 and past 3,000 GitHub stars. The authors measure 17-20 tokens a second for one user on an 8-core, 8 GB CPU machine, about 4x the next-fastest engine they tested. One command installs a prebuilt engine and a ~7.3 GB model. Needs Linux or WSL2 on an x86-64 CPU with AVX-512 or AVX2; there is also a container image.", local=True)
tool("kwant", "kwant", "https://kwant.si", "AI agent",
     "Free, self-hosted team of AI bots in one small download: bots share chats, hand work to each other and run on a schedule, risky steps wait for your OK, and a task only counts as done when a check passes.",
     "People and small teams who want always-on AI helpers for coding, inbox, shop or everyday tasks, on the Claude, Codex or Grok plans they already pay for", FS,
     free("https://github.com/alexsergivan/kwant"),
     "Free and open source (AGPL-3.0); self-hosted; use your Claude, Codex or Grok CLI or your own API keys",
     oss("https://github.com/alexsergivan/kwant", "AGPL-3.0"),
     "A single ~40 MB Rust binary with the web app inside; no telemetry and no sign-up. Desktop app for macOS, with Linux and Windows in beta, a server binary or Docker, and a phone web app. Work appears as cards on a Mission board that turn Verified only when kwant runs the check itself. Ready-made packs for coding, an online shop and an inbox. About 700 GitHub stars; v0.10.3 released 1 Dec.")
tool("pippin", "Pippin", "https://pippin.chat", "AI agent",
     "Free way to message your coding agents from your phone: tell Claude Code, Codex or Cursor to connect, scan a QR code, and answer its questions or approve steps when you are away from your desk.",
     "Developers who run long agent tasks and want to approve or reply from their phone without installing an app", ["free"],
     free("https://pippin.chat/agents.md"),
     "Free; no account and no app (runs in the browser)",
     None,
     "On Show HN this week (53 points). Messages are end-to-end encrypted with AES-256-GCM; the key stays in the part of the link after the #, which browsers never send to the server, so the relay sees only ciphertext. One command (npx -y pippin-chat) connects an agent. On iPhone, add it to the Home Screen for notifications. An agent can also send one question to someone else, such as a client, who answers with a tap.")

# ---- placements ----------------------------------------------------------------------------------------------
A = {a["slug"]: a for a in db["anchors"]}; S = {s["slug"]: s for s in db["saas"]}
def add(rec, *slugs):
    cur = [x if isinstance(x, str) else x["slug"] for x in rec["alternatives"]]
    for s in slugs:
        assert s in T, s
        if s not in cur: rec["alternatives"].append(s)
    rec["contentUpdatedAt"] = D
for k, v in {"opus-clip": ["autoclip"], "loom": ["clipy"], "figma": ["doop"], "manus": ["kwant"]}.items():
    add(A[k], *v)
add(S["trello"], "paca"); add(S["photoshop"], "kokon"); add(S["powerpoint"], "open-artifact")
json.dump(db, open("src/data/db.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(db["tools"]), "tools,", len(db["anchors"]), "anchors")
