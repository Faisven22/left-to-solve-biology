# Tanglegram Maximum Crossing Number: Certified `n = 37` Witness (`crt(T) = 291`)

This certified submission exhibits an explicit size-`37` rooted binary tanglegram `T = (L, R)` (leaves `0..36`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 291,$$

establishing **`γ(37) ≥ 291`** (published upper bound $\lfloor\frac{1}{2}\binom{37}{2} - \frac{37}{4}\rfloor = 324$).

## Construction

- **Left tree `L` (`37` leaves):** `18` leaf cherries `(2k, 2k+1)` arranged under a `19`-leaf top tree.
- **Right tree `R` (`37` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`1,764,263` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["291", "291"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..36}` and dynamically detects all `18` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^17 = 131,072` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 84` and hence `crt(T) = (666 - 84) / 2 = 291`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(37, 2) = 666` pairwise inversions to confirm `crossings = 291`.
