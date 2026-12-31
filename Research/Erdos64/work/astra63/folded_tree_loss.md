# Tree loss for an arbitrary set of actual labels

31 December 2026 UTC. A degree-free variant of [the two-hub
argument](two_hub_trees.md). It gives a stronger charge on the
remaining core, with a weaker connectivity assertion for a newly
constructed small graph. This is a written argument at arbitrary
order.

## 1. Result

Let \(H\) be a finite simple 3-connected dyadic-free graph. Take
any nonempty set \(Y\) of labels and put \(F=H-Y\). In \(F\)
allow any pairwise disjoint connected open decorations of order
at most a fixed integer \(B\ge1\). Each has just one exterior
neighbor in \(F\), outside the union of the open decorations.
Let the retained graph \(R\) be \(F\) minus their open sets.

For a nonempty connected \(W\subset F\) with at most one exterior
neighbor in \(F\), take all edges of \(H\) meeting \(W\). Identify
all exterior sites of this subgraph into one fresh vertex. Call
the result successful if the identification has no duplicate edge
and the graph has no dyadic cycle. In this case all interior sites
retain degree at least three. The fresh site has degree at least
three as well, by 3-edge-connectivity of \(H\) and \(Y\ne\varnothing\).
In particular it is a **literal finite counterexample of minimum
degree three**. When \(H[W]\) is 2-connected, the new graph is
even 3-connected. With its fresh site deleted this follows from
2-connectivity of \(H[W]\), and when that site survives any
remaining component can reach it by following a path out of \(W\)
in the original host after the at most two deletions.

There are constants \(K,C\) depending only on B such that
\[
                           |H|\le C(|Y|+\rho+s_K),               \tag{1}
\]
where \(\rho\) is the cycle rank of \(R\) and \(s_K\) is the
maximum number of disjoint successful open sets \(W\) of order
at most K. In fact if a feedback vertex set \(Z\) of \(R\) is
used, (1) holds with \(Y\cup Z\) as the label set, zero rank
charge and the open sets evaluated off that enlarged label set.
No degree or uniform integrability assumption is made.

At a least-order **unrestricted** counterexample, none of the
successes are possible once \(|H|>K+1\). A comparison at the
3-connected minimum alone would not justify excluding all
successes. Section 3 below spells out the treatment of disconnected
residual graphs and anchors of arbitrarily high degree.

## 2. A fixed price cutoff

