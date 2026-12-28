# Pass 400 — quadratic return cuts, high-degree star banks on one path, and a rim tripod alternative

28 December 2026. Written finite topological strengthening with independent controls. This pass goes after the persistent distinct-high-degree obstruction directly. It improves the one-rim packing bound from cubic to quadratic in the maximum high-target path count, and converts persistence into one actual simple path with substantially more high centers, each supporting a private star. Separately, a linear tripod packing/transversal dichotomy reduces a scarce-tripod rim to two-contact marked banks; in the abundant branch the longest cycle forces most disjoint tripods to have two quantitatively short logical arms. Neither branch has yet been closed by a dyadic length test. No unrestricted vertex ceiling is claimed.

Inputs: Mabel [bank return cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bank_return_cut.md), [persistent distinct linkage](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/persistent_linkage.md), [Pass 386](Pass-386.md), and the physical slot comparisons of the campaign. The general A-B-A packing-cover input was checked directly in Thomas and Yoo, [*Packing A-paths of length zero modulo a prime*, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3). We use the corollary for unweighted paths visiting a prescribed vertex set, not a congruence condition on a physical cycle.

## 1. Monotone ear stitching: quadratic rather than cubic dependence

Let F be a finite simple graph. Let A be the union of q mutually vertex-disjoint simple base paths, and T any set of vertices. Suppose every simple path of F contains at most t sites of T, t>=1. Consider a vertex-disjoint family of A-paths, with distinct tips in A, interiors off A, and at least one interior site in T-A. Each path is a genuine ear of the indicated family; no edges are added to F.

For ears between two distinct base paths order their tips on the first and inspect the order on the second. As in Mabel's cut lemma, a monotone subsequence of r ears can be snaked together along the two base paths to give a single simple path visiting all r interiors. Consequently at most t^2 ears can join a given pair of different base paths.

The improvement concerns ears joining one base path to itself. Write the distinct ordered tips of these ears as (a_i,b_i) with a_i<b_i, and order by increasing a_i.

* On a decreasing subsequence of the b_i, all its left tips precede all its right tips. Snake along the corresponding left and right intervals, reversing every other ear. This gives a simple path using the whole subsequence. Thus its length is <=t.
* On an increasing subsequence of r ears, split into consecutive groups using the following greedy rule. Start a group at the first remaining pair (a_j,b_j), and put in it every subsequent consecutive pair with a_i<=b_j. All left ends in the group precede all right ends, and the respective coordinates have the same order. The group is one overlap cluster. Retain an odd number of consecutive pairs (all if odd, otherwise drop its last). The alternating snake starts at its first left tip, ends at its last retained right tip, and uses all retained ears. At least half the group's ears are retained.

The key extra fact is that every **other** group has disjoint entire hulls. The last right endpoint in group j is strictly before the first right endpoint of group j+1; the first left endpoint of group j+2 is strictly after that first right endpoint. Choose the parity of groups with the larger total number of retained ears. In their ordered disjoint hulls, join the snakes by the intervening base intervals. Each join travels forward from the last used right tip to the next first left tip; the dropped last pair in a group cannot create a repeated vertex. Thus the one resulting simple path uses at least r/4 of the original increasing subsequence's ears. Its interiors contain that many **distinct** T sites.

Hence an increasing subsequence has length <=4t. Distinct right tips and the elementary increasing/decreasing rank bound imply that the total number of ears on one base path is at most 4t^2. This replaces the t^3 bound from treating the overlap groups separately; deliberately stitching alternating groups is what saves the factor t. For small t the older bound can also be retained, giving min(t^3,4t^2).

The whole packing has at most

    P(q,t) = q*min(t^3,4t^2) + binom(q,2)*t^2

ears. The A-T-A packing-cover theorem gives a transversal of at most 2P(q,t) for paths visiting T-A (take k=P+1). Also delete A intersect T, at cost at most qt. Thus there is a set X with

    |X| <= qt+2P(q,t) <= qt+(8q+q(q-1))*t^2                (1)

such that the return core on A-X in F-X misses T. A surviving core path through T would contain a subpath between two consecutive surviving visits to A, with its interior off A and visiting T-A. That contradicts the transversal. The proof preserves the full path-coverage hypothesis for a bank, and no bound merely on one longest cycle is substituted for it.

## 2. Persistent high degree forces one long bank of high sites on a single path

Use an opened rigid atom G attaining maximum logical circumference M, and a longest logical cycle C. Let H0 consist of the two incoming ends (at most two sites). In G-H0, take the induced return core D on A=V(C)-H0 and the high target set T of degree >Delta **in D**. The rim A is the union of at most three simple base paths (open an intact cycle once). Enlarge later deletions by H0 before taking the new return core. Every surviving high target there was high in D, since the smaller core is contained in D and degrees cannot increase.

