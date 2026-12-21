import os
import time
from openai import OpenAI

MODEL_NAME = "nvidia/Llama-3_1-Nemotron-70B-Instruct"

def get_client():
    api_key = os.environ.get("NEBIUS_API_KEY")
    if not api_key:
        return None
    return OpenAI(
        base_url="https://nebius.com",
        api_key=api_key
    )

def run_agent(client, system_prompt: str, user_prompt: str, demo_fallback: str) -> str:
    if client is None:
        time.sleep(1.5)
        return demo_fallback
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2
    )
    return response.choices[0].message.content

def code_sentinel_pipeline(source_code: str):
    client = get_client()
    mode = "LIVE NEBIUS AI MODE" if client else "OFFLINE DEMO MODE (Waiting for NEBIUS_API_KEY)"
    print(f"\n=== CodeSentinel AI Initialized [{mode}] ===\n")

    print("[AGENT 1: Red-Team Hacker] Scanning for exploits...")
    hacker_prompt = "You are an elite Red-Team Security Researcher. Find SQL injection, logic flaws, and vulnerabilities concisely."
    demo_audit = "1. CRITICAL: SQL Injection vulnerability via f-string interpolation on 'user_id'.\n2. HIGH: Unclosed SQLite database connection causing resource leak."
    audit_report = run_agent(client, hacker_prompt, f"Target Code:\n{source_code}", demo_audit)
    print(f"\n--- SECURITY AUDIT REPORT ---\n{audit_report}\n")

    print("[AGENT 2: Principal Architect] Engineering fix...")
    architect_prompt = "You are a Principal Software Architect. Rewrite the code to fix all vulnerabilities. Output ONLY clean Python code."
    demo_fix = """import sqlite3
from typing import List, Tuple, Any

def fetch_user_profile(user_id: str) -> List[Tuple[Any, ...]]:
    with sqlite3.connect('production.db') as db:
        cursor = db.cursor()
        cursor.execute("SELECT id, username, email FROM users WHERE id = ?", (user_id,))
        return cursor.fetchall()"""
    patched_code = run_agent(client, architect_prompt, f"Original Code:\n{source_code}\n\nAudit Report:\n{audit_report}", demo_fix)
    print(f"\n--- SELF-HEALED CODE ---\n{patched_code}\n")

SAMPLE_VULNERABLE_CODE = """
import sqlite3
def fetch_user_profile(user_id):
    db = sqlite3.connect('production.db')
    cursor = db.cursor()
    sql = f"SELECT id, username, email FROM users WHERE id = '{user_id}'"
    cursor.execute(sql)
    return cursor.fetchall()
"""

if __name__ == "__main__":
    code_sentinel_pipeline(SAMPLE_VULNERABLE_CODE)
