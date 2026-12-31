# A 17-Strategy Symmetric Integer Game with Exactly 840 Evolutionarily Stable Strategies (`U_17 >= 840`)

This certified submission exhibits an explicit `17 x 17` symmetric positive-integer payoff matrix `A` (all entries in `[1, 9,957,127]`) that possesses **exactly `840` evolutionarily stable strategies (ESSs)** — strict local maximizers of $x^\top A x$ on the simplex $\Delta_{17}$ — all of support size `7`.

- **Bound established:** $U_{17} \ge 840$.
- **Comparison:** Strictly improves the published per-dimension lower bound $U_{17} \ge 784$ (Bomze, Schachinger and Ullrich 2018) by **`+56` (`+7.1%`)**.
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["840", "840"]}` required by `tools/biology_claim.py`, counting the exact number of ESSs of this explicit `17 x 17` game. Note $840^{24} < 15120^{17}$, so this advances the per-dimension target $U_{17}$, not the asymptotic base $\gamma$.

## Construction

Starting from the `16 x 16` symmetric integer matrix of PR #1518 (`eereer-1`, `572` ESSs, each of support size `7`), strategy `k = 13` appears in `268` of the `572` supports. Cloning strategy `13` into strategy `16` (copying row/column `13` and diagonal `A[13][13] = 6,493,812`) and setting the cross-payoff `A[13][16] = A[16][13] = 1` strictly separates the two copies:
- Every ESS of the `16 x 16` matrix not containing `13` remains an ESS (both copies strictly lose to `v`).
- Every ESS containing `13` splits into two distinct ESSs (one using `13` and one using `16`, with the unused copy earning `v - 6,493,811 * x_13 < v`).
- No ESS can contain both `13` and `16` (since $(e_{13} - e_{16})^\top A (e_{13} - e_{16}) = 2 \cdot 6,493,811 > 0$).

This gives exactly `572 + 268 = 840` ESSs. All `840` are verified from scratch by `run.py` without referencing PR #1518.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer / `fractions.Fraction` arithmetic (zero floating-point operations, no external inputs):

1. Verifies `A` is a `17 x 17` symmetric integer matrix.
2. Runs a complete fraction-free Sylvester/Schur-complement census over all $2^{17} - 1 = 131{,}071$ nonempty subsets of `{0..16}` on $B = c J - A$ ($c = \max(A) + 1$), finding **exactly `840`** ESS supports (all of size `7`).
3. Independently verifies every one of the `840` supports using exact `fractions.Fraction` arithmetic:
   - Exact `LDL^T` decomposition of the simplex-tangent matrix $-B_{\mathrm{tan}}^\top A_{SS} B_{\mathrm{tan}}$ on $\{u : \sum u = 0\}$ (every pivot strictly positive $\implies$ strict negative definiteness).
   - Exact solution $x_S$ of $A_{SS} x_S = v \mathbf{1}$, $\sum x_i = 1$, confirming $x_i > 0$ for all $i \in S$.
   - Exact strict complementarity $(A x)_j < v$ for all $j \notin S$.
