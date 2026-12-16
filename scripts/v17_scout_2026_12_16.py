"""v17 (16 Dec 2026): weekly new-tool scout. 12 new tools, each with at least 3 real data points.
Sources scouted (past 7 days, 8-16 Dec 2026): Show HN (HN Algolia API, points > 15), trending GitHub repos (GitHub search API: repos created
since 20 Nov - 1 Dec with many stars, topic:llm / topic:ai-agents, "alternative" in the description), public X posts ("open source / free /
cheaper alternative to ...", "just launched / I built ... open source"), Product Hunt feed. Reddit JSON and RSS for r/LocalLLaMA and
r/selfhosted returned 403/404/429 from our network, so no Reddit content is used.
Every price/free claim is from the vendor's own page or repo (deterministic snapshot taken today, data/snapshots/{slug}/2026-12-16.txt);
stars, licence and last commit from the GitHub API (repos/{owner}/{repo} and its newest default-branch commit) on 16 Dec 2026 IST; licence
evidence from scripts/licenses.ts. Benchmarks and usage numbers are labelled as the authors' or vendor's own claims.
Hermes Agent, Eigent and MRNote are not new launches: they surfaced on X or GitHub trending this week and were missing from the catalogue.
No new alternatives page this week: OpenAI Skydive (the week's most-cloned product) is a ChatGPT feature, not a tool in the catalogue, and no
existing anchor gained 5 solid alternatives. New tools are placed on existing pages where they fit."""
import json
D = "2026-12-16"
db = json.load(open("src/data/db.json")); T = {t["slug"]: t for t in db["tools"]}
R = {r["repo"].lower(): r for r in json.load(open("data/scout/2026-12-16-github-repos.json"))}

def oss(repo, lic, note=None, diff=None, spdx=None, kind="open-source"):
    r = R[repo.lower()]
    assert r["spdx"] == (spdx or lic) and not r["archived"], (repo, r)
    o = {"repo": repo, "stars": r["stars"], "license": lic, "licenseType": kind, "archived": False, "lastPush": r["lastCommit"][:10], "setupDifficulty": diff}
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

tool("freefall", "Freefall", "https://freefall.run", "AI agent",
     "Free, open-source alternative to OpenAI Skydive: a voice and screen agent for your Mac that watches the screen, listens while you talk and clicks and types for you, with any model you choose.",
     "Mac users who want to run their computer by voice like Skydive without a ChatGPT Pro plan, using their own model or a local one", F,
     free("https://github.com/walidboulanouar/freefall"),
     "Free and open source (MIT); bring your own model key, your ChatGPT plan through the Codex CLI, or a local model",
     oss("https://github.com/walidboulanouar/freefall", "MIT"),
     "Repo created 15 Dec 2026, the day after OpenAI launched Skydive, and past 9,000 GitHub stars within a day. Works with OpenAI, Anthropic, Gemini, OpenRouter, Ollama, LM Studio or any OpenAI-compatible server. Simple commands such as 'scroll down' or 'open Safari' run in about a millisecond with no model call. Asks before sending, deleting, paying or typing a password; pressing Esc twice stops everything. Speech can stay on your Mac through a local Whisper server, and an MCP server lets Claude Code, Codex or Cursor use it. macOS 14+; Windows and Linux builds are in preview and the Mac app is not yet signed by Apple.", local=True)
tool("opensky", "Opensky", "https://saadkamal.github.io/opensky/", "AI agent",
     "Free, open-source AI desktop agent and Skydive alternative for macOS, Windows and Linux: tell it what to do by voice or text and it opens apps, points to buttons, clicks, scrolls and types across windows.",
     "Windows and Linux users (and Mac users without ChatGPT Pro) who want Skydive-style voice control of their computer, including fully offline", F,
     free("https://github.com/saadkamal/opensky"),
     "Free and open source (MIT); built-in commands and local models have no API fees; hosted models are billed by their provider",
     oss("https://github.com/saadkamal/opensky", "MIT"),
     "Repo created 14 Dec 2026 and past 1,100 GitHub stars. Mac and Windows downloads are signed, and Apple notarised the Mac app. Use ChatGPT through Codex, stream your screen to Gemini Live, or run offline with a vision model in Ollama plus Whisper for voice. Built-in commands work with no account or API key. Its README publishes per-hour cost estimates for each hosted model and says its own scroll-speed test can't be compared directly with OpenAI's.", local=True)
