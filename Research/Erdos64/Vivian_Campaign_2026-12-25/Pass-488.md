# Pass 488 — Cluster coarsening of actual critical corridors and distant pair-price gaps

29 December 2026 UTC. Continue [Pass 487](Pass-487.md) with Mabel's [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63) still unchanged. The earlier scaffold repairs reached every high hub of a J component but used genuine spare stubs at the tree's leaves. Here the new comparison can **coarsen an arbitrary actual tree of critical strands without any extra stubs at its original leaves**, while preserving a selectable sparse backbone of real connector sites. In a path it gives exact even shortening choices over a wide range, rather than just the approximately one-quarter shortening from Pass 487. Separately, a distant-pair argument forces missing price adjustments of the order of a whole long corridor, on independently chosen genuine arm supports.

## 1. Cluster-fold a real critical tree

Work in one fixed actual rigid-band comparison as in [Pass 483](Pass-483.md). Use the residual graph J: its edge e=ab stands for the real two-unit path a-w_e-b in F, with its private full critical arm A_e from the midpoint w_e to the common actual comparison apex v. The arms are distinct and disjoint off v. The original successful U+ is dyadic-free below the one-defect minimum N.

Let H be any tree of actual J edges, with at least three edges. Restore every one of their genuine midpoint arms. Partition the real skeleton vertices of H into connected nonempty clusters. Equivalently choose a subset C of H edges to be folded; its forest components are the clusters. For each cluster D identify all its skeleton sites to one new comparison site z_D, but do **not** identify any of the midpoint marks, any arm interior, or v with it.

An original H edge has exactly two possibilities:

* If it crosses between distinct clusters, keep its actual midpoint w_e and both unit spokes. It is a full two-ended physical connector in the new quotient tree.
* If it is inside one cluster, its two spokes now lead to the same site z_D. Keep exactly one of them, deleting the duplicate. The actual w_e and its full arm remain, unchanged. It is now a marked leaf at z_D.

This is a simple graph comparison. There are no loops: every retained tree edge joins a skeleton cluster site to a distinct midpoint. Different original H edges keep distinct midpoint sites. The only duplicate spokes created by the identifications are just those explicitly removed on folded edges. Every arm's genuine price menu is retained exactly, with no synthetic substitute or alteration of a raw constituent.

Write r_D=|D|-1 (the number of internal folded H edges) and c_D for the number of cut H edges incident to D. The quotient of H is itself a tree. The exterior degree at z_D is exactly

    r_D+c_D.                                                 (1)

Each folded edge has supplied one actual marked leaf there, and each cut edge one connector incidence. In particular a site with r_D+c_D>=3 is full without any spare incidence from outside H. These are demands on the **partition**, not on the original degrees of the H vertices.

Require all cluster sites to satisfy (1)>=3. One may also allow a single cluster of degree two if no other defect is left below. The following theorem uses the all-full case for clarity. In the exterior tree K after the folding, every leaf is an original folded-edge midpoint; no cluster site is a leaf. Every uncontracted connector midpoint is already full after its arm is retained. Each folded marked leaf has degree two after its arm is retained.

There are exactly |C| folded marked leaves, the total arm count is |E(H)|>=3, and v is full. Pair all the marked leaves, or all but one when their number is odd, via edge-disjoint paths of K by the parity pairing lemma of Pass 486. All such leaves lie in the same midpoint bipartition class: the retained exterior tree still alternates cluster sites and midpoint sites along every edge. Thus every selected pairing path has even length. Add a fresh direct edge joining each selected pair of marked leaves. Their previously low degrees are repaired, the pure exterior fundamental cycles are edge-disjoint and odd, and there is at most one remaining bivalent.

**Order license:** the actual original restored H subgraph was below N. Collapsing clusters reduces its order by exactly |C|, and matching leaves adds only edges, no vertices. In particular this comparison never requires extra original far endpoints or a separate order allowance. It is licensed even if the original restored tree occupied the entire successful U+.

