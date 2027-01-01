# A strict gain in the coefficient for cubic triangles

1 January 2027 UTC. A finite necessary condition for a cubic counterexample. This uses [triangle contraction and the packing polynomial](../astra63/triangle_density_rank.md). The new step excludes a nearly spanning family with very small total distance to the upper endpoints of the prohibited powers. The argument uses substitutions of many **different** cycles on one receiver at a time. It does not use a minimum counterexample, a limiting law, a computer search, or the conditional price ceiling.

## 1. Result and abstraction

Let G be a nonempty finite simple cubic graph containing no simple cycle of length \(4,8,16,\ldots\). Write s for the number of vertices off triangles and t for the number of triangles. Then
\[
       \boxed{\quad s\ge(1/8+\delta)(s+t),\qquad
                       \delta=2^{-262154}.\quad}                     \tag{1}
\]
Thus \(s\ge n/(3/(1/8+\delta)-2)\) at \(n=|G|=s+3t\), a strict coefficient gain over \(n/22\). The margin is deliberately small. Keep the [earlier additive bound](../astra63/triangle_density_rank.md#1-cubic-consequence) as well. Nothing here gives a lower bound on the number of triangles.

It suffices to work on a connected component. The triangles are disjoint because there are no squares and the graph is cubic. Contract all triangles to obtain a connected simple cubic graph Q of order \(m=s+t\). Two parallel seams would give a square by the direct arcs in the triangles, including the case of two contacts at a single outside vertex. A contracted triangle is flexible and contributes all turn prices 2 and 3, including the outgoing seam edge. An original site, called rigid here, contributes 1. Distinct seams at a triangle reach different original vertices, so every simple Q cycle really supplies all sums of its chosen prices, independently. In fact we prove (1) for any such assignment of rigid and flexible sites to a connected simple cubic Q with each cycle interval avoiding the indicated dyadics.

Use weights \(l_v=u_v=1\) at a rigid site and \(l_v=2,u_v=3\) at a flexible one. Sum them over any vertex set to define L and U. For a cycle C of j vertices let \(s_C\) count its rigid sites, \(d_C\) be the largest power of two strictly below j, and put
\[
                 a_C=4d_C-U(C)=4d_C-3j+2s_C .
\]
This is positive since \(L(C)=2j-s_C\le4d_C\). For a family F let \(a(F)=\sum_{C\in F}a_C\), and write \(\ell(F)\) for its total order.

We use two consequences of [the rank calculation](../astra63/triangle_density_rank.md#3-proof). On any connected subgraph of Q of minimum degree two and order k, with cycle rank r and S rigid sites, \(4S\ge 3r-k+2+[k\text{ even}]+[r\text{ even}]\). On Q itself, some vertex-disjoint family F of cycles satisfies
\[
          m-\ell(F)+a(F)\le 4s-3(m/2+1)+m=4s-m/2-3 .             \tag{2}
\]
For clarity, the rank proof uses the binary polynomial with exponents \(\sum_C(|C|-d_C)\) on the edge-disjoint families. Its degree is attained by a nonempty F since the constant coefficient is one and it vanishes at one. Its order there is at least the minimum of \(r-\lambda(W)+\sum_{C\in W}d_C\), where \(\lambda(W)\) is the rank lost on deleting the edges of W, by the [deletion identity](../astra63/dyadic_slack_rank.md#2-the-deletion-identity). Using \(4d_C=3j-2s_C+a_C\) and \(\lambda(W)\le\min(\ell(W),r)\) gives both bounds as in the cited proof. Here edge-disjoint cycles are vertex-disjoint by the degree bound.

Assume \(s\le(1/8+\delta)m\). Set
\[
                    \alpha=2^{-262144},\qquad \nu=1/4096.
\]
Keep just the members with \(a_C\le\alpha j\), called parents. Their total order J satisfies
\[
                 m-J\le4\delta m/\alpha=m/256,\qquad
                   \sum_{\rm parents}a_C\le4\delta m .           \tag{3}
\]
In particular \(j\ge1/\alpha\). On any parent \(s_C\le (j+a_C)/2\), since \(4d_C\ge2j\). Its interval has width at least \(0.49j\).

Each parent vertex has precisely one edge off its parent cycle. Such an edge may be a chord. All contacts on the parents are distinct. Orient each parent cyclically. A site is strong if every forward list starting there of length from 1 through j contains at most three quarters rigid sites. The number of other sites on that parent is at most \(4s_C/3\). Indeed scan many repeated periods, jumping over a witnessing list whenever the current site is weak, advancing one otherwise. All weak sites are counted within the disjoint jumped lists. Their total length is at most four thirds the number of rigid sites up through one extra period. Divide by the number of periods and take its limit.

## 2. A spacing test on two disjoint sectors

Consider two disjoint linear sectors on the same or different parent cycles, with a matching of edges between them. Positions x on the first sector are ordinary integer indices, strong in its forward order. Write \(y(x)\) for their opposite tips. For an interval on either sector use brackets to include both ends, in whichever order they occur. Suppose
\[
        U([y(x),y(x')])\le 3|x-x'|+A,\qquad A\ge1,\quad x\ne x'.
                                                                   \tag{4}
\]
If the first sector has at most R sites then the number of these edges is at most
\[
                           (2^{15} A)^\nu R^{1-\nu}.             \tag{5}
\]

Take any sublist of span \(r\ge2^{14} A\), starting at \(x_0\). From \(x_0\) to each later x the two sectors and the two edges give a **single** cycle. Its upper price
\[
               B(x)=U([x_0,x])+U([y(x_0),y(x)])
\]
is at most \(6(x-x_0)+A+3\). Its width is at least \((x-x_0)/4\) by strength on the first sector. Start the list of B values with the formal sum of just the two initial vertex weights, at most six. The final B is at least r. Take the first crossing of the largest power of two at most r. At that position \(x-x_0\ge r/16\). The low price must exceed this power by avoidance. So this increase in B is greater than \(r/64\). But at consecutive positions its increase is at most \(6\Delta x+A\) by (4), even if the second tip reverses direction. Therefore there is a gap larger than \(r/500\).

Induct on the number of sites from first to last. Split at this gap. The two new lengths including endpoints sum to at most \((1-1/1024)(r+1)\). Concavity gives (5) since \(2^\nu(1-1/1024)^{1-\nu}<1\), for instance by taking logarithms. The start of the induction is the trivial bound when \(r<2^{14}A\).

## 3. How many different pairs of sectors can occur?

At a dyadic scale R handle edges between different parents whose **smaller** order is in \([R,2R)\), breaking ties consistently. Subdivide each parent of order at least R into disjoint consecutive sectors with at most \(\lfloor R/128\rfloor\) sites, using at most \(256j/R\) sectors. Let \(J_R\) be the total order of the parents allowed at this step. We may restrict the entire count to any sublist of parents.

There are at most
\[
                             2^{30}J_R/R                            \tag{6}
\]
occupied pairs of sectors for these edges, counting a pair just once. To prove it select one representative edge per pair. Color parents independently red or blue with equal probabilities. Require the smaller parent red and the other blue. On each red parent of order in \([R,2R)\) choose one sector uniformly and require its contact there. Each representative survives with probability at least \(2^{-11}\). In the projection use a vertex for each red active parent and one for each blue sector. This graph is simple bipartite and has at most \(257 J_R/R\) vertices.

It cannot have a simple cycle with \(k\ge512\) red vertices. Indeed lift that cycle using the short segment between the tips in each blue sector. Different sectors on one blue parent are disjoint. On a red parent use either the short sector segment or its complementary long arc. No red parent occurs twice. The contacts at each turn are distinct. All choices give one actual simple cycle. All-short low cost is at most \(kR/32\). Each red long choice has low cost at most \(4R\), full interval width at least \(R/4\), and uses more than \(R/2\) sites. These estimates follow from \(s_C\le(1+\alpha)j/2\) and the sector size. Turn on the red long choices one at a time, keeping all preceding ones. The low endpoints increase by at most \(4R\) each time. After the first 16 long choices the intervals overlap successively. They include every integer from some low at most \(kR/32+64R\) to a high of at least \(kR/2\), more than twice that low. This supplies a physical dyadic. Thus the projected circumference is below 1024. Every subgraph has a vertex of degree below 1024 by taking a longest path endpoint. Counting edges and then taking the expectation yields (6), since \(2^{11}\cdot1024\cdot257<2^{30}\).

## 4. Contacts at comparable and separated scales

Call a pair comparable here if both orders are below \(64R\). For two edges in an occupied sector pair, replace the open interval between their contacts in one parent C by the **closed** short interval in the other parent, using both edges. This makes one simple cycle. Its low price is at most \(L(C)+R/64<4d_C\) by the parent width. Consequently its upper price is less than \(4d_C\). Thus
\[
           U(\text{other closed interval})
                     < U(\text{open interval in C})+a_C .
\]
This is (4) with \(A=1+64\alpha R\), and applies in either direction. Since \(R\ge1/(2\alpha)\), the edges with a strong tip in an occupied pair number at most \(2(2^{22}\alpha)^\nu R\) by (5). Apply (6) just to parents of orders in \([R,64R)\). Each parent is charged on at most six dyadic scales. Thus the number of **endpoints** on comparable edges with at least one strong tip is at most
\[
                               2^{35}(2^{22}\alpha)^\nu m .        \tag{7}
\]

When the larger parent has order at least \(64R\), count pairs occupied just once using (6) on all parents of order at least R. Summed over R this costs at most \(2^{33}\alpha m\) endpoints, since \(\sum_R 1/R\le4\alpha\) in the range.

For the other sector pairs, call the smaller parent the donor and the larger the receiver. Keep donors and receivers on disjoint lists, retaining at least a quarter of these edges by independent two-coloring. Both endpoints of a sector pair have fixed parent colors, so every retained pair still offers two or more edges. In descending order of R accept such pairs greedily if the donor is unused and the receiver sector is disjoint from all previously accepted receiver sectors. Charge every rejected pair to a conflicting accepted one.

An acceptance at R pays for at most \(5R\) retained edges including its own. Those sharing its donor have at most \(2R\) contacts. Sectors overlapping its receiver sector on any no larger scale are in that sector enlarged by at most R sites on either side. Every charged receiver contact is a distinct actual vertex. This bound is on all the scales together.

For each acceptance use two edges of the sector pair and the donor's long arc, replacing just the receiver's open short interval. On a given receiver these replacements are simultaneous and independent. Each raises the upper endpoint by at least \(R/2\) and at most \(6R\). The width cannot go down since the donor long arc supplies at least \(R/4\) flexible sites and at most \(R/128\) are lost. If the total gain at a receiver C reaches \(a_C\), turn on replacements until the upper endpoint first reaches \(4d_C\). The overshoot is at most \(6j/64\), less than the retained width. The resulting cycle hits the power. Hence the sum of R over acceptances is below \(2\sum a_C\) when nonempty. Allowing the fourfold sampling and both endpoints, the separated-scale multiplicities cost at most \(80\sum a_C\) endpoints.

## 5. Chords of a parent near a power

We need the next test only on parents C with \(s_C<j/4\). Write
\[
      a=a_C,\qquad D=2d_C,\qquad
      b=L(C)-D=(j-a)/2,\qquad D=(3j-2s_C+a)/2 .
\]
For a chord orient its short side by choosing the smaller **open upper cost**, breaking ties arbitrarily. Let v and u be the low and high costs removed by replacing that open arc by the chord. Endpoint costs stay in the cycle. Thus \(u\le3v/2\), and \(u<D\) since the two open costs together are less than \(2D\).

Set aside a chord if \(u>(D-a)/2\). Then
\[
                 D-a<u<D \quad\text{or}\quad
                             (D-a)/2<u<D/2 .                     \tag{8}
\]
Indeed if \(u\le D-a\), the long cycle after shortening still has high cost at least D, so \(v<b\). The small chord cycle has low cost at most \(v+4<D/2\) because \(s_C<j/4\) and j is large. Its high must therefore be below \(D/2\).

At most \(2^{20}(2^{20}\alpha)^\nu j\) endpoints are on set-aside chords with at least one strong tip. Partition C into 256 consecutive sectors as evenly as possible. Both arc spans of a set-aside chord exceed \(j/8\) by (8) and the per-site upper bound three. Its sectors are therefore disjoint. Fix its two sectors, direction around C of the tested arc, and the range in (8). For a list with its strong tip on a fixed side, the opposite sector obeys (4) with \(A=a+10\). To see this, use cumulative U coordinates to the starts of the vertices. The open cost is the difference of the two coordinates, minus the first vertex weight, plus a fixed full period if needed. Two costs in the same range differ by at most a. Therefore the absolute opposite coordinate difference is at most the first absolute difference plus \(a+3\), and closing the opposite interval adds at most three. This works also when starting at the end of the tested arc. Use (5) with \(A\le11\alpha j\) and sum over ordered sectors, the two ranges, both choices of strong tip and both endpoints. The stated factor allows all these choices.

## 6. A disjoint family of chord shortcuts

In C let q count vertices that are not ends of the remaining chords. These remaining chords are a matching, with each of their chosen short arcs satisfying
\[
                         v<b,\qquad u\le (D-a)/2 .                \tag{9}
\]
We prove
\[
                              j/2\le q+2s_C.                     \tag{10}
\]
The inequality holds trivially in the other case \(s_C\ge j/4\) whatever q is.

No collection of vertex-disjoint closed short arcs can have total v at least b. Otherwise take an inclusion-minimal such collection. One arc is impossible by (9). Two have total u at most \(D-a\). For k at least three, the sum of the v's is at most \(k(b-1)/(k-1)\), by omitting one at a time. So their total u is at most \(9(b-1)/4\le D-a\) using \(s_C<j/4\). Replace all selected arcs by their chords. This is one simple cycle, since complete disjoint intervals are replaced keeping their distinct endpoints, and at least four endpoints remain. Its low is at most D and its high is at least D, impossible.

Regard the intervals as closed geometric arcs including their edges. If their union covers the circle, take a minimal subcover. It has at least four members since every closed arc costs less than \(j/2+4\) at the low weights and \(L(C)>7j/4\). At any common point of three arcs the two extreme extensions would cover the third, which contradicts minimality. The intervals in cyclic order therefore meet only their neighbors, and each successive pair shares at least two sites since no two endpoints coincide. In detail, no interval contains another. In the cyclic order of starts each arc must reach the next start to cover the gap, and cannot reach the one after that without a triple intersection. Thus summing the open site counts gives at least j. Averaging the rotated sets of \(\lfloor k/2\rfloor\) alternate arcs gives a disjoint family with at least \(2j/5\) open sites. Its low removal is at least \(4j/5-s_C>b\), impossible.

Otherwise cut at an uncovered edge and work on the line. Within each connected component of the union, of z sites, take a minimal subcover. Successive arcs again overlap on at least two sites, and nonsuccessive ones are disjoint. Thus the sum of the open site counts is at least \(z-2\). Taking the better alternating subfamily retains I open sites with \(2I\ge z-2\).

Suppose there are h of the q unmatched sites in this component. Its other sites are endpoints in pairs entirely in the component. If \(h\ge1\), parity gives \(2I\ge z-h\), including \(h=1\) since z is then odd. If \(h=0\), keep just its path and matching chords. This graph has z even, \(z\ge4\), minimum degree two and cycle rank \(z/2\). The local rank bound of §1 forces at least two rigid sites there. This remains valid if the path contains all j sites, omitting the uncovered edge. Thus there are at most \(s_C/2\) such components. Summing, with every site outside the union also counted in q, we can retain at least \((j-q-s_C)/2\) open sites. Their low cost is at least \(j-q-2s_C\). It must be less than \(b\le j/2\), which proves (10).

## 7. Sum

Include all parents. For a parent with \(s_C\ge j/4\) put q equal to zero. On every other one the unpaired sites in (10) are paid as follows.

* At most \(3(m-J)\) edges from parents can go to uncovered or discarded vertices, by cubic degree.
* The separated-scale terms in §4 cost at most \(2^{33}\alpha m+80\sum a_C\) endpoints.
* The comparable contacts of (7) and the set-aside chords of §5 having a strong end cost at most \((2^{35}+2^{20})(2^{22}\alpha)^\nu m\) endpoints.
* Every remaining unpaired site is weak. Count it once at its own site, for at most \(4s/3\) in total.

Since \((2^{22}\alpha)^\nu<2^{-63}\), by (3) the two middle items together are below \(m/100\). Thus
\[
                  J/2\le (10/3)s+3(m-J)+m/100.
\]
But \(m-J\le m/256\) and \(s\le(1/8+\delta)m\) make the left side greater than \(0.49m\) and the right side less than \(0.45m\). This proves (1).

Only the initial rank calculation uses a family of cycles without lifting its total. In each length test above the outer seams join the stated arcs into **one** cycle. The available integer intervals come from independent triangle turns on that particular circuit.
