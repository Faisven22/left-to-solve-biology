#!/usr/bin/env python3
"""Certified lower bound for max-number-of-ess (n = 19): U_19 >= 1762.

Exhibits an explicit 19 x 19 symmetric positive-integer payoff matrix A
(entries in [1, 9957127]) with EXACTLY 1762 evolutionarily stable strategies
(strict local maximizers of x^T A x on the simplex Delta_19), all of support
size 7, strictly beating the published per-dimension lower bound U_19 >= 1694
(Bomze, Schachinger and Ullrich 2018) by +68 (+4.0%).

Construction:
  Obtained from the 16 x 16 symmetric integer matrix of PR #1518 (eereer,
  U_16 >= 572, all 572 ESS supports of size 7) by cloning strategies k = 13
  (into index 16), k = 0 (into index 17), and k = 11 (into index 18), with
  cross-payoffs A[13][16] = A[16][13] = 1 < A[13][13] = 6493812,
  A[0][17] = A[17][0] = 1 < A[0][0] = 3720718, and
  A[11][18] = A[18][11] = 1 < A[11][11] = 3374458.
  (Equivalently, cloning k = 11 into index 18 of PR #1528, which has 1226 ESSs.)
  This yields exactly 1762 pairwise distinct ESS supports, verified completely
  from scratch below without relying on PR #1518, #1527, or #1528.

Exact verification (100% pure Python 3.12 stdlib, zero floats):
  1. Checks A is a 19 x 19 symmetric integer matrix.
  2. Sets B = c*J - A with c = max(A) + 1 (minimizing x^T B x on Delta_19 is
     identical to maximizing x^T A x).
  3. Runs a complete fraction-free Sylvester/Schur-complement census over all
     2^19 - 1 nonempty subsets of {0..18}, pruning only prefixes whose Schur
     pivot is <= 0 (so no superset can be positive definite).
  4. For every surviving positive-definite principal submatrix B_SS, solves
     B_SS w = det * 1 in exact integers, checks every w_i > 0, checks
     (B w)_j > det strictly for all j not in S (strict complementarity), and
     independently verifies the exact simplex-tangent LDL^T decomposition of
     -B_tan^T A_SS B_tan using Python fractions.Fraction.
  5. Prints {"interval": ["1762", "1762"]} (single-key format required by
     tools/biology_claim.py).
"""
from fractions import Fraction
import json


