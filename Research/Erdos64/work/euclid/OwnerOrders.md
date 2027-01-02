# A two-thirds owner exponent on an actual maximizing route

2 January 2027 UTC. **Finite improvement of [Vivian Pass 1015 §§1–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/cdf56fc3ef9250f6b9641ed1ca445a94b5489fd3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-1015.md).** A rectangle is ordered on the route. Retaining that information gives the full intersection restriction on lists, stronger than merely excluding a complete three-by-three subgraph.

## 1. Statement and geometry

Use that pass's actual maximum terminal route on the marker-deleted rigid opening with its real private slots. Assume the physical graph is simple and has no cycles of lengths four or eight. Select any m **vertex-disjoint** bare unit links of the route. Orient them along it. At each left and right end select any one off-route incidence as in V1015, with its genuine owner a component off the route or a distinct chord. Write \(L_i,R_i\) for the two names, and K for the number of different names in these choices. Then, for an absolute C,
\[
                   \boxed{\quad m\le C K^{3/2},\qquad
                                 K\ge (m/C)^{2/3}.\quad}         \tag{1}
\]
This holds for **every** choice of owners, with no disjointness assumption on the sets of left and right names. It holds on every sublist too. In particular if \(o(m^{2/3})\) chord owners occur, then \(\Omega(m^{2/3})\) actual open components are required. For a maximizing route with M bare links one can retain at least M/2 by taking alternate links in their order.

Here are the finite inputs of V1015. An owner joining two endpoints supplies a proper ear of maximum at least one, and distinct owners used once each have disjoint open supports. A single unit cannot have both ends at the same owner, since a longer alternative improves the maximum and a second direct unit is impossible. No ordered pair occurs twice. Otherwise the two ears reconnect the route through the reversed intermediate section. A strict increase violates maximality, and equality closes a four-cycle with the two removed units.

For two rows u,v and two columns x,y with four distinct names, consider the four edges with pairs
\[
        a=(u,x),\quad b=(u,y),\quad c=(v,x),\quad d=(v,y).
\]
If all occur, their cyclic order on the route must be a rotation of \(a b d c\) or its reverse. Indeed deleting the four units and inserting the four private ears reconnects a single path in every other order, by the retained-sections matching of V1015 §2. Then either the price increases or the four ears have unit costs and close a genuine eight-cycle with the deleted units. The formal terminal closure is used only to test connectivity of the reconnection. [The check](check_owner_orders.py) recomputes the matchings without an order table.

## 2. No three common symbols in the same linear order

Make a list for each actual owner u by scanning all the pairs in route order and appending the right name whenever the left name is u. Include empty lists. These are K lists on K symbols with no repetitions by the ordered-pair exclusion.

Take any two different rows u,v. Every common right symbol differs from both u and v since loops are absent. Thus the four-name requirement is automatic on **each** rectangle being tested. Suppose x,y occur in this order in both rows. The positions of these two names in one row must strictly enclose the two positions in the other. Indeed the four allowed cyclic rotations and their reversals leave only the two linear orders \(a c d b\) and \(c a b d\) when a precedes b and c precedes d. Equivalently the row in which x occurs first has y occurring last.

If x,y,z occurred in the same order in both rows, the earlier row for x would be the later row for y and therefore the earlier row for z. Applying the same assertion to x,z directly makes it the later row for z, impossible. This proves the required list property without any random partition of the owner universe.

