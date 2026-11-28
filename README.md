<div align="center">

# Awesome Craft Gemini [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.

<img src="assets/craft-gemini.svg" alt="Pixel-art desk with an open notebook, a chat terminal and stacked source tiles, labelled CRAFT GEMINI" width="100%">

![Tools](https://img.shields.io/badge/tools-44-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-415.9k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Gemini?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Gemini?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini/commits/main)

</div>

Open-source tools can now cover a large part of a Gemini workflow: official CLIs and Gen AI SDKs, cookbooks and demos, the Agent Development Kit, Genkit, community plugins, and open-source alternatives to NotebookLM's notebook and podcast features. Google NotebookLM itself is a hosted product and is not open source. Unofficial libraries that automate NotebookLM or Gemini Notebook wrap undocumented interfaces, can break without notice, and are flagged below. Every GitHub entry below was checked on 2026-11-16. Check each project's licence before you send it data or an API key.

## Contents

- [Dashboard](#dashboard)
- [Official CLIs](#official-clis)
- [Official SDKs](#official-sdks)
- [Legacy SDKs](#legacy-sdks)
- [Cookbooks, samples and demos](#cookbooks-samples-and-demos)
- [Agent Development Kit](#agent-development-kit)
- [Genkit and agent protocols](#genkit-and-agent-protocols)
- [NotebookLM alternatives and podcast generators](#notebooklm-alternatives-and-podcast-generators)
- [Unofficial NotebookLM tooling](#unofficial-notebooklm-tooling)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">44</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">415.9k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">62.4k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">29/44</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">10</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-16. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-16. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-16. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">415.9k</span>) and combined forks (<span class="ev-est">62.4k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (44 of 44 entries for stars, 44 of 44 for forks).
- Pushed in the last 30 days (<span class="ev-est">29/44</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-17. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Gemini CLI</b></td><td>Official CLIs</td><td align="right"><span class="ev-fact">108.9k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Open Notebook</b></td><td>NotebookLM alternatives and podcast generators</td><td align="right"><span class="ev-fact">42.0k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>LangExtract</b></td><td>Genkit and agent protocols</td><td align="right"><span class="ev-fact">39.3k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">4</td><td><b>Agent2Agent</b></td><td>Genkit and agent protocols</td><td align="right"><span class="ev-fact">26.6k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">5</td><td><b>ADK for Python</b></td><td>Agent Development Kit</td><td align="right"><span class="ev-fact">22.2k</span></td><td><code>████</code></td></tr>
<tr><td align="center">6</td><td><b>Pydantic AI</b></td><td>Genkit and agent protocols</td><td align="right"><span class="ev-fact">21.2k</span></td><td><code>████</code></td></tr>
<tr><td align="center">7</td><td><b>notebooklm-py</b></td><td>Unofficial NotebookLM tooling</td><td align="right"><span class="ev-fact">20.3k</span></td><td><code>████</code></td></tr>
<tr><td align="center">8</td><td><b>Gemini fullstack LangGraph quickstart</b></td><td>Cookbooks, samples and demos</td><td align="right"><span class="ev-fact">18.4k</span></td><td><code>███</code></td></tr>
<tr><td align="center">9</td><td><b>Gemini API cookbook</b></td><td>Cookbooks, samples and demos</td><td align="right"><span class="ev-fact">17.9k</span></td><td><code>███</code></td></tr>
<tr><td align="center">10</td><td><b>Generative AI on Google Cloud</b></td><td>Cookbooks, samples and demos</td><td align="right"><span class="ev-fact">17.9k</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Official CLIs" : 122607
    "Official SDKs" : 8885
    "Legacy SDKs" : 8369
    "Cookbooks, samples and demos" : 58676
    "Agent Development Kit" : 48012
    "Genkit and agent protocols" : 93728
    "NotebookLM alternatives and podcast generators" : 51635
    "Unofficial NotebookLM tooling" : 23942
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-36-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-6-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-2-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with the Gemini API or a NotebookLM-style workflow. Unofficial NotebookLM libraries may wrap undocumented interfaces and can break without notice. NotebookLM itself is not open source.

## Official CLIs

Official and community command-line tools for talking to Gemini from a terminal or from another agent. Read the Gemini CLI README carefully: its supported account types changed in 2026.

- [Gemini API CLI](https://github.com/google-gemini/gemini-api-cli) - Experimental, stateless command-line interface for the Gemini API, intended so that an existing coding agent or script with shell access can choose a model, generate an asset, analyse a file or launch a managed agent. ![Stars](https://img.shields.io/github/stars/google-gemini/gemini-api-cli?style=flat-square&label=%E2%AD%90)
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Open-source terminal agent for Gemini. The README states that this CLI is maintained for enterprise Gemini Code Assist workflows on Google Cloud, that free individual access and Google AI Pro and Ultra plans moved to Antigravity CLI on 18 June 2026, and that it is not tuned for the Gemini 4 series. ![Stars](https://img.shields.io/github/stars/google-gemini/gemini-cli?style=flat-square&label=%E2%AD%90)
- [LLM](https://github.com/simonw/llm) - Command-line tool and Python library for accessing large language models, including plugins for many providers. ![Stars](https://img.shields.io/github/stars/simonw/llm?style=flat-square&label=%E2%AD%90)
- [LLM Gemini plugin](https://github.com/simonw/llm-gemini) - Plugin for the LLM command-line tool that adds API access to Google's Gemini family of models. ![Stars](https://img.shields.io/github/stars/simonw/llm-gemini?style=flat-square&label=%E2%AD%90)

## Official SDKs

The current Google Gen AI SDKs, plus the Vertex AI Python SDK and LangChain's Google integrations. These are the libraries official documentation recommends for new work.

- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai) - Official Python SDK for integrating Google generative models into applications. It supports the Gemini Developer API and Gemini Enterprise Agent Platform APIs. ![Stars](https://img.shields.io/github/stars/googleapis/python-genai?style=flat-square&label=%E2%AD%90)
- [Google Gen AI SDK for .NET](https://github.com/googleapis/dotnet-genai) - Official .NET SDK for integrating Google generative models into applications. It supports the Gemini Developer API and Gemini Enterprise Agent Platform APIs, and is built for net8.0 and netstandard2.0. ![Stars](https://img.shields.io/github/stars/googleapis/dotnet-genai?style=flat-square&label=%E2%AD%90)
- [Google Gen AI SDK for Go](https://github.com/googleapis/go-genai) - Official Go SDK for integrating Google generative models into applications. It supports the Gemini Developer API and Gemini Enterprise Agent Platform APIs. ![Stars](https://img.shields.io/github/stars/googleapis/go-genai?style=flat-square&label=%E2%AD%90)
- [Google Gen AI SDK for Java](https://github.com/googleapis/java-genai) - Official Java SDK for the Gemini Developer API and Gemini Enterprise Agent Platform APIs. ![Stars](https://img.shields.io/github/stars/googleapis/java-genai?style=flat-square&label=%E2%AD%90)
- [Google Gen AI SDK for JavaScript](https://github.com/googleapis/js-genai) - Official TypeScript and JavaScript SDK for building applications powered by Gemini. It supports both the Gemini Developer API and Gemini Enterprise Agent Platform, formerly Vertex AI. ![Stars](https://img.shields.io/github/stars/googleapis/js-genai?style=flat-square&label=%E2%AD%90)
- [LangChain Google](https://github.com/langchain-ai/langchain-google) - Central repository of Google integrations for LangChain, including langchain-google-genai for the Gemini API, langchain-google-vertexai for Vertex AI, and langchain-google-community for other Google products. ![Stars](https://img.shields.io/github/stars/langchain-ai/langchain-google?style=flat-square&label=%E2%AD%90)
- [Vertex AI SDK for Python](https://github.com/googleapis/python-aiplatform) - Python SDK for Gemini Enterprise Agent Platform, formerly known as Vertex AI, a managed platform for data science and machine learning. The README warns of an upcoming rebrand of the agentengines module. ![Stars](https://img.shields.io/github/stars/googleapis/python-aiplatform?style=flat-square&label=%E2%AD%90)

## Legacy SDKs

Earlier Gemini client libraries that official READMEs now mark as deprecated, plus a retired documentation repository. Use the unified Google Gen AI SDKs or, for some mobile and Dart clients, the Firebase AI libraries instead.

- [Deprecated Gemini Android SDK](https://github.com/google-gemini/deprecated-generative-ai-android) - Legacy Android SDK for Gemini. The repository is archived and the README directs developers to the unified Firebase SDK. This snapshot last saw a push on 2025-05-14. ![Stars](https://img.shields.io/github/stars/google-gemini/deprecated-generative-ai-android?style=flat-square&label=%E2%AD%90)
- [Deprecated Gemini Dart SDK](https://github.com/google-gemini/deprecated-generative-ai-dart) - Legacy Dart and Flutter SDK for Gemini. The repository is archived and the README directs developers to the unified Firebase SDK. This snapshot last saw a push on 2025-04-17. ![Stars](https://img.shields.io/github/stars/google-gemini/deprecated-generative-ai-dart?style=flat-square&label=%E2%AD%90)
- [Deprecated Gemini JavaScript SDK](https://github.com/google-gemini/deprecated-generative-ai-js) - Legacy JavaScript SDK for Gemini. The repository is archived and the README directs developers to the new unified Google Gen AI SDK. This snapshot last saw a push on 2025-08-08. ![Stars](https://img.shields.io/github/stars/google-gemini/deprecated-generative-ai-js?style=flat-square&label=%E2%AD%90)
- [Deprecated Gemini Python SDK](https://github.com/google-gemini/deprecated-generative-ai-python) - Legacy Python SDK formerly published as google-generativeai. The repository is archived and the README directs developers to the new unified Google Gen AI SDK. This snapshot last saw a push on 2025-12-16. ![Stars](https://img.shields.io/github/stars/google-gemini/deprecated-generative-ai-python?style=flat-square&label=%E2%AD%90)
- [Deprecated Gemini Swift SDK](https://github.com/google-gemini/deprecated-generative-ai-swift) - Legacy Swift SDK for Gemini. The repository is archived and the README directs developers to the unified Firebase SDK. GitHub reports no licence file. This snapshot last saw a push on 2026-05-15. ![Stars](https://img.shields.io/github/stars/google-gemini/deprecated-generative-ai-swift?style=flat-square&label=%E2%AD%90)
- [Generative AI docs](https://github.com/google/generative-ai-docs) - Former documentation repository for Google generative AI. The README says the repository is deprecated and no longer maintained, and points readers to ai.google.dev and the Gemini and Gemma cookbooks. This snapshot last saw a push on 2026-01-26. ![Stars](https://img.shields.io/github/stars/google/generative-ai-docs?style=flat-square&label=%E2%AD%90)

## Cookbooks, samples and demos

Official tutorials, quickstarts and sample apps for the Gemini API and for Gemini on Google Cloud. Some demo repositories have not been pushed for several months and are flagged below. The starter applets repository is archived.

- [Gemini API cookbook](https://github.com/google-gemini/cookbook) - Structured learning path of hands-on tutorials and practical examples for the Gemini API, with quick starts, feature guides and links to end-to-end demo repositories. ![Stars](https://img.shields.io/github/stars/google-gemini/cookbook?style=flat-square&label=%E2%AD%90)
- [Gemini API quickstart](https://github.com/google-gemini/gemini-api-quickstart) - Python Flask starter app for getting started with the Gemini API and its multimodal capabilities. This snapshot last saw a push on 2025-04-14. ![Stars](https://img.shields.io/github/stars/google-gemini/gemini-api-quickstart?style=flat-square&label=%E2%AD%90)
- [Gemini fullstack LangGraph quickstart](https://github.com/google-gemini/gemini-fullstack-langgraph-quickstart) - Full-stack starter for building agents with Gemini and LangGraph, using a React frontend and a LangGraph-powered backend. This snapshot last saw a push on 2025-06-18. ![Stars](https://img.shields.io/github/stars/google-gemini/gemini-fullstack-langgraph-quickstart?style=flat-square&label=%E2%AD%90)
- [Generative AI on Google Cloud](https://github.com/GoogleCloudPlatform/generative-ai) - Sample code, notebooks and sample apps that demonstrate how to use, develop and manage generative AI workflows on Google Cloud with Gemini. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/generative-ai?style=flat-square&label=%E2%AD%90)
- [Live API web console](https://github.com/google-gemini/live-api-web-console) - React-based starter app for using the Gemini Live API over a WebSocket. This snapshot last saw a push on 2025-10-14. ![Stars](https://img.shields.io/github/stars/google-gemini/live-api-web-console?style=flat-square&label=%E2%AD%90)
- [Starter applets](https://github.com/google-gemini/starter-applets) - Source for Google AI Studio starter apps, a collection of small apps that demonstrate interactive Gemini experiences and can also run standalone. The repository is archived. This snapshot last saw a push on 2025-02-04. ![Stars](https://img.shields.io/github/stars/google-gemini/starter-applets?style=flat-square&label=%E2%AD%90)

## Agent Development Kit

Google's open-source Agent Development Kit, with language SDKs, documentation, a developer UI and a recipes collection. ADK is described as model-agnostic and optimised for Gemini.

- [ADK docs](https://github.com/google/adk-docs) - Documentation source for Agent Development Kit, an open-source, code-first toolkit for building, evaluating and deploying AI agents. ![Stars](https://img.shields.io/github/stars/google/adk-docs?style=flat-square&label=%E2%AD%90)
- [ADK for Go](https://github.com/google/adk-go) - Open-source, code-first Go toolkit for building, evaluating and deploying AI agents. ADK is described as model-agnostic and deployment-agnostic, while being optimised for Gemini. ![Stars](https://img.shields.io/github/stars/google/adk-go?style=flat-square&label=%E2%AD%90)
- [ADK for Java](https://github.com/google/adk-java) - Open-source, code-first Java toolkit for building, evaluating and deploying AI agents. ![Stars](https://img.shields.io/github/stars/google/adk-java?style=flat-square&label=%E2%AD%90)
- [ADK for JavaScript](https://github.com/google/adk-js) - Open-source, code-first TypeScript toolkit for building, evaluating and deploying AI agents. ![Stars](https://img.shields.io/github/stars/google/adk-js?style=flat-square&label=%E2%AD%90)
- [ADK for Kotlin](https://github.com/google/adk-kotlin) - Open-source, code-first Kotlin toolkit for building, evaluating and deploying AI agents. ![Stars](https://img.shields.io/github/stars/google/adk-kotlin?style=flat-square&label=%E2%AD%90)
- [ADK for Python](https://github.com/google/adk-python) - Open-source, code-first Python framework for building, evaluating and deploying AI agents with flexibility and control. The README describes ADK as model-agnostic, deployment-agnostic and compatible with other frameworks, while being optimised for Gemini. ![Stars](https://img.shields.io/github/stars/google/adk-python?style=flat-square&label=%E2%AD%90)
- [ADK recipes](https://github.com/google/adk-recipes) - Public collection of small, runnable ADK recipes, reference patterns and vertical plugins. The README says the recipes are for demonstration and as starting points, not production use, and notes that the repository is not an officially supported Google product. The earlier adk-samples URL now redirects here. ![Stars](https://img.shields.io/github/stars/google/adk-recipes?style=flat-square&label=%E2%AD%90)
- [ADK Web](https://github.com/google/adk-web) - Built-in developer UI integrated with Agent Development Kit for developing and debugging agents. ![Stars](https://img.shields.io/github/stars/google/adk-web?style=flat-square&label=%E2%AD%90)

## Genkit and agent protocols

Genkit, the Agent2Agent protocol, LangExtract, and a model-agnostic Python agent SDK that is often used alongside Gemini.

- [Agent2Agent](https://github.com/a2aproject/A2A) - Open Agent2Agent protocol for communication and interoperability between opaque agentic applications. The repository was previously published as google/A2A. ![Stars](https://img.shields.io/github/stars/a2aproject/A2A?style=flat-square&label=%E2%AD%90)
- [Genkit](https://github.com/genkit-ai/genkit) - Open-source framework for building full-stack, AI-powered and agentic applications, built and used in production by Google's Firebase, with SDKs for JavaScript, Go, Dart and Python. The repository was previously published under the firebase organisation. ![Stars](https://img.shields.io/github/stars/genkit-ai/genkit?style=flat-square&label=%E2%AD%90)
- [Genkit Python](https://github.com/genkit-ai/genkit-python) - Python SDK for Genkit, Google's open-source framework for building full-stack, AI-powered and agentic applications, including official packages for Google GenAI and Google Cloud. ![Stars](https://img.shields.io/github/stars/genkit-ai/genkit-python?style=flat-square&label=%E2%AD%90)
- [LangExtract](https://github.com/google/langextract) - Python library for extracting structured information from unstructured text using large language models, with precise source grounding and interactive visualisation. ![Stars](https://img.shields.io/github/stars/google/langextract?style=flat-square&label=%E2%AD%90)
- [Pydantic AI](https://github.com/pydantic/pydantic-ai) - Python AI SDK for building typed, extensible agents, with interchangeable model providers and support for running the same agent behind a web frontend, in a terminal or in other interfaces. ![Stars](https://img.shields.io/github/stars/pydantic/pydantic-ai?style=flat-square&label=%E2%AD%90)

## NotebookLM alternatives and podcast generators

Open-source projects that reimplement NotebookLM-style notebooks or podcast generation. Google NotebookLM itself is a hosted product and is not open source.

- [Document-to-podcast](https://github.com/mozilla-ai/document-to-podcast) - Mozilla.ai blueprint that converts input documents into a two-speaker podcast using local open-source models and tools, without required external API calls. This snapshot last saw a push on 2025-08-26. ![Stars](https://img.shields.io/github/stars/mozilla-ai/document-to-podcast?style=flat-square&label=%E2%AD%90)
- [NotebookLlama](https://github.com/unionai-oss/notebook-llama) - Open-source NotebookLM-style implementation that runs on Union, adapted from the NotebookLlama example in Meta's llama-cookbook repository. GitHub reports no licence file. This snapshot last saw a push on 2025-03-19. ![Stars](https://img.shields.io/github/stars/unionai-oss/notebook-llama?style=flat-square&label=%E2%AD%90)
- [Open Notebook](https://github.com/lfnovo/open-notebook) - Open-source, privacy-focused alternative to Google's NotebookLM, with self-hosted notebooks, multi-model providers, search, chat and multi-speaker podcast generation. ![Stars](https://img.shields.io/github/stars/lfnovo/open-notebook?style=flat-square&label=%E2%AD%90)
- [Open NotebookLM](https://github.com/gabrielchua/open-notebooklm) - Tool, inspired by NotebookLM, that processes a PDF and generates a podcast-style dialogue with open-source language and text-to-speech models. GitHub reports the repository as a fork. This snapshot last saw a push on 2024-12-07. ![Stars](https://img.shields.io/github/stars/gabrielchua/open-notebooklm?style=flat-square&label=%E2%AD%90)
- [Podcastfy](https://github.com/souzatharsis/podcastfy) - Open-source Python package and API alternative to NotebookLM's podcast feature, which turns multimodal sources such as websites, PDFs, images and YouTube videos into multilingual audio conversations. This snapshot last saw a push on 2026-05-04. ![Stars](https://img.shields.io/github/stars/souzatharsis/podcastfy?style=flat-square&label=%E2%AD%90)

## Unofficial NotebookLM tooling

Community libraries that automate the hosted NotebookLM or Gemini Notebook product. They are unofficial, depend on undocumented interfaces, and can break without notice. One of the MCP servers is archived and unmaintained.

- [NotebookLM MCP (PleasePrompto)](https://github.com/PleasePrompto/notebooklm-mcp) - Unofficial MCP server for Google NotebookLM that drives a Chrome browser so an agent can chat against a notebook, ingest sources and generate audio overviews. The README says the project is no longer maintained and was archived in September 2026, and that it may stop working when upstream services change. This snapshot last saw a push on 2026-09-10. ![Stars](https://img.shields.io/github/stars/PleasePrompto/notebooklm-mcp?style=flat-square&label=%E2%AD%90)
- [NotebookLM MCP (roomi-fields)](https://github.com/roomi-fields/notebooklm-mcp) - Unofficial MCP server and local HTTP REST API for automating Google Gemini Notebook, formerly NotebookLM, including citation-backed question answering and Studio generation. This is not an official Google library and depends on undocumented interfaces that can change. ![Stars](https://img.shields.io/github/stars/roomi-fields/notebooklm-mcp?style=flat-square&label=%E2%AD%90)
- [notebooklm-py](https://github.com/teng-lin/notebooklm-py) - Unofficial Python API, CLI and agent skill for Google Gemini Notebook, formerly NotebookLM, offering programmatic access to notebook features, including some the web UI does not expose. This is not an official Google library and depends on undocumented interfaces that can change. ![Stars](https://img.shields.io/github/stars/teng-lin/notebooklm-py?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Gemini&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Gemini&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
