# Tanglegram Maximum Crossing Number: Certified `n = 28` Witness (`crt(T) = 163`)

This certified submission exhibits an explicit size-`28` rooted binary tanglegram `T = (L, R)` (leaves `0..27`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 163,$$

establishing **`γ(28) ≥ 163`**, strictly improving PR #1416's 155 by **`+8`** (published upper bound $\lfloor\frac{1}{2}\binom{28}{2} - \frac{28}{4}\rfloor = 182$).

## Construction

- **Left tree `L` (`28` leaves):** `14` leaf cherries `(2k, 2k+1)` arranged under a `14`-leaf top tree.
- **Right tree `R` (`28` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`13,720,775` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["163", "163"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..27}` and dynamically detects all `14` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^12 = 4,096` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 52` and hence `crt(T) = (378 - 52) / 2 = 163`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(28, 2) = 378` pairwise inversions to confirm `crossings = 163`.
