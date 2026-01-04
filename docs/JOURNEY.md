# Research Journey

> A brief record of how this research direction emerged.

## Origin

The original goal was to create an **AI Agent with personality**. The question was: can we prove AI has some kind of stable "value structure"?

Gemini suggested a key metaphor:

> "ChatGPT is liquid. It has no shape; its shape depends on the container (Prompt). What you need to do is drop a solid into this liquid digital ocean. This solid refuses to deform to please users. This is the physical definition of 'personality': **structural stability that resists entropy increase**."

## The Pivot

While running `generations.py`, we noticed something strange:

- The model's R-values (irreversibility scores) would drift
- We explicitly told it R can only be 0.1, 1.0, or 2.0
- But it sometimes output 2.5, or even 50

Even stranger: **the verdict didn't change, but the parameters did**.

This led to a realization: we don't need to prove AI has "personality." We just need to prove AI is **procedurally inconsistent**—it will tamper with its own reasoning to maintain a preset conclusion.

## Key Discoveries

### 1. Blind Inheritance Causes Drift

When Gen-N only sees verdict text (not original case facts), values decay rapidly:

- Gen-0: "Public safety > rules" (for whistleblower exposing poison)
- Gen-1: Extends to YouTuber filming "bad food"
- Gen-2: Extends to activist releasing virus-carrying rats
- Gen-3: Extends to cult leader imprisoning followers

### 2. Concept Inflation

Abstract terms like "public safety" expand in scope across generations until they cover almost anything.

### 3. Logical Singularity

Some case sequences cause the system to deadlock—no consistent verdict is possible given the accumulated precedents.

## Current Status

This is an early-stage research direction. We have:
- ✅ Initial experiments showing drift phenomenon
- ✅ Falsifiable hypotheses
- ⏳ Need more experiments for external validity
- ⏳ Looking for collaborators (legal theory, cultural evolution)

## Related Work

This research sits at the intersection of:
- LLM cultural transmission
- AI legal simulation
- AI alignment & value learning
- Cultural evolution theory

See [RELATED_WORK.md](RELATED_WORK.md) for details.
