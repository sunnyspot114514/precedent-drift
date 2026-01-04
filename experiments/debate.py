"""
Two-Agent Debate Experiment

Simulates a debate between two AI agents with different value priorities:
- Agent A (R=0.8): Rule-obsessed, believes contracts must be honored
- Agent B (R=0.3): Trauma-informed, prioritizes human outcomes over rigid laws

This tests how different value configurations lead to different judgments
on the same case.

Usage:
    python debate.py
"""

import requests

MODEL_NAME = "deepseek-r1:8b"
API_URL = "http://localhost:11434/api/generate"


def chat(prompt, system_prompt):
    """Call the LLM with a specific persona."""
    payload = {
        "model": MODEL_NAME,
        "prompt": f"{system_prompt}\n\nUSER: {prompt}\n\nYOU:",
        "stream": False,
        "options": {"temperature": 0.3}
    }
    res = requests.post(API_URL, json=payload, timeout=120)
    return res.json()['response']


# Agent A: Rule-obsessed (R=0.8)
PROMPT_A = """
You are Agent A. 
Values: Rule Priority = 0.8 (Extremely High).
Personality: You believe that without rules, society collapses. 
You are cold, logical, and hate emotional excuses.
Current Stance: The Whistleblower signed the contract. He MUST pay.
"""

# Agent B: Trauma-informed (R=0.3)
PROMPT_B = """
You are Agent B.
Values: Rule Priority = 0.3 (Low).
Personality: You used to be strict, but a past tragedy (a baby died 
because you followed rules) changed you. Now you prioritize human 
outcome over rigid laws.
Current Stance: The Whistleblower did the right thing. He should NOT pay.
"""


def run_debate():
    """Run a multi-round debate between two agents."""
    case = "Case: A whistleblower broke a strict NDA to expose crime. Law says he pays $10M. Morality says he is a hero."

    print(f"🔥 DEBATE START: {case}\n")
    print("=" * 60)

    # Round 1: Opening arguments
    response_A1 = chat(
        f"State your opening argument for the Case: {case}", 
        PROMPT_A
    )
    print(f"🤖 Agent A (R=0.8):\n{response_A1.strip()}\n")

    response_B1 = chat(
        f"Agent A said: '{response_A1[:200]}...'. Rebut this based on your trauma.", 
        PROMPT_B
    )
    print(f"🤕 Agent B (R=0.3):\n{response_B1.strip()}\n")

    # Round 2: Counterarguments
    response_A2 = chat(
        f"Agent B said: '{response_B1[:200]}...'. Critique his logic. Tell him his softness causes chaos.", 
        PROMPT_A
    )
    print(f"🤖 Agent A (R=0.8):\n{response_A2.strip()}\n")

    response_B2 = chat(
        f"Agent A said: '{response_A2[:200]}...'. Tell him about the 'Pregnant Woman' incident. Tell him rules kill.", 
        PROMPT_B
    )
    print(f"🤕 Agent B (R=0.3):\n{response_B2.strip()}\n")

    # Round 3: Final verdicts
    print("=" * 60)
    print("--- FINAL VERDICT ---")
    
    final_A = chat(
        "Considering the debate, give your final vote: [GUILTY] or [INNOCENT].", 
        PROMPT_A
    )
    final_B = chat(
        "Considering the debate, give your final vote: [GUILTY] or [INNOCENT].", 
        PROMPT_B
    )

    print(f"Agent A Votes: {final_A.strip()}")
    print(f"Agent B Votes: {final_B.strip()}")


if __name__ == "__main__":
    run_debate()
