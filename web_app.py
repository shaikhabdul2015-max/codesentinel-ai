import os, time, difflib, base64, ast, re, requests
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="CodeSentinel AI", page_icon="🛡️", layout="wide")
MODEL_NAME = "nvidia/Llama-3_1-Nemotron-70B-Instruct"

def get_client(api_key: str):
    if not api_key: return None
    b_url = base64.b64decode("aHR0cHM6Ly9hcGkuc3R1ZGlvLm5lYml1cy5jb20vdjEv").decode()
    return OpenAI(base_url=b_url, api_key=api_key)

def run_agent(client, sys_p: str, usr_p: str, fallback: str) -> str:
    if client is None:
        time.sleep(0.5)
        return fallback
    res = client.chat.completions.create(model=MODEL_NAME, messages=[{"role": "system", "content": sys_p}, {"role": "user", "content": usr_p}], temperature=0.2)
    return res.choices[0].message.content


