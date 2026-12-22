# Skills

A curated collection of modular agent skills following the open `SKILL.md`
specification, ready to install into AI coding agents (Antigravity, Claude Code,
Codex, Cursor, and other `agentskills.io`-compatible agents).

---

## Available Skills

| Skill | Description | Path |
| :--- | :--- | :--- |
| **`v-model-software-development`** | Full V-Model software development lifecycle covering requirements planning, de-risk planning & quarantined spikes, architecture & ICD design, technical guide creation, timeline & milestone planning, issue ticket tracking, detailed design, traceable implementation, full V&V, and automated bidirectional traceability auditing. Defaults to regulation-free engineering while staying structurally compatible (via an opt-in overlay) with aerospace standards (`DO-178C`, `ARP4754A`, `NASA NPR 7150.2`, `ECSS-E-ST-40C`). | [`skills/v-model-software-development/`](./skills/v-model-software-development/SKILL.md) |
| **`story-writing`** | Literary collaborator, developmental editor, creative writing partner, and critical reader for publishable literary fiction, operating in explicit modes (`DISCOVER`, `DESIGN`, `EXPERIMENT`, `DRAFT`, `CRITIQUE`, `REVISE`, `LINE EDIT`, `PROOFREAD`). | [`skills/story-writing/`](./skills/story-writing/SKILL.md) |

---

## Installing Skills

### Using the Skills CLI (`npx skills`)
```bash
npx skills add salsicha/Skills
```

Install a single skill:
```bash
npx skills add salsicha/Skills --skill v-model-software-development
```

### Manual Installation

Clone this repository and copy or symlink the desired skill folder into your
agent's skills directory:

| Agent / Scope | Target Skills Directory |
| :--- | :--- |
| **Antigravity (Project)** | `<your-repo>/.agents/skills/<skill-name>/` |
| **Antigravity (Global)** | `~/.gemini/config/skills/<skill-name>/` |
| **Claude Code (Project)** | `<your-repo>/.claude/skills/<skill-name>/` |
| **Claude Code (Global)** | `~/.claude/skills/<skill-name>/` |
| **Codex / Cross-Agent** | `<your-repo>/.agents/skills/<skill-name>/` or `~/.agents/skills/<skill-name>/` |

Example (symlink for Antigravity / cross-agent workspace):
```bash
mkdir -p .agents/skills
ln -s /path/to/Skills/skills/v-model-software-development .agents/skills/v-model-software-development
```

---

## Repository Structure

```text
Skills/
├── LICENSE
├── README.md
└── skills/
    ├── story-writing/
    │   └── SKILL.md                  # Literary fiction collaborator & mode-based workflow
    └── v-model-software-development/
        ├── SKILL.md                  # Core workflow instructions & frontmatter
        ├── references/               # Deep domain & compliance guides (progressive disclosure)
        ├── resources/
        │   └── templates/            # Ready-to-use V-Model templates & RTM schema
        └── scripts/
            └── verify_traceability.py  # Zero-dependency bidirectional traceability auditor
```

---

## License

MIT License — see [`LICENSE`](./LICENSE).