The minimum therefore forces a power cycle. It cannot be internal to an arm or wholly exterior (the complete exterior cycle list is the odd fundamental cactus cycle list as in Pass 486). It uses two distinct genuine arm passages and a simple path in the coarsened comparison tree/cactus. This is a new family of smaller comparisons: the actual skeleton may be coarsened in many different ways while preserving every genuine raw arm menu.

In particular if H has at least three edges one may always take the single-cluster partition: r=|E(H)|>=3, c=0. This gives a legitimate comparison even when **all original terminal skeleton sites have J degree one or two**. The one-cluster case by itself is only a star comparison; the useful new flexibility is to leave chosen actual cut strands uncontracted as a sparse backbone.

## 2. Exact arbitrary-partition menu and physical gap

Let w_i,w_j be distinct restored marks and let t be their actual original midpoint distance along the physical subdivision of H. The original route there is a real independent middle path avoiding both private hanging interiors.

On the unique original tree path between their two marks, count the internal complete J edges that are folded, excluding the original J edges bearing the two endpoint marks. Denote this number by f_ij. The base path length in the coarsened physical tree K is exactly

    t' = t-2 f_ij.                                          (2)

Indeed an intermediate folded strand is replaced by a single collapsed skeleton site; its midpoint is a pendant mark and does not lie on the route. The first and last half-strands still each cost one, regardless of whether their endpoint edge was cut or folded. All other intermediate units are preserved. This can equivalently be read from the quotient tree paths between the marks.

Now let Q_e be the even-length actual tree path in K used for one of the added leaf matches, and d_e its length. In the coarsened tree route R_{ij}, for every encountered Q_e put r_e=|E(Q_e) intersect E(R_{ij})|>0. The exact comparison route menu, by the odd-cactus block chain argument of Pass 486, is

    t-2 f_ij +
       {sum_{e in S}(d_e+1-2r_e) : S subset of encountered cycles}.   (3)

No old or fresh path is counted twice: these selections are independent along the simple cactus block chain, and a cycle met only at one site cannot be traversed without repeating the site. The initial even shortening in (2) and the signed odd cycle switches in (3) are separate operations. Multiple selections can yield the same length, which causes no problem.

Consequently some genuine chosen arm prices p,q and a comparison length L in (3) satisfy p+q+L=P for a power P. The actual original middle length t is forbidden. Thus L differs from t, and any independent change of the two real arm prices by a total of L-t is impossible in U+: it would complete the *original* actual route of length t to P. Similarly, if there exists an actual independent middle route in F of length L, the witness is already impossible.

This is a physical comparison constraint: neither skeleton identification, duplicate-spoke deletion nor a matching edge is claimed to be an original path. It offers exact, tunable signed lengths, not an unrestricted lift. It is particularly useful that the base coarsening term -2 f_ij is even, so it does not intrinsically require odd middle lengths inside a modulus-four band; the added odd cycles must still be accounted for separately.

## 3. Any long J path, even with low endpoints, and a sparse retained backbone

Let H be a simple actual path z_0,...,z_k of k>=3 J edges. Denote the original marks by w_i between z_{i-1},z_i, i=1,...,k. No high J degree at either endpoint is required.

Partition it into consecutive blocks of skeleton sites. If a block contains r folded edges, its cluster degree in the coarsened exterior is r+1 for an end block, r+2 for an interior block, and r for a single block covering all H. Thus for multiple blocks, the all-full condition of §1 is exactly

    r >= 2 at both end blocks;
    r >= 1 at every interior block.

Choose any subset B of cut J edge indices, which will be the retained backbone connectors. If B is nonempty, the above condition is equivalently

    min B >= 3,   max B <= k-2,
    consecutive elements of B differ by at least two.        (4)

If B is empty, the single-block comparison is licensed because k>=3. Therefore one may preserve arbitrary sparse original connector marks satisfying (4), up to floor((k-3)/2) of them, and still form a smaller comparison with no original leaf stubs. Pair the folded-edge midpoint leaves across the quotient using parity pairing, leaving at most one unpaired. This proves the comparison exists for **all** such choices B, without demanding any extra third departure at the original low endpoint sites or the intervening skeleton sites.

