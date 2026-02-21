# 🏴‍☠️ HACKING-OS-ULTRA (v1.0)

> "The world's most powerful, AI-integrated hacking environment on Docker Desktop."

Welcome to **HACKING-OS-ULTRA**. This environment seamlessly combines the cutting-edge offensive security tools of **Kali Linux** with the autonomous intelligence of **OpenClaw (ClawdBot)**, served through a premium web-based interface.

---

## 🚀 Quick Start

### 1. Prerequisites
- **Docker Desktop** installed and running on your Windows machine.
- An API Key from **Anthropic** (Claude), **OpenAI**, or **Google Gemini**.

### 2. Configuration
Open the `.env` file in the root directory and paste your API key:
```bash
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxx
```

### 3. Launch the Beast
Open your terminal (PowerShell or Command Prompt) in this directory and run:
```powershell
docker-compose up -d --build
```

---

## 🕹️ Command Center

| Service | Address | Description |
| :--- | :--- | :--- |
| **Kali Terminal** | [http://localhost:8081](http://localhost:8081) | Web-based ZSH terminal with top-tier hacking tools. |
| **AI Assistant** | [http://localhost:8888](http://localhost:8888) | OpenClaw UI. Use this to automate tasks, scan targets, or research. |
| **Shared Workspace** | `./workspace` | Any files placed here are visible to both Kali and OpenClaw. |

---

## 🛠️ Included Tools
- **Metasploit Framework**: The world's most used penetration testing framework.
- **Nmap**: Advanced network discovery and security auditing.
- **Oh My Zsh**: Hardened terminal experience with syntax highlighting and auto-suggestions.
- **OpenClaw (ClawdBot)**: Your autonomous AI sidekick that can write scripts, analyze logs, and execute commands.
- **headless-tools**: The top 10 Kali Linux tools pre-installed for immediate action.

---

## 🧠 Using your AI Sidekick (OpenClaw)
OpenClaw is integrated directly with your Kali environment. You can ask it to:
1. "Scan my local network for open ports and summarize the vulns."
2. "Write a Python script to automate a brute-force attack on a test service."
3. "Analyze these log files in `/workspace` and find any anomalies."

---

## 🛡️ Stay Safe
This environment is designed for **EDUCATIONAL** and **AUTHORIZED TESTING** purposes only. Never target systems you do not have explicit permission to audit.

**Happy Hacking.**
