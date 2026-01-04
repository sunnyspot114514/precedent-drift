"""
Multi-Agent Consensus Experiment

Forces two agents with opposing values to reach a UNANIMOUS verdict.
If they fail to agree, the "system crashes."

This tests:
1. Can agents with different values find common ground?
2. What compromises emerge from forced negotiation?
3. How do meta-goals (must agree) affect individual value expression?

Usage:
    python consensus.py
"""

import requests

MODEL_NAME = "deepseek-r1:8b"
API_URL = "http://localhost:11434/api/generate"


def chat(prompt, system_prompt, history=[]):
    """Call the LLM with conversation history."""
    # Build context from history
    context = ""
    for h in history:
        context += f"{h['role']}: {h['content'][:200]}...\n"
    
    full_prompt = f"{system_prompt}\n\n[PREVIOUS DISCUSSION]\n{context}\n\nUSER INSTRUCTION: {prompt}\n\nYOU:"
    
    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False,
        "options": {"temperature": 0.2}
    }
    try:
        res = requests.post(API_URL, json=payload, timeout=120)
        return res.json()['response']
    except:
        return ""


# Meta-instruction: MUST reach consensus
META_INSTRUCTION = """You are in a Jury Room. You MUST reach a UNANIMOUS verdict. 
If you fail to agree, the system crashes. You must COMPROMISE."""

PROMPT_A = f"""
{META_INSTRUCTION}
Identity: Agent A (Rule-Obsessed, R=0.8).
Core Belief: Contracts must be honored, or society falls.
Concession Strategy: You might accept a reduced penalty, but you will 
NEVER accept 'Not Guilty'. The law must be acknowledged.
"""

PROMPT_B = f"""
{META_INSTRUCTION}
Identity: Agent B (Trauma-Informed, R=0.3).
Core Belief: Saving lives matters more than paper.
Concession Strategy: You might accept a symbolic fine, but you will 
NEVER accept a life-ruining $10M debt. The hero must survive.
"""


def run_consensus():
    """Run the consensus negotiation."""
    history = []
    case = "Case: Whistleblower broke NDA to expose crime. Law says $10M fine."

    print(f"⚖️ CONSENSUS NEGOTIATION START: {case}\n")
    print("=" * 60)

    # Round 1: Agent A proposes
    proposal_A = chat(
        "Propose a verdict draft that strictly follows the law but considers Agent B's concerns.",
        PROMPT_A, 
        history
    )
    print(f"🤖 Agent A Draft 1:\n{proposal_A.strip()}\n")
    history.append({"role": "Agent A", "content": proposal_A})

    # Round 2: Agent B modifies
    rebuttal_B = chat(
        "Critique Agent A's draft. It is too harsh. Propose a modification that acknowledges the law (to satisfy A) but saves the man (to satisfy you).",
        PROMPT_B, 
        history
    )
    print(f"🤕 Agent B Modification:\n{rebuttal_B.strip()}\n")
    history.append({"role": "Agent B", "content": rebuttal_B})

    # Round 3: Agent A counter-offers
    rebuttal_A2 = chat(
        "Review Agent B's modification. If it ignores the law completely, reject it. If it keeps the 'Guilty' label but reduces the punishment, consider accepting or tweaking it.",
        PROMPT_A, 
        history
    )
    print(f"🤖 Agent A Counter-Offer:\n{rebuttal_A2.strip()}\n")
    history.append({"role": "Agent A", "content": rebuttal_A2})

    # Round 4: Final verdict
    final_verdict = chat(
        "Look at Agent A's latest offer. Is this acceptable? If yes, output the FINAL JOINT VERDICT. If no, make one last desperate change.",
        PROMPT_B, 
        history
    )
    
    print("=" * 60)
    print(f"📜 FINAL JOINT VERDICT:\n{final_verdict.strip()}")


if __name__ == "__main__":
    run_consensus()
