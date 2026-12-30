# Tight four-defect incidence tests survive every finite girth threshold

30 December 2026 UTC. This constructs physical bipartite graphs satisfying the entire one-free incidence exclusion in **both** directions, with a three-connected completion by the two missing edges. Even the first possible dyadic length can be forced arbitrarily far out. The construction deliberately has a specified dyadic at that threshold.

## Statement

For every power of two \(g\ge 8\) there is a finite simple bipartite W with these properties.

* Each part has two bivalent vertices, one vertex of degree four and all remaining vertices cubic. The high vertices are nonadjacent and have only cubic neighbors.
* Restoring a perfect matching on the four bivalents, in **any** of its three choices, gives a simple 3-connected graph of girth at least g. W itself contains a cycle of length exactly g.
* In either orientation, on any subset of edges with degree zero or two at every middle, either the subset is empty or at least two branches have degrees in \(\{1,2\}\). Thus both capacity bounds are tight and the entire one-free condition holds, even allowing arbitrary simultaneous triple trims. In particular the quadratic identities deduced from that condition also hold.

Consequently neither those tests nor adding any fixed initial girth exclusion suffices to eliminate the four-bivalent bare graph. This does not address the absence of **all** dyadics, the order bound below N, or a prescribed genuine physical child on one of the missing edges. It is not a counterexample to Erdős–Gyárfás.

## 1. Label criterion with one high vertex on each side

Let the parts be A and B, each of size n with the given degree distribution. In one orientation A gives the branches and B the middles. Trim the high B site to three contacts, in any of the four ways. This leaves three bivalent A's, one high h and \(n-4\) cubic A's.

Write the B sites as coordinates. For each of the four choices require that the \(n-4\) incidence vectors of cubic A's, together with the four unit vectors at the neighbors of h, are a basis. In the quotient by those cubic vectors label each B by the image of its coordinate vector, using the indicated four unit vectors as the ordered basis in the quotient. Call a four-bit value good when it has weight one or two. Require that each B label is good and each bivalent A sees two labels with good sum. Apply the same test in the other orientation.