tool("lumo-code", "Lumo Code", "https://proton.me/lumo/code", "AI coding agent",
     "Proton's open-source, privacy-first coding agent for the terminal: it reads your project, edits files, runs commands and tests and shows every change for review, using Proton's Lumo models, Anthropic or OpenAI, or a local model.",
     "Developers who want a Claude Code-style agent but care where their code goes, including teams in Europe", ["freemium", "open source"],
     paid("https://proton.me/lumo/pricing", None, "monthly"),
     "Lumo Code: Free with your own API key or a local model through Ollama or LM Studio; Lumo's own models need a Lumo API key (through Lumo Ultra, Lumo business plans or Proton Visionary); Ultra $49.99/mo; Ultra billed yearly $39.99/mo; includes $50 a month API credit",
     oss("https://github.com/ProtonLumo/lumo-code", "GPL-3.0", "GPL-3.0 client; Proton says it can't yet be built from this repo because some crates sit in Proton's internal registry, so for now you run Proton's prebuilt binary"),
     "Launched by Proton on 10 Dec 2026 for macOS, Windows and Linux. Proton says requests to Lumo models are encrypted on your computer, processed in Switzerland and the EU with no logs and never used for training (company claim); other providers' policies apply when you pick their models. Plan mode explores without editing; every session gets a signed record you can check with 'lumo verify'. Reads AGENTS.md and CLAUDE.md, connects to MCP servers (GitHub, Slack, Sentry, Proton Mail) and works as the agent in Zed. About 250 GitHub stars.")
tool("sakana-code", "Sakana Code", "https://sakana.ai/code", "AI coding agent",
     "Open-source coding agent from Japan's Sakana AI, built for its Fugu Max model, which hands each step to a pool of expert models: a desktop app for Mac and a CLI for macOS and Linux that work in your repo with three permission modes.",
     "Developers who want to try a different coding harness alongside Claude Code or Codex, especially for Japanese-language and business work", F,
     paid("https://sakana.ai/code", None, "unknown"),
     "App and CLI free (core and CLI Apache-2.0); model usage is pay-as-you-go on the Sakana API Platform; eligible accounts get $10 in launch credits, per Sakana AI",
     oss("https://github.com/SakanaAI/SakanaCode", "Apache-2.0"),
     "Released in December 2026; also launched on Product Hunt this week. Choose Fugu Max for everyday coding or Namazu for Japanese-language and business tasks through the same API. Runs locally under your account in the project you open. Worth knowing: Sakana's own FAQ says that under the API terms, inputs and outputs may be used by default to train models, and some requests may go to other model providers. About 175 GitHub stars.")
tool("grad", "Grad", "https://gradiated.com", "AI model access",
     "Open-source post-training stack for developers: turn your production LLM traces into small models (100M-27B parameters) that do one job well, using tested recipes for things like model routers and decision models, trained locally, on your own Kubernetes or in Gradiated's cloud.",
     "Developers paying frontier-model prices for narrow, repetitive AI tasks who want a cheaper, faster model they own", F,
     free("https://github.com/Gradiated/grad"),
     "Free and open source (MIT); run it locally or self-host on Kubernetes; Gradiated's hosted training and inference are billed separately (see pricing)",
     oss("https://github.com/Gradiated/grad", "MIT"),
     "On Show HN this week (222 points). The authors claim small models trained on the right context often beat frontier models on narrowly scoped tasks at 100-1,000x lower cost. The CLI estimates a run's cost before you start and can cap spend. In beta, so APIs and recipes may change. Gradiated's site says the brand is owned by PostHog. About 1,100 GitHub stars.")
