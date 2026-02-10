# Probabilistic Dictionary Optimisation
*Published: 10/02/2026*

## Introduction
> The purpose of this project is to resolve noisy or inconsistent inputs by mapping them to the most likely value within a fixed domain. It is intentionally minimal, prioritising interpretability and constrained computation over a brute force enumeration.

---

## What it does
Instead of treating all variants equally, the system prefers the most likely explanations by minimising the likelihood derived cost function. 

1. Defines a constrained domain of valid outputs
2. Creates a set of possible variants from input:
   - flips between upper and lower case
   - adjacent character swaps
   - single character deletions
   - single character insertions
3. Assigns variation to a probability and converts it to a cost
4. Returns the entries with the lowest total cost (most likely)
5. Results a ranked list of most probable matches

---

## Infrastructure Intelligence Relevance
### Suited for environments where
- Inputs arrive with small inconsistencies (case noise, typos, missing or extra characters)
- feasible region (the set of valid identifiers) is known in advance
- decisions must be fast, explainable, and bounded

#### Example applications
- Resolving service or process labels across inconsistent logging formats
- Mapping noisy user or system inputs back to original feasible region

---
