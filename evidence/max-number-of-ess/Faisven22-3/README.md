# A 19-Strategy Symmetric Integer Game with Exactly 1,762 Evolutionarily Stable Strategies (`U_19 >= 1762`)

This certified submission exhibits an explicit `19 x 19` symmetric positive-integer payoff matrix `A` (all entries in `[1, 9,957,127]`) that possesses **exactly `1,762` evolutionarily stable strategies (ESSs)** — strict local maximizers of $x^\top A x$ on the simplex $\Delta_{19}$ — all of support size `7`.

- **Bound established:** $U_{19} \ge 1762$.
- **Comparison:** Strictly improves the published per-dimension lower bound $U_{19} \ge 1694$ (Bomze, Schachinger and Ullrich 2018) by **`+68` (`+4.0%`)**.
- **Claim format:** `claim.json` uses the strict single-key contract `{"interval": ["1762", "1762"]}` required by `tools/biology_claim.py`, counting the exact number of ESSs of this explicit `19 x 19` game. Note $1762^{24} < 15120^{19}$, so this advances the per-dimension target $U_{19}$, not the asymptotic base $\gamma$.

## Construction

Starting from the `16 x 16` symmetric integer matrix of PR #1518 (`eereer-1`, `572` ESSs, each of support size `7`), clone strategies `k = 13` (into index `16`), `k = 0` (into index `17`), and `k = 11` (into index `18`), copying each row/column and diagonal and setting the cross-payoffs to `1` (`A[13][16] = A[0][17] = A[11][18] = 1`, all strictly below the corresponding diagonals `6,493,812`, `3,720,718`, and `3,374,458`). Equivalently, this clones `k = 11` into index `18` of PR #1528 (`1,226` ESSs).

Because each cloned pair `(k, k')` satisfies $(e_k - e_{k'})^\top A (e_k - e_{k'}) = 2(A_{kk} - 1) > 0$, no ESS can contain both copies, and every ESS containing `k` splits strictly into two distinct ESSs (one using `k`, one using `k'`). All `1,762` ESSs are verified from scratch by `run.py` without referencing PR #1518, #1527, or #1528.

## Exact Verification

`run.py` uses only the Python 3.12 standard library and exact integer / `fractions.Fraction` arithmetic (zero floating-point operations, no external inputs):

1. Verifies `A` is a `19 x 19` symmetric integer matrix.
2. Runs a complete fraction-free Sylvester/Schur-complement census over all $2^{19} - 1 = 524{,}287$ nonempty subsets of `{0..18}` on $B = c J - A$ ($c = \max(A) + 1$), finding **exactly `1,762`** ESS supports (all of size `7`).
3. Independently verifies every one of the `1,762` supports using exact `fractions.Fraction` arithmetic:
   - Exact `LDL^T` decomposition of the simplex-tangent matrix $-B_{\mathrm{tan}}^\top A_{SS} B_{\mathrm{tan}}$ on $\{u : \sum u = 0\}$ (every pivot strictly positive $\implies$ strict negative definiteness).
   - Exact solution $x_S$ of $A_{SS} x_S = v \mathbf{1}$, $\sum x_i = 1$, confirming $x_i > 0$ for all $i \in S$.
   - Exact strict complementarity $(A x)_j < v$ for all $j \notin S$.
