# Tanglegram Maximum Crossing Number: Certified `n = 22` Witness (`crt(T) = 95`)

This certified submission exhibits an explicit size-`22` rooted binary tanglegram `T = (L, R)` (leaves `0..21`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 95,$$

establishing **`γ(22) ≥ 95`**, strictly improving PR `#1358`'s `n = 22` lower bound of `94` by **`+1`** (published upper bound `99` from PR `#307`).

## Construction

- **Left tree `L` (`22` leaves, `5 + 6` cherry-tree split):** `11` leaf cherries `(2c, 2c+1)` for `c = 0..10` arranged under an `11`-leaf rooted binary top tree (`10 + 12` leaf split).
- **Right tree `R` (`22` leaves, `11 + 11` balanced split):** explicit rooted binary tree found by 24-core simulated annealing (31.1M evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["95", "95"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs, no cherry-decoupling shortcut):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..21}`.
2. Builds the exact `21 x 21` Gale–Berlekamp agreement matrix `M[k][w]`.
3. Exhaustively enumerates **all `2^20 = 1,048,576` non-root flip vectors** of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 41` and hence `crt(T) = (231 - 41) / 2 = 95`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` and counts all `C(22, 2) = 231` pairwise inversions directly, confirming `crossings = 95`.
