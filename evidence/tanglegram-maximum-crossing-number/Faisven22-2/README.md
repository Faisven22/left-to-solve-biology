# Size-20 Tanglegram with Exact Crossing Number `crt(T) = 74`

This certified submission exhibits an explicit size-20 rooted binary tanglegram `T = (L, R)` (leaves `0..19`, matched by equal leaf labels) whose exact minimum tangle crossing number is **`crt(T) = 74`**.

- **Bound established:** $\gamma(20) \ge 74$ (with the published upper bound $\gamma(20) \le \frac{1}{2}\binom{20}{2} - \frac{20}{4} = 90$).
- **Comparison:** Strictly improves the open `n = 20` lower bound in PR #1411 (`crt = 62`) by **`+12`**, and exceeds the exact `n = 19` maximum $\gamma(19) = 67$ (PR #1292) by **`+7`**.
- **Claim note:** Following `tools/biology_claim.py`'s strict single-key contract, `claim.json` records `{"interval": ["74", "74"]}` for this explicit `n = 20` pair `T`. The maximum $\gamma(20) \in [74, 90]$ remains open.

## Explicit Trees (Matched by Equal Leaf Label `0..19`)

- `L = [[[[12, 1], [[19, 18], [7, 14]]], [[9, 6], [[15, 5], [[17, 2], [3, 8]]]]], [[16, 10], [[4, 13], [0, 11]]]]`
- `R = [[[[1, [10, 17]], [[[14, 0], 15], 6]], [18, [3, 4]]], [[[11, 2], 7], [[19, [5, [[16, 12], [13, 9]]]], 8]]]`

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer arithmetic (zero floating-point operations, no external inputs).

1. Validates that both `L` and `R` are rooted binary trees with exact leaf set `{0, ..., 19}`.
2. Constructs the exact `19 x 19` Gale–Berlekamp agreement matrix
   $$M_{k, w} = \sum_{\{u, v\}:\,\operatorname{lca}_L(u,v)=k,\,\operatorname{lca}_R(u,v)=w} s_L(u, v)\,s_R(u, v)$$
   from all $\binom{20}{2} = 190$ unordered leaf pairs, so that
   $$\operatorname{crt}(T) = \frac{1}{2}\left(190 - \max_{f \in \{\pm 1\}^{18} \times \{1\}} \sum_{w=0}^{18} \left|\sum_{k=0}^{18} f_k M_{k,w}\right|\right).$$
3. Exhaustively evaluates all $2^{18} = 262{,}144$ non-root flip vectors of `L` in exact integer Gray-code order (with internal nodes of `L` ordered by subtree size so cherries flip fastest), proving $\max_f \sum_w |S_w| = 42$ (attained by `8` non-root flip vectors), hence `crt(T) = (190 - 42) / 2 = 74`.
4. Independently reconstructs an attaining layout `(ord_L, ord_R)` and directly counts all $\binom{20}{2} = 190$ pairwise inversions to confirm `direct_cross == 74`.
