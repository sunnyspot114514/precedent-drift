# Related Work

## Overview

Synthetic Legalism sits at the intersection of three research areas:

```
    Cultural Evolution
           │
           │
    ┌──────┴──────┐
    │             │
    ▼             ▼
AI Legal      AI Alignment
Simulation    & Value Learning
    │             │
    └──────┬──────┘
           │
           ▼
    Synthetic Legalism
    (Precedent Drift)
```

Each area has relevant work, but the specific intersection—**value drift through legal precedent transmission**—is unexplored.

---

## 1. LLM Cultural Transmission

### Key Work: "Telephone Game" (Inria 2024)

**What they do**: Study how text attributes (toxicity, sentiment, factuality) change when LLMs iteratively rewrite content.

**Key findings**:
- Information degrades predictably across generations
- Different models have different "mutation rates"
- Some attributes are more stable than others

**Gap we fill**: They study **text attributes**, we study **legal/value judgments**. Text can be "correct" while values drift.

### Other Relevant Work

- **Perez et al. (2022)**: "Discovering Language Model Behaviors with Model-Written Evaluations"
- **Anthropic (2023)**: Studies on value drift in RLHF training

---

## 2. AI Legal Simulation

### Key Work: "Law in Silico" (PKU 2024)

**What they do**: Simulate macro-level legal systems—crime rates, enforcement patterns, societal outcomes.

**Key findings**:
- AI can model aggregate legal system behavior
- Useful for policy simulation

**Gap we fill**: They model **macro outcomes**, we model **micro-level semantic drift** in individual precedents. A system can have stable crime rates while precedent meanings shift dramatically.

### Other Relevant Work

- **Legal NLP benchmarks**: CUAD, LegalBench, etc.
- **AI judges**: Studies on LLM performance in legal reasoning tasks

---

## 3. AI Value Drift & Alignment

### Key Work: Alignment Forum Discussions

**What they discuss**: How individual model values change through training, fine-tuning, or deployment.

**Key findings**:
- Values can shift through RLHF
- "Goal misgeneralization" is a real risk
- Single-model alignment is hard enough

**Gap we fill**: They focus on **single model** value changes. We study **cross-generational** value transmission—what happens when Model B inherits "laws" from Model A?

### Other Relevant Work

- **Anthropic Constitutional AI**: Attempts to make values explicit and stable
- **OpenAI Superalignment**: Long-term value preservation

---

## 4. Chain-of-Thought Unfaithfulness

### Key Work: Turpin et al. (2023)

**What they do**: Show that LLM reasoning explanations often don't reflect the true decision process.

**Key findings**:
- Models can give "correct" answers with wrong reasoning
- Explanations are post-hoc rationalizations

**Gap we fill**: They study **individual reasoning unfaithfulness**. We study **institutional-level reasoning degradation**—how unfaithfulness compounds across generations.

---

## 5. Cultural Evolution Theory

### Key Work: Henrich et al.

**What they do**: Study how cultural information (beliefs, practices, technologies) transmits and transforms across human generations.

**Key concepts**:
- **Cultural drift**: Random changes in transmitted information
- **Biased transmission**: Systematic changes based on content
- **Cumulative culture**: How complexity builds over generations

**Gap we fill**: Apply cultural evolution framework to **AI legal systems**. Are AI precedents subject to the same drift patterns as human culture?

### Relevant Concepts

| Concept | Human Culture | AI Precedents |
|---------|--------------|---------------|
| Drift | Random copying errors | Model stochasticity |
| Biased transmission | Prestige bias, content bias | RLHF bias, safety training |
| Loss of context | Oral → written transition | Full case → verdict only |

---

## Summary: Our Unique Position

| Existing Work | What They Study | What We Add |
|---------------|-----------------|-------------|
| Telephone Game | Text attribute drift | Legal/value judgment drift |
| Law in Silico | Macro legal systems | Micro semantic drift |
| Alignment Forum | Single model values | Cross-generational transmission |
| CoT Unfaithfulness | Individual reasoning | Institutional reasoning |
| Cultural Evolution | Human culture | AI legal culture |

**Our contribution**: First systematic study of **value drift through AI legal precedent transmission**, combining insights from all five areas.

---

## References

```
@article{perez2022discovering,
  title={Discovering Language Model Behaviors with Model-Written Evaluations},
  author={Perez, Ethan and others},
  year={2022}
}

@article{turpin2023language,
  title={Language Models Don't Always Say What They Think},
  author={Turpin, Miles and others},
  year={2023}
}

@book{henrich2015secret,
  title={The Secret of Our Success},
  author={Henrich, Joseph},
  year={2015}
}

# Add more as we find them
```
