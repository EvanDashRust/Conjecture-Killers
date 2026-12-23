# Linear loss of incidences is necessary

**Written theorem, 23 December 2026.** Fix an integer Δ≥3. There
is a constant C depending only on Δ such that the following holds.
Let G be any finite simple subgraph of a finite simple 3-connected
graph H, with maximum degree of **G** at most Δ. Let z count the
vertices of G at which an incidence of H is missing. If G has no
simple cycle of length \(2^j,\ j\ge2\), then
\[
                          |G|\le C(1+z).                    \tag{1}
\]
Here and below \(|G|\) denotes order. In particular, in large
3-connected graphs of bounded degree, **any vertex set hitting
all dyadic cycles has linear size**. This last assertion uses the
degree bound on H as well. If S hits them then in H−S at most
\(\Delta |S|\) sites lose incidences, and
\(|H|\le |S|+C(1+\Delta |S|)\). An edge hitting set costs at least
\((|H|/C-1)/2\) by deleting those edges. This proof does not claim
a linear packing of vertex-disjoint dyadics. Unbounded girth would
preclude such a packing at a uniform positive density.

We build on [the single-path theorem](bounded_degree_three_connected.md)
and its written dependencies. The issue is that the losses might
outnumber the vertices of any **one** long cycle. We amortize the
losses over a packing. No assumption on smaller instances of #64,
no forbidden minor and no restriction on the maximum degree of H
is used in (1).

## Producing a useful packing

