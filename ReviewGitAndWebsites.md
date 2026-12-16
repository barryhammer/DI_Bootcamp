# GitHub repositories and assorted websites to review

## penpot
https://github.com/penpot/penpot
- Penpot is an open-source, browser-based UI design and prototyping platform—often compared to Figma—built for real-time collaboration between designers, developers, and AI agents.
    - **UI & UX design**: Create wireframes, responsive screens, vector graphics, and interactive prototypes.
    - **Web-native layouts**: Lay out interfaces using CSS Grid and Flexbox concepts.
    - **Design systems**: Manage shared libraries, components, variants, and native design tokens.
    - **Developer handoff**: Inspect designs with an inspect mode geared toward open web standards (SVG, CSS, HTML, and JSON).
    - **AI & automation workflows**: Connect external tools and AI clients via plugins, webhooks, APIs, and an MCP server

## awesome
https://github.com/sindresorhus/awesome
- A curated "list of lists" on GitHub that points to hand-picked guides, tools, and resources across hundreds of programming and non-tech topics.
    - Covers broad domains: Groups links under sections like platforms (macOS, Linux, Windows, React Native), back-end/DevOps (Docker, Kubernetes, FastAPI, Rails), computer science (deep learning, cryptography, functional programming), and niche/everyday subjects.

## Awesome-selfhosted
https://awesome-selfhosted.net/

## tokensave-cli
https://github.com/tokensave-dev/tokensave-cli
- a local code-intelligence tool and Model Context Protocol (MCP) server that reduces AI token usage by indexing your codebase into a searchable semantic graph. Instead of letting an AI coding assistant repeatedly run searches and read entire source files into its context window, tokensave-cli lets the agent query a pre-built map of your code to get exact, minimal answers.
     - It parses your repository across 50+ programming languages using tree-sitter to extract functions, classes, types, imports, and call relationships into a local libSQL (SQLite) database.
     - MCP Server Integration. It exposes 80+ specialized tools over MCP to AI assistants like Claude Code, Cursor, Gemini CLI, Codex CLI, and Cline.
     - Targeted Queries. When an AI needs to know how a feature works, it queries the graph for specific symbols, callers, or dependencies—cutting token consumption on common tasks by 60–90%.

## caveman
https://github.com/juliusbrussee/caveman
- An open-source skill pack and local-first proxy toolkit for AI coding agents that cuts token usage by forcing terse, filler-free responses and compressing what agents read and emit.
    - Strips chatty fluff: Answers first without greetings or recaps, while keeping code, commands, URLs, and error messages intact.
    - Puts requests through a local proxy: The full setup routes traffic through a local proxy and compression engine for provider-aware optimizations and smaller tool outputs, with recovery options to preserve originals when needed.
    - Bundles workflow skills: Includes extras for shorter commit messages, compact code reviews, smaller memory files, and subagent/routing workflows.
    - Backs off on risky moments: Switches back to normal full sentences for security warnings and irreversible actions, and leaves artifacts like docs in standard prose.
- Run npx @caveman-ai/cli@latest (requires Node.js 22.13+).

## browser-use
https://github.com/browser-use/browser-use
- An open-source framework and cloud infrastructure that lets AI agents control real web browsers—clicking, typing, navigating tabs, and reading pages—to complete tasks from natural-language prompts instead of brittle CSS/XPath scripts.
    - QA & agent harnesses: End-to-end checks or plugging browser access into coding/agent setups.

## markitdown
https://github.com/microsoft/markitdown
- A lightweight, open-source Python utility (from Microsoft) that converts files and media into Markdown—primarily for LLMs, RAG pipelines, indexing, and text analysis.
    - In Python: Import MarkItDown and call .convert(...) on a file or stream.
    - Tricky layouts: Dense multi-column PDFs or complex tables can still need specialized parsers or OCR tuning.

## repomix
https://github.com/yamadashy/repomix
- Repomix packs an entire code repository (or selected folders/files) into a single, structured file so you can easily hand full-project context to an LLM. Instead of copying and pasting files one by one, it scans a repo, preserves directory layout, and outputs a point-in-time snapshot (by default repomix-output.xml, with Markdown, JSON, and plain text options).
    - Smart filtering: Respects .gitignore rules and lets you narrow scope with include/ignore or glob patterns.
    - Compression & token counts: Tracks token usage to gauge context-window fit, and offers --compress (using Tree-sitter parsing) to keep key signatures while trimming implementation noise.
    - Secret checking: Uses Secretlint-based scanning to flag/avoid leaking credentials or API keys in the output.
    - Local & remote repos: Works on local directories (including private repos via your local git setup) and can pack remote GitHub repos.
   - Optional git history: Can include commit logs/metadata to help models see how code evolved.
