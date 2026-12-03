/* Divisibility and bit tricks are not needed for this fixed-size DFS. */
static unsigned int neighbor[32];
static int cycle_path[32];

static int walk(int root, int u, unsigned int used, int depth, int target) {
    cycle_path[depth-1] = u;
    if (depth == target)
        return (neighbor[u] >> root) & 1u;
    unsigned int available = neighbor[u] & ~used;
    while (available) {
        const int v = __builtin_ctz(available);
        const unsigned int bit = 1u << v;
        available ^= bit;
        if (walk(root, v, used | bit, depth+1, target)) return 1;
    }
    return 0;
}

static int find_cycle(int n) {
    for (int k=4; k<=n; k*=2) {
        for (int r=0; r<=n-k; r++) {
            if (walk(r,r,(2u<<r)-1,1,k)) return k;
        }
    }
    return 0;
}

static int fill(const unsigned char *line, int n, int cubic) {
    if (line[0] != n+63) return 0;
    for (int i=0; i<n; i++) neighbor[i]=0;
    int m=0;
    for (int j=1; j<n; j++) for (int i=0; i<j; i++,m++) {
        if ((line[1+m/6]-63)&(32>>(m%6))) {
            neighbor[i] |= 1u<<j;
            neighbor[j] |= 1u<<i;
        }
    }
    if (cubic) for (int i=0; i<n; i++) if (__builtin_popcount(neighbor[i]) != 3) return 0;
    return 1;
}

/* Positive value locates a graph losing every dyadic cycle when one edge is
   removed; 0 means no such edge in this batch; -1 reports malformed input. */
__declspec(dllexport) int check_lines(const unsigned char *data, int n, int records,
                                     int stride, int *bad_edge) {
    for (int z=0; z<records; z++) {
        if (!fill(data+z*stride,n,1)) return -1;
        int k = find_cycle(n);
        if (!k) return z+1;
        int candidate[32];
        for (int i=0; i<k; i++) candidate[i]=cycle_path[i];
        for (int i=0; i<k; i++) {
            const int a=candidate[i], b=candidate[(i+1)%k];
            neighbor[a] ^= 1u<<b;
            neighbor[b] ^= 1u<<a;
            if (!find_cycle(n)) {
                *bad_edge = 32*a+b; return z+1;
            }
            neighbor[a] ^= 1u<<b;
            neighbor[b] ^= 1u<<a;
        }
    }
    return 0;
}

/* Test adapter for edge-deleted paths, polygons, and small nonregular graphs. */
__declspec(dllexport) int check_general(const unsigned char *line, int n,
                                       int a, int b) {
    if (!fill(line,n,0)) return -1;
    if (a>=0 && b>=0) {
        neighbor[a] &= ~(1u<<b);
        neighbor[b] &= ~(1u<<a);
    }
    return find_cycle(n);
}
