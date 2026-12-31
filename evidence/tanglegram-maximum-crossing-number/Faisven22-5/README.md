# Tanglegram Maximum Crossing Number: Certified `n = 24` Witness (`crt(T) = 118`)

This certified submission exhibits an explicit size-`24` rooted binary tanglegram `T = (L, R)` (leaves `0..23`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 118,$$

establishing **`γ(24) ≥ 118`** (upper bound $\frac{1}{2}\binom{24}{2} - \frac{24}{4} = 132$).

## Construction

- **Left tree `L` (`24` leaves):** `12` leaf cherries `(2c, 2c+1)` arranged under a `12`-leaf top tree.
- **Right tree `R` (`24` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`16.8M` evaluations for `C=12` and `6.8M` for `C=9`).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["118", "118"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..23}` and dynamically detects all `12` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^10 = 1,024` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 40` and hence `crt(T) = (276 - 40) / 2 = 118`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(24, 2) = 276` pairwise inversions to confirm `crossings = 118`.
