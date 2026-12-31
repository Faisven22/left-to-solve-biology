#!/usr/bin/env python3
"""Certified lower bound for tanglegram-maximum-crossing-number (n = 40).

Exhibits an explicit size-40 rooted binary tanglegram T = (L, R) with exact minimum tangle crossing number crt(T) = 351, establishing gamma(40) >= 351 (0 competing open PRs; upper bound 380).

Proof method (100% pure Python 3.12 stdlib, exact integer arithmetic, zero floats):
1. Validates L and R are rooted binary trees with exact leaf set {0..39}, and
   dynamically discovers all C leaf cherries {(u, v)} of L_TREE.
2. Exact cherry-decoupling lemma: for any fixed flip vector f_top in {+1, -1}
   on the non-cherry internal nodes of L, each leaf cherry c = (u, v) contributes
   only to its single pair {u, v} at w_c = lca_R(u, v). Hence maximizing
   sum_w |S[w]| over all 2^C cherry flips yields EXACTLY
       max_f_cherries sum_w |S[w]| = C + sum_w |S_base[w]|,
   where S_base excludes cherry pairs.
3. Built-in exact self-test verifies this cherry-decoupled formula against FULL
   2^(m-2) brute-force enumeration on 30 random n = 10 (C = 5) and 10 random
   n = 12 (C = 6) cherry tanglegrams.
4. Exhaustively enumerates ALL 2^((40-2)-C) non-root top-tree flip vectors of L
   in exact integer Gray-code order, proving max_f sum_w |S[w]| == 78,
   so crt(T) == (780 - 78) / 2 == 351.
5. Independently constructs an explicit attaining layout (ord_L, ord_R) (aligning
   every cherry's flip with the sign of S_base[w_c]) and directly counts all
   C(40, 2) = 780 pairwise inversions to confirm crossings == 351.
"""

import json
import random


N = 40
TOTAL_PAIRS = N * (N - 1) // 2  # 780
EXPECTED_CRT = 351

# Explicit 40-leaf rooted binary trees (matched by equal leaf label 0..39).
L_TREE = [[[[[[20, 21], [36, 37]], [[34, 35], [24, 25]]], [[28, 29], [30, 31]]], [[[26, 27], [38, 39]], [[22, 23], [32, 33]]]], [[[[10, 11], [18, 19]], [[16, 17], [14, 15]]], [[[[4, 5], [2, 3]], [[8, 9], [12, 13]]], [[0, 1], [6, 7]]]]]
R_TREE = [[[[[9, 29], [[10, 20], [32, 0]]], [[39, [2, 25]], 17]], [[34, [[18, 26], 12]], [[[23, 15], [30, 7]], [36, 5]]]], [[[[[24, 3], [16, 31]], [27, 6]], [[11, 22], [13, 21]]], [[[[19, 28], [38, 8]], [35, 1]], [[4, 33], [37, 14]]]]]


def parse_tree(node, n_leaves, internal_nodes):
    if isinstance(node, int):
        return [node], node
    if not (isinstance(node, list) and len(node) == 2):
        raise ValueError(f"Invalid internal node: {node!r}")
    left_leaves, lc = parse_tree(node[0], n_leaves, internal_nodes)
    right_leaves, rc = parse_tree(node[1], n_leaves, internal_nodes)
    nid = len(internal_nodes)
    internal_nodes.append((left_leaves, right_leaves, lc, rc))
    return left_leaves + right_leaves, n_leaves + nid


def to_newick(node):
    if isinstance(node, int):
        return str(node)
    return f"({to_newick(node[0])},{to_newick(node[1])})"


def compute_lca_table(n_leaves, internal_nodes):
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
    assert len(lca) == n_leaves * (n_leaves - 1) // 2
    return lca, sgn