Apply [B. Janzer, O. Janzer, A. Methuku and G. Tardos, *Tight bounds for intersection-reverse sequences, edge-ordered graphs and applications*, Theorem 1.6, p. 3](https://arxiv.org/pdf/2411.07188#page=3). The theorem bounds the sum of sizes of just such K linear orders by \(C K^{3/2}\). The sum here is exactly m. This proves (1).

## 3. Selection and scope

For any prescribed collection Z of k names, at most \(C k^{3/2}\) of the selected bare edges can have **an available owner in Z at each end**. Otherwise choose those two owners just on these edges and apply (1). This is a bound on the edges simultaneously coverable at both ends. It does not require the other incidences at an endpoint to vanish. For every fixed original assignment, the sum of its list lengths on rows and columns both restricted to Z obeys the same bound.

No larger exponent on K in the lower bound follows from the pair and ordered-rectangle constraints alone. For a prime p, use \(p^2\) point names and \(p^2\) names of lines \(y=ax+b\) over the field of p elements, in disjoint roles. List all \(p^3\) incidences in any order. Two different lines have at most one common point, so there is no rectangle at all. This gives the \(3/2\) exponent for the purely combinatorial upper bound, with no claim that the incidence list can occur on a maximizing physical route.

In the bare-link alternative of [Mabel spread_obstruction §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/248d0f6122bfcedc7fc0d7dfe1a43649d13a2be3/Research/Erdos64/work/mabel_ii/expansion/spread_obstruction.md#5-bare-links-or-a-large-individual-term), at the indicated strict rigid occurrence and on its own inputs, linearly many bare links in terminal maximum p therefore force \(\Omega(p^{2/3})\) actual names. The route estimate itself needs no spread premise. The possibility of chord-rich supports and the physical realizability of large ordered owner systems remain distinct questions.

## 4. Two failing rectangles can force a successful reconnection

Under §1 suppose two owner rectangles A,B occur on **eight distinct owners**, using eight vertex-disjoint designated links. In their combined cyclic order on the terminal route the following pattern, including all its cyclic rotations, is impossible.
\[
                             A\,A\,B\,B\,A\,A\,B\,B.
\]

Each rectangle separately must have one of the eight cyclic or reversed orders of §1. Assign two tips to each selected edge, numbered \(2i,2i+1\) in its orientation at positions \(0\le i<8\). Pair equal owners, giving a perfect matching E because every owner is used exactly twice. The retained path segments give the matching connecting \(2i+1\) to \(2i+2\bmod16\), where the final pair uses the formal closure. Testing the \(8^2\) possible internal orders at each of the four rotations of this pattern, the two matchings always form a single cycle. Here is the exhaustive rule, also in [check_paired_rectangles.py](check_paired_rectangles.py). Generate the eight rotations and reflected rotations of \((u,x),(u,y),(v,y),(v,x)\) for each rectangle with separate names. Interleave in the specified positions. From tip zero pair through E then through the retained segments, until returning to a visited tip. Mark both tips of every E step. In each of the 256 cases all 16 tips are marked. The [receipt](check_paired_rectangles.txt) also checks the other 66 interleavings.

Thus the **combined** switch gives one terminal path using an ear in each of eight disjoint owners. A longer inserted ear increases the maximum. If all are unit links then either single rectangle gives an actual eight-cycle on its four old units and four inserted edges, regardless of the failed single reconnection. Both alternatives are impossible. The condition on eight distinct owners avoids requiring two simultaneous passages in the same component. Among the full 4480 order choices with individually failing rectangles, 1536 give this joint reconnection, and these four interleavings are precisely those which always do.

In particular take four disjoint consecutive intervals in route order. Consider any collection of rectangles having two occurrences in each of intervals one and three, and any collection having two in each of intervals two and four. If both collections are nonempty, the four owners of any rectangle on one side hit **every** rectangle on the other side. There is no claim that the single-rectangle bound is numerically improved on rectangle-free examples.

## 5. The six- and eight-edge tests together do not capture all switches

Take the 27 incidences of the affine example in §3 at prime three, ordered by lexicographic index \(9a+3b+x\) for the incidence of \(y=ax+b\) with the point of first coordinate x. Here is a permutation, indexed from zero, found by SAT.
~~~text
0 3 5 17 20 18 13 7 19 14 6 24 15 16 26 25 4 2 8 23 11 9 10 12 21 22 1
~~~
An eligible switch selects a nonempty subgraph in which every used owner has degree exactly two. The two occurrences give the contacts of its single ear. In the usual matching test **none** of the 18 six-edge and 54 eight-edge subgraphs reconnects, yet six ten-edge subgraphs do. One example uses the subsequence
~~~text
3 5 17 13 7 16 8 23 12 22
~~~
Thus if these names were actual component owners on a maximum route, this longer switch would already rule out the order. Each component ear has price at least two. We are testing the ordering predicate, without claiming an actual graph supplies these ears.

The incidence graph is connected cubic on 18 sites. Thus eligibility is exactly nonzero membership in its ordinary binary cycle space of dimension \(27-18+1=10\). [check_owner_cycles.py](check_owner_cycles.py) enumerates all 1,023 supports by summing a basis, verifies every degree and tests the endpoint matching both by direct connectivity and by alternating traversal. There are 62 successful reconnections in total. No abstract cycle-space sum is itself lifted as a simple path. The second connectivity check at the actual order is indispensable.

## 6. All actual endpoint choices, even at repeated positions

At position i write \(L_i^*,R_i^*\) for the sets of **all** eligible names at the left and right tip, respectively. Their intersection is empty by the one-edge test. The Cartesian products \(L_i^*\times R_i^*\) are pairwise disjoint by the two-edge test, since each alleged duplicate could be selected at both positions. K now counts the entire universe of available names. No repeated incidence to one physical owner inflates the counts.

For any subset Z of k names put \(l_i=|L_i^*\cap Z|,\ r_i=|R_i^*\cap Z|\). Then
\[
               \sum_i \min(l_i,r_i)\le C k^{3/2},\qquad
               \sum_i l_i r_i\le k(k-1).                        \tag{4}
\]
The same C as in (1) works for the first inequality. At each position choose a matching of size \(\min(l_i,r_i)\) in its Cartesian product. Insert all the matched ordered pairs consecutively in the route order, breaking ties arbitrarily. A rectangle in this enlarged list must involve **four different positions**. Indeed two entries of a single matching cannot be adjacent corners of the rectangle, since they have both coordinates different. If opposite corners at the same position occur, the other two pairs belong to its full Cartesian product and cannot be used anywhere else. They were not chosen at that position by the matching rule. This proves the assertion. The two-row proof in §2 now applies verbatim, since all four entries of each rectangle are simultaneously selectable in the physical test. No real edge has been replaced twice in a path. The second inequality follows directly by disjointness of the products. The same reasoning explains why simply inserting an entire Cartesian product would not work.

There is a further estimate for sets rather than chosen matchings. Give each of the K names a probability \(p_x\in[0,1]\) with \(T=\sum_x p_x\). Put \(a_i=\sum_{x\in L_i^*}p_x\) and \(b_i=\sum_{x\in R_i^*}p_x\). Then
\[
       \sum_i \min(1,a_i)\min(1,b_i)
                  \le \frac{C}{(1-e^{-1})^2} T\sqrt{1+T}.       \tag{5}
\]
Indeed sample each name independently with its probability. The two ends at i use disjoint lists, so both are hit with probability at least \((1-e^{-a_i})(1-e^{-b_i})\). Use §3 on the sample and let J be its size. Cauchy gives \(\mathbb E J^{3/2}\le\sqrt{\mathbb E J\ \mathbb E J^2}\le T\sqrt{1+T}\). No independence between the tests at different positions is used.

For example if m selected units each have at least d different choices on **each** end, take all name probabilities \(1/d\). Then
\[
                               K\gtrsim d\,m^{2/3}.              \tag{6}
\]
In a route with a linear number of bare links this applies to any chosen subfamily with that amount of freedom on both sides. It cannot be invoked by counting physical incidences that all enter the same open component.
