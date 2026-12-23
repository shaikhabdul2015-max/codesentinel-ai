# 🛡️ CodeSentinel AI: Autonomous Red-vs-Blue Self-Healing Engineer

[![Powered by Nebius](https://shields.io)](https://nebius.com)
[![Streamlit App](https://shields.io)](https://streamlit.io)

**CodeSentinel AI** is an autonomous, adversarial multi-agent security engineer powered by **Nebius Token Factory** and **NVIDIA Llama-3.1-Nemotron-70B-Instruct**. Instead of merely flagging static warnings, it simulates a **2-Round Red-vs-Blue War Room**, verifies fixes inside an isolated **Before/After Exploit Sandbox**, maps vulnerabilities to **OWASP Top-10 & CWE**, and opens **1-Click GitHub Pull Requests**.

---

## 🏗️ Autonomous Multi-Agent Architecture

```mermaid
graph TD
    A[🔗 GitHub Repo / Code Input] --> B[🔍 Dynamic AST & OWASP Scanner]
    B --> C{👹 Round 1: Red-Team Hacker Agent}
    C -->|Maps CWE & Exploit Vector| D[🛡️ Round 1: Blue-Team Architect Agent]
    D -->|Patch v1| E{👹 Round 2: Zero-Day Counter-Attack}
    E -->|Probes Edge Cases & DoS| F[🛡️ Round 2: Final Hardened Code]
    F --> G[⚡ Before/After Exploit Sandbox]
    G --> H[📊 Full-Repo Risk Graph & Audit Report]
    G --> I[🔀 1-Click Autonomous GitHub PR]
```

## 🚀 Key Capabilities
1. **⚔️ Live 2-Round Adversarial Debate:** Red-Team Hacker and Blue-Team Architect battle across two rounds to eliminate both primary flaws and zero-day edge cases.
2. **📋 Dynamic OWASP Top-10 & CWE Compliance:** Automatically classifies SQL Injection (`CWE-89`), Hardcoded Secrets (`CWE-798`), and RCE (`CWE-78`).
3. **⚡ Before vs. After Exploit Sandbox:** Proves exploit neutralization by comparing original payload exposure against the hardened AST-verified build.
4. **📊 Full-Repository Batch Audit & Risk Graph:** Scans entire repositories, visualizes file security scores, and exports downloadable Markdown audit reports.
5. **🔀 1-Click Autonomous GitHub Pull Request:** Creates a new branch, commits the hardened patch, and opens a live GitHub Pull Request automatically.
6. **💬 Ask Sentinel Co-Pilot:** Interactive security assistant for deployment and architecture Q&A.


## 🛠️ Quick Start (Local Setup)
```bash
git clone https://github.com codesentinel-ai
pip install -r requirements.txt
streamlit run web_app.py
```
