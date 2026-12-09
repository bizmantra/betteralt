"""v16 (9 Dec 2026): weekly new-tool scout. 13 new tools, each with at least 3 real data points.
Sources scouted (past 7 days, 2-9 Dec 2026): Show HN (HN Algolia API, points > 25), trending GitHub repos (GitHub search API, repos created
since 15-25 Nov with many stars, plus lookups of repos named in this week's X posts and Show HN), public X posts ("open source / cheaper /
free alternative to ...", "I built ... open source"), Product Hunt feed. Reddit JSON for r/LocalLLaMA and r/selfhosted returned 403 from our
network, so no Reddit content is used.
Every price/free claim is from the vendor's own page or repo (deterministic snapshot taken today, data/snapshots/{slug}/2026-12-09.txt);
stars, licence and last commit from the GitHub API (repos/{owner}/{repo} and its newest default-branch commit) on 9 Dec 2026 IST; licence
evidence from scripts/licenses.ts. Benchmarks and usage numbers are labelled as the authors' or vendor's own claims.
OpenWork, wacrm, Magic Patterns and guitarist.tools are not new launches: they surfaced on X, Product Hunt or Show HN this week and were
missing from the catalogue.
No new alternatives page this week: no anchor gained 5 solid alternatives. New tools are placed on existing pages where they fit."""
import json
D = "2026-12-09"
db = json.load(open("src/data/db.json")); T = {t["slug"]: t for t in db["tools"]}
R = {r["repo"].lower(): r for r in json.load(open("data/scout/2026-12-09-github-repos.json"))}

def oss(repo, lic, note=None, diff=None, spdx=None):
    r = R[repo.lower()]
    assert r["spdx"] == (spdx or lic) and not r["archived"], (repo, r)
    o = {"repo": repo, "stars": r["stars"], "license": lic, "licenseType": "open-source", "archived": False, "lastPush": r["lastCommit"][:10], "setupDifficulty": diff}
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

tool("openwork", "OpenWork", "https://openworklabs.com", "AI agent",
     "Free, open-source alternative to Claude Cowork and Codex: a desktop app for Mac, Windows and Linux where AI agents do real work on your own files, with any model and skills you can share with your team.",
     "People and teams who like the Claude Cowork idea but want to pick their own model, keep files local and share agent skills without per-seat lock-in", FM,
     paid("https://openworklabs.com/pricing", 10, "monthly"),
     "Free: open-source desktop app (MIT), bring your own keys, self-host free for up to 5 users; Team $10 per user/mo (unlimited users, SSO); Enterprise custom",
     oss("https://github.com/different-ai/openwork", "MIT", "MIT for everything outside the /ee folder (LICENSE file); the /ee folder uses the OpenWork Enterprise Edition licence, so GitHub reports NOASSERTION", spdx="NOASSERTION"),
     "Built on OpenCode and works with 50+ model providers, your own API key, a ChatGPT sign-in or any OpenAI-compatible server. About 24,700 GitHub stars. Skills, Claude-compatible plugins and MCP servers carry over from Claude Cowork, and one OpenWork MCP brings the same skills into Codex, Claude Code or Cursor. Optional add-ons on paid plans: a cloud computer per member ($50/mo) and managed models ($10 per user/mo). Surfaced in X posts this week as a Claude Cowork alternative.")
tool("keystone", "Keystone", "https://keystone.armstr.ng", "Local AI",
     "Free, open-source virtual AI Key and AI Port for UniFi Protect: run it on a computer you already have and Protect adopts it like Ubiquiti's hardware, adding plain-English search of your camera footage, event descriptions, face and licence plate recognition.",
     "UniFi Protect home and small-business users who want its AI search and detections, including on third-party cameras, without buying extra hardware", FS,
     free("https://keystone.armstr.ng"),
     "Free and open source (Apache-2.0), every feature included; runs on your own computer; optional vision model through Ollama or an API",
     oss("https://github.com/seeARMS/keystone", "Apache-2.0"),
     "Repo created 1 Dec 2026 and past 1,300 GitHub stars in a week. Search like 'red Tesla today' works on CPU with no extra setup; event descriptions need a vision model (local Ollama or an API). Pairs up to 10 HD third-party ONVIF cameras (Reolink, Amcrest, or Nest through Scrypted) for person, vehicle, animal and package detections. Unofficial community project by Colin Armstrong, not affiliated with Ubiquiti; the author reports testing on UniFi Protect 7.3 and 7.4. Also installs as a Home Assistant OS app.", local=True)
