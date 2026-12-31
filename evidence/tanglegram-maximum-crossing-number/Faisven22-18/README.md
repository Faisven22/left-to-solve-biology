# Tanglegram Maximum Crossing Number: Certified `n = 36` Witness (`crt(T) = 281`)

This certified submission exhibits an explicit size-`36` rooted binary tanglegram `T = (L, R)` (leaves `0..35`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 281,$$

establishing **`γ(36) ≥ 281`**, setting an explicit baseline (`0 competing open PRs`) (published upper bound $\lfloor\frac{1}{2}\binom{36}{2} - \frac{36}{4}\rfloor = 306$).

## Construction

- **Left tree `L` (`36` leaves):** `18` leaf cherries `(2k, 2k+1)` arranged under a `18`-leaf top tree.
- **Right tree `R` (`36` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`2,886,210` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["281", "281"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..35}` and dynamically detects all `18` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^16 = 65,536` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 68` and hence `crt(T) = (630 - 68) / 2 = 281`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(36, 2) = 630` pairwise inversions to confirm `crossings = 281`.
