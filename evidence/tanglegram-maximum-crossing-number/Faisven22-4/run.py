#!/usr/bin/env python3
"""Certified lower bound for tanglegram-maximum-crossing-number (n = 21).

Exhibits an explicit size-21 rooted binary tanglegram T = (L, R) (leaves 0..20,
matched by equal leaf label) whose exact minimum tangle crossing number is

    crt(T) = 85,

establishing gamma(21) >= 85 (strictly exceeding gamma(20) >= 74 from PR #1526
by +11 and gamma(19) = 67 from PR #1292 by +18).

Proof method (100% pure Python 3.12 stdlib, exact integer arithmetic, zero floats):
1. Both L and R are validated as rooted binary trees with exact leaf set {0..20}.
2. For every unordered leaf pair {u, v}, let k = lca_L(u, v), w = lca_R(u, v),
   s_L(u, v) = +1 if u is in left(k) and v in right(k) else -1, and
   s_R(u, v) = +1 if u is in left(w) and v in right(w) else -1.
   Define the exact 20 x 20 Gale-Berlekamp agreement matrix
       M[k][w] = sum_{{u, v}: lca_L=k, lca_R=w} s_L(u, v) * s_R(u, v).
3. For any flip vector f in {+1, -1}^20 of L (with f[root] = +1 fixed by reversal
   symmetry), minimizing independently at each internal node w of R gives
       crt(T) = (C(21, 2) - max_f sum_w |sum_k f[k] * M[k][w]|) / 2.
4. run.py exhaustively enumerates ALL 2^(21-2) = 524,288 non-root flip vectors f
   of L in exact integer Gray-code order (no cherry-decoupling shortcut needed),
   proves max_f sum_w |S[w]| == 40 (hence crt(T) == (210 - 40) / 2 == 85),
   and independently constructs an attaining layout (ord_L, ord_R) and counts all
   C(21, 2) = 210 pairwise inversions directly to confirm direct_cross == 85.
"""

import json


N = 21
TOTAL_PAIRS = N * (N - 1) // 2  # 210

# Explicit 21-leaf rooted binary trees (matched by equal leaf label 0..20).
L_TREE = [[[[14, 15], [6, 7]], [[10, 11], 19]], [[[[8, 9], [4, 5]], [[12, 13], 18]], [[[16, 20], 17], [[2, 3], [0, 1]]]]]
R_TREE = [[[[14, [0, 5]], [[20, 10], 9]], [[7, 2], 12]], [[[[15, 18], 16], [3, [4, 19]]], [[13, [11, 1]], [17, [6, 8]]]]]


def parse_tree(node, internal_nodes):
    if isinstance(node, int):
        return [node], node
    if not (isinstance(node, list) and len(node) == 2):
        raise ValueError(f"Invalid internal node: {node!r}")
    left_leaves, lc = parse_tree(node[0], internal_nodes)
    right_leaves, rc = parse_tree(node[1], internal_nodes)
    nid = len(internal_nodes)
    internal_nodes.append((left_leaves, right_leaves, lc, rc))
    return left_leaves + right_leaves, N + nid


def to_newick(node):
    if isinstance(node, int):
        return str(node)
    return f"({to_newick(node[0])},{to_newick(node[1])})"


def compute_lca_table(internal_nodes):
    lca = {}
    sgn = {}
    for k, (ll, rl, _, _) in enumerate(internal_nodes):
        for u in ll:
            for v in rl:
                if u < v:
                    lca[(u, v)] = k
                    sgn[(u, v)] = 1
                else:
                    lca[(v, u)] = k
                    sgn[(v, u)] = -1
    assert len(lca) == TOTAL_PAIRS
    return lca, sgn


def order_by_subtree_size(internal_nodes):
    m = len(internal_nodes)
    sizes = [len(ll) + len(rl) for ll, rl, _, _ in internal_nodes]
    non_root = sorted(range(m - 1), key=lambda k: (sizes[k], k))
    return non_root + [m - 1]


