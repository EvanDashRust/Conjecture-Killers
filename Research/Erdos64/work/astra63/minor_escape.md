# Exact cycle lengths beyond the local comparison tests

A dyadic means \(2^j\) with integer \(j\ge2\), and all cycles
and paths here are simple with their original physical edge counts.

**Theorem.** Fix integers Δ,h. Every sufficiently large finite
simple **3-connected** graph of maximum degree at most Δ with
no \(K_h\) minor contains a dyadic cycle. More generally, if
3-connected dyadic-free graphs of bounded degree have unbounded
order then, writing m+1 for the longest even cycle length, on
all sufficiently large members their Euler genus is at least
\(c_\Delta m\). Even after deleting \(o(m)\) edges or vertices
their clique minor orders tend to infinity along any sequence
with order tending to infinity.

The positive result has no dependence on the one-defect minimum,
on smaller instances passing #64, or on closing a finite list
of marked-root cases. The threshold is ineffective. It gives no
conclusion at a particular finite order, and neither bounded degree,
minor exclusion nor 3-connectivity may be presumed in #64.
This is a written proof with a long chain of written dependencies,
without a Lean formalization. See the [independent review of the
deduction](minor_escape_review.md) for two shorter arguments
available in the fixed-minor case.

## Stronger statement for paths, without minor exclusion

Use the setting of [escaping paths](escape_paths.md) with **both
local comparison tests removed**. Explicitly, take any sequence
of finite simple dyadic-free graphs G of maximum degree at most Δ
inside 3-connected hosts H, with paths P of length m tending
to infinity. Require P to be longest between its ends in its
own parity and require \(z=o(m)\) sites of G to be missing
incidences of H. Write \(p_R\) for the maximum number of
mutually vertex-disjoint P-ears, including tips in disjointness,
each visiting a site at **graph distance** at least R from P in G.
If
\[
             \lim_{R\to\infty}\limsup p_R/m=0,                \tag{E}
\]
then some \(\gamma>0\) works as follows. For every sufficiently
small fixed \(\eta>0\), eventually all lengths of the parity of m
in
\[
                 [(1/2-\gamma)m,(1-\eta)m]
\]
occur between those ends, retaining any prescribed \(o(m)\)
vertices or edges of P. Thus for any positive \(r=o(m)\) with
\(m+r\) even one can hit \(D-r\) with D dyadic. Take the largest
dyadic at most \((1-\eta)m+r\), with \(\eta<2\gamma\).
Closing requires an actual compatible return. Nothing in this
statement counts a projection or a walk as a cycle.

## Removing the tests

Here are the changes to the proofs. Use the [marked detour
bound](marked_detour.md) for **every** finite connected square-free
subgraph X of a 3-connected host with its own loss count w.
For distinct endpoints
\[
                  b_X\ge 2d_X-7-6w .                         \tag{M}
\]
Always measure losses relative to the original host.

1. The [partition](geodesic_partition.md) and [geodesic
   isolation](geodesic_isolation.md) require no order hypothesis.
   In the latter's grid take R=2. For partition tolerance α use
   minimum length at least \(\max(100,1/\alpha)\). A surviving
   section of length l has at most \(\alpha l\) losses, hence
   maximum increment at least \((1-13\alpha)l\) by (M).
   The [local gcd test and bounded sum](geodesic_integers.md)
   have unchanged hypotheses. They give all even increments
   from a bounded threshold to within a bounded error of the sum
   of the retained maxima of the increments. Thus the grid proof
   goes through with an \(O(\alpha d)\) error, including when
   the menus are summed separately on each of \(o(d)\) intervals
   (one bounded error per interval). Use α as small as needed.

