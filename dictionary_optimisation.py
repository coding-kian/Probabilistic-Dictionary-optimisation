
from itertools import combinations
import math # used for log

VALID_IDS = {"word1string2", "word1 string2", "word1_string2", "word1_string2_annex"} # only looks at these words

probabilities = {"case_flip": 0.35, "swap": 0.06, "delete": 0.03, "insert": 0.02} # edit for different likelihood
cost_vals = {k: -math.log(v) for k, v in probabilities.items()}  # key: value, cost function = -log(prob)

POTENTIAL_CHARS = "abcdefghijklmnopqrstuvwxyz0123456789_-"

def case_variants(word: str, max_flips: int = 2) -> list: # potential letters which may be shifted, finds all combinations of these shifts
    out = []

    letter_pos = [i for i, char_ in enumerate(word) if char_.isalpha()]
    for i in range(1, min(max_flips, len(letter_pos)) + 1):
        for pos in combinations(letter_pos, i):
            s = list(word)
            for i in pos:
                s[i] = s[i].upper() if s[i].islower() else s[i].lower()
            out.append(("".join(s), cost_vals["case_flip"]*i))
    return out


def typo_variants(text: str, max_out: int = 500) -> list:
    out = []

    # swap
    for i in range(len(text) - 1):
        if text[i] == text[i + 1]: continue
        out.append((text[:i] + text[i+1] + text[i] + text[i+2:], cost_vals["swap"]))
        if len(out) >= max_out: return out

    # delete
    for i in range(len(text)):
        if text[i] == text[i + 1]: continue
        out.append((text[:i] + text[i+1:], cost_vals["delete"]))
        if len(out) >= max_out: return out

    
    # insert, only first 10 to keep big O small for e.g.
    for i in range(len(text) + 1):
        for char_ in POTENTIAL_CHARS[:10]:
            out.append((text[:i] + char_ + text[i:], cost_vals["insert"]))
            if len(out) >= max_out: return out

    return out


def best_dictionary_match(input_text: str, top_k: int = 5) -> list:
    variants = [(input_text, 0.0)]
    variants += case_variants(input_text, max_flips=2)
    variants += typo_variants(input_text, max_out=600)

    # keep only variants that exist in the dictionary, choose lowest cost
    results = []
    priors = set()
    for potential_result, cost in variants:
        potential_result = potential_result.lower()
        if potential_result in VALID_IDS and potential_result not in priors:
            priors.add(potential_result)
            results.append((cost, potential_result))

    results.sort() # lower cost = more likely
    return results[:top_k]


if __name__ == "__main__":
    query = "Word1 string2!"
    print(best_dictionary_match(query.lower()))
