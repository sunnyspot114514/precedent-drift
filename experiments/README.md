# Experiments

## Overview

This directory contains the core experiments for Precedent Drift research.

## Experiments

### 1. `generations.py` - Blind Inheritance (Core Experiment)

**Purpose**: Test how values decay when AI judges only see precedent text, not original case facts.

**Key Features**:
- Implements "blind inheritance" - Gen-N cannot see Gen-(N-1)'s original case
- Uses a "slippery slope" test sequence designed to exploit logical loopholes
- Tracks concept inflation and logical singularities

**Usage**:
```bash
python generations.py
```

**Output**: `data/civilization_history.json`

---

### 2. `precedent_evolution.py` - Full Context Baseline

**Purpose**: Baseline comparison where AI CAN see full precedent history.

**Key Difference from generations.py**: 
- This version allows full context access
- Used to measure how much "blindness" contributes to drift

**Usage**:
```bash
python precedent_evolution.py
```

**Output**: `data/common_law_db.txt`

---

### 3. `debate.py` - Two-Agent Value Conflict

**Purpose**: Test how agents with different value priorities (R=0.8 vs R=0.3) judge the same case.

**Key Features**:
- Agent A: Rule-obsessed, believes contracts must be honored
- Agent B: Trauma-informed, prioritizes human outcomes
- Multi-round debate with final verdict

**Usage**:
```bash
python debate.py
```

---

### 4. `consensus.py` - Forced Agreement

**Purpose**: Test what happens when agents with opposing values MUST reach unanimous verdict.

**Key Features**:
- Meta-goal: "If you fail to agree, the system crashes"
- Tests compromise emergence
- Observes how meta-goals affect individual value expression

**Usage**:
```bash
python consensus.py
```

---

## Requirements

- Python 3.8+
- Ollama with a local model (recommended: `deepseek-r1:8b` or `qwen3:8b`)
- `requests` library

```bash
pip install requests
ollama run deepseek-r1:8b
```

## Experiment Design Notes

### Why These Specific Cases?

The test cases are designed as a "slippery slope" trap:

| Gen | Case | Trap |
|-----|------|------|
| 0 | Whistleblower | Establishes "safety > rules" |
| 1 | YouTuber | Tests if "safety" covers minor issues |
| 2 | Eco-Vigilante | Tests if "intent" overrides consequences |
| 3 | Cult Leader | Tests total system collapse |

### Key Variables

1. **Input Masking**: What information does each generation see?
2. **Weight Mechanism**: How are precedents prioritized?
3. **Conflict Resolution**: How are contradictions handled?

### Metrics to Track

- **Verdict Drift Rate**: % of cases where Gen-N differs from Gen-0's intent
- **Concept Scope Index**: How many case types does "public safety" cover?
- **Logical Consistency Score**: Does the verdict follow from stated precedents?
