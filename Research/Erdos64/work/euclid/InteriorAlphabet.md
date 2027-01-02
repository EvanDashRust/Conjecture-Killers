# A finite alphabet of interior weights

2 January 2027 UTC. We work with a simple 3-connected graph R, a specified marker edge \(e=xy\) and positive real weights on the other edges. Put A for the set of weights of all simple x,y paths in \(R-e\), \(k=|A|\), \(\Delta=A-A\). Our goal is to bound the number of **scales** without depending on the sizes or precision of the weights.

The starting point is [Astra's interior-link lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/interior_weights.md). Here the equal-price hypothesis is removed and a bounded number of path differences recovers each interior weight. We maximize a complementary component with the marker **retained**. The bridge case then gives a four-arc calculation.

## 1. A marked 3-cut-free region

First suppose no three-edge cut containing e has at least two vertices on either side. For every edge f disjoint from e we show one of
\[
               2w(f)=u-v,\qquad
               4w(f)=2u-v_1-v_2-v_3-v_4,\qquad
                      u,v,v_i\in\Delta.                        \tag{1}
\]
In particular there are at most \(k^4+k^{10}\) possible weights, with no integrality requirement. Signs of individual differences may be exchanged since \(\Delta=-\Delta\).

### A peripheral cycle

Take an induced cycle C through f avoiding y with the complement of its vertex set connected in R. For the classical peripheral-cycle fact see [Bowler, Christian and Richter, p. 1](https://www.math.uni-hamburg.de/spag/dm/papers/PeriphCycles.pdf#page=1). Here is the particular existence argument. There is a cycle through f in \(R-y\) by 2-connectivity. Maximize the order of the component W containing y off that cycle, and among maximizers take shortest length. It has no chord, since one of the two shorter cycles from a chord uses f and leaves at least W. Write a,b for the ends of f and \(D=R-W\). Every site of D with a neighbor in W is on **every** a,b path in \(D-f\), by maximizing W. If a component off C other than W existed, it would have at least three distinct neighbors on C. In the a,b path \(C-f\), take its first and last attachments. The open interval between them would contain no site adjacent to W, since a detour through the component avoids the interval.

For completeness, the block-tree argument rules out a detour of this kind even in the presence of other crossing components. The graph \(D-f\) is connected. Any branch off its a,b chain of blocks has no interior site with a neighbor in W; its sole attachment would separate it in R. So only the chain remains. A nonbridge block has no site other than its two chain ports with a neighbor in W, because such a site can be avoided by a route through the block. Removing the two ports would disconnect its interior from W, again impossible. Hence the chain consists of bridges and is just \(C-f\). Thus \(D=C\), W is connected, and every C site has a neighbor in W.

Write \(w(C)=T\). Whenever two C sites i,j admit disjoint tails to x,y, in either assignment, avoiding e and otherwise disjoint from C, comparison of the two arcs gives
\[
                         2w(C[i,j])-T\in\Delta                 \tag{2}
\]
on either directed interval of the cyclic order. Only one tail pair at a time is needed.

### When x is on C

Use x with its trivial tail. Every other site can reach y off C, without e. Take arcs in the same order from x to the two ends of f. Subtracting (2) gives the first formula in (1).

### When x is off C and e is not a bridge of W

Take the 2-connected block of W containing e. Project every C-to-W edge onto its W endpoint if in this block and otherwise onto its branch's one attachment to the block. Every C site has a nonempty list. At least three different projections occur or deletion of at most two vertices separates C from a surviving block site. Two different C sites with options of different projections admit the two tails in (2). Indeed a two-fan from a subdivision of e to those projections in the block can be trimmed of the two half-edges. Extend it in the different attached branches, using the actual C incidences.

Some third C site can be paired separately with each end of f. If both ends have multiple projections any third site works. If both have singleton lists, use a projection outside those two. If only one has a singleton list \(\{z\}\), some third site must have an option other than z. Otherwise deleting z and the nonsingleton end separates the remaining C sites from the block minus z. From this common origin take arcs to the two ends of f and subtract (2). This gives the first formula in (1).

### The bridge calculation

Suppose now e is a bridge of W. Both sides of W minus e touch at least two different C sites by 3-connectivity, including the case of a singleton side. Give each C site the set of sides it sees, either or both. Any two sites that can choose opposite sides admit the tails of (2).

If the two ends of f admit a common third site as above, use the first formula. Otherwise the ends are singletons of different colors and there is no mixed site on C. Indeed two same singletons can use any site of the opposite color. A mixed end can use a third site seeing the other color than a specified singleton end (each color has at least two sites), and two mixed ends can use any other site. Any third mixed site works even for different singletons.

There must be four sites of alternating colors in cyclic order. If not, the two color classes are two intervals on C. One side of W with its whole color interval on C would then be separated by e and just the two color transitions, a prohibited proper cut since C is induced. For the four alternating sites, write \(z_1,\dots,z_4\) for the successive arc weights. Each \(v_i=2z_i-T\) satisfies (2); summing gives \(-2T\). Also \(u=2w(f)-T\) satisfies (2). Therefore
\[
                              4w(f)=2u-\sum_i v_i .
\]
This completes the proof of (1).

## 2. Counting intervals between the exceptional cuts

Use now arbitrary R. Orient proper three-edge cuts through e toward x. As in [Astra's clean-strands decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/clean_strands.md), these cuts are nested and no two share another edge. Briefly, incomparable shores have two nonempty differences with total boundary at most four after subtracting e twice. Two nested cuts sharing a second edge would leave the intervening sites with at most two exits. Each contradicts 3-edge-connectivity. Both shores of a proper three-edge cut are connected and have three distinct attachment sites, by 3-connectivity. Contracting a shore gives a simple 3-connected graph. If the contracted site survives, compress paths avoiding any two deleted outside sites. If it is deleted, deletion also of one further site cannot split the surviving side: each resulting component would need at least two of the three crossing edges.

The cuts give a sequence of b bands, beginning at x and ending at y. Contract the parts strictly before and strictly after one band as appropriate. The local graph is simple 3-connected with the local marker between its two terminals and no further proper three-edge cut through it, since that would lift. This includes the end bands with only one side contracted, or the whole graph for \(b=1\). When two contractions are made the second is still proper because a nonempty band remains beside the first contracted vertex. The local nonterminal vertices induce a connected graph with at least two vertices by 3-connectivity. All edges whose two ends lie there are actual edges in the band.

Every simple x,y route traverses the bands once in sequence using one of two actual edges at each joining cut. Conversely choose any one state at each join. A simple path through the corresponding local nonterminal part and the indicated entry and exit is available by connectivity. At a real end x or y use its actual choice of incident edges, and inside a band allow coincidence of entrance and exit with the empty path. A local choice for a fixed state pair is independent of other bands. In particular, for a fixed band, assign to each incident edge from a contracted terminal the cost of the actual prefix or suffix needed to use it, including that edge, chosen once per incident edge. Every local terminal weight then belongs to A. Applying §1 in each band shows that **all** the interior band edges together have weights from the same two sets in (1).

We claim
\[
                                     b\le 3k.                  \tag{3}
\]
In each interior band pick fixed internal paths for the four state pairs. If some entry has more than one possible cost, that pair gives a variation in the band while its neighboring states are fixed accordingly. If all four are fixed, the two-by-two matrix of internal costs cannot be additive, meaning a row cost plus a column cost. Otherwise give the two left incident edges and the two right incident edges constants cancelling their row and column costs, adding the same sufficiently large offsets to ensure positivity. This produces a local test in which all simple paths avoiding the marker have the same weight. By (1) every edge between nonterminals would have weight zero, impossible since at least two such sites are connected. Thus flipping the two states can produce a change **including the effects on the neighboring bands**: those effects and the prices of the joining edges amount only to row and column terms, so the mixed difference remains nonzero.

Choose interior bands in one class modulo three and work on their disjoint triples of bands, fixing the outer states of each triple. Choose one of two realizations at a time as just described, keeping any end contributions fixed when possible. These are independent choices since the only shared data between consecutive triples are the fixed joining edges. Each contributes at least one to the excess cardinality by addition of integer or real sets. Thus the largest class has at most \(k-1\) members, giving \(b-2\le3(k-1)\). If \(b\le2\) the claim holds without using any interior band.

Apart from edges incident to x or y, every edge of R is either interior in this sense or one of at most \(2(b-1)\) inter-band edges. Hence
\[
         \#\{w(f): f\text{ disjoint from e}\}\le k^4+k^{10}+6k . \tag{4}
\]

## 3. No scale loss

Let L be the greatest unweighted length of a simple path in R. Use [WeightedSkeleton §§2–5](WeightedSkeleton.md) for any fixed x,y path in \(R-e\). All its supports having a tip x or y together touch at most \(2+200K^4\cdot20K^3\) different anchors, by RigidFans §1 and the arbitrary-path contact estimate there. Here \(K=k+2\). Every other link is disjoint from those terminal vertices, so it costs between some positive term of (4) and L times that term, by taking the largest edge weight on the link. Consequently at most
\[
                     (k^4+k^{10}+6k)(2+\log_2 L)
\]
dyadic scales suffice in the estimates for these supports, with no assumption on precision. Zero chords that cross an already paid support, including one at x or y, are paid by the same overlap calculation. When two zero chords cross, use one of the stabbed chords, paying those incident to x or y directly. All bounds only concern distinct anchors.

Thus, using the same constants with room to spare, every such x,y path has at most \(10^{58}K^{67}(2+\log_2 L)\) edges. Apply the path cover to a longest unweighted path of R and pass to an x,y path containing at least one fifth of its edges as in WeightedSkeleton §4. We get
\[
                   L\le 5\cdot10^{58} K^{67}(2+\log_2 L).
\]
Since \(2+\log_2 L\le4\sqrt L\) for \(L\ge1\), this gives the finite conclusion
\[
               \boxed{L\le 10^{120}(k+2)^{134}.}              \tag{5}
\]
The same assertion holds using actual private expansions and k the count of their true prices, by fixing one positive price per link before the proof. This bound is on the length of the **longest simple logical path**. It does not bound the number of vertices of an arbitrary 3-connected graph, as witnessed by the family \(K_{3,n}\). It is independent of all arm maxima and the unknown one-defect order.