2. The [strict margin](geodesic_margin.md) now holds without the
   hereditary site comparison. In a proposed violation with
   \(z\le C d^{1-\delta}\), (M) gives \(b=2d+o(d)\). Use step 1
   in both local tests. In the repeated deletion argument write k
   for the **number of incidences** of the current W with P and r
   for its other losses. In the [tail comparison](exterior_mesh.md#tails)
   take just the indicated component with the attachment and the
   fixed label as terminals and all its edges to those terminals.
   Every lost site is one of these two, one of the r, or incident
   to a label. Its simple terminal paths are precisely the tails
   for that component and fixed label. Thus (M) works with
   \(h=1+\varepsilon L+20(k+r+2)\), including single edges.
   This only changes the fixed constant in the smallness choice
   since \(k=o(L)\) in the two-limit estimate. The final
   [finite mean passage argument](geodesic_margin.md#two-ends-and-finite-mean-passages)
   already avoids the earlier finite tests.

3. In [cluster separation](cluster_separator.md) use (M) on F
   and on the two outer pieces. Each has \(o(n)\) sites losing
   incidences of H, so these comparisons cost \(o(n)\) in total.
   The middle piece has the stronger power saving there, so step 2
   applies. This removes every site test from that proof, including
   on F itself. Consequently the [sparse ends proof](sparse_ends.md)
   only needs the stated realization of finite connected induced
   sets in 3-connected hosts, with losses at their actual boundary.
   It gives \(v<1/2\) almost surely under those remaining hypotheses.

4. For the [escape proof](escape_paths.md) pass to the same local
   limits at uniform path sites. Every fixed ball transfers including
   the incidences of its interior and misses all losses almost surely.
   Thus the finite realizations in step 3 exist by transferring a
   sufficiently large ball. There is no nonempty finite set behind
   at most two sites, by 3-connectivity and the surviving distant
   path sites. There is no dyadic. The construction of finite
   portions uses the transversal for paths through the remote set,
   then the [physical expander argument](../shore_push/PeripheralExpanderAdjustment.md)
   and finite counting as there. None of these uses either test.

5. In the two-ended case use the [line-rooted guard
   estimates](line_root_two_ends.md#what-is-integrable) and the
   [argument with no finite regions behind two sites](geodesic_isolation.md#applying-the-line-results-with-these-hypotheses).
   For three longitudinal tracks there is no nontrivial finite
   two-pole expansion, so the local expansion hypothesis is
   vacuous. For just two tracks use the
   [finite cells](../shore_push/VertexPairStripCells.md)
   between separated pair hulls. The [unmarked cell
   argument](one_hub.md#unmarked-components) gives a bounded
   recurrent band with a through menu of difference gcd one or
   two. Use the physical tree caps on that type and minimum
   through totals elsewhere. With two lines those through totals
   are integrable by the line passages. With a single locally
   longest line they are integrable by the extension to outer
   hulls in [the two-track calculation](line_root_two_ends.md#two-tracks-without-a-bound-on-finite-components).
   This is the same stationary sum and parity closing, without
   invoking a comparison for attached two-poles. In particular,
   one does not assert that the old two-site test holds in the
   limit. Its uses have been bypassed.

6. The [one-ended line argument](line_root_one_end.md) and
   [ambient interpolation](ambient_tiles.md) use neither test.
   As in the escape proof, a local lengthening even of opposite
   parity gives two disjoint occurrences in the approximants and
   an even lengthening. Thus the only surviving case has one
   locally longest line and one end, with at most two ends in
   each exterior component. Step 3 applies. Compactness and upper
   semicontinuity of the expected speed give the stated uniform
   slack along the sequence as in that proof.

This proves the stronger path statement. The single fixed-degree
hypothesis throughout is on G. At any invocation on a smaller
piece use a subgraph of G, so host degree need not be bounded.

## From paths to the graph statement

Take a 3-connected graph H with longest even cycle length m+1.
Such a cycle exists and m tends to infinity with the order at
bounded degree. Indeed diameter tends to infinity and three
internally disjoint paths between two distant sites have two
with the same parity. Their union is an even cycle of length
at least twice the diameter. Open a longest even cycle at one
edge and delete the edge, obtaining G with at most two losses
and a longest odd path P **between its specified ends**. A longer
odd path would close to a longer even cycle in H.

On any dyadic-free sequence, (E) would give \(D-1\) between the
neighbors across the deleted edge, impossible. By [the tripod
minor argument](minor_tripods.md), \(p_R=O_{\Delta,h}(1+m/R+z)\)
in the minor-excluded class, which gives (E). The same deduction
holds if \(o(m)\) vertices or edges must first be deleted for
minor exclusion, or if Euler genus is \(o(m)\) after such edits.
These edits concern only the minor calculation. The path theorem
is applied to G before the edits. If there were no uniform
positive lower bound on the genus ratio for large dyadic-free
graphs of degree at most Δ, a sequence with ratio tending to
zero would contradict this deduction. This proves the claims.

## Remaining obstruction

In any putative sequence of growing 3-connected bounded-degree
counterexamples, one can pass to a subsequence with a fixed
\(\rho>0\) and \(R\to\infty\), arbitrarily slowly, such that at
least \(\rho m\) disjoint ears reach distance R. The tripod
argument gives a simple bipartite graph of minimum degree
\(\Omega_{\Delta,\rho}(R)\) on ordered intervals of at most R
path sites. Its edges lift to mutually disjoint ears of length
at least R and at most their index spans. They can turn within
the bins. A cycle there has **no prescribed physical length**.
It remains to rule this configuration out or use the available
turns and passages to force an exact length. Other issues in #64
include finite exceptions, unbounded degrees and low connectivity.
