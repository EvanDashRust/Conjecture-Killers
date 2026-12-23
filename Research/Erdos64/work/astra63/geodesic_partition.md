# Disjoint bounded sections carrying almost all of a shortest path

Let H be a finite simple 3-connected graph, G a connected subgraph
with a geodesic P of d edges between s,t, and b the longest simple
s–t length in G. A mark is a site of G with an incidence of H
missing. Additional marks are permitted. All subgraphs use physical
vertices and edges of H. Fix constants Δ,C≥1 and δ>0 and assume

    maximum degree in G ≤ Δ,    b ≤ Cd,    marks ≤ C d^(1−δ).

**Partition theorem.** Given η>0 and an integer m≥1, there is a
constant W such that for all sufficiently large d we can retain
disjoint connected subgraphs F_i of G with these properties.

* Their intersections with P are disjoint intervals P_i of lengths
  d_i≥m, including the entire corresponding subpaths. We have
  Σ d_i ≥ (1−η)d.
* Each F_i has at most η d_i sites missing incidences of H.
  The longest simple path in it between the ends of P_i has
  length b_i≤W. No upper bound on the order of H relative to d
  is imposed.
* All substitutions for the P_i by terminal paths in the F_i
  work simultaneously, including keeping any P_i unchanged.

There is no cycle exclusion. All constants are uniform. The use of a
power saving in the initial number of marks is discussed below.

## Splitting a section

At every stage we have disjoint connected subgraphs meeting P in
separate intervals as above, with a mark at each site missing an
incidence of H. Retain the initial marks whenever their sites survive.
A substitution stays off the rest of P, hence simultaneous substitutions
give a simple path from s to t. Each P interval remains a geodesic and
the sum of the local terminal maxima over **any** such disjoint
sections is at most b.

In fact take **any** integer k>32, and split for J levels with
k^J≤d. Write D_j=(d+1)/k^j. If a section has at most two path
sites or is too short to split as specified below, discard it.
For a parent of positive path length with longest terminal path
of length l, put

    r = max(3,⌈l^(4/5)⌉).

Make k equal successive child intervals (in vertices), separated
by k−1 gaps each of r omitted vertices. Discard fewer than k
leftover vertices at the right. Require at least two sites per
child. Discarding an unsplittable parent costs O_k(l^(4/5))
path edges, as does splitting a parent, counting the gaps and
all connecting edges.

For one splitting section with u marked sites, first use the
cleaning in [the separator theorem](distant_rails.md) off its
P interval. All hypotheses hold in H because its interval has
at least three sites. The remaining mark count is at most 2u.
In every gap apply the separator theorem in the same cleaned
graph to the prefix ending just before it and the suffix starting
just after it. At most

    10^4 (1+l/r)^4 = O(l^(4/5))

vertices per gap suffice. Take the union of these separators.
Delete their vertices and all omitted interval sites, restoring
any separator site in a retained interval with only its interval
edges. This description includes deleting every non-interval
incidence at a restored site. In the resulting graph no component
can meet two child intervals. A path going between them would
have a section with endpoints on different child intervals and
no other interval vertex inside, avoiding all the separators
and crossing a gap. Such a section cannot use a restored site,
since no edge between different child intervals was retained and
the only edges there are interval edges. Keep just the component
of each child. Any site losing an incidence at this stage is
restored or was adjacent to a deleted or restored site. Mark them.

Thus the total mark count over the children is bounded by

    2u + O_(Δ,k)(l^(4/5)).                                       (1)

In particular there is no multiplier k on u. Cleaning was done
**once** in the parent before computing any of its k−1 cuts.
No incidences are supplied by treating a lost vertex as a
physical connector.

## Quantitative loss

Write z for the original number of marks and p=k^J. For the next
estimate we have not used the bounds on b or z in the theorem.
The disjoint sections at depth J satisfy

    d_i + 1 ≤ D_J,    Σ b_i ≤ b,    #sections ≤ p,
    d − Σ d_i ≤ O_(Δ,k)(b^(4/5) p^(1/5)),
    Z = Σ z_i ≤ 2^J z + O_(Δ,k)(b^(4/5) p^(1/5)),                (2)

where z_i counts marked sites. Indeed, the size of one child is
at most the parent size divided by k. At depth j the sum of
local maxima l is at most b. By concavity the sum of l^(4/5)
is at most b^(4/5) k^(j/5). Sum the length charges directly
and the charges from (1) with factors 2^(J−1−j). Even the latter
geometric sum is bounded as claimed since 2/k^(1/5)<1.

## Bounded sections

Choose k>32 with log_k 2 < δ. Use the largest J with D_J≥M, M a
sufficiently large constant. Thus M≤D_J<kM. The total missing
length and Z sum to at most o(d) + O_(Δ,k,C)(d M^(−1/5)).
Remove any section having more than η d_i marks, at total length
loss at most Z/η. Remove sections with d_i<m at cost at most mp.
Finally remove those with b_i>W. This costs at most kM b/W,
by the first line of (2). Choose M sufficiently large, then
W sufficiently large, then d sufficiently large. This proves
all assertions of the theorem.
