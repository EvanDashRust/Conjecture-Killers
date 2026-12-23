# A physical cycle through many distinct ears

This counting lemma uses the [permutation theorem](permutation_rungs.md).
The application to passages of different prices is in
[counting between bins](detour_bins.md). The advantage over projecting
one simple cycle in the graph of bins is that the physical cycle
can use several disjoint turns within the same bin.

## The projection lemma

Use any family of vertex-disjoint finite paths called bins. Let X be a
simple graph on the bins. Each edge of X has a physical path between its
two bins. These paths are called ears. They miss all bins internally and
have disjoint interiors. At any one site of a bin at most Δ ears have tips.
Work in the union of the bins and all these ears.

Suppose every simple cycle in this union uses fewer than L whole ears,
where L is an integer at least three. Then

    average degree of X = O_Δ(L^(7/9)).                         (1)

A simple cycle of X lifts by taking the turn in each visited bin between
its two incident tips. Coincident tips give a zero-length turn. In
particular X itself has circumference below L. We will also use physical
cycles that visit a bin several times on disjoint intervals.

### A dense subgraph of order at most 3L

By pruning vertices of degree less than half the initial average, take
a nonempty subgraph of minimum degree at least D, where D is half that
average. We can assume L large and D ≥ L^(7/9), since smaller D already
suffices. A longest path gives D < L by considering the neighbors of an
end on the path.

Take a connected component. If it has at most 3L vertices keep it.
Otherwise use a depth-first search tree and take a deepest vertex v whose
descendant subtree, including v, has at least L+1 sites. Form S from
whole child subtrees of v, omitting v itself, and stop as soon as their
union has at least L sites. Each child subtree has at most L sites,
so |S| < 2L. In an undirected
depth-first search every edge joins comparable sites of the tree. A
nontree edge has tree distance less than L by its fundamental cycle.
Thus every neighbor of S outside S is among the first L sites on the
tree path from v to the root, counting v. The graph on S and those
sites has at most 3L vertices and at least
LD/2 edges. Remove vertices of current degree less than D/12. This
removes at most LD/4 edges in total.

In either case we now have a graph on n ≤ 3L bins of minimum degree at
least d = D/12. Denote its edge count by e. All subsequent degrees g(u)
are in this graph before any further selection, so g(u) ≥ d and e ≥ nd/2.

### Selecting two sets of turns

Read the tips at each bin u in path order, breaking ties arbitrarily.
Use the first and last floor(g(u)/10) edges as the two outer lists.
All the others form its middle. Discard from consideration as middle
tips any tied to an outer tip, at most 2Δ per bin. At least
3e/5 − 2Δn ≥ e/2 edges have middle tips at both ends, for large L.

Randomly give each bin one of four types independently and uniformly.
For each of P and Q there are target bins and connector bins. For a
target of either letter consider edges on each of its two outer lists
leading to connectors of the same letter. There is a choice with both
of the following properties, say with α = 1/1000.

* Each target u has at least αg(u) such connectors on each list.
* At least αnd edges have a middle tip at both ends and join a P-target
  to a Q-target. Call these edges candidate rungs.

Indeed the first condition holds with probability 1−o(1) by binomial
concentration and a union bound over at most 3L vertices, since
d ≥ L^(7/9)/12 and the neighbors in each list are distinct. The expected
number in the second condition is at least e/16. The bad assignments
for the first condition contribute at most o(e) to this expectation.

On either letter use only target–connector edges from the two outer
lists of the target. A turn at a target using opposite lists passes
through the whole middle of that bin. At connectors the turn is free.

### A cycle for P

Let h(u) count candidate rungs at a P-target. Keep only P-targets
with h(u) ≥ αd/2. Their total h is at least αnd/2. Put β = α²/16.
Iteratively remove P-connectors of current degree below βd and
P-targets with fewer than αg(u)/2 remaining neighbors on either list.
Each removed target had lost at least αg(u)/2 edges to previously
removed connectors. The sum of g(u) over removed targets is therefore
at most 2nβd/α = αnd/8. Since g(u) ≥ h(u), some targets remain.

In this remaining bipartite graph choose a longest simple path beginning
at a target and using opposite lists at every internal target. Write x
for the first target. Its list opposite the first edge has at least
αd/2 connector neighbors.

* If all those neighbors lie on the path, close the initial portion to
  the farthest one by its edge to x. The terminal connector has no
  restriction on its turn, and x uses opposite lists.
* Otherwise choose such a connector y outside the path. Every target
  neighbor of y must be on the path, since an unused neighbor could
  be prepended via y. Close from x via y to its farthest target neighbor
  on the path. There are at least βd candidate neighbors. Only the
  closing target might fail to use opposite lists.

This gives a simple projected cycle whose lift P passes through the
middles of p ≥ βd−1 P-targets, each having at least αd/2 candidate
rungs. Call these p targets preserved.

### A path for Q by weighted pruning

For each Q-target u write w(u) for the number of candidate rungs to
preserved P-targets. Put

    H = Σ w(u) ≥ p αd/2,             τ = αd H/(100n).

Discard targets with w(u) < H/(4n), losing at most H/4 in weight.
Now iteratively remove Q-connectors whose current neighbors have total
weight below τ, and Q-targets with fewer than αd/2 remaining neighbors
on either outer list. The total weight of targets removed during this
iteration is at most 2nτ/(αd) = H/50. Indeed each removed target lost
at least αd/2 edges to previously removed connectors. Charge each such
edge by the target weight when its connector was removed. Consequently
there are surviving targets and connectors.

Start at any surviving Q-connector and extend a simple path alternately
to a new target and to a new connector, using opposite lists at the
target. Continue until the sum of target weights along the path is at
least τ. Before reaching τ, the current connector has an unused target
neighbor by its surviving weight bound. The number of previously used
targets is less than 4nτ/H = αd/25, so at most αd/25+1 connectors are
used. This leaves a new connector on the opposite list of the next
target. Thus the construction succeeds. Its lift Q passes through the
middle of every target visited.

### Closing the two rails

The lifted P and Q are disjoint since the bin types are disjoint and
all ear interiors are private. At least τ candidate rungs connect their
actual sites. Retain r ≥ τ/(2Δ) of them with all tips distinct by
greedy deletion. Hence r = Ω_Δ(d³/n), tending to infinity in the
range considered.

Remove the interior and edges of one transition ear on P, retaining
its two tips, to give the top rail. The path Q is the bottom rail.
All retained rungs are whole ears with interiors off these rails.
By the permutation theorem there is a simple path between the two ends
of the top rail, in the two rails and the rungs, using at least
r^(3/4)/4096 whole rungs. Close by the removed ear. Its interior is
disjoint from the constructed path. This is a simple physical cycle,
regardless of the order or number of its visits to individual bins.

Therefore

    L > c_Δ (d³/n)^(3/4) ≥ c′_Δ D^(9/4) / L^(3/4).

This proves (1). More generally a top-to-top exponent λ in place of
3/4 would give the projection exponent (1+1/λ)/3 by the same proof.