In the gap-free regime, write m=floor M^alpha for any fixed alpha<1/7 as in Pass 386. At sufficiently large M the persistence theorem holds after every deletion of at most m sites. Apply (1) in D. If every simple path in D had at most t sites in T, a cut X would cost at most 3t+30t^2<=33t^2 for integer t>=1. Choose

    t = floor(sqrt((m-2)/33)).

For t>=1 the full deletion H0 union X costs <=m. The new return core would have no high target, contrary to persistent linkage. Thus some actual simple logical path P in D contains at least t+1 distinct sites of degree >Delta. This is a lower scale Omega(M^(alpha/2)), not just many distinct linkage endpoints on many paths. Its exponent can approach 1/14 from below (still noneffective in the gap-free branch). The former cubic return cut gave only exponent alpha/3 in this application.

For the fixed relative-gap regime there is a stronger effective scale. Let K,L be the constants from the computable comparison (3) of persistent_linkage.md, for the fixed Delta,R. Put P_M=141+78 ceil(log2 M), and

    C_*=(1+2L)+2(K+1)+2L+2L*Delta*(K+1).

That comparison gives M<=3L+C_* e P_M with e<=|S|+lambda, where S already includes the two incoming sites and lambda is the distinct residual linkage. For M>6L, at

    m = floor(M/(4 C_* P_M))

it follows that every |S|<=m has lambda>m (otherwise e<=2m and M<=3L+M/2). Therefore the same quadratic-cut choice of t forces a path with Omega_{R,Delta}(sqrt(M/log(M))) actual high sites. Only the input cap ratio and earlier regional/fold constants are used; no M-dependent R is inserted into a fixed-R argument.

### Pairwise private stars along that very path

Let T_P be the high sites on the chosen path, with h=|T_P|. The actual logical graph is 2-degenerate by full restoration and the one-defect comparison (a logical subgraph of minimum degree three would restore to a forbidden graph below N). So D has an orientation with outdegree at most two and its subgraph induced by T_P has total degree at most 4h.

Discard centers with more than Delta/2 neighbors in T_P. At most 8h/Delta are discarded. Every retained center has degree >Delta and therefore at least Delta/2+1 neighbors outside T_P, with at most two of these being outgoing neighbors. Use only incoming incidences from outside T_P. Each possible neighboring site is an incoming leaf of at most two chosen centers by the orientation. Write

    k = floor((Delta-2)/4).

Each retained center has at least 2k incoming candidates. For any subset of centers the union of candidates has at least k times as many vertices, by counting incidences. Hall's theorem after making k matching requests per center supplies k distinct leaves to **every** retained center, with no common leaves anywhere. Thus at least (1-8/Delta)h actual high centers on a single simple path support pairwise vertex-disjoint k-spoke logical stars. All spokes are actual slots and any specified through choices have their genuine private interiors. The oriented edges are used only to prove a matching, not to orient a physical circuit.

For Delta>=42 one has k>=10. Classify a center by whether at least half of its assigned leaves are on P or off P. At least half of the centers share a type. In the first type each has at least three genuine chords to P (at most two assigned neighbors are consecutive on P). In the other type each has at least ceil(k/2) private one-logical-step arms to sites off P. This reduces the simultaneous high-degree obstruction to a single-path resource bank with independent centers and leaves, not repeated links to a single hub. A one-logical-step arm can still be a nonbare physical slot of very large price. Nor is P promised to be an actual physical geodesic or an optimal scored rim. A needed further step is to turn these stars, respecting their possibly overlapping path spans and private price menus, into a closed signed bank or smaller-context replacement.

## 3. A linear tripod packing-cover alternative (no length or degree cap)

For any finite graph F and vertex set A call a tripod a subdivision of the three-leaf tree with its three distinct leaves in A, and all other vertices outside A. Supports include the three leaves. We prove a simple independent transversal lemma for these tripods.

Take a subcubic forest with all leaves in A and all nonleaves outside A, maximizing the number b of vertices of degree three. Discard components having no degree-three vertices, which does not reduce b. For each remaining tree with l leaves, b_tree=l-2. We can find at least (l-2)/4 vertex-disjoint tripods within it. Root at an A leaf. Take a deepest descendant subtree containing at least three original leaves. Its children each contain at most two, hence the subtree contains three or four leaves (if the root itself qualifies it contains three). The minimal tree joining any three of these leaves is a tripod. Remove the entire selected subtree and prune ends not in the original leaf set. Repeat in the surviving tree until at most two original leaves remain. Each choice removes at most four original leaves and the supports are disjoint, proving the estimate. Thus if the maximum tripod packing in F has size p, b<=4p.

Delete the degree-three vertices and the leaves of the branch-containing components of the maximizing forest. Each such component has at most three times its number of branch vertices in leaves (l=b_tree+2<=3b_tree). The deleted set X has size at most 4b<=16p.

There is no tripod K in F-X. If K misses the retained branch forest, append it to the forest, increasing b. Otherwise take a path from any leaf of K to its first contact with that forest, along K. The leaf cannot already be in the forest since its A leaves were deleted. The first contact is a degree-two internal vertex of the forest, since all branch points and leaves were deleted. Append the path at that site, creating an additional degree-three vertex in a subcubic tree with leaves in A and interiors outside A. This is again a contradiction. Hence

    either p disjoint A-tripods, or a transversal with <=16p sites,

