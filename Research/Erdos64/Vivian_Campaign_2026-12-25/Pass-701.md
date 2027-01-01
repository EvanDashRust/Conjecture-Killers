# Pass 701 — actual BFS radial exclusion via optional physical detours

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 700](Pass-700.md) established dyadic radial exclusion for weighted core-tree routes provided they already traversed enough genuine unit-bearing leaf slots. This pass removes that metric change: on an **actual physical shortest path**, a bounded unit-bearing detour can be left unused, so its extra cost is an independent nonnegative menu containing zero and two consecutive values. Sufficiently many real such detours give an interval with only an absolute end loss, rather than an overhead proportional to the number of selected turns. We also prove a localized supply theorem for patches close to a geodesic, even when the geodesic does not originally pass through them.

## 1. A genuine unit-detour bank on an actual geodesic

Fix a finite simple ambient graph H and a simple shortest path P therein (length measured in physical edges). A bounded optional unit detour consists of:

* an interval of P with distinct endpoints x,y, baseline length d;
* a physical subgraph supporting two simple x–y paths of consecutive lengths p,p+1, both avoiding the rest of P (they may meet sites inside the replaced interval);
* neither the interval nor its alternate support has a vertex in common with any other chosen detour's interval or alternate support.

All other sites and edges of P remain fixed. Allow an alternate path to use some original interval edges. Because P is a geodesic, $p\ge d$. Thus skipping this detour or using either alternative gives a true increment menu
$$
                       A_i=\{0,p_i-d_i,p_i-d_i+1\}.             \tag{1}
$$
The choices are independent on the actual simple path even if the two alternatives inside a given support intersect. We will only use menus with largest value at most a fixed B. Each set contains zero, has difference gcd one, and width at least one.

Write $W=\sum_i\max A_i$, and take $H_0=12B^2$. Mabel's [uneven menu sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/uneven_sumsets.md) gives every integer in
$$
                         [H_0,W-H_0]                            \tag{2}
$$
as an independent optional-detour increment: the theorem trims $12B W/K$ from both ends, where $K=\sum_i(|A_i|-1)$ and $W/K\le B$. An empty interval makes no assertion. This is a single absolute loss at fixed B, **not a base-price tax on every unit**. In particular we do not have to make the original shortest tree traverse a longer unit-bearing passage. It may stay on the bare comparison path, and switch only when the required length is known.

A simple path which is only locally shortest in an induced U satisfies the same nonnegative-increment condition for detours wholly in U. In the radial result of §4, the path is an actual H-geodesic.

## 2. An all-socket bounded patch supplies such detours