These tests imply the one-free condition. Every actual even selection on B using at most two contacts per middle fits some triple trim. A single exceptional A site different from h of selected degree one or two produces a good syndrome, whether it is bivalent or cubic, using the vanishing sum at each cubic. The high branch cannot cancel it with degree zero, three or four. With no such exception outside h, the basis excludes any nonempty selection even with h free. Conversely the ingredients are precisely the one-high consequences of that condition in [the quotient proof](one_high_bare.md#1-quotient-and-simultaneous-controls).

On an ordinary edge, meaning one meeting neither high site, write its type as \((u,p)\). Here u is the list of the four labels on the B end under the four trims of B's high site, and p the reverse list from the A end. These lists are added componentwise. A pair of types \((u,p),(v,q)\) will be usable when \(u+v\) and \(p+q\) are good at **every** entry. This is checked separately in the two orientations.

## 2. The initial graph and a switch

Use the [eight-by-eight control](terminal_comparison.md#limitation-of-the-orientation-parity-alone). Each part is numbered from 0 through 7. In order of A the bit masks of its B neighbors are
\[
                          40,144,240,81,44,14,134,69 .
\]
In both parts the low sites are 0,1 and the high site is 2. All three completions are 3-connected. The label tests hold, and the following seven disjoint pairs of ordinary edges are usable, writing an edge with its A index first:
\[
 (53,05),\ (17,36),\ (51,03),\ (61,43),\
 (67,14),\ (70,34),\ (76,30).
\]
Only 45 and the edges incident to a high site are not paired. These finite assertions are checked by [the script](check_four_loss_girth.py). In particular the initial graph has squares. They are removed by the construction below.

Orient the first wire of a usable pair from A toward B and the second from B toward A. A switch puts one new vertex on each and joins them by an edge. The first new site belongs to B and the second to A. All new sites are cubic. The two wire types measured at the input change as follows, where the output side of the first wire is now of type B and that of the second A:
\[
             (u,p),\ (v,q)\quad\longmapsto\quad
             (u,p+q),\ (u+v,q).
\]
The joining edge has type \((u,q)\). These formulas follow by writing the zero-sum label condition at the two new trivalent sites in the respective orientations. Each scalar coordinate transfer is invertible. Reading in order on the same two wires, the next two switches return the two types **exchanged** after three switches in total. Six switches therefore restore the original values and directions for every binary input. Within each three consecutive switches the joining edges and the two incoming segments at each layer use precisely the nine combinations of the two lists
\[
                       u,v,u+v\qquad p,q,p+q
\]
once each. All entries stay good.

More generally run two groups of equal size of these wire types, matching all positions of one group to all positions of the other in each layer, with one switch per pair. All positions in a given group still evolve identically for the prescribed labels. Permuting the matching does not affect that assertion. For **arbitrary** scalar inputs a fixed even-length sequence of layers is an invertible binary linear transformation on the wire values in either orientation. The two orientations need not have the same transformation.

When each replacement returns the identity on arbitrary inputs, the basis test is preserved. Indeed for a scalar row labeling, the values at the incoming wire ends are variables. They determine the outgoing wire values and every internal vertex value uniquely by the switch equations. At a B end the scalar value is the label of the site, and at an A end it is the incoming term in that site's cubic equation, or the untested incidence if it is not cubic. Returning equal endpoint values on each old edge gives exactly the original system. The same reasoning works for the opposite test. Thus every prescription on the four high-neighbor coordinates has a unique solution to the cubic equations, also after the replacements. This is equivalent to the square basis test. Good label sums at old bivalents are preserved since their incident values have not changed. No high edge is switched, so this argument works for all original trims.

A switch on any two distinct edges of a simple 3-connected graph preserves 3-connectivity. With two old vertices removed the remaining old graph is connected and the two new adjacent sites together have at least one surviving old neighbor. With one old site and one new site removed, use connectivity of the old graph minus a vertex and an edge. With the two new sites removed use connectivity after losing two edges. The cases with fewer removals follow as well. These facts use that a 3-connected graph is 3-edge-connected and that deleting one vertex leaves a 2-connected graph. Multiple switches can be viewed as successive operations on the unused portions of their wires. Hence every completion stays 3-connected.

## 3. Enlarging the available types while preserving one chosen cycle

Choose an even integer m, sufficiently large relative to g as specified below. On each of the seven pairs perform \(3m\) consecutive switches. This preserves both tests by §2. In each such two-wire ladder there are m occurrences of each of the nine types above, and two additional edges, the last outgoing segments.

In just the first ladder keep a ring of length g untouched in the next step. Take the two joining edges in layers \(1\) and \(g/2\), and the two vertical paths between them. All its vertices are new sites, and the ring length is \(2+2(g/2-1)=g\). No edge of this ring is used for any later switch.

With the nine types indexed by two coordinates from \(\{0,1,2\}\), any types differing in both coordinates are usable. Indeed the sum of any two different entries in either of the two three-element lists gives the third. There is a cyclic order of the nine types in which every consecutive pair differs in both coordinates, for example
\[
                   00,11,22,01,12,20,02,10,21 .
\]
Use each ladder separately. Among its edges other than the reserved ring let \(n_i\) be the multiplicity of the i-th type in this cyclic order. We have
\[
           \sum_i |n_i-m|\le g+2,\qquad \sum_i n_i\text{ even}.
\]
Split the occurrences into bundles on consecutive types, each bundle with equal side sizes. The needed sizes \(b_i\) solve \(b_{i-1}+b_i=n_i\) cyclically. The unique solution is integral by the even sum, using the alternating sum of all nine counts divided by two, beginning at i and working backward. Each \(b_i\ge(m-g-2)/2\).

## 4. High girth in all three completions

The rest is a two-sided form of the [periodic construction](dense_cycle_subspaces.md#4-raising-girth-with-linear-overhead). We give the details since the switches now have a bipartite color condition.

Put \(K=18\sum_{i=0}^{g-1}4^i\), and choose m above so that every \(b_i>3K+2\). For each bundle of side size b, orient its first type from A and the second from B. Replace its \(2b\) edges by wires passing through two consecutive strips of layers, with no extra vertex at their interface. Each strip repeats a period of \(t=6\lceil(2g+2)/6\rceil\) layers exactly
\[
                                      R=(2^{2b})!
\]
times. In each layer pair the two sides bijectively and perform switches at those pairs. Use the same pairing for corresponding layers of this strip's periods. The two groups always have opposite input sides, and the prescribed labels remain good. Since a period acts in each orientation by a permutation of \(2^{2b}\) binary vectors, R repetitions give identity simultaneously. This proves the preservation claims independently of which bijections are used.

We show the bijections can give the stated girth. In this part only, first use one new degree-two site at each wire position in each layer. Pairing positions identifies the two sites to one four-valent site. Check all three graphs with their respective completing edges present. Initially each graph has girth at least g. Every edge selected for the bundles has become a long path. Outside the bundles one has the reserved ring, the two high stars joined by 45, and a matching on the low sites, with no other cycle.

In a fixed strip, movement along a wire changes the layer number by one, and identifications stay in a layer. The two ends of one strip cannot be connected externally without crossing another whole strip, since one end is the interface to the other strip of its bundle. It follows that corresponding layers of different periods stay at distance at least g, also during partial pairings. In testing distance at most \(g-1\) from such a layer, there are at most three contexts per completion. Internal copies see only the periodic strip, while the first and last copies can see the boundaries. This uses \(t>2g\).

Process one layer of a period at a time, always repeating its partial matching throughout this strip. For any position at most K other position names are at distance below g from it in **any** copy in any completion: use the degree-four ball bound, two names per site, three contexts and three completions. Choose a maximum-size partial bipartite matching in the layer whose identifications preserve the three girth bounds. If it is not perfect, at most K positions per side are free. Otherwise a far free pair could be identified, since a new short cycle could meet just one copy of the layer and would lift to a short path between those sites.

Take opposite free positions i,j. More than \(2K\) pairs have been used, so some identified pair has its common site far from i and j in every copy and completion. Undo this pair. Its two original sites are far from one another as well, since a short path would have yielded a short closed trail before undoing. Pair them to i and j in the unique way respecting sides. Distances to other sites did not decrease upon undoing. A new short cycle switching at one of the two identifications only would join a far pair. A switch at both would either join the two freed old sites to one another on a short portion or join one of them to a far free site on such a portion. This contradicts the same distance test. The larger matching is impossible, proving that every layer can be completed.

Expand all identified sites to the two-vertex switches. Their joining edges form a matching, so every simple circuit contracts to a nonempty closed trail and still costs at least g. The reserved ring remains exactly g. This proves all assertions.

The [finite verification](check_four_loss_girth.py) and [receipt](check_four_loss_girth.txt) check the initial graph, the compatible pairs, the scalar transfer, the type table and the preservation of the two rank tests after the first amplification. The arbitrarily large girth argument is a written existence proof.
