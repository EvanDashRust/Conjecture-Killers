# Review and a shorter deduction of the transitive limit result

31 December 2026 UTC. Written mathematical audit. The statement
under review concerns sufficiently large **connected** finite simple
vertex-transitive graphs. I found no gap in that statement. No
numerical cutoff or general finite exclusion follows from the limit
argument.

## Immediate deduction from the earlier bounded-degree theorem

Let \(G\) be a finite connected vertex-transitive graph of degree
\(d\ge3\) without a square. It is 2-connected since some vertex is a
non-cut vertex. In fact it is 3-connected. Otherwise, with
\(n=|G|\), take a minimum size side \(U\) behind a separating pair.
Then \(|U|\le(n-2)/2\). Its exterior vertex boundary has size two.
If a distinct translate intersects it, the intersection and union
have orders between one and \(n-3\). Both boundaries have size at
least two by 2-connectivity, hence exactly two by submodularity of
closed-neighborhood cardinality minus set size. The intersection
would give a smaller side by taking one of its components.

Consequently the translates partition \(G\). The stabilizer of
\(U\) is transitive there, and every vertex in every part has the
same number \(k\in\{1,2\}\) of external incidences. If \(k=1\), the
two exterior neighbors can supply at most two edges back into
\(U\), while \(|U|\ge d\). If \(k=2\), every site sees both
exterior neighbors and \(|U|\ge d-1\ge2\), giving a square. This
proof also handles small orders, with no appeal to a connectivity
theorem.