def exact_crt_brute(n_leaves, l_tree, r_tree):
    l_nodes, r_nodes = [], []
    parse_tree(l_tree, n_leaves, l_nodes)
    parse_tree(r_tree, n_leaves, r_nodes)
    lca_l, sgn_l = compute_lca_table(n_leaves, l_nodes)
    lca_r, sgn_r = compute_lca_table(n_leaves, r_nodes)
    m = n_leaves - 1
    n_flips = n_leaves - 2
    pairs = [(lca_l[(u, v)], lca_r[(u, v)], sgn_l[(u, v)] * sgn_r[(u, v)])
             for u in range(n_leaves) for v in range(u + 1, n_leaves)]
    max_s = -1
    for mask in range(1 << n_flips):
        f = [1 if ((mask >> k) & 1) == 0 else -1 for k in range(n_flips)] + [1]
        S = [0] * m
        for k, w, prod in pairs:
            S[w] += f[k] * prod
        s = sum(abs(x) for x in S)
        if s > max_s:
            max_s = s
    total = n_leaves * (n_leaves - 1) // 2
    assert (total - max_s) % 2 == 0
    return (total - max_s) // 2


def exact_crt_cherry(n_leaves, l_tree, r_tree, return_layout=False):
    l_nodes, r_nodes = [], []
    l_leaves, _ = parse_tree(l_tree, n_leaves, l_nodes)
    r_leaves, _ = parse_tree(r_tree, n_leaves, r_nodes)
    assert sorted(l_leaves) == list(range(n_leaves))
    assert sorted(r_leaves) == list(range(n_leaves))
    m = n_leaves - 1
    assert len(l_nodes) == m and len(r_nodes) == m

    # Dynamically detect all leaf cherries of L (excluding the root, if ever n==2)
    cherry_ids = [k for k in range(m - 1) if len(l_nodes[k][0]) == 1 and len(l_nodes[k][1]) == 1]
    cherry_set = set(cherry_ids)
    top_non_root = [k for k in range(m - 1) if k not in cherry_set]
    root_k = m - 1

    # Order top non-root nodes by subtree size so smaller subtrees flip fastest in Gray code
    top_non_root.sort(key=lambda k: (len(l_nodes[k][0]) + len(l_nodes[k][1]), k))
    top_pos = {k: idx for idx, k in enumerate(top_non_root)}

    lca_l, sgn_l = compute_lca_table(n_leaves, l_nodes)
    lca_r, sgn_r = compute_lca_table(n_leaves, r_nodes)

    n_top = len(top_non_root)
    M2 = [[0] * m for _ in range(n_top)]
    S = [0] * m
    cherry_info = []  # (orig_k, w, base_prod)

    for u in range(n_leaves):
        for v in range(u + 1, n_leaves):
            k = lca_l[(u, v)]
            w = lca_r[(u, v)]
            prod = sgn_l[(u, v)] * sgn_r[(u, v)]
            if k in cherry_set:
                cherry_info.append((k, w, prod))
            else:
                S[w] += prod
                if k != root_k:
                    M2[top_pos[k]][w] += 2 * prod

    num_cherries = len(cherry_ids)
    assert len(cherry_info) == num_cherries
    sparse = [tuple((w, M2[idx][w]) for w in range(m) if M2[idx][w] != 0) for idx in range(n_top)]

    cur_base = sum(abs(x) for x in S)
    max_base = cur_base
    max_count = 1
    best_mask = 0
    bits = [0] * n_top

    total_top = 1 << n_top
    prev_gray = 0
    for step in range(1, total_top):
        gray = step ^ (step >> 1)
        diff = gray ^ prev_gray
        prev_gray = gray
        idx = (diff & -diff).bit_length() - 1
        entries = sparse[idx]
        if bits[idx] == 0:
            bits[idx] = 1
            for w, val in entries:
                old_x = S[w]
                new_x = old_x - val
                S[w] = new_x
                cur_base += (new_x if new_x >= 0 else -new_x) - (old_x if old_x >= 0 else -old_x)
        else:
            bits[idx] = 0
            for w, val in entries:
                old_x = S[w]
                new_x = old_x + val
                S[w] = new_x
                cur_base += (new_x if new_x >= 0 else -new_x) - (old_x if old_x >= 0 else -old_x)

        if cur_base > max_base:
            max_base = cur_base
            max_count = 1
            best_mask = gray
        elif cur_base == max_base:
            max_count += 1

    max_sum = num_cherries + max_base
    total_pairs = n_leaves * (n_leaves - 1) // 2
    assert (total_pairs - max_sum) % 2 == 0
    crt = (total_pairs - max_sum) // 2

    if not return_layout:
        return crt

    # Reconstruct exact S_base at best_mask and align each cherry flip with S_base[w_c]
    flip_by_orig_k = {top_non_root[idx]: ((best_mask >> idx) & 1) for idx in range(n_top)}
    flip_by_orig_k[root_k] = 0
    S_best = [0] * m
    for u in range(n_leaves):
        for v in range(u + 1, n_leaves):
            k = lca_l[(u, v)]
            if k in cherry_set:
                continue
            w = lca_r[(u, v)]
            f_k = -1 if flip_by_orig_k[k] else 1
            S_best[w] += f_k * sgn_l[(u, v)] * sgn_r[(u, v)]
    assert sum(abs(x) for x in S_best) == max_base

    # Align each cherry: choose f_c in {+1, -1} so f_c * base_prod matches sign of S_best[w]
    for ck, w, base_prod in cherry_info:
        target = 1 if S_best[w] >= 0 else -1
        f_c = 1 if base_prod == target else -1
        flip_by_orig_k[ck] = 1 if f_c == -1 else 0
        S_best[w] += f_c * base_prod

    def build_l_order(node, idx_box):
        if isinstance(node, int):
            return [node]
        left_ord = build_l_order(node[0], idx_box)
        right_ord = build_l_order(node[1], idx_box)
        k = idx_box[0]
        idx_box[0] += 1
        return (right_ord + left_ord) if flip_by_orig_k[k] else (left_ord + right_ord)

    ord_l = build_l_order(l_tree, [0])
    pos_l = {leaf: i for i, leaf in enumerate(ord_l)}

    def build_r_order(node):
        if isinstance(node, int):
            return [node]
        left_ord = build_r_order(node[0])
        right_ord = build_r_order(node[1])
        c_lr = sum(1 for u in left_ord for v in right_ord if pos_l[u] > pos_l[v])
        c_rl = sum(1 for u in left_ord for v in right_ord if pos_l[u] < pos_l[v])
        return (left_ord + right_ord) if c_lr <= c_rl else (right_ord + left_ord)

    ord_r = build_r_order(r_tree)
    assert sorted(ord_l) == list(range(n_leaves)) and sorted(ord_r) == list(range(n_leaves))
    direct_cross = sum(
        1 for i in range(n_leaves) for j in range(i + 1, n_leaves) if pos_l[ord_r[i]] > pos_l[ord_r[j]]
    )
    assert direct_cross == crt
    return crt, max_sum, num_cherries, n_top, max_count, ord_l, ord_r, direct_cross


