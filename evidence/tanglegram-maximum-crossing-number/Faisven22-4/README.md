# Tanglegram Maximum Crossing Number: Certified `n = 21` Witness (`crt(T) = 85`)

This certified submission exhibits an explicit size-`21` rooted binary tanglegram `T = (L, R)` (leaves `0..20`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 85,$$

establishing **`γ(21) ≥ 85`** (advancing past `γ(20) ≥ 74` from PR `#1526` by `+11`, and `γ(19) = 67` from PR `#1292` by `+18`).

## Construction

- Found by 24-core cherry-decoupled simulated annealing (`C = 8` cherries + `5` singletons in `L`, `13.6M` evaluations), then verified completely from scratch without any cherry-decoupling shortcut.
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["85", "85"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..20}`.
2. Builds the exact `20 x 20` Gale–Berlekamp agreement matrix `M[k][w]`.
3. Exhaustively enumerates **all `2^19 = 524,288` non-root flip vectors** of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 40` and hence `crt(T) = (210 - 40) / 2 = 85`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` and counts all `C(21, 2) = 210` pairwise inversions directly, confirming `crossings = 85`.
