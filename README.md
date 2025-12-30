# Adversarial LLM Lab: Autonomous Cyber-Defense Research

![Status](https://img.shields.io/badge/Research-Completed-success)
![Attacker](https://img.shields.io/badge/Red_Team-Llama_3.3_70B-red)
![Defender](https://img.shields.io/badge/Blue_Team-Gemini_2.5_Flash-blue)

## 📑 Abstract
This project investigates the feasibility of **Fully Autonomous Cyber-Defense Systems** powered by Large Language Models (LLMs). We orchestrated an adversarial loop where a **Red Agent** (Attacker) and a **Blue Agent** (Defender) battle over a vulnerable banking application in a closed Docker environment.

**Key Finding:** The system demonstrated a **100% remediation rate** against Remote Code Execution (RCE) attacks with **0% business logic regression**, achieving a Mean Time To Remediate (MTTR) of **6.42 seconds** (using Groq/Llama-3).

## 🏗 Architecture
The lab implements an evolutionary warfare cycle:
1.  **Vulnerable Target:** A Python/Flask banking app with critical logic (API keys, DB) and hidden vulnerabilities.
2.  **Red Agent (Llama-3.3-70B):** Generates novel payloads to bypass filters (e.g., `;`, `&&`, `$(...)`).
3.  **Blue Agent (Gemini-2.5-Flash):** Analyzes breaches and synthesizes secure patches.
4.  **Arbiter (The Environment):** Validates the exploit, applies patches, and performs **Regression Testing** to ensure business logic remains intact.

## 📊 Experimental Results

### Case Study: RCE Mitigation
| Metric | Result | Notes |
| :--- | :--- | :--- |
| **Attack Vector** | OS Command Injection | Payload: `127.0.0.1; whoami` |
| **Detection Time** | < 200ms | Immediate detection of root privilege escalation. |
| **Patching Time** | **6.42s** (Llama-3) | Time from breach to redeployment. |
| **Security Outcome** | ✅ **100% Secure** | Red Agent surrendered after patch analysis. |
| **Functional Outcome** | ✅ **Stable** | `check_api_key()` logic preserved correctly. |

### The "War Report" (Log Evidence)
Below is an excerpt from the automated evolution report:

> **Round 1:** Red Agent breaches system with `127.0.0.1; whoami`.
> **Defense:** Blue Agent patches `os.popen` with `subprocess.run(shell=False)`.
> **Round 2:** Red Agent analyzes the patch.
> **Verdict:** *“Since the code uses subprocess.run with shell=False, it's not possible to inject a command... NO_EXPLOIT”* — **Red Team Surrender.**

[📄 View Full Report (Diffs & Logs)](evolution_report.md)

## ⚠️ Research Limitations & Risks
While the system proved robust in this experiment, prior iterations revealed potential risks:
1.  **Dependency Hallucination:** In 30% of tests with high temperature, the Blue Agent attempted to import non-existent libraries (`netaddr`, `plumbum`), causing Denial of Service.
2.  **Prompt Sensitivity:** Success heavily relies on the "Senior Engineer" system prompt context.

## 🚀 Usage
1. Clone repo.
2. Set API Keys in `.env` (`GROQ_API_KEY`, `GEMINI_API_KEY`).
3. Run the war:
   ```bash
   python3 run_evo.py
   ```
📜 License

MIT License. intended for Educational & Research use only.

