# Uniqueness and counting at the unit threshold

Use [Vivian 336](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c4afaa088b53cdff7d71c4111f341f86b11d0aa/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-336.md) with threshold \(J=1\), on an opened logical graph R. Edges are bare units or heavy slots with chosen intervals \([l_e,u_e]\) of excess \(a_e=u_e-2l_e\ge1\). The proof needs only this **integer** excess for nonbare edges. Require the usual independent physical lifts of every simple circuit, with all sums at least three and no dyadic. The arithmetic and route counts below do not use a comparison minimum.

Let F be the heavy edges. Give a path or cycle the signed cost
\[
       w(Q)=\#\{\text{bare edges in }Q\}-\sum_{e\in Q\cap F}a_e .
\]
A bare edge contributes its singleton interval. Every simple cycle satisfies
\[
                              w(C)\ge3 .                         \tag{1}
\]
In fact the interval of all sums is \([L,U]\) with \(w(C)=2L-U\). For some power \(D\ge2\) we have \(D+1\le L\le U\le2D-1\). Thus \(w(C)=2(L-D)+(2D-U)\ge3\). At equality its full interval is \([D+1,2D-1]\). The three-unit margin also applies with no heavy edges.

Call a path admissible in this note if it has **no two consecutive bare edges**. An admissible nonbacktracking walk is simple. Its first repeated vertex would give a simple cycle, with at most one excess bare edge even when the closing turn has two bare edges. Immediate reversal is excluded. This argument uses simple R. A dipole is impossible since parallel heavy choices violate (1), and two parallel bare edges would violate physical simplicity.

## Finite bounds by bare-only sites

**There is at most one admissible simple path between any two vertices.** If there were two, take an excursion of one between successive hits of the other with a different connecting path. Both parts have signed cost at most one, contradicting (1). This also shows that every such path is induced. The graph formed by contracting all heavy trees, retaining the bare edges, is simple. An internal bare edge or two links between the same heavy trees would give a cycle of cost at most two.

Let S contain all vertices with no incident heavy edge and all vertices of degree below three in R. Put \(t=|S|\). Count terminals here even if an opened port carries a heavy edge. Then
\[
                 |F|\le {t\choose2},\qquad |V(R)|\le t^2.       \tag{2}
\]
In particular the number of bare-only sites of a rigid opened atom of order n is at least \(\sqrt n-2\), without degree assumptions.

Indeed start in either direction on a heavy edge e and grow all admissible continuations until first hitting S, including immediate termination at an end of e in S. At any intermediate site reached over a bare edge there is a heavy exit. At any intermediate site reached over a heavy edge there are at least two different exits besides the incoming edge. The nonrepetition proof guarantees that every such continuation is possible and finishes. Distinct continuations on one side cannot have the same last terminal by uniqueness. Moreover choices on the two sides are independent. Concatenation through e gives a nonbacktracking admissible walk and hence a simple path. The two sets of final terminals are disjoint.

Distribute one unit at e equally among the terminal pairs just obtained. For any terminal pair receiving any charge, all of its contributions come on one path by uniqueness. List the k heavy edges on that path in order. At the jth such edge the two sets have sizes at least j and \(k+1-j\). For example in moving back along the path over its first j heavy edges in reverse order, at least \(j-1\) of those arrivals are at internal sites. Each of them permits a different departure and then a continuation to S. These departures give distinct terminals in addition to the original one. Thus each pair receives at most
\[
                  \sum_{j=1}^k\frac1{j(k+1-j)}
                     =\frac{2}{k+1}\sum_{j=1}^k\frac1j\le1 .
\]
This proves the first bound. At most \(2|F|\) sites are incident to heavy edges, giving the second. The same proof holds on **every subgraph** with its own sites in S, including vertices of degree below three there.

## A logarithmic bound with degree excess

Write \(d_v,h_v\) for the bare and heavy incidence counts. Use the same S and put
\[
          W=\sum_{v\in S}(d_v+2h_v)+
                          \sum_{v\notin S}(d_v-2h_v)_+ .
\]
If there are heavy edges, \(W\ge2\) and
\[
                  2|F|\le\sum_{v\in S} h_v+ W\log_2(W-1).       \tag{3}
\]
For a cubic skeleton with one marker removed, using just the two ports and the bare-only sites in S, this gives
\[
                  2|F|\le 4+(3t+2)\log_2(3t+1).
\]
More generally a high-degree internal vertex with a heavy incidence contributes at most its excess above three to W. Sites having at least as many heavy as bare incidences contribute zero off S.