Use \(b=B+1,\ h=200(b+1)\), and the integer bounds
\[
      M_0=1+B(B+1),\qquad
      M_{j+1}=M_0+(M_j+1)M_j,\qquad
      K=(h+2)(M_h+1).
\]
For each power \(D\in[2,4K]\) take a maximal family of paths of
length D between distinct labels with pairwise disjoint open parts
in F. Label endpoints can be shared. The projection on \(Y\) is
simple since a parallel pair gives a cycle of length \(2D\).
Any dyadic in it would lift to one with multiplier D in the
original graph. Thus the number is \(O(|Y|)\) at each D by
[Liu and Montgomery](https://arxiv.org/abs/2010.15802).
Put the union of all open parts into \(S\), of size \(O_B(|Y|)\).
This is a hit on the paths themselves. We take **no neighborhoods**
of \(S\).

Every connected nonempty \(W\) of size at most K avoiding S with
only one exterior neighbor \(v\) in F is successful or has a
simple \(v\)-to-label path of power cost at least two, with its
whole interior in \(W\). Indeed two labels meeting one site of
\(W\) are already excluded by the test at two, and a duplicate
with \(v\) gives a power path of length two. Any new dyadic
after identification opens between different exterior sites.
Two labels are excluded by the choice of S. The only remaining
possibility is the asserted power. If \(W\) has no exterior
neighbor in F it must be successful under these same hypotheses.

For a path in \(F-S\) with direct label incidences or private
candidate arms avoiding S, a chosen power per arm, including a
unit direct incidence, gives both injections \(i\mapsto i\pm p_i\)
whenever its order with all the arms is at most K. To verify this,
an equality \(i+p_i=j+p_j,\ i<j\), gives price \(2p_i\) since
\(p_i>p_j\). It either closes physically or contradicts the hit
at \(2p_i\). Reverse for the other sign. The same argument forbids
a dyadic difference of opposite coordinates in the correct order.
Consequently the path test (5) of [the two-hub note](two_hub_trees.md)
applies with no replication needed. It only uses the price bound
\(\min(i,m-i)+b\) there. All tests here are of cost below \(4K\).

## 3. Counting the remaining forest

Take a spanning forest in \(R\), anchor both ends of all omitted
edges, and anchor the sites of S and of one maximum family of
\(s_K\) successful open sets, using the joint for a decoration
site. There are \(O_B(|Y|+\rho+s_K)\) anchored sites. Denote
this set by A, before any rooting. A child or decoration with
no anchored representative and order at most K has its actual
power arm from §2 whenever it has one exterior neighbor in F.

At any site \(v\) outside A, the number of its anchor-free
decorations is at most \(B+1\). Indeed the power arms to labels
have costs at most \(B+1\), and two equal costs give a dyadic
cycle or a hit at their doubled cost, since the joint also
avoids S. This gives \(M_0\) as a bound on its order with these
decorations. Likewise an anchor-free rooted descendant subtree
of height at most \(j\le h\), including all its decorations,
has order at most \(M_j\). Its child subtrees are full connected
open sets with just one exterior neighbor in F and order at most
\(M_{j-1}\), so their power prices must be distinct and bounded
by \(M_{j-1}+1\). The subtree root itself need have no exterior
neighbor for this induction.

First consider a forest component with no anchor at all. Root it
arbitrarily. If its height is below \(h\), then with its
decorations it is a bounded entire component of F, which must be
successful by §2, impossible by maximality. Otherwise take a
site of descendant height exactly h. Its whole subtree with its
decorations has order at most \(M_h\). There is just one possible
forested boundary site besides the labels, the top. Take the
diameter in the bare tree, dropping from service its endpoints
and the projection of the top. Every other diameter site has
a direct label incidence or a full off-diameter child side or
decoration, by its actual degree. This side can be taken in
either tree direction since it avoids the top. It is bounded by
K and misses all anchors. Its arm length obeys the diameter
price bound as in the two-hub proof. The path test now contradicts
diameter at least h.

Each forest component thus has a root in A. Keep all ancestors
of A and all sites of descendant height at least h. This core
has no nonanchor leaf, since such a leaf would give the same
height-h test. It has no run of \(h+1\) consecutive nonanchor
sites with a single core child. The segment with all its
off-core children and decorations has order at most K and at
most two boundary sites, the top and bottom. Its diameter test
again has at most four unserviced positions. This proves that
the core has \(O_B(|A|)\) sites, by counting leaves, branching
sites and the bounded unary runs.

At nonanchor sites, all off-core subtrees and decorations together
have bounded order by the same distinct-power test. At the
anchors themselves we need a **joint** count. Every off-core
child subtree at an anchor is anchor-free with one outside
neighbor in F, as are decorations there containing neither a
site of S nor a selected successful open site. Their prices are
at most \(M_h+1\). At each price the actual paths from A to
\(Y\) have disjoint interiors outside \(A\cup Y\), irrespective
of the degrees of the anchors. Project on \(A\cup Y\) as in
§2. This charges \(O_B(|A|+|Y|)\) such branches, each of
bounded order. Decorations containing sites of S or selected
open sites contribute at most \(B(|S|+Ks_K)\) sites. This proves
(1).

For the feedback vertex version, move Z to the labels. Each
decoration touching a new label now forms a separate component
of bounded order and may simply be kept as a component. Its
possible cycles are not charged. If this component meets S or
a selected open set, its whole order is charged to that site
as before. Otherwise it is a bounded whole component and is
successful by §2. The remaining forest has exactly the hypotheses
used above, proving the variant.

The result does not make the full terminal graph a minor with
prescribed lengths. Successful identifications give separate
graphs, and every path used to refute a failed identification
retains its actual label endpoint.
