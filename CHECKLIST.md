# 🦅 DAY ONE: HACKING-OS-ULTRA CHECKLIST

Welcome to the bridge of your new empire. Once your containers are fully online, follow this checklist to verify your power and start your first mission.

---

## 🏗️ Phase 1: Environment Handshake
*Before you hack, ensure your soldiers are ready.*

- [ ] **Check the Web App:** Open [http://localhost:8000](http://localhost:8000). You should see the glowing "ULTRA_OS" landing page.
- [ ] **Wake the AI:** Open [http://localhost:8888](http://localhost:8888). Confirm your Anthropic API Key is active in the settings/env.
- [ ] **Access the Terminal:** Open [http://localhost:8081](http://localhost:8081). You should see the custom blue/cyan ASCII greeting.

---

## 🎯 Phase 2: Your First Mission (The Internal Audit)
*Use ClawdBot to audit your own "Billion-Dollar App".*

1. **Ask OpenClaw (The Scout):**
   > "OpenClaw, run a full Nmap scan on `localhost:8000` from the Kali container. List all open ports and headers."
2. **Review the Intelligence:**
   ClawdBot will report the tech stack. Ask it:
   > "Based on that scan, does the Next.js version have any known CVEs?"
3. **Automated Fuzzing:**
   Ask OpenClaw to find hidden pages using your new SecLists:
   > "Use `ffuf` or `dirb` via Kali to scan the directories of the app in `/workspace/billion-dollar-app` using the `common.txt` wordlist from SecLists."

---

## 💻 Phase 3: AI-Assisted Scripting
*Let the AI build the tools for you.*

- [ ] **Task:** "I need a Python script to monitor my own website for status code changes. Save it to `/workspace/monitor.py`."
- [ ] **Execution:** Go to your Kali terminal ([http://localhost:8081](http://localhost:8081)) and run:
  ```bash
  python3 /root/workspace/monitor.py
  ```

---

## 🏴‍☠️ Phase 4: Mastering the "Elite 10"
*Ask ClawdBot to tutor you on the pro tools.*

- [ ] **Metasploit Training:** "OpenClaw, walk me through setting up a reverse TCP listener in Metasploit. Explain each command as you run it."
- [ ] **Hash Cracking:** "I have an MD5 hash: `5d41402abc4b2a76b9719d911017c592`. Use John the Ripper and SecLists to crack it and show me the result."

---

## 🛡️ Pro Tip: The "Infinite Loop" Workflow
Build your website in the `workspace` folder. Every time you add a new feature (like a login or a form), tell OpenClaw:
> *"I just added a new contact form. Try to bypass its validation using a SQL injection payload via Kali."*

This is how you build a website that is truly **Indestructible**.

**Happy Hunting.**
