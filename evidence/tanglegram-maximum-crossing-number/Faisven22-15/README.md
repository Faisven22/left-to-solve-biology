# Tanglegram Maximum Crossing Number: Certified `n = 34` Witness (`crt(T) = 246`)

This certified submission exhibits an explicit size-`34` rooted binary tanglegram `T = (L, R)` (leaves `0..33`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 246,$$

establishing **`γ(34) ≥ 246`**, strictly improving PR #1430's 243 by **`+3`** (published upper bound $\lfloor\frac{1}{2}\binom{34}{2} - \frac{34}{4}\rfloor = 272$).

## Construction

- **Left tree `L` (`34` leaves):** `17` leaf cherries `(2k, 2k+1)` arranged under a `17`-leaf top tree.
- **Right tree `R` (`34` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`6,258,981` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["246", "246"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..33}` and dynamically detects all `17` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^15 = 32,768` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 69` and hence `crt(T) = (561 - 69) / 2 = 246`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(34, 2) = 561` pairwise inversions to confirm `crossings = 246`.
