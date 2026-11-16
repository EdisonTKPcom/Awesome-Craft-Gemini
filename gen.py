#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = '2026-11-16'
ACTIVE_SINCE = '2026-10-17'

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft Gemini"
SLUG = "Awesome-Craft-Gemini"
TAGLINE = "A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling."
SVG = "craft-gemini.svg"
SVG_ALT = "Pixel-art desk with an open notebook, a chat terminal and stacked source tiles, labelled CRAFT GEMINI"
LEAD = "Open-source tools can now cover a large part of a Gemini workflow: official CLIs and Gen AI SDKs, cookbooks and demos, the Agent Development Kit, Genkit, community plugins, and open-source alternatives to NotebookLM's notebook and podcast features. Google NotebookLM itself is a hosted product and is not open source. Unofficial libraries that automate NotebookLM or Gemini Notebook wrap undocumented interfaces, can break without notice, and are flagged below. Every GitHub entry below was checked on 2026-11-16. Check each project's licence before you send it data or an API key."
LICENCE_NOTE = "Read each project licence before you use it with the Gemini API or a NotebookLM-style workflow. Unofficial NotebookLM libraries may wrap undocumented interfaces and can break without notice. NotebookLM itself is not open source."

C = [
    (
        "Official CLIs",
        None,
        [
            (
                "Gemini API CLI",
                "google-gemini/gemini-api-cli",
                "Experimental, stateless command-line interface for the Gemini API, intended so that an existing coding agent or script with shell access can choose a model, generate an asset, analyse a file or launch a managed agent.",
            ),
            (
                "Gemini CLI",
                "google-gemini/gemini-cli",
                "Open-source terminal agent for Gemini. The README states that this CLI is maintained for enterprise Gemini Code Assist workflows on Google Cloud, that free individual access and Google AI Pro and Ultra plans moved to Antigravity CLI on 18 June 2026, and that it is not tuned for the Gemini 4 series.",
            ),
            (
                "LLM",
                "simonw/llm",
                "Command-line tool and Python library for accessing large language models, including plugins for many providers.",
            ),
            (
                "LLM Gemini plugin",
                "simonw/llm-gemini",
                "Plugin for the LLM command-line tool that adds API access to Google's Gemini family of models.",
            ),
        ],
    ),
    (
        "Official SDKs",
        None,
        [
            (
                "Google Gen AI Python SDK",
                "googleapis/python-genai",
                "Official Python SDK for integrating Google generative models into applications. It supports the Gemini Developer API and Gemini Enterprise Agent Platform APIs.",
            ),
            (
                "Google Gen AI SDK for .NET",
                "googleapis/dotnet-genai",
                "Official .NET SDK for integrating Google generative models into applications. It supports the Gemini Developer API and Gemini Enterprise Agent Platform APIs, and is built for net8.0 and netstandard2.0.",
            ),
            (
                "Google Gen AI SDK for Go",
                "googleapis/go-genai",
                "Official Go SDK for integrating Google generative models into applications. It supports the Gemini Developer API and Gemini Enterprise Agent Platform APIs.",
            ),
            (
                "Google Gen AI SDK for Java",
                "googleapis/java-genai",
                "Official Java SDK for the Gemini Developer API and Gemini Enterprise Agent Platform APIs.",
            ),
            (
                "Google Gen AI SDK for JavaScript",
                "googleapis/js-genai",
                "Official TypeScript and JavaScript SDK for building applications powered by Gemini. It supports both the Gemini Developer API and Gemini Enterprise Agent Platform, formerly Vertex AI.",
            ),
            (
                "LangChain Google",
                "langchain-ai/langchain-google",
                "Central repository of Google integrations for LangChain, including langchain-google-genai for the Gemini API, langchain-google-vertexai for Vertex AI, and langchain-google-community for other Google products.",
            ),
            (
                "Vertex AI SDK for Python",
                "googleapis/python-aiplatform",
                "Python SDK for Gemini Enterprise Agent Platform, formerly known as Vertex AI, a managed platform for data science and machine learning. The README warns of an upcoming rebrand of the agentengines module.",
            ),
        ],
    ),
    (
        "Legacy SDKs",
        None,
        [
            (
                "Deprecated Gemini Android SDK",
                "google-gemini/deprecated-generative-ai-android",
                "Legacy Android SDK for Gemini. The repository is archived and the README directs developers to the unified Firebase SDK. This snapshot last saw a push on 2025-05-14.",
            ),
            (
                "Deprecated Gemini Dart SDK",
                "google-gemini/deprecated-generative-ai-dart",
                "Legacy Dart and Flutter SDK for Gemini. The repository is archived and the README directs developers to the unified Firebase SDK. This snapshot last saw a push on 2025-04-17.",
            ),
            (
                "Deprecated Gemini JavaScript SDK",
                "google-gemini/deprecated-generative-ai-js",
                "Legacy JavaScript SDK for Gemini. The repository is archived and the README directs developers to the new unified Google Gen AI SDK. This snapshot last saw a push on 2025-08-08.",
            ),
            (
                "Deprecated Gemini Python SDK",
                "google-gemini/deprecated-generative-ai-python",
                "Legacy Python SDK formerly published as google-generativeai. The repository is archived and the README directs developers to the new unified Google Gen AI SDK. This snapshot last saw a push on 2025-12-16.",
            ),
            (
                "Deprecated Gemini Swift SDK",
                "google-gemini/deprecated-generative-ai-swift",
                "Legacy Swift SDK for Gemini. The repository is archived and the README directs developers to the unified Firebase SDK. GitHub reports no licence file. This snapshot last saw a push on 2026-05-15.",
            ),
            (
                "Generative AI docs",
                "google/generative-ai-docs",
                "Former documentation repository for Google generative AI. The README says the repository is deprecated and no longer maintained, and points readers to ai.google.dev and the Gemini and Gemma cookbooks. This snapshot last saw a push on 2026-01-26.",
            ),
        ],
    ),
    (
        "Cookbooks, samples and demos",
        None,
        [
            (
                "Gemini API cookbook",
                "google-gemini/cookbook",
                "Structured learning path of hands-on tutorials and practical examples for the Gemini API, with quick starts, feature guides and links to end-to-end demo repositories.",
            ),
            (
                "Gemini API quickstart",
                "google-gemini/gemini-api-quickstart",
                "Python Flask starter app for getting started with the Gemini API and its multimodal capabilities. This snapshot last saw a push on 2025-04-14.",
            ),
            (
                "Gemini fullstack LangGraph quickstart",
                "google-gemini/gemini-fullstack-langgraph-quickstart",
                "Full-stack starter for building agents with Gemini and LangGraph, using a React frontend and a LangGraph-powered backend. This snapshot last saw a push on 2025-06-18.",
            ),
            (
                "Generative AI on Google Cloud",
                "GoogleCloudPlatform/generative-ai",
                "Sample code, notebooks and sample apps that demonstrate how to use, develop and manage generative AI workflows on Google Cloud with Gemini.",
            ),
            (
                "Live API web console",
                "google-gemini/live-api-web-console",
                "React-based starter app for using the Gemini Live API over a WebSocket. This snapshot last saw a push on 2025-10-14.",
            ),
            (
                "Starter applets",
                "google-gemini/starter-applets",
                "Source for Google AI Studio starter apps, a collection of small apps that demonstrate interactive Gemini experiences and can also run standalone. The repository is archived. This snapshot last saw a push on 2025-02-04.",
            ),
        ],
    ),
    (
        "Agent Development Kit",
        None,
        [
            (
                "ADK docs",
                "google/adk-docs",
                "Documentation source for Agent Development Kit, an open-source, code-first toolkit for building, evaluating and deploying AI agents.",
            ),
            (
                "ADK for Go",
                "google/adk-go",
                "Open-source, code-first Go toolkit for building, evaluating and deploying AI agents. ADK is described as model-agnostic and deployment-agnostic, while being optimised for Gemini.",
            ),
            (
                "ADK for Java",
                "google/adk-java",
                "Open-source, code-first Java toolkit for building, evaluating and deploying AI agents.",
            ),
            (
                "ADK for JavaScript",
                "google/adk-js",
                "Open-source, code-first TypeScript toolkit for building, evaluating and deploying AI agents.",
            ),
            (
                "ADK for Kotlin",
                "google/adk-kotlin",
                "Open-source, code-first Kotlin toolkit for building, evaluating and deploying AI agents.",
            ),
            (
                "ADK for Python",
                "google/adk-python",
                "Open-source, code-first Python framework for building, evaluating and deploying AI agents with flexibility and control. The README describes ADK as model-agnostic, deployment-agnostic and compatible with other frameworks, while being optimised for Gemini.",
            ),
            (
                "ADK recipes",
                "google/adk-recipes",
                "Public collection of small, runnable ADK recipes, reference patterns and vertical plugins. The README says the recipes are for demonstration and as starting points, not production use, and notes that the repository is not an officially supported Google product. The earlier adk-samples URL now redirects here.",
            ),
            (
                "ADK Web",
                "google/adk-web",
                "Built-in developer UI integrated with Agent Development Kit for developing and debugging agents.",
            ),
        ],
    ),
    (
        "Genkit and agent protocols",
        None,
        [
            (
                "Agent2Agent",
                "a2aproject/A2A",
                "Open Agent2Agent protocol for communication and interoperability between opaque agentic applications. The repository was previously published as google/A2A.",
            ),
            (
                "Genkit",
                "genkit-ai/genkit",
                "Open-source framework for building full-stack, AI-powered and agentic applications, built and used in production by Google's Firebase, with SDKs for JavaScript, Go, Dart and Python. The repository was previously published under the firebase organisation.",
            ),
            (
                "Genkit Python",
                "genkit-ai/genkit-python",
                "Python SDK for Genkit, Google's open-source framework for building full-stack, AI-powered and agentic applications, including official packages for Google GenAI and Google Cloud.",
            ),
            (
                "LangExtract",
                "google/langextract",
                "Python library for extracting structured information from unstructured text using large language models, with precise source grounding and interactive visualisation.",
            ),
            (
                "Pydantic AI",
                "pydantic/pydantic-ai",
                "Python AI SDK for building typed, extensible agents, with interchangeable model providers and support for running the same agent behind a web frontend, in a terminal or in other interfaces.",
            ),
        ],
    ),
    (
        "NotebookLM alternatives and podcast generators",
        None,
        [
            (
                "Document-to-podcast",
                "mozilla-ai/document-to-podcast",
                "Mozilla.ai blueprint that converts input documents into a two-speaker podcast using local open-source models and tools, without required external API calls. This snapshot last saw a push on 2025-08-26.",
            ),
            (
                "NotebookLlama",
                "unionai-oss/notebook-llama",
                "Open-source NotebookLM-style implementation that runs on Union, adapted from the NotebookLlama example in Meta's llama-cookbook repository. GitHub reports no licence file. This snapshot last saw a push on 2025-03-19.",
            ),
            (
                "Open Notebook",
                "lfnovo/open-notebook",
                "Open-source, privacy-focused alternative to Google's NotebookLM, with self-hosted notebooks, multi-model providers, search, chat and multi-speaker podcast generation.",
            ),
            (
                "Open NotebookLM",
                "gabrielchua/open-notebooklm",
                "Tool, inspired by NotebookLM, that processes a PDF and generates a podcast-style dialogue with open-source language and text-to-speech models. GitHub reports the repository as a fork. This snapshot last saw a push on 2024-12-07.",
            ),
            (
                "Podcastfy",
                "souzatharsis/podcastfy",
                "Open-source Python package and API alternative to NotebookLM's podcast feature, which turns multimodal sources such as websites, PDFs, images and YouTube videos into multilingual audio conversations. This snapshot last saw a push on 2026-05-04.",
            ),
        ],
    ),
    (
        "Unofficial NotebookLM tooling",
        None,
        [
            (
                "NotebookLM MCP (PleasePrompto)",
                "PleasePrompto/notebooklm-mcp",
                "Unofficial MCP server for Google NotebookLM that drives a Chrome browser so an agent can chat against a notebook, ingest sources and generate audio overviews. The README says the project is no longer maintained and was archived in September 2026, and that it may stop working when upstream services change. This snapshot last saw a push on 2026-09-10.",
            ),
            (
                "NotebookLM MCP (roomi-fields)",
                "roomi-fields/notebooklm-mcp",
                "Unofficial MCP server and local HTTP REST API for automating Google Gemini Notebook, formerly NotebookLM, including citation-backed question answering and Studio generation. This is not an official Google library and depends on undocumented interfaces that can change.",
            ),
            (
                "notebooklm-py",
                "teng-lin/notebooklm-py",
                "Unofficial Python API, CLI and agent skill for Google Gemini Notebook, formerly NotebookLM, offering programmatic access to notebook features, including some the web UI does not expose. This is not an official Google library and depends on undocumented interfaces that can change.",
            ),
        ],
    ),
]

