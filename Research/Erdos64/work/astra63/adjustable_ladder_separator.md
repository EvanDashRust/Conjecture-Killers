# Power saving for a physical ladder with adjustable connections

All lengths count edges in a finite simple undirected host. A set of n disjoint connected vertex sets, or bins, has at most B vertices per bin. For each edge of a finite simple graph Q on the bins take a private connection between the indicated sockets. It offers two simple paths with the same actual ends, of lengths p and p+2 with 1≤p≤P. The support of a connection meets the bins only at its endpoints, and different connections may share only a socket. Paths in one menu need not be disjoint from each other. We only use one at a time. Write W=P+2B. No degree condition on the host, and no lower bound on the fraction of the host occupied by these bins, is used.

**Ladder theorem.** If the physical host is dyadic-free and the ordinary two-rail r-column ladder is a minor of Q, then for constants depending only on W,

    r ≤ C_W n^beta,                      beta<1.                   (1)

In particular this applies to any simple subgraph of the graph of bounded-price step-two returns between bounded intervals on disjoint perimeters. It uses the entire physical price, including the stems. It tolerates arbitrarily different subdivision lengths.

### Physical realization

The ladder has maximum degree three. In each disjoint branch set of its minor model take a tree joining the ends of the chosen incident links. With three ends use their median as the center, with two use either end. The branches to the ends have disjoint interiors, allowing zero-length branches or coincident ends. This gives a subdivision of the ladder in Q. Its used graph has at most n sites, maximum degree at most three and at most 3n/2 edges. In every used physical bin do the same on a spanning tree connecting its at most three used sockets. Between the bin centers each used logical edge then has two physical choices of total length at most W+2, whose baselines are at most W. All chosen paths form an actual subdivision: a single bin center can be an original socket, but the different arms in its tree meet only there and the exterior supports are private. Every eligible rectangular ladder circuit is consequently a simple cycle under every choice.

Fix all baseline prices. Let s_i be the cumulative sum of both horizontal rail lengths up to column i, and let b_i be that column's rung length. The s_i are distinct increasing integers. Their range and the sum of all b_i are each at most 3Wn/2. Between distinct columns i<j the physical baseline is

    H = s_j − s_i + b_i + b_j.

Its parity is even if s_i+b_i and s_j+b_j agree modulo two. If the circuit uses q underlying Q-edges then H≤Wq, and it realizes all lengths H,H+2,...,H+2q. This charges adjustment on every underlying connection, including those inside long subdivided ladder links. Boundary turns have already been counted at their actual tree medians.

### Counting short rungs with compatible parity

Take K=ceil(4Wn/r). At least half the rungs cost at most K, hence at least r/4 short ones have one common bit. Their positions s_i form a subset S of an integer interval of length O(Wn). For any positive difference x of two positions in S there is no dyadic D satisfying

    x+2K ≤ D ≤ (1+2/W)x.                                        (2)

It would be an even length in the exact physical rectangle interval above. For x≥4WK it follows in particular that there is no dyadic in [ux,vx], where u=1+1/(2W) and v=1+1/W.

Here is the elementary counting step, as in the [distance-gap count](diffuse_unbounded.md#passing-to-a-finite-graph). In any interval of length T≥C_W(K+1) containing a point of S, one side of this point has room at least T/2. Choose the largest dyadic with D/u≤T/2. Then D/u>T/4, and the translated open interval of distances (D/v,D/u) on that side is empty. Its length is at least c_W T and its bottom exceeds 4WK when C_W is large. With a fixed integer b>4/c_W, at least one of b equal subintervals is empty, taking half-open intervals to avoid endpoint conventions. Iterate down to length C_W(K+1); the terminal intervals contain O_W(K+1) integers each. With e=1−log_b(b−1)>0 the count in an interval of length U is at most

    C_W (U+K+1)^(1−e) (K+1)^e.

This also covers a starting interval shorter than the stopping scale. Here U=O_W(n) and K+1=O_W(n/r), since the branch sets imply r≤n. Thus r^(1+e)≤C_W n, proving (1) with beta=1/(1+e). A single giant connector or failure of any given short rectangular cycle does not affect the proof.

### Polynomial separators and short circuits

If Q also has maximum degree at most a fixed Delta, every n-vertex subgraph has an edge cut of sparsity O_(W,Delta)(n^(−gamma)) for some gamma>0 and n≥2. Disconnected subgraphs have sparsity zero. Here sparsity is crossing edges divided by the smaller shore order. [Chuzhoy and Nimavat, *Large Minors in Expanders*, Theorem 1.2 and Definition 1](https://arxiv.org/pdf/1901.09349) give a minor model of every graph of size (edges plus vertices) at most c alpha³ n/(Delta^5 log² n) in any alpha-expander for 0<alpha<1, with an absolute c>0. Use a ladder of size 5r−2 and alpha=min(1/2,sparsity/2). Its minor order bound (1) gives alpha=O(n^((beta−1)/3) log^(2/3)n), including rounding and the case of a tiny minor bound. For large n this excludes alpha=1/2. Any fixed gamma<(1−beta)/3 now works, adjusting the constant for small n. The quotation is a graph minor input only; (2) is what lifts the model to physical cycles.

There is also a balanced deletion of O(n^(1−gamma)) edges. As long as a component exceeds n/2, cut it by the previous bound. Its size is comparable to n, and the sum of its detached smaller side sizes is at most n until balance, because each is at most n/2 and need never be cut again in this round. Recurse on components to obtain, for any positive integer k, a deletion of at most C n k^(−gamma) edges leaving components of order at most k. At each dyadic size band a vertex participates in at most one balanced round. In particular average degree exceeding 2+epsilon forces a logical cycle of length O_(W,Delta,epsilon)(1), since a forest retains less than n edges. Removing edges on a maximal disjoint family of such short cycles shows quantitative short-cycle abundance when required, using bounded degree to pay for removed vertices. For parallel realizations one may apply the separator to the simple graph and pay the bounded maximum multiplicity when cutting its links. Loops require no cuts.

The same conclusions hold with adjustable *bins* and rigid connectors when every used pair of distinct ports at a visited bin admits costs q and q+2 of bounded baseline, with baseline parity equal to a difference of fixed port bits. To justify that variant, map a subcubic topological model first in the logical graph. At its degree-two sites choose the transit for the two specified ports; at a degree-three junction costs for its three pairs can differ. Parities still split into individual port bits. For rectangle length bookkeeping, use half-integer signed branch prices (d_ab+d_ac−d_bc)/2 at port a and cyclically, which add to the actual baseline for each chosen pair. These prices have absolute value O(W), may be negative, and do not define physical paths. One can instead avoid signed data altogether: along the two entire rails fix the straight-through transit at every junction; use their increasing cumulative physical lengths, and when a short rung is used at an end, correct the two boundary turns at that column by at most O(W). The rectangle baseline is now x+b_i+b_j+O(W), and the parity remains a sum of two column bits by the port condition and additivity on edges. Each rectangle still visits as many distinct adjustable logical sites as edges, supplying a positive relative width. In the short-rung counting argument increase the error 2K to O(K+W) on both sides and decrease the relative width by a factor of two for x sufficiently larger than W(K+W). The same empty intervals and power saving follow. Every route itself is constructed by choosing the physical paths within the distinct visited bins. Distinct ports must be available even at nonbranch subdivision sites for this variant.

These are written results, without a new Lean replay. They show a failure of simultaneous routing in a *bounded* adjustable representation entails separators with a power saving, even when its physical model is sublinear in an ambient graph. They do not show that arbitrary minimum-degree-three graphs possess a covering representation of this type.

