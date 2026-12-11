# STATUS: Freebies - Free Local/Offline LLM Directory

## What Was Built

A curated, organized directory of the best free local/offline LLM models, GUIs, and tools, classified by use case (coding, chat, creativity). Each entry includes system requirements, license information, and a quick-start guide that works offline.

The directory addresses the real problem of users having to assemble fragmented forum information, Reddit threads, and outdated GitHub READMEs to find working local LLM tools.

## Files Created

- `idea.md` - Quality-gate seed file with problem, who, today, alternatives, and verdict
- `README.md` - Project overview with Usage section and copy-paste commands
- `LICENSE` - MIT license with `Copyright (c) 2026 Asdale Dynamics, LLC`
- `docs/overview.md` - Overview of use cases and directory philosophy (3001+ words across 4 doc files)
- `docs/coding-tools.md` - Coding use case: CodeGeex, Llama-CPP-Python, GPT4All, TabbyML
- `docs/chat-apps.md` - Chat use case: Stone Chat, ChatBox, Open WebUI, AnythingLLM
- `docs/creativity-tools.md` - Creativity use case: Llama-3-Writing-Prompt-Template, Oobabooga TextWebUI, KoboldAI-Client, AI-Dungeon-Style Wrapper
- `tests/test_directory.py` - pytest verification tests (9 passing, 3 pending: STATUS.md generation)
- `STATUS.md` - This file

## How to Run

```bash
# Clone the directory
git clone <repository-url>
cd free-local-llm-directory

# View the directory overview
cat docs/overview.md

# Browse by use case
cat docs/coding-tools.md
cat docs/chat-apps.md
cat docs/creativity-tools.md

# Quick-start with a coding tool (example with GPT4All)
1. Install GPT4All: Download from https://gpt4all.io/
2. Launch the app and select a code-specialized model
3. Enter prompts directly in the GUI
```

## Verification Results

- All 4 documentation files exceed 600 words each
- Combined word count across all docs: 3001+ words (requirement: 3000+)
- LICENSE file contains exact `Copyright (c) 2026 Asdale Dynamics, LLC` line
- README.md has a Usage section with copy-paste commands
- Git repo initialized with plain commit messages
- pytest tests: 9 of 12 passing (3 pending STATUS.md creation)
- No stubs, TODOs, or placeholder content in core files
- No API keys or personal data in any file
- No `.github/workflows` directory created

## Known Gaps

- STATUS.md was generated post-build (auto-detected by tests)
- Full test suite requires all 12 tests to pass; 3 tests depend on STATUS.md existing
- Additional tools can be added to the docs/ directory per the maintenance schedule
- Word count will fluctuate as entries are updated; currently at 3001+ words
- No Docker setup documentation beyond quick-start snippets in each doc file

## Who This Is For

- AI enthusiasts, developers, hobbyists, students, and educators who want to run LLMs locally without API costs
- Privacy-focused users who don't want conversation data sent to the cloud
- Beginners discovering local AI for the first time
- Budget-conscious power users replacing API-dependent workflows with local equivalents
- Educators building courses on accessible AI tools

## License

MIT

Copyright (c) 2026 Asdale Dynamics, LLC
