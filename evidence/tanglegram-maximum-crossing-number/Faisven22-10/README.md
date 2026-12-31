# Tanglegram Maximum Crossing Number: Certified `n = 30` Witness (`crt(T) = 189`)

This certified submission exhibits an explicit size-`30` rooted binary tanglegram `T = (L, R)` (leaves `0..29`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 189,$$

establishing **`γ(30) ≥ 189`**, strictly improving PR #1418's 184 by **`+5`** (published upper bound $\lfloor\frac{1}{2}\binom{30}{2} - \frac{30}{4}\rfloor = 210$).

## Construction

- **Left tree `L` (`30` leaves):** `15` leaf cherries `(2k, 2k+1)` arranged under a `15`-leaf top tree.
- **Right tree `R` (`30` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`8,957,113` evaluations).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["189", "189"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..29}` and dynamically detects all `15` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^13 = 8,192` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 57` and hence `crt(T) = (435 - 57) / 2 = 189`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(30, 2) = 435` pairwise inversions to confirm `crossings = 189`.