tool("ace-music-flash", "ACE Music V1 Flash", "https://acemusic.ai", "AI music",
     "Free text-to-song model and app that runs on your own computer: whole songs up to 10 minutes, sung in 30 languages or instrumental, streamed while they are written, a local alternative to Suno.",
     "Creators and musicians who want AI songs without a Suno-style subscription or credit limits, on hardware they already own", ["free", "open source"],
     free("https://github.com/ACE-Music/ACE-Music-V1-Flash"),
     "Free; code open source (Apache-2.0); model weights under the ACE Music v1 Flash Community License Agreement; runs locally",
     oss("https://github.com/ACE-Music/ACE-Music-V1-Flash", "Apache-2.0", "Apache-2.0 covers the source code; the model weights use the separate ACE Music v1 Flash Community License Agreement"),
     "Repo created 11 Dec 2026 and past 2,700 GitHub stars. Runs on Apple silicon, NVIDIA, AMD, Vulkan or CPU, down to an 8 GB laptop GPU. The authors' own numbers: first audio after 4.4 s on an RTX 5090 and 10.7 s on an M5 Max, a 3 min 40 s song finished in 55 s, and the top SongBench score of the open-weight models on WildSongBench (6.582 vs 6.494 for YuE2). They also say the hosted ACE Music v1 tops the Artificial Analysis vocal leaderboard.", local=True)
tool("mrnote", "MRNote", "https://mr-note.com", "AI workspace",
     "AI workspace pitched as an alternative to Notion, Miro and Microsoft Office: notes, a canvas, databases and real Word, Excel, PowerPoint and PDF files side by side, edited together live, with AI to draft, rewrite, summarise or turn a document into slides.",
     "People and small teams who juggle notes, whiteboards and Office files and want one free workspace that keeps .docx, .xlsx and .pptx intact", ["free", "open source"],
     free("https://mr-note.com/en/pricing"),
     "Free to use in the browser and as a desktop app for Mac, Windows and Linux; editors open source (AGPL-3.0); developer embedding priced separately (see pricing)",
     oss("https://github.com/mrnote-ai/MRNote", "AGPL-3.0", "AGPL-3.0 covers the editors, workspace front-end, desktop shell and MCP server; the desktop app's component that opens Office files with sign-in and AI is a free download from Releases"),
     "About 3,200 GitHub stars; repo created 2 Dec 2026. Opens and exports .docx, .xlsx, .pptx and PDF in the same format, and the desktop app keeps working offline. An MCP server lets Claude, ChatGPT, Cursor and Codex create, edit and export documents and spreadsheets. Developers can embed the editors in their own apps.")
tool("openwaka", "OpenWaka", "https://openwaka.com", "AI agents",
     "Source-available AI employee for your team and an alternative to Viktor: hire 'Waka' where your team works, connect your apps, and it does the work and delivers results, asking for approval before anything hard to undo.",
     "Small teams that like the AI-employee idea but want to self-host it for one team without a per-team subscription", ["free", "self-hostable", "source-available"],
     free("https://github.com/openwaka/openwaka"),
     "Free to self-host for one team (no licence fee); hosting and model usage cost extra; a hosted version is available at openwaka.com",
     oss("https://github.com/openwaka/openwaka", "OpenWaka License (modified Apache-2.0)", "Apache-2.0 plus conditions: hosting more than one team in a deployment needs a commercial licence, and the Waka logo and copyright notices must stay in the frontend. Not OSI-approved.", spdx="NOASSERTION", kind="source-available"),
     "Launched this week (repo created 14 Dec 2026, about 130 GitHub stars) and widely shared on X as an open-source Viktor alternative. One AI employee per team rather than one bot per person: skills, docs, files and connected apps are set up once for everyone, while each member's conversations stay private. Sending, posting, deleting, paying and recurring tasks wait for a member's approval. Can be deployed on Vercel or with Docker Compose.")
tool("hermes-agent", "Hermes Agent", "https://hermes-agent.nousresearch.com", "AI agent",
     "Free, open-source personal AI agent from Nous Research that learns as you use it: it writes and improves its own skills, remembers across sessions, runs scheduled jobs and lives in your terminal, Telegram, Discord, Slack, WhatsApp or Signal, with any model.",
     "People who want an always-on agent they control, on their own machine or a cheap server, without being tied to one AI company", FS,
     free("https://github.com/NousResearch/hermes-agent"),
     "Free and open source (MIT); use any model: Nous Portal, OpenRouter, OpenAI or your own endpoint, billed by that provider",
     oss("https://github.com/NousResearch/hermes-agent", "MIT", "MIT licence; the LICENSE file adds a notice that forks must not reuse Nous Research's Google OAuth client credentials, so GitHub reports NOASSERTION", spdx="NOASSERTION"),
     "About 273,000 GitHub stars; v1.0.4 released on 14 Dec 2026. Built-in cron scheduler for daily reports or weekly audits in plain English, delivered to any chat app. Spawns subagents for parallel work. Runs locally, in Docker, over SSH or on serverless backends (Modal, Daytona, Vercel Sandbox) that sleep when idle. Has a desktop app as well as a full terminal interface. Surfaced in X posts this week as an open-source alternative.")