tool("zword", "Zword", "https://zword.to", "AI coding agent",
     "Free, open-source reverse-engineering engine built for AI agents and an alternative to Ghidra: it reads executables, libraries, firmware and app packages and decompiles them to readable C, with an MCP server your agent can query.",
     "Security researchers and developers who want Claude Code, Codex or another agent to analyse binaries quickly, with answers tied back to the original bytes", F,
     free("https://github.com/sai2fast/zword"),
     "Free and open source (Apache-2.0); two binaries (zword and zword-mcp) for Linux, macOS and Windows",
     oss("https://github.com/sai2fast/zword", "Apache-2.0"),
     "Repo created 7 Dec 2026 and past 1,400 GitHub stars within two days. One Rust binary with no JVM or Python. Authors' own benchmark: all functions in eight real binaries decompiled in 61 seconds versus 40 minutes for Ghidra 12.2 headless, and Zword's pseudocode preferred 53 to 33 (18 ties) in their function-by-function comparison. Every answer marks what was read from the file and what was inferred. Works inside IPSWs, APKs, IPAs and disk images. Surfaced on X this week.")
tool("openaeo", "OpenAEO", "https://github.com/wespreadjam/openaeo", "SEO",
     "Free, open-source answer-engine optimisation (AEO) skill and playbook: your coding agent audits how ChatGPT, Claude, Gemini, Perplexity, Copilot and Google AI talk about your product, then gives you a ranked fix list.",
     "Founders and marketers who want to know whether AI assistants recommend their product, without paying for an AI-visibility dashboard", F,
     free("https://github.com/wespreadjam/openaeo"),
     "Free and open source (MIT); no API keys, no paid tools and no dashboard; runs in your coding agent",
     oss("https://github.com/wespreadjam/openaeo", "MIT"),
     "Repo created 29 Nov 2026 and past 1,200 GitHub stars. Builds 20-30 buyer questions, runs them through Claude and gives a paste pack for the other assistants, then separates mentions, citations and real recommendations, checks what AI says about your prices against your live site, and checks robots.txt, schema and llms.txt for AI crawlers. Can draft fix pages and outreach emails. Published by Jam (spreadjam.com), whose team runs AEO audits for founders. Surfaced in X posts this week as a free alternative to Profound.")
tool("wacrm", "wacrm", "https://wacrm.tech", "Customer support",
     "Free, open-source WhatsApp CRM on the official WhatsApp Business API: one shared inbox for your team, contacts, sales pipelines, broadcasts and no-code automations, with AI-drafted replies on your own OpenAI or Anthropic key.",
     "Small businesses that sell or support customers on WhatsApp and want a team inbox and pipeline without per-seat CRM fees", FS,
     free("https://github.com/ArnasDon/wacrm"),
     "Free and open source (MIT); self-hosted, no per-seat fees; WhatsApp Business API and your AI provider bill you directly",
     oss("https://github.com/ArnasDon/wacrm", "MIT"),
     "About 3,900 GitHub stars. Data stays in your own Supabase project; built on Next.js. Roles for owner, admin, agent and viewer. An MCP server lets Claude, Cursor and other AI tools work the CRM, read-only by default. The project compares itself with Kommo, Trengo and Chatwoot on its site. Surfaced in X posts this week as an open-source alternative to Kommo, Trengo and WATI.")
