# Four through paths are enough for a short adjustable chain

30 December 2026 UTC. This gives a finite use of [short chorded cycles](short_chorded.md) and of the [four-path identity at an interior edge](two_differences.md). It adapts the two joining trees of [Ma, Lemma 2.4](https://arxiv.org/pdf/2612.42014#page=6). The switches below can be on different parts of the chain. Neither a unit change in one part nor identical cycle lengths are required.

## 1. Pair the differences

Suppose a private graph with two indicated ends has actual through lengths \(a,b,c,d\) in \([1,Q]\), satisfying
\[
                           a+b-c-d=2.                           \tag{1}
\]
The paths themselves can intersect. Only one will be used. At two distinct such graphs with the same signed value \(w=a-c=d-b+2\), the selections
\[
                   (c_{\rm first},d_{\rm second}),\qquad
                   (a_{\rm first},b_{\rm second})
\]
have totals differing by exactly two, with the second total larger. Among m graphs, group by w and pair within each group. At least \((m-2Q-1)/2\) pairs result since \(w\in[-Q,Q]\). On a real chain of private pieces this gives every even increment up to twice the pair count, starting at the smaller selection in each pair. Unpaired pieces may be fixed arbitrarily.

In particular take **any** two entrance sites, one in each open arc of a cycle delimited by a chord. The last two paths in [the four-option list](short_chorded.md#5-short-local-choices-for-erdős-gyárfás) and the first two give (1). The sites need not lie near a midpoint. Another supply is the two-difference test in a 3-connected graph opened by deleting an edge, where a disjoint tested edge is in no proper three-edge cut with that opening. The resulting four actual terminal paths give (1) even if other contacts are very far apart. In both cases one still needs the size bound on the chosen paths.

## 2. A single independently traversable circuit

Let the fixed outside cost be s. There are m independently selectable through menus in \([1,Q]\) on the circuit, at least \(4Q+2\) of which satisfy (1). Write D and P for the sum of minima and of maxima, respectively, both including s. Suppose at least one choice gives an even total. Put \(E=(2Q+1)Q\). Then **every even integer** in
\[
                              [D+E,P-E]                         \tag{2}
\]
is attained.

Reserve one mixed-parity menu first if there is any. Use §1 to take Q disjoint pairs on the remaining list of witnesses. On these pairs we have a step-two progression of width \(2Q\). If a mixed menu was reserved, add it now. Its two parity choices cover all integers between the old lower endpoint plus the menu maximum and the old upper endpoint plus the menu minimum. This interval has width at least Q, so adding the other menus gives the full interval between the resulting extremes by overlap. If no menu was mixed, every menu has a single parity and the progression extends from minimum to maximum on that lattice by the same overlap. The target parity is even by hypothesis. Only the paired terms and one reserved menu have been restricted, losing at most E at either end. This proves (2). Thus an actual dyadic-free circuit with these hypotheses satisfies \(P-2D<3E\), by testing the first dyadic at least \(D+E\).

## 3. A routing test that has no surplus requirement

Take a finite simple graph. For any integer \(Q\ge2\) and any **even** target \(P\ge 1000Q^2\), the following conditions suffice for a physical simple cycle of length P.

* There are \(3P\) pairwise vertex-disjoint supports. Each has two distinct ends and four actual through paths as in (1), with no repeated vertex on any one path. They stay in that support. Assign to each end a different outside root adjacent to that end. Each root is in its own protected vertex set, disjoint from all supports and all other protected sets.
* For any two roots on different supports, after any at most \(10P\) forbidden vertices outside their two protected sets, there is a simple path between those roots of length at most Q, avoiding the forbidden vertices, all supports and all other protected sets. The interiors of the two current protected sets can be used.

The bounds below allow unrestricted costs of the fixed parts of the chain up to the displayed length per join. The number of supports is a sufficient bound, independent of the order of the ambient graph.

Build three disjoint chains. Work with both end vertices of each support on the chain, linking the exit of one to the entrance of the next by the two attachment edges and a root path. For a new join forbid every vertex of preceding root paths. In particular all unused protected sets remain untouched. For each chain **start** with \(100Q\) supports and fix at least \(40Q\) pairs as in §1, taking the lower choices. The paired supports need not be consecutive. The initial length is at most \(100Q(2Q+2)\le300Q^2\).

Append fresh supports with arbitrary choices until the first length at least \(P/2-12Q\). Each increase is positive and at most \(2Q+2\le3Q\). The initial length is strictly below the stopping threshold. Each chain therefore has length in
\[
                         [P/2-12Q,\ P/2-9Q)
\]
and uses fewer than P supports. There are enough supports and all three constructions together have used fewer than \(3P/2\) edges in root paths. Their vertices cost at most twice that number, since each root path is nontrivial.

Join the three initial roots by a tree, using one root as source for two paths, both with the same forbidden set of previous chain joins. They may overlap. Take a subtree of their union minimal for the three roots. Add the three original attachment edges. The result is a tree of size at most \(2Q+3\) edges meeting the chains only at their three initial ends, each a leaf. Do the same for the three final roots, now avoiding the whole initial tree. The initial tree missed all final protected sets. The size estimates fit within the forbidden budget throughout, even when the first tree is added to it.

For each pair of chains, their paths in the two trees close them to a simple cycle, of length between \(P-24Q\) and P. The three lengths sum to an even integer because each chain and every used tree edge occur twice. Choose a cycle of even length. Its gap to P is even and at most \(24Q\). The switches in just one of its chains supply that gap by §1. This last adjustment cannot intersect the joins, since those avoided the **whole** supports, including unused paths.

In particular the first power of two at least \(1000Q^2\) gives a finite exclusion. No claim is made that the disjoint collection in [physical chord packing](physical_chord_packing.md) necessarily admits these joins.

## 4. A checkable sufficient expansion condition

Suppose the ambient graph has order n and every set of size at most \(n/2\) has at least \(\alpha\) times its size in external neighbors. Keep the supports and protected sets of §3. Suppose their union together with any \(10P\) more vertices has size at most H. For each root suppose there is a region, disjoint from all other regions, containing the root and its protected set. Inside this region, after deleting all supports, all other protected sets and any \(10P\) vertices outside its own protected set, the root must reach at least M sites in at most r steps. Assume \(M\ge2H/\alpha\) and
\[
                   2r+2\lceil \log n/\log(1+\alpha/2)\rceil
                              \le Q .
\]
Then the required pairwise joins exist. After the allowed deletions for two roots, each ball of size between M and \(n/2\) gains at least \(\alpha/2\) times its size at the next step. Both balls grow past half the graph and intersect. This uses actual paths with all the specified forbidden sets. As in [Ma's protected regions](https://arxiv.org/pdf/2612.42014#page=5), the growing regions for future connectors need not be protected in their entirety.

The [checks](check_signed_chord_chain.py) and [receipt](check_signed_chord_chain.txt) test the pair identities, the interval claim by full sumsets, and the three-chain stopping and parity calculation. They do not establish the missing supply of many appropriately attached supports in a minimum counterexample.