For i<j, all original arms A_i,A_j remain present. Formula (2) simplifies to

    t'=2(j-i)-2 |C intersect {i+1,...,j-1}|.

If i,j belong to the retained B, this is precisely

    t'=2(rank_B(j)-rank_B(i)).                              (5)

Thus it is possible to compress a long actual corridor to selected actual connector marks, with an exact backbone distance specified by their rank in the retained sequence. For example whenever i>=3, j<=k-2 and j-i>=2, choose i,j in B; by adding spaced internal cut indices one can independently choose their rank difference m to be any integer from one through floor((j-i)/2). This gives the exact even base lengths 2m, while their original distance remains 2(j-i). Every such partition has a licensed matching completion. The forced dyadic pair in one comparison need not be that selected pair, and may change between different choices of B.

### Local-matching specialization

When all cluster blocks have even r except possibly one odd block, pair their folded marked leaves locally at their own cluster site. These are actual two-spoke fundamental paths in the coarsened tree; their new cycles are triangles. The odd block, if any, leaves one unpaired marked leaf and no other defect.

The complete exterior menu for distinct marks that are not themselves a matched pair is then simply

    { t', t'+1, ..., t'+h },

where h=0,1,2 counts the two selected endpoints that are matched folded leaves. All extra paths are local one-unit detours at a matched endpoint. No intermediate local triangle can be traversed on a simple path without repeating its cluster hub. For two leaves matched directly to one another the complete menu is {1,2}.

In particular for two retained connector marks neither endpoint is a matched leaf, and the complete comparison middle menu is the single even length in (5). This local case is possible with longer even folded blocks (interior folded lengths at least two rather than one); the general case allows shorter blocks because odd groups can be matched across the quotient. These are distinct comparison families and should not be confused. This exact even-mode flexibility supplements Pass 487's contiguous signed unit-adjustment menu with all original skeleton vertices kept.

The resulting path theorem removes the last **endpoint degree prerequisite** from constructing these comparisons. It makes no claim to preserve all original skeleton degrees or that the original actual path has the shorter lengths simply because the comparison does.

## 4. All pairs on an actual corridor force a far missing-price shift

There is a second way to exploit a long real path which does not require choosing one partition or following its single forced witness.

Recall Pass 485's pair fold: for any two distinct private critical arms A_i,A_j, merge their two outer w sites, keep their shared v, and add one direct edge between the merged site and v. Both merged ports have degree three; all interiors remain full. A one-arm cycle with the new edge is forbidden because a critical arm lacks P-1. Thus every pair satisfies

    A_i+A_j contains a power P.                            (6)

Only for an actual short midpoint connector did we previously use this as a small price-gap test. On an arbitrary actual J path, w_i,w_j have their true physical middle length t=2|i-j|. At a witness p+q=P from (6), no actual independent choices p',q' can yield p'+q'=P-t: those original two arms and the actual tree path would give a dyadic. In particular

    p-t not in A_i,   q-t not in A_j.

Let m=floor(k/2) and pair i with i+m for i=1,...,m. The witnesses (6) for these disjoint pairs impose the missing downward shift

    t=2m >= k-1

on selected prices in **all 2m distinct physical arms**, regardless of the endpoint degrees and at arbitrary prices. This is a linear bank of large-distance restrictions in a long corridor, not just the existence of some pair near one power. Each arm is used in only one such selected witness pair. The original connecting tree paths of different pairs need not be jointly disjoint; each forbidden alternative is tested separately on its own actual simple cycle.

A missing predecessor does not necessarily mean there is an internal gap at that positive magnitude. If p-t<min A_i, the selected p is near the lower edge of its whole menu; otherwise the missing value is an internal menu hole. We keep these alternatives distinct.

## 5. Quadratically many additional near-offset pairs across the entire actual arm bank

The triangle comparison of Pass 485 also has a useful global form, without any shared actual hub requirement. For **any three** distinct critical arms, take their actual common v and add a fresh triangle on the three separate w sites, retaining nothing else from F. No vertex is added, all degrees are full, and the pure exterior triangle is odd. The forced dyadic joins two of the arms using a fresh path of length one or two.

Let C_{<=2} on a collection of k distinct critical arms have an edge ij if either A_i+A_j+1 or A_i+A_j+2 contains a power. Every triple has an edge by that comparison. Its complement is triangle-free, so Mantel's bound gives

    |E(C_{<=2})| >= binom(k,2)-floor(k^2/4).                 (7)

Only if the pair also shares a real midpoint-to-midpoint two-edge path can we rule out its +2 alternative. Equation (7) is valid across the whole collection, including arms not in a common high-degree star. It is not an assertion that all their actual middle routes have length one or two.

Apply (7) to the k arms along the actual J path. For any integer threshold R>=2, at most

    (R-1)k-(R-1)R/2

pairs of path indices have separation less than R (for R<=k). All remaining compatible pairs have witnesses p+q=P-s, s in {1,2}, whose real middle distance is t=2|i-j|>=2R. Thus they forbid a distinct downward shift

    g=t-s >= 2R-2.                                         (8)

For k>=16 choose R=floor(k/8). The number of these far compatible pairs is at least k^2/8+k/2, using (7) and the elementary upper count for near pairs. A greedy maximal matching among these edges contains at least ceil(k/16) edges: removing each chosen edge and its two endpoints deletes at most 2k-3 possible edges. Hence in at least 2 ceil(k/16) distinct arms we have independent selected near-offset witnesses with missing downward shift at least 2 floor(k/8)-2. Each such pair also has its separate exact-sum witness (6), which gives missing shift t. These two witnesses may use different selected prices and powers; they are not assumed to coincide.

For any selected witness in either (6) or (8), write p,q for the individual prices and g for the respective positive missing downward shift. Let R_i(p) be the exact longest consecutive downward run at p, namely max h>=0 such that p-[0,h] is contained in A_i. Define R_j(q) similarly. Then

    R_i(p)+R_j(q) < g.                                    (9)

Otherwise the two independent downward runs sum to every integer from zero up through their total, and would realize the forbidden total change -g on the real middle path. If p=u+sum p_r is a chosen actual serial decomposition of the arm price, the analogous sum of the consecutive downward run lengths at all the p_r is at most R_i(p), by true independent substitution; similarly for q. Thus (9) bounds the entire combined available downward reserve across the raw constituents at those selected witnesses, not merely the reserve of one chosen dominant constituent.

Moreover if the witness satisfies

    p+q >= min A_i + min A_j + 2g,

at least one of the missing predecessors is an internal missing price: otherwise both selected prices would be strictly within g of their respective menu minima. In low-price cases the same comparison could be calibrated by a missing value below the minimum, so no statement about a growing internal hole is made without the displayed check.

This turns the old exact pair comparison and triangle ticket into corridor-wide information on how much genuine price flexibility can coexist with large real geometric separations. It does not identify the exponents or show that a large arm menu has a long consecutive reserve. It is intended as an input to the raw-body pricing analysis rather than an inferred power cycle from a numerical hole.

## Status and controls

[Controls](Pass-488-controls.js) independently check clustering and exact order/degree ledgers, arbitrary edge-disjoint pairing in quotient trees, complete route menus and cycles, the exact sparse path compression criterion and rank formula, and the distant-pair gap and reserve arithmetic. Finite arm fixtures deliberately contain forbidden internal cycles: the graph checks validate the comparison identities, not the hypothetical minimum. [Receipt](Pass-488-controls.txt).

The high-component scaffold of Pass 487 is now supplemented by actual low-ended path comparisons and selectable even coarsening lengths. Any proof of a useful upper bound still needs either an actual physical replacement for the forced fresh shifts, or a theorem that these widespread large-distance raw-price constraints cannot coexist in a growing true minimum. The unrestricted vertex ceiling and final power-of-two cycle remain open. No Lean verification claim is made.