tool("sculta", "Sculta", "https://github.com/wrong-nebula/sculta", "AI agent",
     "Free, open-source 3D modelling engine built for AI agents and a lighter alternative to headless Blender: agents describe parts in a short pipe language and get solid models, previews and drawings from one tiny binary.",
     "Developers and makers who have coding agents create 3D parts and want a fast, small tool instead of scripting a full Blender install", F,
     free("https://github.com/wrong-nebula/sculta"),
     "Free and open source (GPL-3.0); CLI, WASM (npx) and MCP server",
     oss("https://github.com/wrong-nebula/sculta", "GPL-3.0"),
     "Repo created 2 Dec 2026 and past 14,000 GitHub stars in a week. About 1.7 MB as a native binary or under 1 MB as WASM. Exports .glb, .obj and .stl, renders studio PNG previews and dimensioned SVG drawings. Authors' own benchmark against headless Blender 5.3: about 77-89x faster cold start, 3.49x fewer completion tokens across 12 models and a 95.5-100% pass rate versus 79.1%.")
tool("magic-patterns", "Magic Patterns", "https://www.magicpatterns.com", "Design",
     "AI design and prototyping canvas pitched as a Claude Design alternative: bring in your PRDs, codebase and design system, have its MagicOS design agent explore variants with your team, then hand the winner to your coding agent.",
     "Product teams, PMs and designers who prototype with AI and want designs that use their real components", ["freemium"],
     paid("https://www.magicpatterns.com/pricing", 20, "monthly"),
     "Free plan with monthly credits; Starter $20/mo (1,000 credits, unlimited team members); Business $100/mo (5,000 credits); Enterprise custom; 15% off billed annually",
     None,
     "MagicOS, its new design agent, launched on Product Hunt this week. Every plan has unlimited seats. Connects to GitHub and to Claude Code, Cursor and Codex over MCP; live multiplayer editing. The vendor says it is SOC 2 and ISO 27001 certified and used by 500,000+ teams (vendor claim).")
tool("frostbyte", "Frostbyte", "https://getfrostbyte.dev", "Project management",
     "Lightweight project tracker and Linear alternative built for software made with coding agents: tasks, releases and user feedback in one plan that Claude Code and Codex read and update over MCP.",
     "Solo developers and small teams who build with AI agents and want a simple tracker their agent can work from, with flat prices instead of per-seat fees", ["freemium"],
     paid("https://getfrostbyte.dev/pricing", 16, "monthly"),
     "Free $0 forever (1 project, 3 people, 250 tasks, 15 AI credits/mo); Indie $16/mo (5 projects); Studio $29/mo (unlimited projects); Business contact; 7-day free trial on Indie and Studio; flat prices, no per-seat fees",
     None,
     "On Show HN this week (53 points) as a lightweight Linear alternative for you and Claude Code. Includes a Frostbyte Agent, a public feedback portal with roadmap, and GitHub and Slack integrations on paid plans. Yearly billing saves up to 26%, per the pricing page.")
tool("clara", "Clara", "https://sherwinvishesh.github.io/clara/", "Project management",
     "Free, open-source project board for teams that work with coding agents: tickets are Markdown files in your repo, people use a CLI or web board, and agents claim tickets over MCP, work in their own git worktrees and hand in work for review.",
     "Software teams that want a Jira-style board their AI agents can use, with no server, database or account", F,
     free("https://github.com/sherwinvishesh/clara"),
     "Free and open source (Apache-2.0); runs in your repository with no server or account; no telemetry",
     oss("https://github.com/sherwinvishesh/clara", "Apache-2.0"),
     "Repo created 26 Nov 2026 and near 1,000 GitHub stars. Agents get 19 MCP tools to find the next ready ticket, claim it, ask a question and hand it in. A 'second brain' wiki of the project is kept by the agents and linked to tickets, docs and code; it writes hand-in summaries, sprint retros and daily standups. Install from npm (clara-ipm); needs Node 22+.")
tool("offlaneai", "OfflaneAI", "https://offlaneai.com", "Image editing",
     "Free set of 50 browser tools, 18 of them AI, that run on your own device so nothing is uploaded: remove backgrounds or objects, upscale and restore photos, split songs into vocals and instrumental, transcribe, fix grammar and more.",
     "Anyone who wants quick AI photo, audio and text fixes without sign-ups, credits, watermarks or sending files to a server", ["free"],
     free("https://offlaneai.com/"),
     "Free; no account, credits, watermarks or daily caps (runs in your browser)",
     None,
     "On Show HN this week (39 points). Models run on your graphics chip through WebGPU, or on the processor through WebAssembly when WebGPU is missing. The first run downloads a model, from about 25 MB for a portrait cut-out to about 650 MB for the writing tools. Uses openly licensed models such as Whisper and GFPGAN. The site says it may show a few ads in the future. Its own FAQ notes the small writing models slip on names, numbers and nuance.", local=True)
