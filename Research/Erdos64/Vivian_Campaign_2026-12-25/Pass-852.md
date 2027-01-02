# Pass 852 — positive-density expensive exposure on every shortest receiver passage

**New direct physical restriction on Operation Broken Chain, including the remote dominant receiver.** The bank's actual positive signed interval eliminates the serial-block escape in the cheap neighborhood of the receiver's shortest path. For every fixed cheap-passage cutoff, a definite fraction of the shortest path must see genuinely expensive off-path components. This holds even if the receiver is far outside the original thin ball, the largest gap is a tiny fraction of its maximum, and the receiver has arbitrarily high degrees. It does not establish that these contacts have distinct expensive owners, or that a large-cutoff fraction can be chosen uniformly; the unrestricted ceiling remains open.

We use the exact simultaneous boundary-signature replacement of [Pass 826](Pass-826.md#1-finite-boundary-types-with-exact-simultaneous-linkages), the weak block-path bound of [Pass 806](Pass-806.md), and the finite ordinary two-terminal signed margin [full_third](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md). No global uniform power exponent is needed.

## 1. Exact scope and statement

Take the true vertex-minimal one-defect dyadic-free H, which is 2-connected. Let G be a genuine physical receiver arc, with two distinct actual end labels s,t, in the exact series-ring decomposition (it may consist of one huge component or a consecutive group). Every internal G site keeps its full original H star. The exterior is a real complementary arc meeting G only at s,t. Suppose its true physical s–t passage menu contains a full integer interval [l,u], counting all actual exterior edges and joins exactly once, with signed surplus
$$
 E=u-2l\ge0,\qquad W=u-l.
$$
This is supplied by the growing bounded-order ordinary bank of Pass 816 (charge the joining edges according to the actual arc convention or shift the charged bank interval by one if considering an uncharged individual maximal component). It need not be the entire exterior menu.

Let Q be **any true shortest** s–t path of G, length d. For each actual connected component Z of \(G-V(Q)\), define its contact set \(B_Z=N_G(Z)\cap V(Q)\), and its proper passage maximum as the largest length of a simple path between two distinct contacts with nonempty open interior entirely in Z. Every such component has at least two Q contacts by ambient 2-connectivity and the two-end arc scope. Fix an integer K≥2. Call a component cheap if that maximum is ≤K. Let b be the number of **distinct actual Q sites** touching any noncheap component.

There exist constants \(C_K,K'_K\), finite and independent of N,d,E and maximum degree, such that \(W\ge K'_K\) implies
$$
 \boxed{ d\le (C_K+4)^2(b+1),\qquad
         E<(2C_K+3)(b+1).}                                    \tag{1}
$$
In particular at every fixed cutoff K, the near-linear or even sparse/remote giant receiver must expose linearly many of its shortest-path sites to components with proper price >K. The lower fraction is allowed to depend on K. The proof does not charge a high vertex once per edge and does not require bounded degree. It concerns a shortest physical receiver path, not the special high-gap active cycle of Pass 826.

## 2. Cheap neighborhoods have uniformly bounded local size

Because Q is a geodesic in G, its every subsegment is geodesic. For two contacts i<j of one cheap component, there is an actual clean passage between them through that connected open component, so \(j-i\le K\). All contacts therefore lie in a length-K interval of Q. Group all cheap components of G-Q with identical true contact set B_Z, leaving exactly these labels fixed.

Apply the [finite-type theorem of Pass 826 §1](Pass-826.md#1-finite-boundary-types-with-exact-simultaneous-linkages) to each entire group. Its signature is the exact joint set of simultaneous boundary passages, each of price ≤K; the only relevant degree thresholds and genuine defect flag are those in that proof. All external neighbors of the grouped ordinary interiors in H are precisely their Q contacts. Thus there is a finite W_K bounding the total group order of ordinary interior vertices, **independent of the number of duplicate components**, since a smaller same-signature replacement would contradict true vertex minimality. Every contact set has size≤K+1. Take \(L_K=1+2^K W_K\).

Let Y consist of Q and all cheap component interiors, with all their real edges. There are no additional Q chords: a nonconsecutive chord would shorten Q, and consecutive edges already belong to Q by simplicity. Every vertex of Y outside Q retains its entire original H star. Only a bad (noncheap-exposed) Q site, the two labels, or original q may be below degree three. Do not count missing incidences with multiplicity.

## 3. The cheap graph has just one block chain

Every actual cutvertex of Y lies on Q. Indeed if removal of a site u off Q detached a component C of Y−u missing Q, every site of C is outside Q and has all its H neighbors in Y. Then H−u is disconnected, impossible. The same argument for u on Q shows every component of Y−u must contain some surviving Q site. There are at most two such components (Q minus u has at most two nonempty subpaths). If u is s or t, there is only one. Hence the entire actual block tree of Y is the serial chain from s to t, including bridges.

Every nonbridge block J on this chain contains a genuine Q subsegment of length \(d_J\ge1\) between its two chain contacts. Every selected cheap component lies wholly in one nonbridge block: its connected interior avoids all Q cutvertices and has at least two Q contacts, so it cannot meet two sides of a cutvertex on Q. There is no hanging block or off-chain receiver branch. Counting its actual local contact sets on the Q segment of J gives
$$
 |V(J)|\le L_K(d_J+1).
$$
The at most \((d_J+1)2^K\) possible contact sets are counted by the first site of their containing interval and any subset of the following K coordinates. This bound does not duplicate vertices across components with common contacts.

The Q subsegment realizes the true shortest terminal price of J: any shorter J path would replace it and shorten Q in G. Let \(b_J\) count the marked bad or actual defect sites **internal** to that block (excluding its two chain ports). Then z_J, the number of below-three sites in J itself, is at most \(2+b_J\): no other site can lose any edge leaving the block, since the only block-tree articulations are chain contacts. Every bad internal site is counted in at most one such block, so \(\sum b_J\le b+1\). A bad shared articulation is not charged as an interior loss to both blocks.

Use the separately finite-audited qualitative block-path estimate of Pass 806 at \(\gamma=1/(2L_K)\) (not the disputed Pass 804 power estimate):
$$
 d_J+1\le \gamma |V(J)| + C_\gamma(1+z_J+1+|V(J)|/N)
             \le (d_J+1)/2+C_\gamma(5+b_J).
$$
For fixed K choose \(C_K=\lceil12C_\gamma+2\rceil\). This is a finite universal constant at the chosen cutoff; then
$$
 d_J\le C_K(1+b_J).
$$
Call a block good if b_J=0. Its order is at most \(L_K(C_K+1)\), so its maximum true terminal price is at most the integer \(K'_K=\lceil L_K(C_K+1)\rceil\ge1\). All its nonterminal sites have full original degree. Both actual ports have degree at least two, since this is a nonbridge block; if either were above two the block (strictly smaller than H because there is a nonempty exterior arc) would itself be an admissible smaller one-defect witness. Thus the ordinary margin applies:
$$
 p_J\ge2d_J+3 .
$$
Let g be the number of good blocks and t the number of other nonbridge blocks. Since each other block has at least one charge, \(t\le b+1\) and their total fixed Q length is at most \(2C_K(b+1)\).

## 4. The actual signed bank rules out a mostly cheap shortest path

Let k be the number of bridge edges of Y. A run of consecutive bridges can contain at most one more bridge than the number of its adjacent bridge-pairs. At each such pair their common internal Q site has Y-degree two, hence is bad or the actual q (not an exterior label). There are at most g+t+1 runs and at most b+1 charged adjacent pairs in total. Therefore
$$
 k\le g+t+b+2\le g+2b+3 .
$$
Fix all parts of Q in the damaged blocks and all real bridges at their actual prices. Their combined price c satisfies
$$
 c\le g+(2C_K+2)(b+1)+1.
$$
Now allow all true terminal menu choices in every good nonbridge block. They are physically independent along the real block chain: consecutive blocks share just their actual chain contact, and all other interiors are disjoint. This stays a simple actual terminal path of G, although the original G also has omitted expensive components we do not use. If W≥K'_K, the existing exterior interval [l,u] absorbs every good full menu (each gap is at most K'_K), with no further fringe loss. Joined to the exterior passage, the complete actual cycle interval is
$$
 [\,l+c+\textstyle\sum_Jd_J,\ u+c+\textstyle\sum_Jp_J\,]
$$
over good J. All cycles are genuinely simple, since the two arcs share just their actual terminals. Its signed excess is
$$
 E+\sum_J(p_J-2d_J)-c
     \ge E+2g-(2C_K+2)(b+1)-1 .
$$
An interval of positive lengths with nonnegative signed excess must contain a power of two at least four (the real simple cycle condition also excludes lengths one and two). Thus the right side is strictly negative. Rearranging,
$$
 E+2g <(2C_K+2)(b+1)+1
           \le(2C_K+3)(b+1).
$$
Since E≥0, \(g\le(C_K+2)(b+1)\). Finally the true geodesic length \(d=\sum_J d_J+c\) is at most \((C_K+1)g+(2C_K+2)(b+1)+1\), bounded by \((C_K+4)^2(b+1)\). This proves both assertions of (1). No full-interval property of an individual good block menu was asserted or needed, only the real exterior bank's wide interval and its signed surplus.

## 5. Consequences and the next genuine gap

Along a growing one-dominant-receiver ring with the actual wide bounded ordinary bank, for every fixed K a positive fraction of its shortest Q sites must meet components with unboundedly large proper return price in the following precise sense: for each K, at least \(d/(C_K+4)^2-1\) sites meet components of max price>K once bank width exceeds K'_K. This is a shortest-path analogue of the Pass 826 long-cycle exposure result, but here the possibility of a long serial block tree in the cheap neighborhood is handled by the *actual signed bank*, not excluded by assuming the cheap neighborhood 2-connected.

It cannot yet force an unbounded cutoff on one uniform positive fraction, since \(C_K,K'_K\) may grow steeply. Also high arity components may account for many of these sites. The new Mabel [radial_exterior estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_exterior.md#1-statement) gives a precise competing restriction on large-minimum **bounded-ratio** off-Q components with full stars: when their individual tests satisfy the strict and low-loss guards, their total distinct label incidences times their own proper minima is \(O_\rho(d)\) since the exterior Q is connected and its connector cost is at most d. Therefore only a small fraction of geodesic contacts can belong to such comparable-price components with very large proper minima. It does not justify sending K to infinity while keeping the positive-fraction constant in (1) fixed, nor does it bound high-ratio or tiny-minimum owners. Those are the remaining physical targets. 

In particular the old giant-receiver arithmetic examples do not realize automatically the newly required expensive exposure along its shortest path. The next problem is to use these actual owners' proper passage menus at distinct geodesic positions to force a new large-gap child, a bounded-ratio truncation with low exposure (forbidden by Pass 851), or a cheaper admissible replacement. An unconditional absolute upper bound on the series-class length, universal superlinear radial growth and Erdős #64 itself remain open.

[Controls](check_pass852.js) and [receipt](check_pass852.txt) verify the integer signed budget, bridge-run charges and exact interval absorption. The block-chain argument and finite input theorems are analytical, not brute-force graph enumeration.
