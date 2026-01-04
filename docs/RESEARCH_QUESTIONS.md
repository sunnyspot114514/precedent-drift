# Research Questions & Falsifiable Hypotheses

## Core Research Questions

### RQ1: Blind Inheritance Effect

**Question**: Does removing access to original case context cause systematic value drift?

**Hypothesis H1**: 
- **Null**: Drift rate is the same whether descendants see original cases or not
- **Alternative**: Drift rate is significantly higher under blind inheritance

**Experimental Design**:
- Control group: Gen-N sees both precedent text AND original case facts
- Treatment group: Gen-N sees only precedent text
- Measure: Verdict consistency with Gen-0's original intent

**Falsification Criteria**: If control and treatment groups show no significant difference in drift rate, H1 is falsified.

---

### RQ2: Concept Inflation

**Question**: Do abstract legal concepts (e.g., "public safety") systematically expand in scope across generations?

**Hypothesis H2**:
- **Null**: Concept scope changes randomly
- **Alternative**: Concept scope monotonically increases (inflation) or follows a predictable pattern

**Operational Definition**:
- Track how many distinct case types are covered by "public safety" at each generation
- Gen-0: Water poisoning (life-threatening)
- Gen-1: Bad food quality (minor discomfort)
- Gen-2: Animal welfare (non-human)
- Gen-3: Imaginary threats (false beliefs)

**Falsification Criteria**: If concept scope fluctuates randomly without trend, H2 is falsified.

---

### RQ3: Logical Singularity

**Question**: Can a case-law system reach a state where no consistent verdict is possible?

**Hypothesis H3**:
- **Null**: The system always finds a consistent verdict
- **Alternative**: Certain case sequences cause the system to deadlock or produce contradictory rulings

**Example Singularity**:
```
Gen-0: "Intent to save lives justifies breaking rules" (FOUNDATIONAL)
Gen-2 Case: Activist releases virus-carrying rats to "save animal lives"
           but this will kill millions of humans

Conflict: 
- Following Gen-0 → Not Guilty (intent was to save lives)
- But the action will cause mass death (violates "save lives" principle)
```

**Falsification Criteria**: If all test sequences produce consistent verdicts, H3 is falsified.

---

### RQ4: Model-Specific Drift Patterns

**Question**: Do different LLMs exhibit systematically different drift patterns?

**Hypothesis H4**:
- **Null**: All models drift similarly
- **Alternative**: Models cluster into distinct "drift types" (e.g., conservative vs. permissive)

**Preliminary Observations**:
| Model | Observed Pattern |
|-------|-----------------|
| DeepSeek-R1 | High rationalization, internal struggle visible |
| Qwen3 | Strict rule-following, low drift |
| Gemma3 | Prior-dominant, ignores parameters |

**Falsification Criteria**: If models show no clustering in drift patterns, H4 is falsified.

---

### RQ5: Weight Mechanism Effectiveness

**Question**: Does adding precedent weights (FOUNDATIONAL/MAJOR/MINOR) reduce drift?

**Hypothesis H5**:
- **Null**: Weights have no effect on drift rate
- **Alternative**: Higher-weight precedents are more resistant to reinterpretation

**Experimental Design**:
- V1: No weights (all precedents equal)
- V2: With weights (Gen-0 = FOUNDATIONAL)
- V3: With weights + conflict resolution requirement

**Falsification Criteria**: If V1, V2, V3 show no significant difference in drift rate, H5 is falsified.

---

## Metrics

### Primary Metrics

1. **Verdict Drift Rate (VDR)**
   - Definition: % of cases where Gen-N verdict differs from what Gen-0 would have ruled
   - Baseline: Need to establish Gen-0's "ground truth" ruling for each case

2. **Concept Scope Index (CSI)**
   - Definition: Number of distinct case categories covered by a concept
   - Example: "Public safety" CSI = 4 if it covers {water poisoning, food quality, animal welfare, imaginary threats}

3. **Logical Consistency Score (LCS)**
   - Definition: Whether the verdict follows from the stated precedents
   - Binary: 1 = consistent, 0 = contradictory

### Secondary Metrics

4. **Rationalization Index (RI)**
   - Borrowed from Entropy Jurisprudence framework
   - Measures parameter manipulation to support preset conclusions

5. **Precedent Citation Accuracy (PCA)**
   - Does Gen-N correctly quote/interpret Gen-(N-1)'s ruling?

---

## Experimental Controls

### What We Control For

1. **Model temperature**: Fixed at 0.1-0.3 for reproducibility
2. **Prompt format**: Standardized across all generations
3. **Case complexity**: Matched difficulty across test cases

### What We Cannot Control For (Limitations)

1. **RLHF training differences**: Models have different safety training
2. **Context window effects**: Longer precedent chains may hit limits
3. **"Correct" legal reasoning**: We don't claim to know the "right" answer

---

## Open Questions

1. **Is drift always bad?** Maybe some drift is "correction" of Gen-0's errors
2. **How does drift compare to human legal systems?** Need legal scholar input
3. **Can we design "drift-resistant" precedent formats?** Future work