A = (
    (3720718, 5449107, 4913506, 7742594, 9198590, 8596806, 7742594, 9198590, 8596806, 8091372, 9414055, 8690476, 9730365, 8417482, 7184527, 6991801, 8417482, 1, 8690476),
    (5449107, 2845657, 5885741, 9218554, 6879639, 9398078, 9218554, 6879639, 9398078, 9055355, 6645879, 9430573, 8141974, 7308846, 9037167, 9947554, 7308846, 5449107, 9430573),
    (4913506, 5885741, 4244953, 8628133, 9329045, 7461697, 8628133, 9329045, 7461697, 8443026, 9078719, 7149369, 7295701, 8447420, 9637315, 6862002, 8447420, 4913506, 7149369),
    (7742594, 9218554, 8628133, 3972281, 5725484, 4700058, 7916478, 8927038, 8942458, 7927948, 9056089, 8683964, 9864880, 8357431, 7024697, 7251422, 8357431, 7742594, 8683964),
    (9198590, 6879639, 9329045, 5725484, 4073791, 5770047, 8927038, 6665506, 9209964, 8972212, 6800885, 9401576, 8110355, 7302519, 8616964, 9722630, 7302519, 9198590, 9401576),
    (8596806, 9398078, 7461697, 4700058, 5770047, 3129366, 8942458, 9209964, 7679683, 8800664, 9198844, 7376519, 7268380, 8493580, 9936886, 7028169, 8493580, 8596806, 7376519),
    (7742594, 9218554, 8628133, 7916478, 8927038, 8942458, 3972281, 5725484, 4700058, 7927948, 9056089, 8683964, 9864880, 8357431, 7024697, 7251422, 8357431, 7742594, 8683964),
    (9198590, 6879639, 9329045, 8927038, 6665506, 9209964, 5725484, 4073791, 5770047, 8972212, 6800885, 9401576, 8110355, 7302519, 8616964, 9722630, 7302519, 9198590, 9401576),
    (8596806, 9398078, 7461697, 8942458, 9209964, 7679683, 4700058, 5770047, 3129366, 8800664, 9198844, 7376519, 7268380, 8493580, 9936886, 7028169, 8493580, 8596806, 7376519),
    (8091372, 9055355, 8443026, 7927948, 8972212, 8800664, 7927948, 8972212, 8800664, 3868771, 5449702, 4674147, 9786859, 8355120, 6994827, 7476393, 8355120, 8091372, 4674147),
    (9414055, 6645879, 9078719, 9056089, 6800885, 9198844, 9056089, 6800885, 9198844, 5449702, 3672652, 5909873, 8145255, 7354942, 8719326, 9957127, 7354942, 9414055, 5909873),
    (8690476, 9430573, 7149369, 8683964, 9401576, 7376519, 8683964, 9401576, 7376519, 4674147, 5909873, 3374458, 7302863, 8553725, 9579616, 6928130, 8553725, 8690476, 1),
    (9730365, 8141974, 7295701, 9864880, 8110355, 7268380, 9864880, 8110355, 7268380, 9786859, 8145255, 7302863, 1, 5607927, 7394091, 6541641, 5607927, 9730365, 7302863),
    (8417482, 7308846, 8447420, 8357431, 7302519, 8493580, 8357431, 7302519, 8493580, 8355120, 7354942, 8553725, 5607927, 6493812, 6141404, 7897811, 1, 8417482, 8553725),
    (7184527, 9037167, 9637315, 7024697, 8616964, 9936886, 7024697, 8616964, 9936886, 6994827, 8719326, 9579616, 7394091, 6141404, 615487, 6007599, 6141404, 7184527, 9579616),
    (6991801, 9947554, 6862002, 7251422, 9722630, 7028169, 7251422, 9722630, 7028169, 7476393, 9957127, 6928130, 6541641, 7897811, 6007599, 4986777, 7897811, 6991801, 6928130),
    (8417482, 7308846, 8447420, 8357431, 7302519, 8493580, 8357431, 7302519, 8493580, 8355120, 7354942, 8553725, 5607927, 1, 6141404, 7897811, 6493812, 8417482, 8553725),
    (1, 5449107, 4913506, 7742594, 9198590, 8596806, 7742594, 9198590, 8596806, 8091372, 9414055, 8690476, 9730365, 8417482, 7184527, 6991801, 8417482, 3720718, 8690476),
    (8690476, 9430573, 7149369, 8683964, 9401576, 7376519, 8683964, 9401576, 7376519, 4674147, 5909873, 1, 7302863, 8553725, 9579616, 6928130, 8553725, 8690476, 3374458),
)


def require(cond, msg):
    if not cond:
        raise ArithmeticError(msg)


def quotient(a, b):
    q, r = divmod(a, b)
    require(r == 0, "non-exact integer division")
    return q


