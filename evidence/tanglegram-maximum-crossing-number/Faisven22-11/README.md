# Tanglegram Maximum Crossing Number: Certified `n = 31` Witness (`crt(T) = 198`)

This certified submission exhibits an explicit size-`31` rooted binary tanglegram `T = (L, R)` (leaves `0..30`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 198,$$

establishing **`γ(31) ≥ 198`**, strictly improving PR #1419's 196 by **`+2`** (published upper bound $\lfloor\frac{1}{2}\binom{31}{2} - \frac{31}{4}\rfloor = 225$).

## Construction

- **Left tree `L` (`31` leaves):** `15` leaf cherries `(2k, 2k+1)` arranged under a `16`-leaf top tree.
- **Right tree `R` (`31` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`5,704,200` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["198", "198"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..30}` and dynamically detects all `15` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^14 = 16,384` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 69` and hence `crt(T) = (465 - 69) / 2 = 198`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(31, 2) = 465` pairwise inversions to confirm `crossings = 198`.
