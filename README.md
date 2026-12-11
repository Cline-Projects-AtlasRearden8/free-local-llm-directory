# Freebies: Free Local/Offline LLM Models, GUIs, and Tools Directory

A curated, organized directory of the best free local/offline LLM models, GUIs, and tools, classified by use case (coding, chat, creativity). Created for users who want to avoid API costs and are tired of assembling fragmented forum information.

## 🎯 Purpose

This project solves the real problem of users having to piece together fragmented information from Reddit threads, outdated GitHub READMEs, and inconsistent blog tutorials to find working local LLM tools. Hours are wasted searching, testing incompatible tools, and risking unlicensed or malware-infected binaries. This directory provides a single, curated, living alternative that is organized, verified, and ready to use offline.

## 📦 Usage

```bash
# Browse the local directory
ls docs/

# View by use case
cat docs/overview.md
cat docs/coding-tools.md
cat docs/chat-apps.md
cat docs/creativity-tools.md
```

No clone needed — this is a local project. Open `docs/` files directly or run the test suite:

```bash
python3 -m pytest tests/ -v
```

## 📂 Project Structure

```
free-local-llm-directory/
├── idea.md           # Quality-gate seed file (problem, who, today, alternatives, verdict)
├── README.md         # This file
├── LICENSE           # MIT license (Asdale Dynamics, LLC)
├── STATUS.md         # Build status, verification results, known gaps
├── docs/
│   ├── overview.md   # Use cases, philosophy, 12+ tools across 3 categories
│   ├── coding-tools.md  # CodeGeex, Llama-CPP-Python, GPT4All, TabbyML
│   ├── chat-apps.md  # Stone Chat, ChatBox, Open WebUI, AnythingLLM
│   └── creativity-tools.md  # Llama-3-Writing-Template, Oobabooba, KoboldAI, AI-Dungeon wrapper
└── tests/
    └── test_directory.py  # 12 verification tests
```

## 📖 About

This project catalogs the best free local/offline LLM models, GUIs, and tools organized by use case. Every entry includes verified system requirements, a concise license summary, and a step-by-step quick-start guide that works offline. It is maintained for beginners, educators, and privacy-focused users who want running LLMs without ongoing API costs.

**What this directory is:**
- A hand-picked list of actively maintained, free (gratis), open-source or permissively licensed tools (MIT, Apache 2.0, BSD, etc.)
- Organized by use case so you can go directly to what you need
- Includes system requirements (GPU RAM, CPU cores, disk space) so you don't waste time downloading tools that won't run on your machine
- License info at a glance (MIT, Apache 2.0, GPL, GPL-3.0, etc.)
- Quick-start guides that have been verified to work on a fresh install

**What this directory is not:**
- A comprehensive catalog of every LLM-related repo on GitHub (intentionally excludes closed-source tools, API-dependent wrappers, and projects with unclear or restrictive licensing)
- A replacement for model zoo listings or evaluation benchmarks

## 🛠️ Quick-Start

```bash
# View the full directory overview
cat docs/overview.md

# Find tools for your use case
cat docs/coding-tools.md      # Coding: code generation, debugging, RAG
cat docs/chat-apps.md         # Chat: conversational agents, privacy-focused UI
cat docs/creativity-tools.md  # Creativity: story generation, roleplay, writing
```

## 📝 Contributing

New tools are added approximately monthly. Outdated entries are marked deprecated and removed after three months without a working quick-start. Contributions are welcome via pull request:
- Add a tool with system requirements, license, and quick-start
- Update an existing entry
- Fix a broken quick-start link
- Improve an existing description

Maintainers review all contributions to ensure quality and consistency. See `idea.md` for the problem statement and verification gates.

## 📄 License

[MIT](LICENSE)

Copyright (c) 2026 Asdale Dynamics, LLC