Suppose to the contrary there is a sequence with \(n=|G|\to\infty\)
and \(z=o(n)\). The uniform-vertex limit argument of
[the fan lemma](patch_fans.md#the-surviving-graph-and-the-quantifiers)
applies to G itself. Pass to a subsequence with this limit. All
fixed neighborhoods miss losses in the limit. A bounded component
would need a loss since H is connected and growing, so the limit
is infinite. The proof by splitting and counting marked directions
works componentwise, and yields a unimodular dyadic-free, one-ended,
3-connected graph almost surely. Here and below take just the
connected component of the root in a local limit.

For every fixed integer l, this limit has a simple even cycle of
length ≥l. Take two vertices at distance at least max(2,l) and
three internally disjoint paths between them. For clarity, finite
Menger suffices in a locally finite 3-connected graph. Start with
one finite path. For every one of its internal sites choose a
finite path avoiding it. For every pair made of that first site
and an internal site of the corresponding new path, add a path
avoiding both. In this finite union no two sites other than the
ends separate the ends. Two of the three paths supplied by Menger
have the same parity. They close a simple even cycle.

For each l some fixed-radius ball therefore witnesses such a cycle
with probability greater than 1/2. In G a positive fraction of
roots qualify eventually. Select disjoint witness balls greedily.
At bounded degree this yields a packing of even cycles of length ≥l
and total order at least \(c_l n\) for some \(c_l>0\). Taking
\(L\to\infty\) sufficiently slowly, a packing maximizing total order
among those of vertex-disjoint even cycles of length ≥L satisfies
\[
                 m\to\infty,\qquad z=o(m),\qquad q\le m/L=o(m), \tag{2}
\]
where m is total order and q is the number of cycles. Indeed use
each l only after the packing guarantee holds, \(c_l n\ge l\)
and \(z/(c_l n)\le1/l\). Write A for the union of the rim sites,
and orient each rim arbitrarily.

## Escape relative to the union

Write \(p_R\) for the maximum number of vertex-disjoint simple
paths with distinct ends in A, interiors off A, each reaching
G-distance ≥R from A. Ends count in disjointness. Then
\[
               \lim_{R\to\infty}\limsup p_R/m=0.              \tag{3}
\]
Indeed, otherwise for some fixed ρ>0 and \(r\to\infty\) there are,
along a subsequence, at least ρm disjoint such paths for R=r.
Choose \(b\to\infty\) with \(\Delta^b=o(r)\). Use the
[simultaneous three-fan proof](patch_fans.md) for the set A, with
one step of two. We specify the only change to its packing proof.
The flow and near-minimizer arguments use only that \(|A|\ge3\).
After deleting \(R_2\), keep **all** components meeting A. There
are at most q, every surviving ear stays, their total order is
\(\Omega(mr)\), and all losses still lie among the original losses
and \(\partial R_2\). Thus the uniform-root argument applies to
their union just as above. The distance exclusions and thinning of
joint links are unchanged. The final single-path choice of two
same-color links is unnecessary.

Consequently at least cm disjoint patches of bounded order K have
three private links each to distinct sites of A, each link of
length at least b. Take each pair of links in a patch and use its
two internal passages differing by two. This gives ear prices
p and p+2, \(p\ge2b\), with the largest p in a patch at most the
sum of the other two plus K. A patch can be used for only one
pair at a time. The [packing estimate](fan_packing.md) gives
\[
             cm\le O(m/L+m b^{-2/9}\log^{14/3}(2b))=o(m),
\]
a contradiction.

## A limit seen from the rims

Root uniformly on A. Pass diagonally to retain all cut flags below for a sequence of positive tolerances decreasing to zero. In any such subsequential limit the decoration
becomes a union of oriented double rays since \(L\to\infty\).
We claim that the connected limit has just one such line, has
one end, and satisfies all the hypotheses of the
[ambient interpolation theorem](ambient_tiles.md) with mean
speed strictly less than 1/2.

Here are the details of adapting the [escape proof](escape_paths.md)
with [the local tests removed](minor_escape.md#stronger-statement-for-paths-without-minor-exclusion).

* For each small α>0 choose R so that \(p_R\le\alpha m\)
  eventually. Apply the cited Thomas–Yoo transversal for A–B–A
  paths with B the sites at distance ≥R. The set A in that
  statement need not be connected. Restore sites of A in the
  transversal with just their rim edges, so no surviving excursion
  visiting B can use them. Discard components missing A and remove
  the maximal regions off A with one outside neighbor. As in the
  path proof, each such region contains a lost site and the new
  loss can be charged there. A site off A with no two independent
  arms to distinct sites of A would be in such a region by Menger.
  Thus all retained sites are at original distance <R. Total
  order is \(O_{\Delta,R}(m)\), with \(O_\Delta(\alpha m)+o(m)\)
  losses, since the repairs before cleaning touch at most a bounded
  number of neighbors per transversal site.
* The same splitting within those portions, with α fixed first,
  gives bounded pieces and \(O_\Delta(\alpha m)+o(m)\) marks.
  The cost and the argument charging any three infinite directions
  to marks are additive over components. The double count for
  transport between line sites chooses a uniform member of A.
  It includes **all** lines, also those on different rims.
  Fixed neighborhoods miss host losses by (2). The transfer of
  finite sets, the absence of finite regions behind at most two
  sites, at most two ends overall and at most two ends of every
  component off the lines now follow exactly as in the escape proof.
  The arguments for the absence of a cut vertex and uniqueness of
  the line use these properties, transport and the small local cut
  probabilities. They do not require the approximating lines to
  belong to a common path.
* If a finite line section had a longer substitute missing the
  rest of the line, some bounded test would have positive limiting
  probability. The test checks the actual section and prohibits
  other sites of **all** rims in the substitute. In the finite
  graphs we can thin to a linear number of disjoint bounded
  witnesses by bounded degree. An even gain improves one rim.
  Otherwise since \(q=o(m)\) two witnesses lie on the **same**
  rim. Simultaneous replacement of their disjoint sections makes
  one longer even simple cycle, still disjoint from the other
  rims. Both outcomes contradict maximality. The single-line
  two-ended case is now excluded by the same local lengthening
  theorem. The [sparse ends argument](sparse_ends.md) with the
  [marked comparison](minor_escape.md) gives \(v<1/2\) almost
  surely. In particular the mean is strictly below 1/2.

## Getting one actual cycle

Forget all auxiliary cut flags. We explain the choice of a single rim. Averaging the savings over
a disconnected union would not produce the required simple cycle.

Open each rim C at an arbitrary edge \(e_C\), forming an oriented
path in \(G-e_C\), with all other decorations forgotten. Let
\(\nu_C\) be the law rooted uniformly on the sites of that path.
Select C with probability \(|C|/m\). By bounded degree, on a
further subsequence these random probability measures converge in
distribution to a law Q on probability measures on rooted decorated
graphs. These spaces are compact metrizable in the local and weak
topologies. The barycenter of Q is the preceding line-rooted limit
law. For each fixed viewing radius the chance to see an opening
endpoint is \(O_\Delta(q/m)\) with a radius-dependent constant.
The chance of seeing another rim also tends to zero. Indeed for
any fixed order window the event that some visible decorated site
is not in that window has a local test. In the limit its probability
goes to zero as the window grows by uniqueness of the line. A
different rim always lies outside the window.

Almost every measure under Q therefore gives full measure to the
properties just proved, including \(v<1/2\). These are measurable
properties, tested by countable limits of finite conditions.
Stationarity of each selected law follows separately. Every point
of the support of Q is a subsequential limit of individual
\(\nu_C\)'s, by weak convergence on open neighborhoods and a
diagonal choice. Each such limit is stationary by counting the
one-step shifts on the individual paths, which have diverging
lengths. Choose a support point with the full-measure properties.
Its own mean speed is strictly below 1/2.

Apply [finite ambient interpolation](ambient_tiles.md#costs-and-exactness)
to **that subsequence of individual paths**, of lengths
\(a=|C|-1\). For fixed small ε, it supplies every odd length
from \((\mathbb E v+\varepsilon)a\) to \((1-\varepsilon)a\).
Choose ε so the lower coefficient is less than half the upper.
Taking the largest power of two \(D\le (1-\varepsilon)a+1\)
gives the length \(D-1\). The edge \(e_C\) was deleted. Restoring
it closes a physical simple cycle of length D in G. This final
path need not respect any of the other rims. This contradiction
proves (1).

[Independent review](linear_review.md) checks the new transfer,
including the selection of an individual rim. This argument and
its dependencies are written mathematics, without a certified
explicit C or a Lean proof.