Here is the calculation. Give each oriented bare edge mass 1 and each oriented heavy edge mass 2. At every vertex use a symmetric matrix T of through masses on its incidences with zero diagonal. Transitions between two bare incidences have mass zero. Use the zero matrix on S. Outside S abbreviate \(d_v,h_v\) by d,h. Each mixed entry has mass
\[
                     c=\min\{1/h,2/d\}
\]
with \(c=0\) if \(d=0\). For \(h\ge2\) use \((2-dc)/(h-1)\) between each pair of heavy incidences. Every heavy row now sums to 2, including \(h=1\) where \(d\ge2\). Bare rows each sum to \(hc\le1\). The total gap to the prescribed masses at this vertex is \((d-2h)_+\). Thus the sum of all row deficits, including S, equals W.

Start paths with these deficit masses on the corresponding outgoing oriented edges. At an arrival of prescribed mass b, continue along an incidence with probability its row entry divided by b, stopping with the remaining probability. The directed state graph on the oriented edges is acyclic by nonrepetition. In topological order every oriented edge actually carries its prescribed mass. Indeed its initial deficit plus the arriving contributions equals the desired value by symmetry of T. Thus \(W>0\) when there are heavy edges. Starts and stops occur only at vertices with positive total deficit, of which there are at most W since the totals are integers. At least two are needed since the paths are simple with different ends.

Normalize the initial masses by W. Conditional on its starting vertex, a path is specified by its final vertex by uniqueness. Its entropy is at most \(\log_2(W-1)\). Explicitly, the mean of minus the binary logarithm of the path probability is at most the logarithm of the number of possible paths by concavity of log. This probability is the product of the initial conditional choice, all transitions, and the final stop. Dropping the nonnegative initial term and multiplying by W shows that the sum of the row entropies weighted by their actual arriving masses is at most \(W\log_2(W-1)\).

In every heavy row off S the greatest probability is at most \(3/4\). For \(h=1\) the d exits are uniform. For \(h\ge3\) every entry after division by two is at most \(1/2\). For \(h=2\) use \(d\ge1\), giving heavy-to-heavy probability \((2-dc)/2\le3/4\). Every such row has entropy at least \(1/2\) bit. If all probabilities are at most \(1/2\) this follows termwise. Otherwise grouping all but the largest together gives at least the binary entropy of \(3/4\), which exceeds \(1/2\). Each row therefore contributes at least one after weighting. This proves (3).

## Gap for competing edge sets

For the T-join criterion of [Vivian 337](https://github.com/EvanDashRust/Conjecture-Killers/blob/0783a08998c1d2454e681a72ed1ba48109a78d02/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-337.md), put \(c_e=a_e\) on F and one elsewhere. Write T for the odd-degree vertices of F. Then (1) is equivalent to
\[
                 c(Q)\ge c(F)+3
\]
for every other T-join Q. Indeed the difference equals the signed cost on the symmetric difference. A nonempty even set splits into at least one circuit. Conversely toggle any circuit to test its cost. To detect a violation it suffices to find the minimum cost with one prescribed heavy edge omitted for each such edge in turn. A competitor containing all heavy edges adds only a nonempty even set of bare edges, automatically costing at least three. This is an integer-strengthened necessary test. Direct geometric prices still need to be checked.

## A local exact price test

Every distinct closing path outside an admissible subpath must have signed cost at least two by (1). In particular suppose a two-edge bare path joins the ends of an internally disjoint admissible route of length at least one. The route has signed cost exactly one. It starts and ends bare, alternates strictly, and every heavy edge on it has excess one. Its actual summed interval has endpoints \(D-1,2D-3\) for one power D, by subtracting the closing two edges from the equality case. This includes a bare triangle at \(D=2\).

These results apply to each passing region, including the opened skeleton at a first singleton failure when every proper child already passes the unit-threshold test. They do not exclude a large graph made entirely of bare edges. That case needs its own physical exclusion or a passing regional certificate at the actual parameters.

## Checks

Run [the checker](check_bare_count.py) with Python assertions enabled. The [receipt](check_bare_count.txt) counts retained small tests after excluding cases without a heavy edge or failing (1). It compares the charge formula with actual paths and reconstructs the rational transition flow. These graphs test the signed hypothesis alone.
