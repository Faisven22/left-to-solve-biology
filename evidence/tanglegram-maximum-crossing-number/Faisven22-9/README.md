# Tanglegram Maximum Crossing Number: Certified `n = 29` Witness (`crt(T) = 171`)

This certified submission exhibits an explicit size-`29` rooted binary tanglegram `T = (L, R)` (leaves `0..28`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 171,$$

establishing **`γ(29) ≥ 171`**, setting an explicit baseline (`0 competing open PRs`) (published upper bound $\lfloor\frac{1}{2}\binom{29}{2} - \frac{29}{4}\rfloor = 196$).

## Construction

- **Left tree `L` (`29` leaves):** `14` leaf cherries `(2k, 2k+1)` arranged under a `15`-leaf top tree.
- **Right tree `R` (`29` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`8,621,818` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["171", "171"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..28}` and dynamically detects all `14` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^13 = 8,192` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 64` and hence `crt(T) = (406 - 64) / 2 = 171`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(29, 2) = 406` pairwise inversions to confirm `crossings = 171`.