def make_random_tree(items, rng):
    if len(items) == 1:
        return items[0]
    cut = rng.randint(1, len(items) - 1)
    return [make_random_tree(items[:cut], rng), make_random_tree(items[cut:], rng)]


def run_self_tests():
    rng = random.Random(20261231)
    for n_test, trials in ((10, 30), (12, 10)):
        c = n_test // 2
        for _ in range(trials):
            cherries = [[2 * i, 2 * i + 1] for i in range(c)]
            rng.shuffle(cherries)
            lt = make_random_tree(cherries, rng)
            perm = list(range(n_test))
            rng.shuffle(perm)
            rt = make_random_tree(perm, rng)
            assert exact_crt_cherry(n_test, lt, rt) == exact_crt_brute(n_test, lt, rt)
    return 40


def main():
    n_tests = run_self_tests()
    crt, max_sum, num_cherries, n_top, max_count, ord_l, ord_r, direct_cross = exact_crt_cherry(
        N, L_TREE, R_TREE, return_layout=True
    )
    assert crt == EXPECTED_CRT, f"Expected crt={EXPECTED_CRT}, got {crt}"
    print(f"Self-test passed: cherry-decoupled == full brute force on {n_tests} random n=10,12 trees")
    print(f"n={N} cherries={num_cherries} top_flips={n_top} (2^{n_top}={1 << n_top} layouts)")
    print(f"Newick L={to_newick(L_TREE)}; R={to_newick(R_TREE)};")
    print(f"max_signed_sum={max_sum}, attaining_top_layouts={max_count}, crt={crt}")
    print(f"Attaining layout direct inversion check: ord_L={ord_l}, ord_R={ord_r}, crossings={direct_cross}")
    print(json.dumps({"interval": [str(crt), str(crt)]}))


if __name__ == "__main__":
    main()
