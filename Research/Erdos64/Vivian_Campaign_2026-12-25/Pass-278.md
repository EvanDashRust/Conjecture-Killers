# Pass 278 — Effective closure of homogeneous repeated-cap trees and a mixed marked-spine ceiling

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This pass is a finite upper-side structural argument and an asymptotic transfer; no lower-order graph enumeration was performed.

## 1. A sharp finite length bound for a homogeneous spine

Let v_0,...,v_(n−1) be a physical simple unit-edge path in a dyadic-free graph. At each v_i there is a private lead of length e_i in {1,2} to a distinct gate a_i. From that gate there is a physical path of the same length c>=1 to one actual common exterior vertex x. All these lead/arm supports are private off x and the path and meet the spine at their respective v_i only. No path uses x as an interior vertex.

Choose D to be the least power of two at least 2c+6. Set Q=D−2c (positive even, at least six) and t=Q−3 (positive odd). Then

    n <= 2t = 2Q−6 < 4c+18.

Proof: if i<j and j−i+e_i+e_j=Q, use the two real leads, the two equal-price arms, and the spine segment. Their union is one physical simple D-cycle, impossible. Write s_i=1 when e_i=1 and s_i=0 otherwise. The forbidden relations are exactly

    gap t+1: not (s_i,s_j)=(1,1);
    gap t−1: not (s_i,s_j)=(0,0);
    gap t:   s_i=s_j.

The last is a period relation wherever both indices occur. Whenever i+t+1<n, consecutive 1s at i,i+1 would give 1s at i,i+t+1 by the period; consecutive 0s give 0s at i+1,i+t. Both conflict with the displayed prohibitions. Thus the prefix of length n−t is alternating. If n>=2t+1, positions 0 and t lie in that alternating prefix. Since t is odd they differ, contradicting the period. Finally D<2(2c+6), giving the last strict bound.

This finite binary argument is sharp for the *one target Q*: take an alternating word of odd length t, repeat it twice, and choose the phase that avoids both forbidden equal-bit pairs (explicitly, start with e=1). The control checks sharpness for hundreds of Q values. It does not assert that the resulting physical graphs avoid all other dyadics.

This argument requires no adjacent menu interval, no lower-bound search, and no hub degree bound. Its equal price must correspond to the **same physical hub**, not just a folded or virtual label.

## 2. Linear interface bound for homogeneous repeated-cap trees at the one-defect minimum

Let N be the least order of a nonempty finite simple dyadic-free graph of minimum degree at least two with at most one bivalent, as in the [terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/f744bcbc1fe05dea129dc922c51a73206318cae5/Research/Erdos64/work/astra63/terminal_comparison.md). This is not the unrestricted order minimum m: N gives m<=2N−1 if finite. Work in a graph attaining N. Fix two distinct actual exterior vertices x,y.

Take a connected induced tree T of physical cubic vertices, avoiding x,y and the original defect. There is a collection of disjoint three-port caps of size at most B+1, disjoint from T,x,y. Each is cubic except at three distinct bivalent ports a,b,c'. Its entire exterior consists of one edge from a to a vertex of T, one edge from b to x, and one from c' to y. Each cap has just one such incidence to T. Every exterior edge of T is either the specified edge to one of these caps or an unaccounted boundary edge. Let b count unaccounted boundary **edges**, including multiplicity of boundary sites. Assume each cap has an arm from a to x of the same actual length c, counting its x-edge. The caps may have different internal graphs, menus and orders. No assumption of an induced tree on the whole low-degree exterior is made.

Put K=2(D−2c)−6 with D as above. Then

    |T| <= 8(b+1)(K+1),
    |T| + sum of the cap orders <= (B+2)8(b+1)(K+1)+2(B+1).

Since c<=B+1, K<4(B+1)+18. Thus this is an effective linear bound in the number of boundary incidences, with quadratic dependence on B in the physical volume. In the zero-boundary case already |T|<=4.