Every finite connected vertex-transitive counterexample is regular.
Its degree is at most an absolute integer \(\Delta\) by
[Liu and Montgomery](https://arxiv.org/abs/2010.15802).
The square-free argument above gives 3-connectivity.
Consequently its order is less than \(n_\Delta\) by the
[bounded-degree 3-connected theorem](bounded_degree_three_connected.md)
already written in this project on 23 December 2026. That much
stronger input has no comparison-order restriction. It predates
the transitive extension and implies the entire finite-order
conclusion immediately. The direct transitive proof offers a
different dependency chain. I use the older theorem as a written
input here, without a fresh audit of all its own dependencies.

## An alternative deduction from the prior limit theorem

Now take an unbounded sequence of connected vertex-transitive
counterexamples. Their degrees are uniformly bounded by the
[high-average-degree theorem of Liu and Montgomery](https://arxiv.org/abs/2010.15802).
The preceding paragraph makes every graph 3-connected. The
finite-sequence conclusion of `remote_switch.md`, using the
one-ended 3-connected limit theorem `../shore_push/VertexSeparatorLimit.md`,
applies without an order minimum. The latter permits a specified
edge meeting all dyadics, satisfied vacuously here. Every
subsequential uniform-root limit is one-ended, 3-connected and has
only finite short-cycle overlap classes at each fixed cutoff. By
transitivity and bounded degree we may stabilize every rooted ball.
The limit is infinite and transitive. At its root each pair of
incident edges lies on a finite cycle. The maximum \(L\) of
finitely many witnessing lengths works at every vertex, so all
edges are in **one** infinite class at cutoff \(L\), impossible.

The archived theorem's hyperfiniteness and general two-site-separator
proofs have additional dependencies. The direct route of
`transitive_limit.md` avoids those dependencies.

The same short deduction applies for fixed degree bound and
bounded number of vertex orbits to **3-connected** input graphs.
In a connected graph with at most \(k\) orbits, every radius-\(k\)
ball contains a representative of every orbit, by connectedness
of the quotient on orbits. Thus a stabilized limit has at most
\(k\) vertex orbits. More explicitly, take representatives among
the finitely many sites of its radius-\(k\) ball. For each site in
the limit and every radius, at least one representative has the
same rooted ball at that radius. One representative works at
unbounded radii and hence is equivalent by diagonal selection.
Take \(L\) over all representatives. This extension retains the
3-connectivity hypothesis. An arbitrary fixed counterexample, if
one exists, could be copied at every site of an odd cycle by
identifying a chosen vertex at that site. The connected resulting
graphs would have a bounded number of orbits, and no new simple
cycle except the odd cycle.

## Checks on the direct proof

* In the bounded-degree application of `minimum_star_piece.md`,
  the small-set expansion comes from counting lost stars only on
  the two copies of the current vertex boundary. The small sides
  after a one- or two-site deletion have polylogarithmic order,
  since the pruning can keep half the stronger initial expansion.
  The minimality multiplier on those sides and the one-cycle
  pockets is \(O_a((1+\log\log n)^2)\) for the exponent in use.
  Two different overlapping maximal small sides have a proper
  intersection with two different exterior neighbors, one in each
  difference. Submodularity would enlarge the side. For disjoint
  cycles the complements of their respective giants are nested or
  disjoint. Thus the double application of that multiplier and the
  single \(O(\log n)\) cycle-size factor still cost \(o(n)\).
  The high-girth rank count in the bounded-degree version of
  `even_expander.md` gives linear coverage by the short cycles.
* In the two-neighbor case of the entrance construction, it is
  essential to use actual stars in the original 2-connected host.
  This holds because damage counts every lost incidence. Every
  subset inside a clean small cut side has at least two outside
  neighbors, so the two-pole network with edges meeting the side
  is a chain of blocks. An off-chain branch would have just one
  contact. At least one block is nontrivial. The finitary marker
  reduction in `even_expander.md` §2 gives a difference of one or two
  there using only the full interior degrees. In particular one
  needs **no** one-defect comparison or order bound at this stage.
  The same clean-side and 2-connectivity argument gives the
  one-deletion escape. Menger on the short avoiding paths then
  produces two attachments to distinct reserved sets. Previous
  supports avoid the whole of every reserved set. The two final
  trees in `signed_chord_chain.md` are built outside all supports,
  so adjusting a paired difference after the parity choice is
  physically legitimate.
* In the limit, a separating ball must have a vertex outside each
  selected ball in each infinite component before exiting the small
  set, as the ball lies wholly inside the unexposed sites. Other
  disjoint connected balls do not merge these components. The
  terminal tree count therefore proves the end bound without any
  separate estimate for expansion of an infinite graph.
* If using the finite 3-connectivity proof above, finite components
  after deleting one or two vertices in the limit are excluded by
  direct transfer instead of the infinite atom argument. Such a
  finite trap is visible together with every incidence at its
  trapped vertices, and in sufficiently large approximants its
  exterior beyond the two sites is nonempty. End separators
  consisting of two sites still require the rail argument. Every
  separating pair hits both longitudinal double rays. A skipped
  rail vertex cannot be a member of any separating pair, and the
  monotonicity and consecutive-rung proof gives a physical square
  even if several rungs share a site.
* The one-ended proof needs no random selection of remote switches
  in this application. Any single certified patch and its full
  finite guard region have translates avoiding any prescribed
  finite neighborhood. The two-erasure test for the four sources
  supplies at least three disjoint rays. After trimming at last
  terminal visits the join proof protects both unused rays. In the
  eventual-length step the replacement on each short cycle
  increases length by at most \(L-2\), and decreases cause no
  problem since only the first threshold crossing is required.
* The two-ended argument uses only the bare case of
  `three_tracks_unit.md`. No finite full-interior two-pole expansion
  is possible by the no-trap fact. In the nine-guard calibration
  the three distinct neighbors of each central off-rail vertex
  have disjoint links to distinct rail sites. Shortcuts at intact
  guards prove the two-deletion test. High conductance along these
  links proves that the noncollinearity determinant is nonzero for
  some boundary data. Thus it can also be made nonzero in the open
  set with the two prescribed signs on the selected rail-to-ear
  edge. Perturbing with the central cycle as boundary preserves the
  strict interior inequalities. The two orientations may differ
  off that cycle. Their difference on the cycle is one edge, which
  is what the integral circulation needs. A pair of paths from
  the monitors uses distinct sockets and stays off both end
  guards internally. The prescribed socket joins at either
  2-connected guard are independent of the other guard, so the
  separable three-socket charges give the claimed physical menu.

## Deterministic two-ended closing

One can replace the entire stationary repetition argument in this
case. Take one certified finite strip \(S\) between connected end
guards, with a nonconstant through menu of difference gcd one or
two for each prescribed pair of sockets on each side. Orient the
ends. The end-preserving subgroup has index at most two and has
an infinite, hence unbounded, orbit of any site by transitivity.
Choose an end-preserving automorphism \(h\) with \(hS\) in an
infinite component beyond \(S\), disjoint from it. This is possible
since the strip is finite and connected, and the finitely many
finite components off it have finite union. Invert if necessary.
As \(h\) preserves the end order, the strips \(h^i S\) are
pairwise disjoint and ordered.

Choose two disjoint proper connectors in the first gap and
translate them to every other gap. They fix both pairs of sockets
for every strip. Write \(e\) for total connector length and \(b\)
for a minimum through total in one strip. Choose a tree of the
strip containing a baseline pair of disjoint through paths, and
take the tree paths across its left and right sockets as caps of
costs \(l,r\). The strip is connected and the disjoint baseline
paths form a forest. Tree parity gives \(l+r\equiv b\bmod2\).
Between strip 0 and strip \(j\) close with the right cap at 0
and the left cap at \(j\). The baseline
\[
                    r+l+je+(j-1)b
\]
is even for every even \(j\). The interior \(j-1\) menus are
identical and independently realizable. Subtract their minimum.
Nonnegative combinations give every sufficiently large even
offset since the gcd is one or two, and offset \(x\) needs at
most \(x\) positive terms. Thus for each even \(j\) one can add
every even value from a fixed constant through \(j-1\). Baselines
grow by \(2(e+b)\) between successive such indices, so all large
even lengths occur. No assumption about simultaneous use of the
two caps of one strip is needed.

## Literature scope

I found no earlier proof of the full asymptotic transitive
statement in the sources checked. No priority claim is warranted.
[Burkhart](https://arxiv.org/abs/2611.05060) proves the unrestricted
order result for Cayley graphs of odd-order and finite nilpotent
groups. The [girth-six census verification](https://www.researchgate.net/publication/400160938_Power-of-Two_Cycles_in_Cubic_Bipartite_Vertex-Transitive_Graphs_of_Girth_Six)
has additional hypotheses and an order cutoff. The
[linear circumference theorem of Ma and Zhao](https://arxiv.org/abs/2610.02053)
guarantees a cycle of positive linear size and does not prescribe
its length. None of these results by itself settles the residual
finite connected vertex-transitive question.
