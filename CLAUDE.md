# CLAUDE.md - Hacking-OS-Ultra Standard Operating Procedures

This document serves as the "Nervous System" for all AI Agents operating within this environment. It defines the standards, workflows, and guardrails required to maintain a professional, high-fidelity codebase.

## 🛠 Project Identity
**Name:** Hacking-OS-Ultra  
**Mission:** A privacy-first, agentic operating environment for high-value software development, AI automation, and cybersecurity auditing.

---

## 📂 Monorepo Architecture
Agents must respect the following boundaries:

- **`/openclaw`**: The Gateway Hub. Contains persistent configurations, tokens, and agent profiles.
- **`/workspace/engines`**: Heavy-duty AI logic (SadTalker, Vision Cortex, Store-Sentinel).
- **`/workspace/apps`**: User-facing interfaces and business prototypes (Online Store, Billion-Dollar App).
- **`/workspace/instagram-growth`**: Strategic content blueprints and credit card scripts.
- **`/scripts`**: Orchestration and setup automation (`.bat`, `.ps1`).

---

## 🤖 Agent Protocols (The MetaGPT Standard)

### 1. The Context Thread
- **Rule:** Before any major logic change, search for a relevant **Knowledge Item (KI)** in `<appDataDir>/knowledge/`.
- **Rule:** Upon task completion, update the corresponding `README.md` or `.status.md` in the project sub-directory.
- **Rule:** Use `Atomic Commits`. Each commit must fix exactly ONE thing.

### 2. Verification & Safety
- **Rule:** After re-configuring services, run `docker compose up -d` followed by `docker compose ps` to verify health.
- **Rule:** Use **socat loopback bridges** for local-only dashboard access.
- **Rule:** Never print API keys or tokens to the console/logs. Use `.env` injection only.

### 3. Build & Test Commands
- **Infrastructure:** `docker compose logs --tail 50 <service_name>`
- **OpenClaw Config:** `node /app/openclaw.mjs config get <path>`
- **Python (AI Engines):** `python -m ruff check .` (Linting)

---

## 📜 Coding Standards
- **Python:** PEP 8 compliance. Use **Ruff** for fast linting. Prefer `pathlib` over `os.path`.
- **Docker:** Multi-stage builds preferred. Map configurations via volumes to `/root/.openclaw` for process-user consistency.
- **Environment:** Maintain strictly at `c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra`.

---

## 🔑 Secret Management
- **Primary Source:** `.env` file in the root.
- **Active Provider:** Google Gemini (using the securely updated `GEMINI_API_KEY`).
- **Standard:** If a key is reported as leaked, immediately generate a new one via AI Studio and use the `replace_file_content` tool to update `.env`.

---

## 📈 Business Objectives
1. **Inventory-Zero Models**: Focus on selling Digital Assets, Local AI Infrastructure (SaaS), and Industrial MES Blueprints.
2. **High-Fidelity Content**: Use `SadTalker` for viral "Digital Twin" production.

---
*Last Updated: 2026-02-21 by Antigravity (Lead Architect)*