- One-off CLI: npx repomix@latest (or install via npm, yarn, bun, Homebrew, or Docker).
- Scoped/compressed runs: repomix --include "src/**/*.ts,**/*.md" or repomix --compress.

## LLMLingua
https://github.com/microsoft/LLMLingua
Trims down long LLM prompts before you send them—cutting token costs, speeding up inference, and keeping most of the meaning intact (up to ~20x compression in benchmarks).
- LLMLingua: General prompt compression using small-model perplexity, targeting up to 20x compression with minimal drop-off.
- LongLLMLingua: Query-aware compression and reordering aimed at RAG and long contexts, helping reduce "lost in the middle" effects.
- LLMLingua-2: Distills GPT-4 data into a BERT-style token classifier for faster, more task-agnostic compression.

## docat
https://github.com/docat-org/docat
A lightweight, self-hosted tool for hosting multiple documentation projects with multiple versions at once. It doesn't build or write docs itself—it's meant to sit behind generators like MkDocs or Sphinx and serve prebuilt static HTML (usually zipped and uploaded).
    - Multi-project, multi-version hosting: Keeps older and newer versions of docs accessible side by side, with support for tagging (like latest) and hiding/showing versions.
    - Upload & CLI workflow: Accepts static HTML uploads (including via the docatl CLI tool or raw HTTP/API calls).
    - Project claiming & auth: Projects can be claimed for a token (Docat-Api-Key) used for mutations like deleting versions or renaming; public deployments are typically locked down further with HTTP basic auth on write/delete endpoints in NGINX.
    - API docs: Exposes OpenAPI specs via Swagger UI (/api/docs) and ReDoc (/api/redoc).
- The standard setup is a Docker container (ghcr.io/docat-org/docat) with a mounted volume for persisted docs, NGINX config, and tokens.

## rxresu
https://rxresu.me/
Free, open-source resume builder.

## WeTTY
https://butlerx.github.io/wetty/#/
- An open-source, browser-based terminal emulator that gives you a Linux or Unix command-line interface—and SSH access to local or remote machines—right inside a web browser over HTTP or HTTPS.

## MCP tutorial
https://glama.ai/blog/2024-11-25-model-context-protocol-quickstart

## Claude can use your SQLite Database
https://www.youtube.com/watch?v=wxCCzo9dGj0

## Colab CLI
https://github.com/googlecolab/google-colab-cli
Google Colab CLI turns your local terminal into a direct control center for Google Colab's cloud CPUs, GPUs, and TPUs, letting you offload heavy computing without opening a web browser.
- One-Shot Ephemeral Jobs. Run a local Python script on a cloud GPU with a single command (colab run script.py). It automatically spins up a VM, executes the code, streams outputs back to your terminal, and tears down the runtime when finished to save compute units. You can even use it as a script shebang (#!/usr/bin/env -S colab run --gpu T4).
- Interactive & Persistent Sessions. Keep a named runtime alive (colab new -s work) for multi-step workflows, drop into a remote interactive Python REPL (colab console / colab repl), or open an SSH shell with port forwarding (colab ssh).
- File & Artifact Management. Transfer datasets up (colab upload) and pull trained model weights, generated media, or results back to your machine (colab download).
- Workspace Automation. Mount your Google Drive (colab drivemount), authenticate Google Cloud services like BigQuery (colab auth), and install dependencies rapidly using uv (colab install).
- Local AI & Machine Learning. Fine-tune LLMs (like Gemma) or run heavy embedding and speech-to-text models (like Whisper) from a lightweight laptop without draining your battery or heating up your machine.
### Using uv (recommended)
uv tool install google-colab-cli

### Using pip
pip install google-colab-cli

### Google Antigravity Plugin
agy plugin install https://github.com/googlecolab/google-colab-cli

### Quick Start
1. Provision a new session
`colab new`
2. Execute code from stdin
`echo 'print("Hello from Google Colab!")' | colab exec`
3. Stop and release the VM resource
`colab stop`