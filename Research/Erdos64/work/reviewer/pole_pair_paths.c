typedef unsigned long long Mask;

static void visit(int root, int current, Mask seen, int depth, int n, int cap,
                  const Mask* adj, Mask* rows) {
    if (current > root) rows[n*root+current] |= 1ull<<depth;
    if (depth >= cap) return;
    Mask next = adj[current] & ~seen;
    while (next) {
        Mask bit = next & -next;
        next ^= bit;
        visit(root, __builtin_ctzll(bit), seen|bit, depth+1, n, cap, adj, rows);
    }
}

__declspec(dllexport) void all_paths(int n, int cap, const Mask* adj, Mask* rows) {
    for (int root=0; root<n; ++root) visit(root, root, 1ull<<root, 0, n, cap, adj, rows);
}
