# 🛡️ CodeSentinel AI: Autonomous Red-vs-Blue DevSecOps & Cyber-Deception Platform

[![Powered by Nebius](https://shields.io)](https://nebius.com)
[![Live App](https://shields.io)](https://streamlit.app)
[![CI/CD Guard](https://github.com)](https://github.com)
[![License: MIT](https://shields.io)](LICENSE)

**CodeSentinel AI** is an autonomous, self-evolving multi-agent security and cyber-deception engineer powered by **Nebius Token Factory** and **NVIDIA Llama-3.1-Nemotron-70B-Instruct**. Instead of merely flagging static alerts, it orchestrates a **2-Round Red-vs-Blue War Room**, verifies fixes inside an isolated **Before/After Exploit Sandbox**, generates **Active Hacker Honeypot Traps**, and opens **1-Click GitHub Pull Requests**.

---

## 🏗️ Autonomous Multi-Agent Architecture

```mermaid
graph TD
    A[🔗 GitHub Repo / Code Input] --> B[🔍 Dynamic AST & OWASP Scanner]
    B --> C{👹 Round 1: Red-Team Hacker Agent}
    C -->|Maps CWE & Exploit Vector| D[🛡️ Round 1: Blue-Team Architect Agent]
    D -->|Patch v1| E{👹 Round 2: Zero-Day Counter-Attack}
    E -->|Probes Edge Cases & DoS| F[🛡️ Round 2: Final Hardened Code]
    F --> G[⚡ Before/After Exploit Sandbox + Pytest]
    G --> H[🍯 Active Honeypot Trap & SHA-256 Proof]
    G --> I[📊 Full-Repo Risk Graph & Certificate]
    G --> J[🔀 1-Click Autonomous GitHub PR]
```

## 🚀 Enterprise & Industry-First Capabilities
1. **⚔️ Live 2-Round Adversarial Debate:** Red-Team Hacker and Blue-Team Architect battle across two rounds to eliminate primary flaws and zero-day edge cases.
2. **📋 Dynamic OWASP Top-10 & CWE Compliance:** Automatically detects SQL Injection (`CWE-89`), Secret Exposure (`CWE-798`), and OS Command RCE (`CWE-78`).
3. **⚡ Before vs. After Exploit Sandbox + Pytest Generator:** Proves payload neutralization and exports runnable `test_security.py` suites.
4. **🍯 Active Hacker Honeypot & Blast-Radius Simulator:** Generates decoy tarpit traps with Canary Tokens, estimates 6-month breach impact, and issues `SHA-256` tamper-proof seals.
5. **🧠 Self-Evolving Threat Memory:** Persists learned CWE signatures across sessions and exports official HTML Security Compliance Certificates.
6. **🔄 Multi-Language Secure Transpiler:** Converts hardened Python routines into memory-safe **Go**, **Rust**, or **TypeScript**.
7. **🔀 1-Click Autonomous GitHub PR & CI/CD Guard:** Opens live Pull Requests automatically and enforces continuous AST audits via GitHub Actions.

## 🛠️ Quick Start (Local Setup)
```bash
git clone https://github.com
cd codesentinel-ai
pip install -r requirements.txt
streamlit run web_app.py
```