tool("editroom", "Editroom", "https://robbietilton.com/editroom", "Video editing",
     "Free, open-source video editor for Mac with an AI 'Magic' mode: type what you want, such as an intro montage from the best moments, and watch it get cut, alongside pro tools like colour grading, speed ramps and audio mixing.",
     "Mac creators who want a fast, free editor with AI cuts instead of a CapCut or Descript subscription", F,
     free("https://github.com/robbietilton/Editroom"),
     "Free and open source (MIT); Mac app; AI features use your Claude or ChatGPT plan, or Apple's on-device model",
     oss("https://github.com/robbietilton/Editroom", "MIT"),
     "Repo created 16 Nov 2026 and past 2,200 GitHub stars. A 7.5 MB app that the author says plays 4K in real time with no proxies. Every clip is transcribed so you can search what was said, cuts can land on the beat of your music, and one edit exports as vertical, square or portrait. Claude and ChatGPT can edit an open project over MCP with no API key. The Local option runs on Apple's on-device model with nothing sent anywhere.", local=True)
tool("guitarist-tools", "guitarist.tools", "https://guitarist.tools", "AI music",
     "Free, open-source guitar practice studio with an AI stem separator: split songs into parts and play along with synced tabs, plus practice routines, a tab builder and Neural Amp Modeler tones, in your browser or a desktop app.",
     "Guitarists who want practice tools, amp tones and AI stem splitting for play-along without subscriptions or uploads", F,
     free("https://github.com/Guitarist-Tools/guitarist.tools"),
     "Free and open source (MIT); runs locally in the browser or as a desktop app for macOS, Windows and Linux",
     oss("https://github.com/Guitarist-Tools/guitarist.tools", "MIT"),
     "On Show HN this week (190 points). Available in 11 languages. Stem separation (Songs Studio) is in the desktop app, which also adds low-latency USB audio and live amp, cab and 14-pedal play-through. Data stays on your device, with one-click JSON backup. About 210 GitHub stars.", local=True)
tool("minimail", "minimail", "https://github.com/riseandignite/minimail", "AI agent",
     "Free, open-source, keyboard-driven Mac mail client for several Gmail accounts that AI agents can use too: Claude summarises, drafts replies and tags mail with no API key, and Claude Code or Codex can search, read, send or leave drafts for you.",
     "People with several Gmail accounts who want a fast inbox their coding agent can work in, with mail kept on their own Mac", F,
     free("https://github.com/riseandignite/minimail"),
     "Free and open source (MIT); runs on your Mac with no minimail server, account or analytics",
     oss("https://github.com/riseandignite/minimail", "MIT"),
     "On Show HN this week (37 points); repo created 4 Dec 2026. Snooze, follow-up reminders when nobody replies, ten seconds to undo a send and one-click unsubscribe. Mail opens as plain text so senders can't see that you opened it. Early project with about 50 GitHub stars.")

# ---- placements ----------------------------------------------------------------------------------------------
A = {a["slug"]: a for a in db["anchors"]}; S = {s["slug"]: s for s in db["saas"]}
def add(rec, *slugs):
    cur = [x if isinstance(x, str) else x["slug"] for x in rec["alternatives"]]
    for s in slugs:
        assert s in T, s
        if s not in cur: rec["alternatives"].append(s)
    rec["contentUpdatedAt"] = D
for k, v in {"claude": ["openwork"], "figma": ["magic-patterns"], "capcut": ["editroom"], "descript": ["editroom"]}.items():
    add(A[k], *v)
add(S["trello"], "frostbyte", "clara"); add(S["zendesk"], "wacrm"); add(S["photoshop"], "offlaneai")
json.dump(db, open("src/data/db.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(db["tools"]), "tools,", len(db["anchors"]), "anchors")