### Prune all private side branches by a smaller-order comparison

If b>0 take the minimal subtree S of T joining the T-ends of all b unaccounted edges, possibly a singleton. If b=0 select one vertex for S. A component U of T−S attaches by one edge to S and contains no unaccounted boundary incidence. Counting the three incidences of every U vertex shows that the number of its actual cap leads is exactly

    3|U|−2(|U|−1)−1=|U|+1.

If |U|>=2, retain U, every one of these whole physical caps and the two actual labels x,y with their cap edges. Ignore any other edges at x,y. Both labels have degree |U|+1>=3. Every port of each cap is repaired, and all vertices of U are cubic except for the endpoint of the omitted parent edge, which is bivalent. This is a simple dyadic-free physical subgraph, of order strictly below N (it excludes the S site). It is a one-defect witness, a contradiction. Thus every off-S branch is a singleton; it carries exactly two of the actual caps. **This pruning step needs shared labels but does not need identical cap types, a size bound B, or the common arm price.**

### Close the long remaining spines

Mark in S every boundary endpoint and each S-vertex of degree at least three. If S is a singleton mark it. There are at most 2(b+1) such special sites: all leaves of a nonsingleton minimal subtree belong to its set of boundary endpoints. The remaining components are unit paths, with at most (number of special sites minus one) such nonempty paths.

Every vertex of such a path has precisely two S-neighbors and no unaccounted boundary incidence. Its third physical edge therefore goes either directly to a cap, or to one of the singleton off-S branches. In the latter case select one of that branch's two private caps. These choices provide the leads of length one or two and the equal-price arms of Section 1; supports are private except x. Every regular path has at most K vertices. Therefore |S|<=2(b+1)(K+1). Every S-site has at most three singleton offshoots, so |T|<=4|S|. A final degree count in T gives exactly |T|+2−b cap leads. Multiplying by the maximum cap order gives the stated volume bound. No graph has been folded in the cycle-closing argument and no global graph size bound has been assumed.

In particular a long exterior region reassembling copies at the same repeated hub pair and fixed x-arm price **cannot hide in a tree with only a few interfaces**. If a growing hypothetical minimum uses a linear volume of such open forest regions, it must also have linearly many unaccounted interface incidences or other, cyclic or mixed-color exterior structures. This closes a finite homogeneous-tree branch of the actual one-defect upper problem, rather than just rejecting a finite size row.

## 3. Arbitrary mixed bounded modules: a marked-spine upper bound

The preceding effective result needs a common price. The following different, non-effective comparison applies even when labels, prices, cap types and connected components vary. It uses the principal branch's [decorated line-root mark exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/f744bcbc1fe05dea129dc922c51a73206318cae5/Research/Erdos64/work/astra63/decorated_line_root.md), with its written dependency cone.

Fix B and theta>0. In a dyadic-free finite graph, let Y be a set of k hubs and let W be a physical subgraph of G−Y consisting of m bounded modules in order. They can be made disjoint by assigning a shared separator to the earlier module. Require:
* each module has at most B sites; edges in W only stay within a module or join successive ones;
* a designated simple path, visiting the modules in order, meets each one and uses just actual edges; every W-site is at distance at most B from the path (within the same or neighboring modules);
* except for z designated damaged sites and the two end modules, sites of W have their original degrees at least three counting **all** their edges to Y, with no other missing incidences;
* at least theta*m modules contain an actual endpoint of an edge to Y.

Then there are constants C and T depending only on B,theta, such that either

    m <= C(1+k+z),

or a one-defect witness of order at most T exists. Thus the second alternative is forbidden at an actual N-minimum with N>T, including a genuine subgraph of a larger 2-connected graph. It is also forbidden at an unrestricted minimum of order >2T−1 by the one-defect doubling comparison. Constants are not evaluated.

### Proof by a path-rooted marked limit