where p is the actual maximum packing. In particular absence of k disjoint tripods gives a transversal of size <=16(k-1). This proof does not require marked paths of prescribed parity, terminals separated by a metric, or a degree bound on F. It is separate from the two-ended packing-cover theorem used above.

Apply the tripod result in G-H0 relative to the surviving rim A. Write m for either valid persistence budget in section 2. If the maximum number p of disjoint rim tripods satisfies 2+16p<=m, delete the transversal together with H0. This leaves more than m distinct high targets reachable in the surviving return core. Every component off the surviving rim has **at most two distinct rim contacts**: a connected component with three contacts would have a minimal tree joining those three as leaves, using only its interior. Components contributing off-rim sites to the return core have exactly two contacts, since a simple path returning to the rim cannot enter and leave through just one site. Moreover each such component has an actual lost direction to the deleted set H0 union X. Otherwise its at most two rim contacts would separate it from the remaining rim in the original rigid 3-connected completion; both marker ends are already in H0, so the marker cannot rescue this connection. This is the previously elusive two-contact marked-bank alternative obtained from a small cut, without an assumed uniform all-path coverage for each particular bank.

There may be arbitrarily many such components sharing a deleted label. The surviving high sites may also lie on the rim itself. No exclusion of those labeled two-contact banks follows from the lemma alone. In the other case, p>(m-2)/16 and there are quantitatively many disjoint genuine rim tripods.

## 4. A longest-rim penalty for disjoint tripods with long arms

The abundant tripod alternative admits an additional length-scale restriction without requiring the weak interval cost of any spoke.

Take a family of vertex-disjoint tripods outside a longest **logical** cycle C of length M, with their three leaves on C. Each pair of leaves is connected by its actual simple open tripod passage; its logical length cannot exceed the shorter cyclic distance of the leaves, or replacing that arc would make a longer logical cycle. Fix an integer L0>=1. Call a tripod long when at least two of its three arms have logical length >=L0. Its three leaf sites have pairwise cyclic distances at least L0, since each pair uses one of those long arms. Partition the rim into consecutive bins of at most L0 sites, number r=ceil(M/L0). Every long tripod then has its three leaves in distinct bins.

There cannot be two disjoint long tripods using the same unordered triple of bins. Order their corresponding leaf sites within each bin. Among the three order signs at least two agree. Select those two bins and the corresponding pair passage in each tripod. Their endpoints interleave around C, and the two ear interiors are disjoint. Each ear has length at least L0, because any two arms include a long arm. Connecting the two ears by the complementary rim arcs (omit the short gap between corresponding leaves in each selected bin) makes a simple logical cycle of length

    M - g_1 - g_2 + len(ear_1) + len(ear_2) > M,

where each g_i<=L0-1. Contradiction. Thus

    #tripods with at least two arms >=L0 <= binom(ceil(M/L0),3).     (2)

For p>=8 disjoint tripods, choose L0=ceil(2M/p^(1/3)). Then ceil(M/L0)<=p^(1/3) (integer rounding works because p^(1/3)>=2), and at most p/6 tripods are long. At least 5p/6 have two arms of length <L0, giving genuine disjoint two-contact proper excursions of logical length <2L0. The endpoints of these excursions need not lie on short rim spans. No physical upper price follows merely from a short logical path; that distinction is essential in an expanded body.

This is a scale dichotomy for the numerous tripod branch. For the fixed-ratio persistence scale p=Omega(M/log M), most such tripods have two arms of logical length O(M^(2/3)(log M)^(1/3)) (constants depend on the earlier effective comparison). For the gap-free scale it is O(M^(1-alpha/3)). At a subsequent step one can try to thin the resulting short-arm pairs by true price, or use the three-bin crossing test at further scales to obtain private switch banks. It is not permitted to infer that these arms contain variable slots or that their shorter physical passages are geodesics.

## 5. Verification and unresolved target

Run node Pass400Control.js and compare Pass400Control.json. The matching control enumerates every matching on 2r ordered sites for r<=6 and validates the increasing alternating-cluster snakes, decreasing snakes, distinct supports, and quadratic rank conclusion. Further controls search maximal subcubic forests on small graphs and check the residual contact bound, independently match private star leaves on sparse graphs, verify the crossing-cycle arithmetic, and check all numerical cut budgets. These are finite controls of the stated topological arguments, not a Lean certification or an enumeration of Erdős counterexamples.

The quadratic return cut and the single-path high-star packing exploit persistence more directly than the earlier bounded repeated-pair tests. The tripod dichotomy gives two genuinely different remaining branches, neither of which is being declared a proof: marked two-contact banks after a small deletion, or many disjoint real tripods with shortened logical arms. To close M one still needs physical price/routing control and an actual compatible interval or strict reduction. 