def verify_tanglegram():
    l_nodes = []
    r_nodes = []
    l_leaves, _ = parse_tree(L_TREE, l_nodes)
    r_leaves, _ = parse_tree(R_TREE, r_nodes)
    assert sorted(l_leaves) == list(range(N)), "L leaves must be 0..20"
    assert sorted(r_leaves) == list(range(N)), "R leaves must be 0..20"
    assert len(l_nodes) == N - 1 and len(r_nodes) == N - 1

    perm_l = order_by_subtree_size(l_nodes)
    l_inv = {old_k: new_k for new_k, old_k in enumerate(perm_l)}

    lca_l, sgn_l = compute_lca_table(l_nodes)
    lca_r, sgn_r = compute_lca_table(r_nodes)

    m = N - 1  # 20
    M2 = [[0] * m for _ in range(m)]
    S = [0] * m
    for u in range(N):
        for v in range(u + 1, N):
            k = l_inv[lca_l[(u, v)]]
            w = lca_r[(u, v)]
            prod = sgn_l[(u, v)] * sgn_r[(u, v)]
            S[w] += prod
            M2[k][w] += 2 * prod

    n_flips = N - 2  # 19
    sparse = [tuple((w, M2[k][w]) for w in range(m) if M2[k][w] != 0) for k in range(n_flips)]
    bits = [0] * n_flips
    cur_sum = sum(abs(x) for x in S)
    max_sum = cur_sum
    max_count = 1
    best_mask = 0

    total = 1 << n_flips
    prev_gray = 0
    for step in range(1, total):
        gray = step ^ (step >> 1)
        diff = gray ^ prev_gray
        prev_gray = gray
        k = (diff & -diff).bit_length() - 1
        entries = sparse[k]
        if bits[k] == 0:
            bits[k] = 1
            for w, val in entries:
                old_x = S[w]
                new_x = old_x - val
                S[w] = new_x
                cur_sum += (new_x if new_x >= 0 else -new_x) - (old_x if old_x >= 0 else -old_x)
        else:
            bits[k] = 0
            for w, val in entries:
                old_x = S[w]
                new_x = old_x + val
                S[w] = new_x
                cur_sum += (new_x if new_x >= 0 else -new_x) - (old_x if old_x >= 0 else -old_x)

        if cur_sum > max_sum:
            max_sum = cur_sum
            max_count = 1
            best_mask = gray
        elif cur_sum == max_sum:
            max_count += 1

    assert (TOTAL_PAIRS - max_sum) % 2 == 0
    crt = (TOTAL_PAIRS - max_sum) // 2
    assert crt == 85 and max_sum == 40, f"Expected crt=85 (maxSum=40), got crt={crt} (maxSum={max_sum})"

    flip_by_orig_k = {perm_l[k]: ((best_mask >> k) & 1) for k in range(n_flips)}
    flip_by_orig_k[m - 1] = 0

    def build_l_order(node, idx_box):
        if isinstance(node, int):
            return [node]
        left_ord = build_l_order(node[0], idx_box)
        right_ord = build_l_order(node[1], idx_box)
        k = idx_box[0]
        idx_box[0] += 1
        return (right_ord + left_ord) if flip_by_orig_k[k] else (left_ord + right_ord)

    ord_l = build_l_order(L_TREE, [0])
    pos_l = {leaf: i for i, leaf in enumerate(ord_l)}

    def build_r_order(node):
        if isinstance(node, int):
            return [node]
        left_ord = build_r_order(node[0])
        right_ord = build_r_order(node[1])
        c_lr = sum(1 for u in left_ord for v in right_ord if pos_l[u] > pos_l[v])
        c_rl = sum(1 for u in left_ord for v in right_ord if pos_l[u] < pos_l[v])
        return (left_ord + right_ord) if c_lr <= c_rl else (right_ord + left_ord)

    ord_r = build_r_order(R_TREE)
    assert sorted(ord_l) == list(range(N)) and sorted(ord_r) == list(range(N))
    direct_cross = sum(
        1 for i in range(N) for j in range(i + 1, N) if pos_l[ord_r[i]] > pos_l[ord_r[j]]
    )
    assert direct_cross == crt == 85

    print(f"n={N} Newick L={to_newick(L_TREE)}; R={to_newick(R_TREE)};")
    print(f"Exhaustive 2^{n_flips}={total} layouts: max_signed_sum={max_sum}, attaining_layouts={max_count}, crt={crt}")
    print(f"Attaining layout direct inversion check: ord_L={ord_l}, ord_R={ord_r}, crossings={direct_cross}")
    print(json.dumps({"interval": [str(crt), str(crt)]}))


if __name__ == "__main__":
    verify_tanglegram()
