# The remaining obstruction is an individual large rigid skeleton

**Written result under the stated proof inputs.** In a 2-connected full pole of order less than the one-defect minimum N, a fixed bound B on the order of each rigid skeleton gives a computable bound \(J_B\) on the **entire physical order**. There is no maximum-degree, branching-rank, depth, slot length or host-to-pole order hypothesis. The rigid skeleton order counts actual skeleton sites only, omitting the interiors replaced by its slots. The marker is virtual. A parallel node counts as order two.

Consequently, for any given B a large actual minimum N forces a single rigid skeleton with more than B sites. This remains true with arbitrarily many high-degree sites. In the genuine-defect case one can require that every body in every slot at the chosen skeleton has order at most \(J_B\), with arbitrary numbers in series. The analogue at the unrestricted minimum is made precise below.

The inputs are the [physical decomposition](general_pole_geometry.md), [surplus and height proof](general_pole_price.md), their cited earlier results and the [unequal-size sum lemma](atom_clock.md#many-terms-of-unequal-sizes). In particular the [multiplicative margin](ordinary_margin.md) is used with its [conditional audit](ordinary_review.md) and prior computer-assisted comparisons. The search proving computability is **not evaluated**. This result does not impose a uniform bound on the remaining rigid skeleton itself.

## From short hierarchy paths to a whole interval

Fix \(B\ge4\). For a body let \(X=1+L\) be its charged set of terminal lengths and \(M=\max X\). Use the maximizing tree in the physical proof. Each node v satisfies
\[
       m_v=1+\ell_v-z_v+\sum_{\rm chosen}m_i,\qquad
                          m_v-1\ge\sum_{\rm chosen}(m_i-1).
\]
Here \(\ell_v\le B\) counts the slots on its chosen route and \(z_v\) their total number of identifications. All charges have the uniform margin \(m_i-2\min X_i\ge\gamma m_i\). The first price bound in the surplus proof gives \(f_i=|X_i|-1\ge m_i/[2(B+1)]\), so the unequal-size sum lemma applies unchanged, using the same difference hypotheses.

For \(M\to\infty\) and fixed \(\epsilon>0\), retain the nodes with \(m_i>\epsilon M\). Their number is \(o(M)\). Indeed the retained leaves have disjoint subtrees and number at most \(2/\epsilon\) eventually by the weight \(m-1\). Cover the retained tree by paths from the root to those leaves and use the [height bound](general_pole_price.md#eliminating-long-chains-even-with-parity-changes). The first unretained pieces, called the fringe, therefore give
\[
  M=q+\sum_{\rm fringe}m_i,\qquad
  q=\sum_{\rm retained}(1+\ell_v-z_v)\le o(M),\qquad
                            m_i\le\epsilon M .
\]
The sign on q matters. It can be negative. All sums \(q+\sum_{\rm fringe}X_i\) are actual charged prices at the root by independent substitution in the chosen routes. Inside each retained atom we have fixed a single route, and in a series the costs of all joins stay fixed. We never combine two alternatives at a parallel node.

Let C be an integer at least the constant in the unequal-size sum lemma. We obtain a full integer interval of charged prices ending at or above \(M-C\lceil\epsilon M\rceil\). Its upper endpoint minus twice its lower endpoint is at least
\[
           \gamma\sum_{\rm fringe}m_i-q-3C\lceil\epsilon M\rceil .
\]
Since \(q\le o(M)\), choosing \(\epsilon<\gamma/(12C)\) gives an excess at least \(\gamma M/2\) eventually. This is an actual interval even when the fringe has many identifications.

If orders were unbounded, the elementary arity and depth observation in the physical proof would make M unbounded as well. Fix the top skeleton along a subsequence. Pass further so each slot maximum either stays bounded or diverges, with at least one diverging slot. A diverging slot has a full integer interval of physical prices with diverging excess. In (1) of the physical proof use the preceding interval at each sufficiently large child. For the bounded remaining terms use the [bounded sum calculation](unbounded_strings.md#the-cost-of-a-long-part-of-a-string), giving excess at least their number minus a constant by the additive margin. When there are only boundedly many such terms, fixed prices cost a bounded amount. The slot translation \(1-z\) costs at most one in excess.

Use a simple circuit through a diverging slot in the opened skeleton. This exists since removing the marker preserves bridgelessness, also for the two parallel alternatives. Combine intervals on diverging slots with fixed prices elsewhere. Their sum is a full interval of physical cycle lengths with upper endpoint at least twice the lower, a contradiction. This proves the order bound.

## A terminating finite search

Use successive exact heights of the rooted decomposition, with a leaf at height zero. At each level enumerate all bodies with this height and skeleton sizes at most B. Require simplicity, the true port degrees and other degree lower bounds, 2-connectivity, dyadic avoidance, and **no one-defect witness anywhere through the entire order of the candidate**. This last condition is decidable for each candidate by finite enumeration. It implies order strictly below N and is inherited by the smaller children. One can test the decomposition directly by the maximal-interior rules of [the physical construction](rigid_connector_budget.md#direct-construction-in-the-rigid-case).

At height zero use order at most B. If J is at least four and bounds the previously accepted orders, consider one physical circuit of the current skeleton. Suppose it uses k children across its slots. For \(k\ge J+1\), every integer between the two extreme sums less endpoint losses \(J(J+1)\) at each end is realized. In uncharged lengths each child has maximum at least twice minimum plus two. The fixed joining cost of this circuit is at most \(k+B\), including bare edges. Hence for \(k\ge B+3J(J+1)+1\) the resulting excess would be positive, forcing a dyadic. Identifications only help. Every slot is on a circuit, so we may use
\[
                   V(B,J)=B+B^2 J\,[B+3J(J+1)+1]
\]
as the new order cutoff. This also covers a dipole. The tests used to set this cutoff concern just the earlier children or physical circuits in the candidate, so no missing test on an unknown order is being assumed.

The first empty height stops the search. Any taller body would have a descendant of this height. The order bound just proved implies termination since m decreases strictly on descent. Use the largest returned order, or four if larger, as \(J_B\). All constants here are relative to the listed written proof inputs. In particular no numerical value for \(\gamma\) is needed.

There is a useful fixed-test form. If \(N>V(B,J_B)\), any dyadic-free physical expansion in the stated pole model, with every skeleton bounded by B, has order at most \(J_B\). Require actual 2-connected full bodies at the nodes, private slot substitutions with the prescribed join rules and the given skeleton structure. Indeed a lowest violation would have child orders at most \(J_B\). The circuit calculation gives order at most \(V(B,J_B)<N\), since the child tests are licensed. This contradicts the returned cutoff. Equivalently one can enumerate all eligible physical decompositions rather than choose a particular decomposition at each height. The order proof uses only the stated structure of the decomposition.

## The one-defect minimum

For N take the usual order and edge tie-breaks, with a bivalent preferred next. In the [branch without a defect](serial_reassembly.md#the-branch-without-a-bivalent-vertex) the graph is itself simple 3-connected cubic. Its order is bounded by the [effective embedded coefficient](effective_embedded_loss.md#verification-of-the-returned-bound) with no damage.

In the other branch, open \(H-q\) at the unique bivalent q. Its chain of nonbridge blocks consists of bodies of order below N, with a unit edge or identification at each interface. Apply the full recursive skeleton construction in every block. If every rigid skeleton has order at most B, the whole graph satisfies
\[
             N\le 1+J_B[\,3J_B(J_B+1)+4\,].                    \tag{1}
\]
Indeed each block has order at most \(J_B\). A series of k such blocks together with q uses at most \(k+1\) fixed joining edges around the ring. The interval calculation just used gives excess at least \(k-1-3J_B(J_B+1)\) for \(k\ge J_B+1\). It cannot reach zero. The loose bound (1) follows by counting vertices.

If (1) fails, take a lowest rigid skeleton of order greater than B. Every one of its children has order at most \(J_B\). This is a single **simple 3-connected skeleton**, with the opening marker omitted for physical tests. Each remaining slot has an actual price set \(1-z_e+\sum X_i\), with possible identifications and arbitrary series lengths. Every simple circuit off the marker avoids dyadics with every combination of those prices. The terminal edge was not added to H. There is no longer an additional alternative of an unrestricted number of high-degree sites inside an assembly of bounded-order skeletons.

## The unrestricted minimum

For the least order m with minimum degree at least three use \(N\le m\le2N-1\) by [the wedge construction](terminal_comparison.md#exact-reduction). This already converts the preceding argument to a size implication at m. It forces the large skeleton **in a graph at N**. Here is a version within the unrestricted minimum itself.

At a cutvertex use [the two-side equality](unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex). There are two 2-connected sides of order N each with that site as its unique bivalent. The preceding genuine-defect proof uses the order comparison alone. For a large m it gives the stated large rigid skeleton inside a side.

For a 2-connected unrestricted minimum G, take \(m>16\) and the [fixed padding](unrestricted_anchor.md#padding-to-hit-all-large-sides-at-small-vertex-boundary) Z of at most 1171 sites, including at least three. It meets every connected set of order at least \(m/8\) with at most two distinct outside neighbors. Take the maximal nonempty U off Z with at most two neighbors. They are disjoint and nonadjacent, each with two exterior labels x,y, as in [the earlier reduction](effective_strings.md#5-arbitrary-high-degrees-with-a-charged-incidence-term). Each component sees both. Three components would restore degree at least three at both labels in a smaller physical subgraph. Thus \(|U|<m/4\). Neither label has more than two incidences to U, since otherwise the graph on U and both labels with just these contacts, pruning a possible leaf label, has the one-defect degree condition and order at most \(|U|+2<N\).

On each component with its two contacts trim an exterior label when it has just one incidence, moving that port inward. The two ports are distinct by 2-connectivity and the minimum degree. Their degrees are **exactly** two in the resulting side. Otherwise that side is a one-defect comparison of order below N. Thus each component gives a series of full bodies with a unit bridge or a shared port at each join. This proof uses no assumption that the sites off Z are cubic. If any body has a rigid skeleton of order above B, choose a lowest one as before. Otherwise all these blocks have order at most \(J_B\).

In the last case there is a large simple 3-connected skeleton with a bounded number of possibly artificial edges. Write A for all vertices outside the maximal sets, including Z. Keep every ordinary edge on A and one separate logical edge for each component just considered. Each logical edge lies on a circuit. Ordinary edges inherit this by projecting a physical cycle. For a component between x and y there is an x,y path outside it by taking paths to the two labels from a third anchor, avoiding the opposite label in each case. Such paths cannot enter the component before hitting their targets.

Let v count the sites of A and write p for the number of blocks on an edge. On each logical circuit of length l with total block count k, the joining cost is at most \(k+l\). The same interval proof gives \(k\le Wl\) where \(W=3J_B(J_B+1)+3\). Uniform even edge sets yield \(\sum p\le W e\) for e logical edges. This is also valid for a parallel pair, since there are no parallel physical unit edges. At least half the links have \(p\le2W\) and each of these offers a power price at most \(D=2WJ_B+1\). For a bare edge use one, for a common inward neighbor use two, and otherwise identify the two exterior labels on that single component with its incident edges. The merger is simple of degree at least two, all other degrees are at least three, and the comparison order is below N by the padding. A forced dyadic opens at the merger to **distinct** old labels since a same-label lift gives an old dyadic. The length bound follows by counting interior sites.

At any one chosen power the logical graph on A is simple and dyadic-free by the exact fixed-multiplier lift. If \(v<m\), it is 2-degenerate by unrestricted minimality. Therefore \(e\le4Dv\) in this case, and
\[
                            m\le(1+4DJ_B W)v
\]
in either case, including \(v=m\) directly. Simplify parallel edges and complete Z to a clique. Any nonempty subset of \(A-Z\) had at least three distinct exterior neighbors, since otherwise adjoining the interiors of all incident links would contradict maximality. This proves 3-connectivity for \(v\ge4\), by considering any component missing the surviving clique after at most two deletions. For \(m>(1+4DJ_BW)B\) the resulting skeleton has order greater than B. At most \(\binom{1171}{2}\) edges are artificial, all inside Z. For each real edge one can retain any one of its physical alternatives. All simple cycle choices avoiding the artificial edges are dyadic-free.

The last construction is a skeleton statement with explicit omissions. No cycle is lifted through an artificial clique edge. It is distinct from the single marker omitted in the recursive result at N.

## Verification scope

The [nested control](check_general_pole.py) uses [the original graph routines](check_rigid_connector.py). Run `python -B check_general_pole.py` in this directory with Python 3.10 or later and assertions active. The [receipt](check_general_pole.txt) compares terminal and cycle sets directly on 1,280 synthetic expansions, with single and double identifications and odd-only advance cases. The graphs include dyadics. The control tests the identities, separately from the avoidance assumptions or the termination of the order search.

## What could complete this route

For the reduction at N it remains to control the order of a simple rigid skeleton with expanded slots. A bound depending on \(J_B\) for one such skeleton alone can grow faster than B and does not bound B. What would suffice is, for instance, a computable B forcing a valid smaller comparison whenever the first skeleton exceeding B occurs, together with a verified exclusion through the resulting finite cutoffs. A uniform descent at every remaining finite order would suffice on its own. No such comparison or exhaustion is obtained here. In particular the effective reduction cannot eliminate a single small finite minimum by taking a limit.
