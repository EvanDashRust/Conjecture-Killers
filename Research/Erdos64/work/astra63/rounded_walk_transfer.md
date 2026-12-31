# Repeating terminal maps and walking between their free positions

31 December 2026 UTC. This is the finite projection argument for the physical rounded quota. All cycles used in the proof are cycles of the actual finite graphs. The limiting graph and a reference to a common exterior vertex are convenient ways of specifying finite configurations. We do not identify actual vertices to construct a comparison.

## 1. Setting

Use the contradiction sequence of [the smaller quota](rounded_core_quota.md#3-real-simultaneous-labels) with one change. Only bounded **first-type** regions are excluded, through cutoffs tending to infinity. Thus the graphs \(G_n\) are simple and dyadic-free, of increasing order denoted by n, and have \(o(n)\) sites below degree three. They have no bounded 2-connected subgraph of order at least three with rounded demand
\[
           c=\sum_x (2-\lceil d(x)/2\rceil)\le2
\]
using its own degrees. By the block calculation of [that note](rounded_core_quota.md#2-an-all-order-low-site-estimate), no bounded connected subgraph on at least three vertices has such demand either. As throughout, "bounded" means a fixed bound as n tends to infinity, and each separate test is prohibited eventually.

Take the same exceptional set Y of size \(o(n)\) and uniform-root marked limit L off Y. We recall the features used here.

* L is locally finite, unimodular and of finite expected degree. Its vertices have degree at least three counting one additional unit at a marked vertex. Both L and the graph obtained by joining all marks to a new vertex z are dyadic-free.
* A fixed finite connected marked configuration having positive probability of occurring somewhere has \(\Omega(n)\) vertex-disjoint copies off Y, with an actual edge to Y at each required mark. This follows by visibility within some fixed radius and uniform integrability as in [the limit construction](absolute_window_edges.md#2-the-additional-test-in-the-limit). Extra incidences are immaterial for subgraph tests.
* Every finite connected U in L has c at least three when it has at least three vertices. For a specified set S of marks in U write
  \[
          c^*(U,S)=\sum_{x\in U}
             (2-\lceil(d_U(x)+{\bf1}_{x\in S})/2\rceil).
  \]
  If the copies can be taken with one common map from S to Y, in any fixed multiplicity, then
  \[
                            c^*(U,S)\ge |S|/2 .                 \tag{1}
  \]
  Indeed for \(t=|S|\ge1\) the graph of p copies with these actual edges to the common labels is connected of rounded demand at most \(p(c^*-t/2)+2t\). If (1) fails, a fixed sufficiently large p contradicts the exclusion. For \(t=0\), (1) is automatic.

Every argument below fixes only finitely many paths in a finite connected marked pattern, extending U to include them as necessary. The repeated-map test uses just U and its selected marks. To conclude an almost-sure assertion in L one can exclude each prohibited finite pattern of positive probability and use countability. When there are several possible outcomes of a thinning, only **existence** of a permitted one for that finite pattern is asserted.

## 2. Determination of one destination by another

In the \(\Omega(n)\) disjoint copies of one fixed pattern choose one actual edge from each of a fixed list of distinct marked positions to Y. Each copy supplies a tuple of actual destination labels. Pass to subsequences and keep fixed positive fractions as follows. First fix the equality pattern of each tuple. We may also require labels used for different classes of this equality pattern to come from disjoint palettes by independently coloring Y and averaging. Thus two positions always have equal labels or their label sets are disjoint.

For each ordered pair of positions i,j, let \(m_{ij}(x,y)\) be the current number of tuples assigning them x,y. If
\[
                   \sum_x\max_y m_{ij}(x,y)
\]
is bounded below by a positive multiple of n along a subsequence, retain a largest fiber over y separately at each x. Now the label at i determines that at j by a fixed function for each n. Otherwise the displayed quantity is \(o(n)\), and stays so under thinning. Perform these finitely many operations in any order. Write \(i\Rightarrow j\) for determination. It is reflexive and transitive, since a composite function on the final list could not have the \(o(n)\) bound. Use equivalence classes for mutual determination and call the classes which have no incoming strict determination sources. Every position is determined by a source.

A set of positions determined by one position satisfies (1). There are \(o(n)\) choices for the determining label and \(\Omega(n)\) tuples. The determining position need not be in U or among the selected positions.

For the two given positions i,j let P be any fixed set of simple i,j path lengths in the pattern plus two. The prices use the two edges to Y. If \(\gcd P\) is a power of two, including one, i and j are comparable by determination. To see this, retain just one tuple per different unordered pair of labels, ignoring identical labels which give determination already. The graph of these pairs has bounded degeneracy by the [fixed-menu consequence of Liu and Montgomery](hub_links.md#packing-paths-of-a-given-number-of-links), applied on every subset. Indeed any simple projected cycle lifts with independent price choices in the different copies. Orient this graph with bounded outdegree. Splitting the tuples by direction and outgoing index would give \(\Omega(n)\) tuples witnessing determination in one direction, impossible if both ordered sums are \(o(n)\). In particular this applies to nonconstant menus with difference gcd one or two.

## 3. Free walks with a common label

Call a directed step \(i\to j\) free when \(i\not\Rightarrow j\). One may prescribe any fixed finite sequence of free steps and traverse it on actual labels, using a different tuple at each step and selecting an actual price on the marked pair in that tuple. Consecutive steps have the same label in their common position. All labels along this path can be required distinct, even on returning to a position previously used.

Here are details of the finite pruning for this assertion. Choose an integer H greater than three times the number of intended steps plus ten. As long as some free step \(i\to j\) and remaining i label x have fewer than H different j labels occurring with x, remove all remaining tuples at this i label. The total loss charged to that step is at most \(H\sum_x\max_y m_{ij}(x,y)=o(n)\), using the list before pruning. Each such x is erased only once at that step. Thus \(\Omega(n)\) tuples remain. At each transition there are enough choices of the next label to avoid all previously used labels and all labels supplied there by previously used tuples. Each step uses just one path in one physical copy.

Suppose a position k is strictly determined by all vertices of a nontrivial strongly connected set I of free steps. Then its actual label is constant along any such walk in I. At either end of the walk one can use **one more fresh tuple** with the end label to reach that k label, paying any available price on the corresponding marked pair plus its two edges to Y. Indeed each end position has an outgoing free step, so there are at least H incident choices of tuple. The k label is disjoint from the palettes of I by strictness. Only this one extra label is visited. In particular the two terminal connections together with the walk form a simple physical cycle, including when the first and last positions are equal as positions but their labels differ.

Use positive integer prices \(P_{ij}=2+L(i,j)\) on free steps in I, for simple path menus inside the pattern, with the same menu in either direction when both occur. Let h be the gcd of the prices of all nonempty directed closed walks, with independently chosen prices on their steps. It is positive. At any one base i the same gcd is obtained using just walks starting there, by inserting any closed walk between fixed outward and return paths and comparing with omission. A finite list suffices to get this gcd. Concatenating those walks realizes every sufficiently large multiple of h, by the elementary numerical semigroup argument after division by h. For example, take one positive generator and represent every residue modulo it by nonnegative sums of all the generators. Adding copies of the first generator fills the tail.

Consequently, if \(A_i=2+L(i,k)\) is the price menu for a terminal connection, then
\[
              A_i+A_i\ \text{misses every residue modulo h
                       attained by arbitrarily large dyadics}.       \tag{2}
\]
Otherwise choose a single sufficiently large dyadic in that residue, subtract the two prices, and realize the remaining fixed positive multiple of h by the free walk. Its length may be large but is fixed before pruning. This contradicts dyadic exclusion. One may use different terminal prices, since their two tuples are different. For any \(i,j\in I\) the analogous exclusion holds for
\[
                        A_i+A_j+\text{price of an i,j walk},       \tag{3}
\]
by inserting the closed walk at i.

If \(A_i\) has difference gcd one or two, (2) implies
\[
                       h\notin\{1,2,3,4,5,6,10\}.                \tag{4}
\]
For 1,2 use twice any value. For 3,5,6,10 take twice a value not divisible by the odd prime. Powers of two traverse all the nonzero residues at 3 and 5. For 4 either an even value suffices or the odd values cover both odd residues. This uses no assumption that an individual arm has power price.

## 4. At most two private classes on a path or in a block

In the list distinguish helper positions and ordinary positions. Require at least one helper. Each helper is comparable with all other positions by §2, and for one fixed helper k require the terminal menu \(A_i\) to have difference gcd one or two at every ordinary position i. Include any needed witnessing paths, staying off Y. Suppose also that any three different ordinary positions lie on one simple path of the pattern in some order. This is so on an ordinary path or within a 2-connected block, by the two-fan lemma. It is enough to include one such path per triple.

If a source determines the entire list, (1) applies to all positions intended for U. Otherwise there are at least two sources, all ordinary. Call a position common if determined by **every** source, private otherwise. All helpers are common. The private positions I form a strongly connected set of free steps. Positions in different sources have both free directions, and every other private position is incomparable to some source, since it cannot determine that source. In fact the undirected graph of two-way free steps on I is connected. Every private position strictly determines k by comparability, for otherwise k would imply it was common.

Use the full pattern menus on the free steps. Modulo h there are potentials \(\phi_i\) such that each price at \(i\to j\) is \(\phi_j-\phi_i\). Define the potentials by walks from a reference position and compare using one common return walk. A two-way step gives \(2(\phi_j-\phi_i)=0\), hence this equality holds for **every** pair in I by connectivity. Between inequivalent positions there is always a free direction. Thus all prices for any such pair are given by the potential difference, in either order.

Three inequivalent private positions would have a simple path through them in some order i,j,l. Its two successive sections give prices whose sum is the full i,l price plus two. Comparing potentials yields \(h\mid2\), contrary to (4). So there are exactly two private classes A and B, both sources. Every price \(2+L(i,j)\) with \(i\in A,j\in B\) has residue \(u_{ij}=\phi_j-\phi_i\), with \(2u_{ij}=0\bmod h\). Potentials within one class may differ. In particular
\[
                      h/\gcd(h,2)\ge4,\qquad h\ge7.             \tag{5}
\]
This conclusion concerns lengths throughout the chosen fixed pattern, regardless of which of its edges are retained in U.

Two consequences will be used below.

* For a simple i,j path with i,j in opposite classes, its length plus two, doubled, is divisible by h. If two positions of the **same** private class occur successively on such a path before reaching the opposite class, twice the length between them is divisible by h by subtraction. In a 2-connected block no adjacent ordinary positions are both private. For opposite classes this follows from \(h\nmid6\). For the same class, continue their edge to an opposite-class position after deleting the first vertex.
* Among ordinary positions on a path all private positions are separated by at least **four** edges in path order. Indeed for opposite classes a separation from one to three would require \(h\mid6,8,10\), respectively. Separation two is excluded for all marks by the common-apex square. For the same class take an opposite position on the path. If it is between the two, the opposite-class test already gives the required separation. If outside, use subtraction. The same holds cyclically on any simple cycle containing the ordinary positions.

For clarity, if the determinant of a chosen set is the larger of A and B, all common positions and at least half of the private ones are available with one repeated map. If there is one source, call all positions common and put the private count p equal to zero. Either way one loses at most \(\lfloor p/2\rfloor\) of the ordinary positions when using (1). There is no bound asserted on the map count for all the private positions together.

## 5. A precise cost rule

The following is the main use. Along a finite connected U select r ordinary bivalents with direct marks and w other bivalents with attached finite branches. Each such branch has two helper marks, and including the branch makes its base full. Apart from the base and the two helpers, which become full on their selected exterior edges, all its sites are full. Require private branches with no other vertices in U. Additional helpers can be used only in the surrounding pattern. Assume the comparability, terminal variation and three-position hypotheses of §4.

If the contribution to c from the rest of U is at most E, then for an available choice of private classes as in §4 one has
\[
          0\ \le\ E-w-\tfrac12 r+
                   \tfrac32\lfloor p/2\rfloor.                  \tag{6}
\]
Indeed retain every indicated branch and both its helpers and mark as many ordinary bivalents as the chosen source controls. The base and its branch have nonpositive contribution to \(c^*\) and the two helpers cost one on the right in (1). An ordinary bivalent costs \(+1\) for omission or \(-1/2\) after specifying it and subtracting its contribution on the right in (1). This proves (6). If \(|A|\le|B|\), one may use \(|A|\) instead of \(\lfloor p/2\rfloor\).

These rules require no combinations of paths within one copy. In particular calculations with potential differences are arithmetic comparisons using separate walks, not simultaneous passage tests on a pattern.
