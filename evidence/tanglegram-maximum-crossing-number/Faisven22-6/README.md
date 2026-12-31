# Tanglegram Maximum Crossing Number: Certified `n = 26` Witness (`crt(T) = 137`)

This certified submission exhibits an explicit size-`26` rooted binary tanglegram `T = (L, R)` (leaves `0..25`, matched by equal leaf label) whose exact minimum tangle crossing number is:

$$\operatorname{crt}(T) = 137,$$

establishing **`γ(26) ≥ 137`**, strictly improving PR `#1414`'s `n = 26` lower bound of `132` by **`+5`**.

## Construction

- **Left tree `L` (`26` leaves):** `13` leaf cherries `(2c, 2c+1)` arranged under a `13`-leaf top tree.
- **Right tree `R` (`26` leaves):** explicit rooted binary tree found by 24-core cherry-decoupled simulated annealing (`17.1M` evaluations for `C=13` and `5.5M` for `C=10`).
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["137", "137"]}` required by `tools/biology_claim.py`.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floats, no external inputs):

1. Validates `L` and `R` are rooted binary trees with exact leaf set `{0..25}` and dynamically detects all `13` leaf cherries of `L`.
2. Runs a built-in exact self-test verifying the cherry-decoupled formula matches full `2^(n-2)` brute-force enumeration on `30` random `n = 10` (`C = 5`) and `10` random `n = 12` (`C = 6`) cherry tanglegrams.
3. Exhaustively enumerates all `2^11 = 2,048` non-root top-tree flip vectors of `L` in exact integer Gray-code order, proving `max_f sum_w |S[w]| = 51` and hence `crt(T) = (325 - 51) / 2 = 137`.
4. Constructs an explicit attaining layout `(ord_L, ord_R)` (aligning each cherry flip with `S_base[w_c]`) and directly counts all `C(26, 2) = 325` pairwise inversions to confirm `crossings = 137`.