Negate the finite alternative with C,T tending to infinity. There are growing module chains with k+z=o(m) and no bounded one-defect witness. Root uniformly on the designated oriented path. Its length is between m−1 and Bm−1. Locally the degree and ball order are bounded in terms of B, since consecutive bounded modules are the only interactions in W. End modules and any fixed-radius neighborhood of damaged sites have o(m) path-root incidence. Pass to a rooted decorated local limit. The designated line is bi-infinite and its uniform root law is stationary, by shifting the root one position along the finite chains. The component has at most two ends: all vertices are at bounded distance of the line and each edge changes the module coordinate by at most one. Removing any finite set leaves all sufficiently distant left sections connected to the negative line tail and all sufficiently distant right sections connected to the positive tail. This uses the proximity-to-line hypothesis, not just a cardinality bound per module.

Mark W-sites with an actual edge to Y. For each fixed power D>=2, a maximal family of physical D-edge paths between different Y-labels, with disjoint interiors in W, has O(k) members. This follows from the [equal-price hub projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/f744bcbc1fe05dea129dc922c51a73206318cae5/Research/Erdos64/work/astra63/many_hub_fans.md#charging-witnesses-on-different-hubs) and Liu–Montgomery's hereditary linear edge bound. In particular all sites incident with multiple hub labels are covered by the length-two family. For each fixed D>=4, any physical path of length D−2 between two distinct marks that misses the interior hitting set would either close a dyadic at a common hub or enlarge the maximal family. Thus all fixed-radius neighborhoods of all such exceptional sites for a fixed D have o(m) path-root incidence. Bounded local module width is enough for this charge, even if every real hub has unbounded degree. It follows in the limiting component that every physical site has degree at least three counting at most one mark, and joining marks to a fresh common apex creates no dyadic. Physical routes were counted before folding; no cycles were assumed to lift from the common apex.

Every finite one-defect comparison required by the decorated line-root theorem holds in this limiting component because the comparison size is fixed and the excluded orders T diverge. The law is exactly its at-most-two-ended line-root setting. The theorem rules out any mark anywhere in the component. But a positive fraction of the finite modules contained a mark, each at distance at most B from the path, and distinct modules each contain a path-site. Hence the limiting root sees a mark with probability at least theta/B. This proves the contradiction and the finite alternative.

### Consequence for the actual bridge/block decomposition

Combine the preceding lemma with [Pass 277's rare-label branching budget](Pass-277.md). Fix a number k of high labels, a maximum degree Delta after deleting them, a bound A on the orders of all blocks of that remaining graph (bridges count as blocks), and a bound L on consecutive mark-free one-child nodes of its rooted block tree. At the minimum N, root the defect component at a block containing the defect. Other components can be rooted arbitrarily.

There is then a finite bound on N in terms of k,Delta,A,L. This is a restricted **upper-order ceiling**, not an enumeration through any number. The proof is rank induction. Each block has at most A*Delta children, because each possible shared articulation has degree at most Delta. The rank is at most 2k+1 by Pass 277. At fixed rank r, follow the unique equal-rank child until none remains. All side subtrees have lower rank and have bounded physical order by induction. Assign each articulation to its highest block. The spine modules consisting of a spine block plus all its side subtrees have bounded order B_r. All physical incidences of the rooted subtree are retained except at the incoming articulation (at the first module), at Y, and the possible original defect. Select a simple path through each spine block between its two successive articulations, with a trivial path at an end if necessary. In the rooted block tree these consecutive articulations are distinct for an internal node. The assigned module is connected after the incoming articulation is removed because a nonbridge block is 2-connected and a bridge leaves a singleton. Thus every module site is within bounded distance of the designated path, all physical supports fit the serial-chain hypotheses, and root losses are confined to a bounded interface. 

Every nonroot side subtree contains a hub mark by the rare-label property (the possible original defect is at the root of its own component). Consequently a mark-free module along the equal-rank spine has no side subtree and its block is mark-free. Apart from endpoints, every mark-free run is therefore a run of mark-free one-child nodes. Bounded L supplies positive mark density along any sufficiently long spine. The marked-spine theorem bounds its length in terms of B_r,L,k provided N exceeds its bounded comparison threshold; otherwise N is already bounded. This proves the inductive bound on all subtrees.

Finally, if the total order of each remaining connected component is bounded by P, each component avoiding the defect supplies a power-length path between distinct Y-labels (provided N>P+1). A component has at least two different Y-neighbors because the original graph is 2-connected, unless it is the whole residual and only one exterior site exists. In the latter case the component still has at least two incidences to that one label, and the same fold comparison below N excludes it unless the comparison already has order N. A site with two hub-neighbors supplies length two. Otherwise fold all hub contacts to a fresh apex, retaining the entire component; the folded apex has degree at least two and there is at most one bivalent. The forced dyadic opens between distinct actual labels (equal labels would give a physical dyadic). The equal-price projection bounds the number of such components at each power by O(k); only O(log(P+1)) powers occur, and the possible defect component costs at most one further component. If the comparison order equals N then N<=P+1 directly. Hence the total original order is bounded in terms of the fixed parameters.

The additional L hypothesis is real. A long unmarked serial chain is not ruled out by the marked-line argument. The theorem isolates it, and unbounded block sizes or an unbounded number of high labels, as the remaining ways to bypass this particular ceiling. It does not close the actual unrestricted problem.

## 4. A limit of the elementary arm argument

One cannot simply replace the equal prices in Section 1 by arbitrary bounded adjacent-price menus, without the physical comparison hypotheses. Here is an abstract periodic control on a unit spine, period 16, with two consecutive possible arm costs a_i,a_i+1 at each site:

    a = 29,30,22,28,25,25,26,17,21,22,19,20,17,17,18,25.

Modulo 16, all possible i+arm prices lie in T={0,1,8,9,13,14,15}, while all possible i−arm prices lie in S={2,3,5,6,7,10,11,12}. These sets are disjoint. All arms cost at least 17, so a dyadic closure target below 64 is either too small or divisible by 16. Every larger dyadic is divisible by 16, whereas equality to j−i+arm_i+arm_j would require an intersection of T and S. No such closure is possible. These are numerical menus, **not** a constructed minimum-degree-three graph. In particular the full one-defect comparisons and marked-line hypotheses are not automatically met. This explains why a bare bounded-menu arithmetic proof cannot replace the mixed-module theorem.

## Verification and collaborator scope

Hosted independent [control](Pass278Control.js) checked all literal binary strings at the claimed boundary for Q=6,8,10, all possible required odd-period words at Q=6 through 20, and the sharp alternating-period construction through Q=1024. The exact periodic mixed-menu obstruction was also checked; [receipt](Pass278Control.log). All new proofs above are written; no new Lean kernel replay is claimed (the Dot environment was offline and the controls are native hosted JS).

Principal [f744bcb](https://github.com/EvanDashRust/Conjecture-Killers/commit/f744bcbc1fe05dea129dc922c51a73206318cae5) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) at start. No collaborator scripts executed. User's priority remains the universal upper order ceiling. The homogeneous forest and bounded marked-spine subfamilies now have finite upper bounds, but the general actual graph need not belong to either.

Late principal update [9fb6e05](https://github.com/EvanDashRust/Conjecture-Killers/commit/9fb6e050d1f47d64442d5901f8771746c98841a6): [uniform_core_gap.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/9fb6e050d1f47d64442d5901f8771746c98841a6/Research/Erdos64/work/astra63/uniform_core_gap.md) reports a uniform small qualifying-core supply under fixed positive deficit density, and a linear edge-disjoint packing, conditional on previous stable routing and absence of a one-defect witness through 2811. This is directly relevant to the remaining small-core/large-host gap, but does not bound the whole host. The complete proof dependency audit is a next target; no independent replay is claimed.