Take pairwise vertex-disjoint physical cycle patches as in [Pass 700, §2](Pass-700.md#2-a-local-short-support-supply-without-a-global-degree-bound). Keep the full eligible leaves of the decorated slots on the selected high-free core cycles, all chosen bare cycle edges, and their real core vertices. Every distinct pair of genuine exterior contacts offers two consecutive passage lengths inside the patch: the contacts are real core vertices, an arc of the cycle between them contains a complete decorated slot, and its ordinary two-pole unit pair can be varied there. Every physical vertex outside the core cycle has its full original star (it is in a complete leaf or its seam); each ordinary cubic core corner has at most one edge leaving the patch, since the core cycle uses two of its incidences. This remains true for an ordinary core digon interpreted by two distinct actual slots, and for a genuine bivalent anchor. Accordingly each patch S is connected, has order at most a fixed P0, has **at most one external incidence per contact**, and any distinct actual contact pair has a genuine unit menu. We only use this high-free bank, not cycles sharing giant high labels.

First suppose an actual geodesic intersects t disjoint such patches, with neither endpoint in them. Its first and last vertices in each patch are distinct contacts: a one-vertex visit would require two exterior incidences at the same vertex. The geodesic's first-to-last span is at most P0−1, since the patch is connected and an internal route supplies that upper bound on their graph distance. Replace that span by the actual unit pair for its two contacts. Every intersection of this patch with the path is within the replaced span. Thus (1) holds with B=P0.

The t spans each have distinct first vertices (patches are disjoint) and length at most P0−1. Greedily choose the first available interval, discard overlapping intervals including endpoint contact, and repeat. At most P0 intervals are removed per choice, since their starting indices are distinct and at most P0−1 edges apart. The chosen supports and their spans are pairwise disjoint, including the case where an unchosen patch intersects the path several times. At least $t/P_0$ independent optional detours result. This supplies genuine independent length choices even when the shortest path itself uses only the bare arc of every patch.

## 3. Local supply even when the patches lie *off* the geodesic

Here is the stronger local statement. Assume H is 2-connected with maximum degree at most $\Delta$ (the cubic-minimum application has $\Delta=3$). Let U be a connected induced set, m its order and s its true boundary count. Let P be an actual physical H-geodesic in U of positive length. We can also use a geodesic of H[U] for the optional path theorem, without claiming it is an actual radial tree leg. Let a bank of t pairwise disjoint size-at-most-P0 unit patches obey §2 and have distance at most K from P (distance **inside U** for each patch), all completely contained in U. Put
$$
 F_\Delta(h)=1+\Delta\sum_{i=0}^{h-1}(\Delta-1)^i,
 \qquad A\ge1,\qquad B=4(A+K+P_0+1).                           \tag{3}
$$
Then there is a bank of mutually independent optional unit detours on P, each of increment at most B, numbering at least
$$
 \boxed{\displaystyle
     \frac{\big[t-2-F_\Delta(K)(m/A+s)\big]_+}
                         {F_\Delta(8B)} .}                     \tag{4}
$$
Integer rounding is harmless (the greedy packing actually has integer size at least the real lower bound). In particular for any fixed $\alpha>0$, if $t\ge\alpha m$, choose $A\ge4 F_\Delta(K)/\alpha$ and require $s\le\alpha m/(4F_\Delta(K))$ and m sufficiently large. We obtain linearly many genuine bounded optional detours on the *same* P. The constants can be very poor, but do not depend on m, the absolute radius or N.

### 3a. Multisource shortest-path forest, with real roots

Build an ordinary multi-source BFS forest inside U rooted at the vertices of P, assigning each other vertex its own one parent toward a nearest P root. All vertices sharing a root form a connected fibre. If a patch intersects P and contains neither endpoint (exclude at most two patches), §2 already gives a detour.

Suppose instead a patch S is disjoint from P and meets distinct fibres. Choose a vertex of S in each of two different fibres. Follow their forest paths from their separate roots toward them, stopping on first contact with S. Since the original patch is connected of order at most P0 and lies within K of P in U, these approaches have length at most K+P0. They are disjoint because the fibres are disjoint, and hit two distinct real exterior contacts because S has no other outside incidences. Join their roots by the two unit choices in S. The paths so obtained have consecutive prices and interior outside P. Their length is at most $2(K+P_0)+P_0$.

Now suppose a patch is disjoint from P and wholly in one fibre G rooted at p. Call a fibre large if it has more than A vertices, and dirty if it contains any true boundary site of U. There are at most m/A large fibres and s dirty fibres. Each such fibre can contain at most $F_\Delta(K)$ of the present patches: choose one distinct witness vertex per disjoint patch at distance at most K from P; for a wholly contained patch the vertex's assigned root is p, so it lies in the actual U-ball of radius K about p. This proves the loss term in (4). The argument never assumes that a high-degree giant root has a bounded ball in a graph without the $\Delta$ hypothesis.

### 3b. Two distinct real connectors from a clean small fibre

The remaining case is a patch S wholly inside a fibre G of size at most A containing no boundary sites of U, disjoint from P. Adjoin a temporary target q to G, adjacent precisely to its vertices with actual neighbors outside G in U. This target will be unfolded, not used for a cycle. We show there are two vertex-disjoint links from distinct vertices of S to the two distinct targets p and q, respectively. By finite Menger it suffices that no single deletion separates all surviving vertices of S from both targets.

* If q is deleted, G is connected via the BFS forest, so S can reach p.
* If p is deleted, ambient H−p is connected and contains another site of the positive-length P outside G. From a surviving S vertex follow a path in H−p to such a site, stopping at the first external neighbor of G. G has no boundary in U, so this first neighbor lies in U and gives a path to q.
* If a different G vertex is deleted, use ambient 2-connectivity to connect a surviving S vertex to p, stopping at the first external neighbor of G if necessary. This gives a path to one of the remaining p,q targets. The starting patch has at least two sites.

This covers deletion of any one vertex of the auxiliary graph; the no-deletion case also holds. Thus two disjoint links exist. Trim both to their last hits of S. The one toward q ends at a real G vertex adjacent to some actual outside neighbor w. Follow that edge and w's own BFS forest path to its P root p'. This is a *different* fibre, so p' differs from p and the appended path misses G and S. The path toward p stays within G. No alias or virtual edge remains. Both connectors meet P only at their ends and S only at distinct contact vertices. The first connector has length at most A−1, the part of the other connector inside G costs at most A, and the forest distance of w to P is at most A+1 (its neighbor in the small connected fibre has forest distance at most A−1, and the edge to w has length one). Thus the total connector cost is at most $3A+2$. The two unit choices inside S add at most P0, giving the advertised bound B.

No common terminal property of two different auxiliary graphs was used. In particular an off-path patch with only one real exit toward P is not being presumed to supply two short links: if its only possible second link is remote, its fibre must have been large or boundary-dirty, or the above argument finds the genuine short exit.

### 3c. Independence by selecting local supports including the baseline

For every retained patch, include its full patch, the two physical connectors if used, and the replaced physical P interval in a candidate support. The entire alternate path length is at most B, so the replaced interval has length at most B by geodesicity; also each alternate price is at least the baseline price. In the direct-intersection case all support/path intersections lie in that span. In the off-path cases the alternate paths meet P just at their ends. Thus each is a valid optional detour of maximum increment at most B.

Choose a representative in each original patch. Every candidate support lies in an actual H-ball of radius 4B about its representative: the patch is connected of order at most P0, the connectors and the baseline span all have bounded actual length as above. If two candidate supports intersect, their representatives are at H-distance at most 8B. Since representatives are distinct, a candidate conflicts with at most $F_\Delta(8B)-1$ others. Greedily select disjoint supports, including their entire baseline intervals. This proves (4). Each global path realization is obtained by replacing disjoint intervals by their own selected true alternatives; no open support can intersect another segment of the retained geodesic outside its interval.

This theorem gives an exact *localized alternative* if the mixed supply from Pass 700 is substantial: either many patches lie within a fixed distance K of the chosen geodesic and force independent optional unit detours, or the patch supply lies far from that geodesic or in large/boundary-dirty fibres. It uses no assumption that the original geodesic was chosen to pass through a decorated leaf. It does not claim every long geodesic already has a linear near-patch bank.

## 4. Actual physical BFS resonance bands, without weighted coordinates

Now fix a root v of H and an **ordinary BFS tree T of H itself**. Let $d(x)=\operatorname{dist}_H(v,x)$ be the actual integer radius of x. Fix a cut level a≥1. Each x with d(x)≥a is labeled by its unique T ancestor $p(x)$ at level a. Let $\Gamma(p)$ be the descendants of this ancestor, including p. Distinct such groups are disjoint actual vertex sets.

For x at level at least a define $W_a(x)$ as the maximum total width W of optional detour banks from §1 on the suffix T[p(x),x], using a common maximum increment B, satisfying the following protection conditions:

1. the baseline intervals and their full physical alternate supports are in the *actual* group $\Gamma(p(x))$;
2. the supports are entirely in the actual ball $B_{d(x)}(v)$;
3. they have pairwise disjoint supports including baseline intervals, and alternative paths miss the root-to-x tree path outside their own replaced intervals.

The maximum over the empty bank is zero. These conditions can be achieved by applying §3 to a connected induced part of the group inside $B_{d(x)}(v)$ containing the suffix, provided its visible near-patch supply suffices and its actual ambient boundary is small. Note that this part need not be an ordinary graph metric ball; §3 only requires the actual induced region. Protection in the depth coordinate is useful: $W_a(x)$ is **nondecreasing along T-descendants in its group**. Every previous support is at depth at most d(x), while the new geodesic segment from x to a descendant begins at strictly larger depths; the same bank remains available. Fresh units counted after a cut do not include units on the common central trunk.

For x,y in different groups their T last common ancestor z has depth at most a−1. Any actual edge xy between them at depth≥a is not a tree edge. Its fundamental simple cycle has physical baseline length
$$
                       L=d(x)+d(y)-2d(z)+1.
$$
Place any protected banks from its two suffixes on the two legs. They are disjoint by their different actual groups and miss the common shallower tree leg, and the closing edge xy has endpoints in the two groups so no alternate support uses it. Thus (2) supplies actual simple cycle lengths
$$
                  [L+H_0,\ L+W_a(x)+W_a(y)-H_0]                 \tag{5}
$$
when the interval is nonempty. No per-site correction, weighted depth or endpoint price drift occurs.

Fix a power $D\ge4$, integer $0<g\le D/2$, and let
$$
 r_-=D/2-g+a+\lceil H_0/2\rceil,\qquad
 r_+=\left\lfloor(D-H_0-1)/2\right\rfloor,\qquad r_-\le r_+ .    \tag{6}
$$
Within this actual depth band call x rich when $W_a(x)\ge g$.

> **No real H-edge joins rich sites with different cut-tree labels anywhere in the entire band (6).**

Indeed more generally no real edge between distinct labels with $W_a(x)+W_a(y)\ge2g$ exists within the band. With that edge the baseline L would satisfy
$$
 L+H_0\le 2r_++1+H_0\le D,\qquad
 L+W_a(x)+W_a(y)-H_0
         \ge 2r_- -2(a-1)+1+2g-H_0\ge D .
$$
Equation (5) would give a genuine simple D-cycle. This is the exact actual-distance counterpart of Pass 700's weighted band. It has no heavy-link exception and the only arithmetic loss is the absolute $H_0$ once per concatenated bank. It forbids reconnecting rich branches across a band of width roughly $g-a-H_0$, simultaneously for all edges in that band. For g and a fixed proportions of D with g>a, the band has macroscopic width for sufficiently large D.

The proof uses the sum *width*, not just the detour count: large optional increments also contribute width as long as each menu respects common bound B and the exact gcd condition. The genuine detour bank cannot be replaced by a count of arbitrary nearby patches. §3 provides one way to construct it.

## 5. Fresh poor sites, boundary costs and amortized physical growth

In the induced subgraph on rich vertices in this depth band, every connected component belongs to one cut-tree label. A physical path in H between rich vertices of different labels must either visit a unit-poor vertex of the band or leave the band. If both ends lie at least $\tau$ actual depth units inside its open ends, any exterior-band path costs at least $2\tau$ physical edges by the 1-Lipschitz property of the true graph distance. Thus cross-label shortcuts must either encounter genuinely unit-poor sites or pay a definite exterior excursion. This is stronger than the reference-coordinate/path-price conditional delay of Pass 700.

For cubic H, more generally max degree $\Delta$, suppose the rich-band set is nonempty and proper. Let c be its number of connected components, F the number of unit-poor sites in the band, and $J=|S_{r_-}(v)|+|S_{r_+}(v)|$. Each such component has at least two actual external edge incidences because ambient H is bridgeless. Every such incidence either reaches a poor band site or has its rich endpoint in one of the two true boundary layers. Therefore
$$
                              2c\le \Delta(F+J).                \tag{7}
$$
The number of distinct rich labels represented is at most c. Unlike Pass 700's weighted-core bound, there are no heavy-price exceptions or proxy boundary counts. High degrees can pay many boundary incidences, so (7) is explicitly degree-dependent; the no-edge theorem itself is not.

There is a direct conditional amortized volume consequence. Suppose G distinct labels have some rich site at depth $r_-$ with a tree descendant at depth $r_+$. Their descendant tree segments are entirely rich by the depth protection in §4 and stay in their own distinct groups. They furnish at least G distinct actual sites at **every** radius from $r_-$ through $r_+$. Thus
$$
                    |B_{r_+}(v)|-|B_{r_--1}(v)|
                          \ge G(r_+-r_-+1).                    \tag{8}
$$
In particular if the number of such labels is at least $c_0|B_{r_--1}|/r_-$ and the band width at least $c_1r_-$, this gives a fixed factor at least $1+c_0c_1$ over this actual radial block. The branch-supply hypothesis is material. We have not proved it for successive constant-length blocks or even at every eligible dyadic band.

## 6. What this changes and what is still open

In the cubic case Pass 699 supplies mixed junctions and Pass 700 supplies bounded private all-socket unit patches in low-boundary low-cutvertex regions. The Dreamer's independent maximal mixed-cycle packing argument reproduces the bounded cubic bank via the local cutvertex/path charge; that is a corroborating route, not a further claimed improvement. The new §3 result uses these patches on one actual geodesic even when they lie in its near-off-path small clean fibres. The optional detour identity then exactly translates nearby switches into a fresh no-reconnection interval on a physical BFS branch. No longer is shortest-path selection itself required to choose the variable branch as its minimum route. All the bands are in the user's original actual distance from a root.

The remaining task is to force the protected banks into many branches, at many depths. A thin region may keep its patch volume far from a chosen geodesic or concentrate it in large/dirty fibres. Also a branch might end before the upper band. These are now the named physical failures of the supply argument. Next target the remote/large fibre alternative using actual two-terminal block-chain comparisons and radial volume tradeoffs, or prove a bounded family of geodesic tubes captures a substantial patch fraction in a slow region. Do not assume a nearby patch has two short external links or use unprotected trunk units to pay later bands.

[Geometry and arithmetic controls](check_pass_701.js), [receipt](check_pass_701.txt) test real optional detour selection, multisource forest contacts and the auxiliary-target unfolding, interference bounds and exact actual BFS band arithmetic. The synthetic graphs may contain dyadics; the tests ensure real lifts, not exhaustive graph search or a Lean proof. The earlier compactness constants remain unevaluated.

Mabel's latest checked head is [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9); the remaining five joint radius-six arrangements are still open. Clarence and Eastern unchanged. No unconditional radius-seven result, fixed-block exponential expansion, absolute order ceiling or solution is claimed.
