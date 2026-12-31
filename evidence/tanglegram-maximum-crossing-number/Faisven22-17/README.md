# Tanglegram Maximum Crossing Number: Certified `n = 35` Witness (`crt(T) = 257`)

This certified submission exhibits an explicit size-`35` rooted binary tanglegram `T = (L, R)` (leaves `0..34`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 257,$$

establishing **`γ(35) ≥ 257`**, setting an explicit baseline (`0 competing open PRs`) (published upper bound $\lfloor\frac{1}{2}\binom{35}{2} - \frac{35}{4}\rfloor = 289$).

## Construction

- **Left tree `L` (`35` leaves):** `17` leaf cherries `(2k, 2k+1)` arranged under a `18`-leaf top tree.
- **Right tree `R` (`35` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`2,588,240` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["257", "257"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..34}` and dynamically detects all `17` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^16 = 65,536` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 81` and hence `crt(T) = (595 - 81) / 2 = 257`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(35, 2) = 595` pairwise inversions to confirm `crossings = 257`.