INTRO = {
    "Official CLIs": "Official and community command-line tools for talking to Gemini from a terminal or from another agent. Read the Gemini CLI README carefully: its supported account types changed in 2026.\n",
    "Official SDKs": "The current Google Gen AI SDKs, plus the Vertex AI Python SDK and LangChain's Google integrations. These are the libraries official documentation recommends for new work.\n",
    "Legacy SDKs": "Earlier Gemini client libraries that official READMEs now mark as deprecated, plus a retired documentation repository. Use the unified Google Gen AI SDKs or, for some mobile and Dart clients, the Firebase AI libraries instead.\n",
    "Cookbooks, samples and demos": "Official tutorials, quickstarts and sample apps for the Gemini API and for Gemini on Google Cloud. Some demo repositories have not been pushed for several months and are flagged below. The starter applets repository is archived.\n",
    "Agent Development Kit": "Google's open-source Agent Development Kit, with language SDKs, documentation, a developer UI and a recipes collection. ADK is described as model-agnostic and optimised for Gemini.\n",
    "Genkit and agent protocols": "Genkit, the Agent2Agent protocol, LangExtract, and a model-agnostic Python agent SDK that is often used alongside Gemini.\n",
    "NotebookLM alternatives and podcast generators": "Open-source projects that reimplement NotebookLM-style notebooks or podcast generation. Google NotebookLM itself is a hosted product and is not open source.\n",
    "Unofficial NotebookLM tooling": "Community libraries that automate the hosted NotebookLM or Gemini Notebook product. They are unofficial, depend on undocumented interfaces, and can break without notice. One of the MCP servers is archived and unmaintained.\n",
}


RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