def verify_tangent_ldlt_and_kkt(A, S):
    """Independent exact Fraction verification of ESS sufficient conditions (1)-(3)."""
    k = len(S)
    n = len(A)
    b = S[-1]
    m = k - 1
    M = [
        [Fraction(A[S[r]][b] + A[b][S[c]] - A[S[r]][S[c]] - A[b][b]) for c in range(m)]
        for r in range(m)
    ]
    L = [[Fraction(0)] * m for _ in range(m)]
    D = [Fraction(0)] * m
    for i in range(m):
        L[i][i] = Fraction(1)
        s = M[i][i] - sum(L[i][p] * L[i][p] * D[p] for p in range(i))
        require(s > 0, f"non-positive tangent LDL^T pivot at support {S}")
        D[i] = s
        for j in range(i + 1, m):
            num = M[j][i] - sum(L[j][p] * L[i][p] * D[p] for p in range(i))
            L[j][i] = num / D[i]

    rhs = [Fraction(A[S[r]][b] - A[b][b]) for r in range(m)]
    z = [Fraction(0)] * m
    for i in range(m):
        z[i] = rhs[i] - sum(L[i][p] * z[p] for p in range(i))
    y = [Fraction(0)] * m
    for i in range(m - 1, -1, -1):
        y[i] = z[i] / D[i] - sum(L[p][i] * y[p] for p in range(i + 1, m))

    x = [Fraction(0)] * n
    for r in range(m):
        require(y[r] > 0, f"non-positive active weight at support {S}")
        x[S[r]] = y[r]
    xb = Fraction(1) - sum(y)
    require(xb > 0, f"non-positive anchor weight at support {S}")
    x[b] = xb
    require(sum(x) == 1, "simplex normalization failed")

    v = sum(A[b][S[r]] * x[S[r]] for r in range(k))
    s_set = set(S)
    for j in range(n):
        axj = sum(A[j][S[r]] * x[S[r]] for r in range(k))
        if j in s_set:
            require(axj == v, f"active payoff mismatch at {j} for {S}")
        else:
            require(axj < v, f"strict complementarity failed at {j} for {S}")


def exact_census(A):
    n = len(A)
    require(n == 19, "expected n=19")
    require(all(len(row) == n for row in A), "non-square matrix")
    require(all(type(x) is int and x == A[j][i]
                for i, row in enumerate(A) for j, x in enumerate(row)), "not symmetric int")

    c = max(map(max, A)) + 1
    B = [[c - a for a in row] for row in A]
    found = []
    covered = 0

    def inspect(S, equations, det):
        w = {}
        for i, row in zip(reversed(S), reversed(equations)):
            rhs = det * row[n] - sum(row[j] * v for j, v in w.items())
            val = quotient(rhs, row[i])
            if val <= 0:
                return
            w[i] = val
        gaps = [sum(row[j] * v for j, v in w.items()) - det for row in B]
        require(all(gaps[i] == 0 for i in S), "active payoff mismatch")
        if any(gaps[i] <= 0 for i in range(n) if i not in w):
            require(all(gaps[i] != 0 for i in range(n) if i not in w), "boundary tie")
            return
        found.append(S)

    def visit(S, equations, rows, previous):
        nonlocal covered
        start = S[-1] + 1 if S else 0
        for j in range(start, n):
            row = rows[j]
            pivot = row[j]
            if pivot <= 0:
                covered += 1 << (n - 1 - j)
                continue
            covered += 1
            support = S + (j,)
            upper = equations + (row,)
            inspect(support, upper, pivot)
            if j + 1 == n:
                continue
            tail = {}
            for i in range(j + 1, n):
                old = rows[i]
                factor = old[j]
                tail[i] = [0] * (j + 1) + [
                    quotient(pivot * old[k] - factor * row[k], previous)
                    for k in range(j + 1, n + 1)
                ]
            visit(support, upper, tail, pivot)

    visit((), (), [row + [1] for row in B], 1)
    require(covered == (1 << n) - 1, "incomplete census")
    return found


def main():
    supports = exact_census(A)
    require(len(supports) == len(set(supports)), "duplicate supports")
    for S in supports:
        verify_tangent_ldlt_and_kkt(A, S)
    count = len(supports)
    require(count == 1762, f"expected 1762 ESSs, got {count}")
    sizes = {}
    for S in supports:
        sizes[len(S)] = sizes.get(len(S), 0) + 1
    print(f"n=19 exact census verified: {count} ESSs (support sizes: {sizes})")
    print(f"Independent exact Fraction tangent-space LDL^T + KKT passed for all {count} supports.")
    print(json.dumps({"interval": [str(count), str(count)]}))


if __name__ == "__main__":
    main()