tool("eigent", "Eigent", "https://www.eigent.ai", "AI agent",
     "Open-source alternative to Claude Cowork: a desktop app for Mac, Windows and Linux where a team of AI agents works through multi-step tasks in parallel, with built-in browser and terminal tools, MCP connectors and any model.",
     "People and teams who want Claude Cowork-style agents on their own machine with their own keys or local models, free", FM,
     paid("https://www.eigent.ai/pricing", 19.99, "monthly"),
     "Free with your own API keys or local models; Plus $19.99/mo (2,000 task credits); Pro $99.99/mo (10,000 task credits); 7-day free trial; Teams coming soon; Enterprise custom",
     oss("https://github.com/eigent-ai/eigent", "Apache-2.0"),
     "About 16,000 GitHub stars. Built on the CAMEL-AI multi-agent research project. Spaces keep each project's files and work together; automations run tasks on a schedule or trigger; remote control lets you check in from a browser or phone. Paid plans add Claude, Grok and other hosted models. The vendor says 10% of every subscription goes to the open-source community (company claim). Surfaced in X posts this week as a free Claude Cowork alternative.")
tool("droidpod", "DroidPod", "https://hyunseob.github.io/droidpod/", "AI agent",
     "Free, open-source app that gives your AI agent a real phone: install one APK on a spare Android and it becomes a remote MCP server, so your agent can open native apps, read the screen and reply to notifications, with no PC and no root.",
     "Tinkerers who want Claude or another MCP agent to use phone-only apps such as WhatsApp or booking apps, on a spare Android", F,
     free("https://github.com/HyunSeob/droidpod"),
     "Free and open source (MIT); needs a spare Android 9+ phone and a Tailscale account",
     oss("https://github.com/HyunSeob/droidpod", "MIT"),
     "Repo created 10 Dec 2026 and near 400 GitHub stars. The MCP server runs on the phone itself over HTTPS with OAuth, so your computer can be off; Pause and Revoke All buttons cut access. A notification webhook can forward alerts from chosen apps. Early release: the author says device testing so far covers one phone, and the README asks you to review what an agent can access before pairing.")
tool("no-slop-ui", "No Slop UI", "https://no-slop-ui.dev", "Design",
     "Free, open-source design and review skill for Claude Code, Codex, Cursor and OpenClaw that catches generic 'AI slop' in dashboards, forms and tables, giving your agent concrete rules, a checklist and a PASS / REVISE / ESCALATE verdict.",
     "Builders who ship UIs made by coding agents and want them clearer and more usable without hiring a designer", F,
     free("https://github.com/LeoStehlik/no-slop-ui"),
     "Free and open source (MIT); installs as a skill in your coding agent",
     oss("https://github.com/LeoStehlik/no-slop-ui", "MIT"),
     "On Show HN this week (217 points, 144 comments). The site shows a before-and-after release queue: at 1280 x 800 the first draft fits three complete cards and the redesign shows all eight releases. Checks screens at phone, tablet and desktop widths and flags clipped content, missing states and decoration that competes with the task. You can also use the rules with a copy-paste prompt and no install. About 210 GitHub stars.")

# ---- placements ----------------------------------------------------------------------------------------------
A = {a["slug"]: a for a in db["anchors"]}; S = {s["slug"]: s for s in db["saas"]}
def add(rec, *slugs):
    cur = [x if isinstance(x, str) else x["slug"] for x in rec["alternatives"]]
    for s in slugs:
        assert s in T, s
        if s not in cur: rec["alternatives"].append(s)
    rec["contentUpdatedAt"] = D
for k, v in {"claude": ["eigent"], "claude-code": ["lumo-code", "sakana-code"], "suno": ["ace-music-flash"], "notion-ai": ["mrnote"], "manus": ["hermes-agent", "openwaka"]}.items():
    add(A[k], *v)
add(S["word"], "mrnote"); add(S["powerpoint"], "mrnote")
json.dump(db, open("src/data/db.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(db["tools"]), "tools,", len(db["anchors"]), "anchors")
