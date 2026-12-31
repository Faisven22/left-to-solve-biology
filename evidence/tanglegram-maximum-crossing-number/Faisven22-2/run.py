#!/usr/bin/env python3
"""Certified lower bound for tanglegram-maximum-crossing-number (n = 20).

Exhibits an explicit size-20 rooted binary tanglegram T = (L, R) (leaves 0..19,
matched by equal leaf label) whose exact minimum tangle crossing number is

    crt(T) = 74,

establishing gamma(20) >= 74 (strictly beating PR #1411's n = 20 lower bound 62
by +12, and exceeding gamma(19) = 67 from PR #1292 by +7; published upper bound
is (1/2) * C(20, 2) - 20/4 = 90).

Proof method (100% pure Python stdlib, exact integer arithmetic, zero floats):
1. Both L and R are validated as rooted binary trees with exact leaf set {0..19}.
2. For every unordered leaf pair {u, v}, let k = lca_L(u, v), w = lca_R(u, v),
   s_L(u, v) = +1 if u is in left(k) and v in right(k) else -1, and
   s_R(u, v) = +1 if u is in left(w) and v in right(w) else -1.
   Define the exact 19 x 19 Gale-Berlekamp agreement matrix
       M[k][w] = sum_{{u, v}: lca_L=k, lca_R=w} s_L(u, v) * s_R(u, v).
3. For any flip vector f in {+1, -1}^19 of L (with f[root] = +1 fixed by reversal
   symmetry), minimizing independently at each internal node w of R gives
       crt(T) = (C(20, 2) - max_f sum_w |sum_k f[k] * M[k][w]|) / 2.
4. run.py exhaustively enumerates all 2^(20-2) = 262,144 non-root flip vectors f
   of L in exact integer Gray-code order, proves max_f sum_w |S[w]| == 42 (hence
   crt(T) == (190 - 42) / 2 == 74), and independently constructs an attaining
   layout (ord_L, ord_R) and counts all C(20, 2) = 190 pairwise inversions directly
   to confirm direct_cross == 74.
"""

import json


N = 20
TOTAL_PAIRS = N * (N - 1) // 2  # 190

# Explicit 20-leaf rooted binary trees (matched by equal leaf label 0..19).
L_TREE = [[[[12, 1], [[19, 18], [7, 14]]], [[9, 6], [[15, 5], [[17, 2], [3, 8]]]]], [[16, 10], [[4, 13], [0, 11]]]]
R_TREE = [[[[1, [10, 17]], [[[14, 0], 15], 6]], [18, [3, 4]]], [[[11, 2], 7], [[19, [5, [[16, 12], [13, 9]]]], 8]]]


def parse_tree(node, internal_nodes):
    """Validate rooted binary tree and return (leaf_list, node_id)."""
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
    """Return lca[(u, v)] and dir[(u, v)] for all u < v in 0..N-1."""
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
    """Return permutation putting smallest non-root subtrees first and root last."""
    m = len(internal_nodes)
    sizes = [len(ll) + len(rl) for ll, rl, _, _ in internal_nodes]
    non_root = sorted(range(m - 1), key=lambda k: (sizes[k], k))
    return non_root + [m - 1]


def verify_tanglegram():
    l_nodes = []
    r_nodes = []
    l_leaves, _ = parse_tree(L_TREE, l_nodes)
    r_leaves, _ = parse_tree(R_TREE, r_nodes)
    assert sorted(l_leaves) == list(range(N)), "L leaves must be 0..19"
    assert sorted(r_leaves) == list(range(N)), "R leaves must be 0..19"
    assert len(l_nodes) == N - 1 and len(r_nodes) == N - 1

    # Reorder internal nodes of L so cherries are flipped most often in Gray code
    perm_l = order_by_subtree_size(l_nodes)
    l_nodes_ord = [l_nodes[k] for k in perm_l]
    l_inv = {old_k: new_k for new_k, old_k in enumerate(perm_l)}

    lca_l, sgn_l = compute_lca_table(l_nodes)
    lca_r, sgn_r = compute_lca_table(r_nodes)

    m = N - 1  # 19
    M2 = [[0] * m for _ in range(m)]
    S = [0] * m
    for u in range(N):
        for v in range(u + 1, N):
            k = l_inv[lca_l[(u, v)]]
            w = lca_r[(u, v)]
            prod = sgn_l[(u, v)] * sgn_r[(u, v)]
            S[w] += prod
            M2[k][w] += 2 * prod

    # Sparse non-zero updates per non-root node k (0..17)
    n_flips = N - 2  # 18
    sparse = []
    for k in range(n_flips):
        entries = tuple((w, M2[k][w]) for w in range(m) if M2[k][w] != 0)
        sparse.append(entries)

    # Exact Gray-code enumeration over all 2^18 = 262,144 non-root flip vectors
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
    assert crt == 74, f"Expected crt=74, got {crt}"
    assert max_sum == 42

    # Independent direct verification of an attaining layout (ord_L, ord_R)
    flip_by_orig_k = {perm_l[k]: ((best_mask >> k) & 1) for k in range(n_flips)}
    flip_by_orig_k[m - 1] = 0  # root unflipped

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
    assert direct_cross == crt == 74

    print(f"n={N} Newick L={to_newick(L_TREE)}; R={to_newick(R_TREE)};")
    print(f"Exhaustive 2^{n_flips}={total} layouts: max_signed_sum={max_sum}, attaining_layouts={max_count}, crt={crt}")
    print(f"Attaining layout direct inversion check: ord_L={ord_l}, ord_R={ord_r}, crossings={direct_cross}")
    print(json.dumps({"interval": [str(crt), str(crt)]}))


if __name__ == "__main__":
    verify_tanglegram()
