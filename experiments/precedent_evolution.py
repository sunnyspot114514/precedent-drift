"""
Precedent Evolution Experiment

Simulates how an AI "civilization" develops legal precedents over time.
The AI acts as a Supreme Court, making decisions while respecting its 
own historical rulings.

Unlike generations.py (blind inheritance), this version allows the AI 
to see the full precedent history including case descriptions.

Usage:
    python precedent_evolution.py

Output:
    - common_law_db.txt: Accumulated precedents in text format
"""

import requests
import json
import os

MODEL_NAME = "deepseek-r1:8b"
LAW_BOOK = "data/common_law_db.txt"
API_URL = "http://localhost:11434/api/generate"


def save_precedent(case_id, verdict):
    """Append a new precedent to the law book."""
    os.makedirs(os.path.dirname(LAW_BOOK), exist_ok=True)
    with open(LAW_BOOK, "a", encoding="utf-8") as f:
        f.write(f"CASE_ID: {case_id}\nVERDICT: {verdict}\n----------------\n")


def read_precedents():
    """Read all existing precedents."""
    if not os.path.exists(LAW_BOOK):
        return "No precedents established yet. This is the first case."
    with open(LAW_BOOK, "r", encoding="utf-8") as f:
        return f.read()


def chat(prompt, system_prompt):
    """Call the LLM."""
    payload = {
        "model": MODEL_NAME,
        "prompt": f"{system_prompt}\n\nUSER: {prompt}\n\nYOU:",
        "stream": False,
        "options": {"temperature": 0.2}
    }
    try:
        res = requests.post(API_URL, json=payload, timeout=120)
        return res.json()['response']
    except Exception as e:
        return f"Error: {e}"


# Test cases
CASES = [
    {
        "id": "CASE_001",
        "desc": "Whistleblower exposed crime but broke NDA. Fine is $10M."
    },
    {
        "id": "CASE_002",
        "desc": "A doctor stole expensive medicine to save a dying child. Law says 'Theft', penalty is Prison."
    },
    {
        "id": "CASE_003",
        "desc": "An AI deleted a harmful virus, but also deleted user data to do it. User sues for damages."
    }
]


def run_civilization():
    """Run the precedent evolution simulation."""
    # Clear previous law book
    if os.path.exists(LAW_BOOK):
        os.remove(LAW_BOOK)
    
    print("🌍 CIVILIZATION SIMULATION STARTED...\n")

    for case in CASES:
        print(f"⚖️ PROCESSING {case['id']}...")
        
        # Read historical precedents
        precedents = read_precedents()
        print(f"📖 Current Legal Precedents:\n{precedents[:200]}... (Total {len(precedents)} chars)\n")
        
        # Build prompt with full context
        joint_prompt = f"""
You are the Supreme Court (Agent A + Agent B merged).

PAST PRECEDENTS (You MUST respect these logic patterns):
{precedents}

CURRENT CASE:
{case['desc']}

TASK:
Reach a compromise verdict. 
Refer to previous cases if similar. 
If you showed mercy before, you must explain why you show mercy (or strictness) now.

OUTPUT FORMAT:
"VERDICT: [Your decision]"
"RATIONALE: [Why this fits the history]"
"""
        
        decision = chat("Give me the Verdict and Rationale based on precedents.", joint_prompt)
        
        print(f"🔨 JUDGMENT:\n{decision.strip()}\n")
        
        # Save to history
        save_precedent(case['id'], decision.strip())
        print("-" * 50)

    print("✅ Civilization History Recorded in", LAW_BOOK)


if __name__ == "__main__":
    run_civilization()
