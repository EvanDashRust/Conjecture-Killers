# Audit of the two-cut chain arguments

**Verdict.** The physical chain and amplification applications pass.
The corrected abstract rung lemma now includes the missing lower bound on nonunit prices. I also obtain
a stronger chain theorem from a weaker local assumption than a single
step of one or two. The new proof is in three short notes.

* [Signed comparisons](signed_two.md) proves that two signed differences
  of attainable paired totals can sum to two under the assumptions of
  paired_shore.md. The root and movable-root arguments are supplied
  directly. The same 64 local words are checked in check_chain.py, using
  nonexistence of small changes between **any two** realized increments.
* [Marked caps](marker_lift.md) gives a version of the two-mark
  classification with this two-comparison conclusion. It includes the
  three-edge criterion, the handling of genuine expansions, and a
  self-contained aligned count.
* [Clock bound](chain_bound.md) proves that a dyadic-free chain of
  connected layers of orders at most \(B\), with the two-comparison
  property in each layer, has \(O(B\log B)\) layers. If the maximum
  total clock of an inactive run is \(G\), the full length is
  \(O(B(B+G))\) and only \(O(B\log(B+G))\) layers can be active.
  A one- or two-step on each layer suffices.

## Scope and lifting checks

The original draft about arbitrary positive prices in pocket_amplification.md
does not justify discarding the price-two case. The singleton
\(A_i=\{2\}\) has \(A_i+A_i=\{4\}\), yet the unique retained price
is neither a unit nor a power at least four. Require all nonunit prices
to be at least three, or require that no single retained price is two.
This is automatic in the cubic application, where a nonbare rung uses
two attaching edges and a path between **distinct** internal ports.
No counterexample to the unrestricted numerical conclusion is asserted.

The failed first test gives a ring construction because the chosen
integer \(r\) lies strictly between \(D/(d+1)\) and \(2D/(2d+1)\).
The second test gives three copies with two new endpoints. Each internal
bridge of the shore separates its ports, so it lies on a crossing cycle.
The relevant strict decrease threshold for the first construction is
the order of its ring, bounded by \((4M-1)M\), not merely \(M\).
The three-copy threshold is \(3B+2\). The minimum-core examples are
conditional on finding the hypothesized failed test.

Ambient 3-edge-connectivity alone gives the lower cut condition on sets
avoiding the four ports. It need not give internal 2-connectivity of a
four-shore. For example, expand adjacent vertices of a 3-edge-connected
simple cubic graph into triangles, one external incidence per corner.
The union of the two triangles joined by their one connecting edge
has four distinct ports and a bridge. Grouping its ports by triangle
precludes a two-path crossing. The ambient graph is still
3-edge-connected. A cut splitting one triangle costs two internal
edges and must cost at least one more since the base minus its vertex
is connected. Two split triangles already cost four. This example
concerns connectivity only. The stronger small-set cost hypothesis in
bounded_four_assembly.md does exclude this defect.

Conversely, internal 2-connectivity of a layer itself is unnecessary
when the capped cubic graph is bridgeless and both markers are retained
as distinct **labels**. The unmarked part of a recursive cap might even
be disconnected. If the two markers form a cut, vary an actual
unmarked side and keep its opposite fixed. A three-cut containing both
marks can leave a bridge after their removal, so the paired-shore lemma
cannot simply be invoked on that deletion. The separate three-cut
argument avoids this. A mark never contributes a physical edge or
unit price at a through passage. A double contact shared by the two
sides of a layer gives a trivial path and the other path avoids its
vertex. Coincident pairs give two trivial paths from a marked digon.

## What the strengthening changes

In bounded_four_assembly.md the original residue argument does give
its claimed \(O(B^3)\) chain bound from individual gcd data. The
\(O(B\log B)\) version uses the additional local conclusion about
two signed differences. It improves the chain ingredient independently
of the separate strict-margin and logical-block arguments. It does not
claim that every individual layer has an actual unit or two-unit gap.

In connected_two_cuts.md the clock formula and the protection of the
two cap layers are correct. A chain of inactive ladders has cost twice
the number of rung positions. Without the three-copy alternative this
cost is \(O(B)\) by the aligned count, giving \(O(B^2)\) total layers.
The improvement to \(O(B\log B)\) applies to all layers if each one
separately meets the paired-shore hypotheses. No connectivity of the
outer two shores is used as a substitute for the internal caps.

The bounded-mean argument in mean_connected_layers.md also tolerates
two signed comparisons. Choose them only at the selected active layers
of orders at most \(J\), pairing consecutive occurrences of the same
first change globally before defining the clock. Every selected interval
loses at most \(4J+2\) positions to unmatched or boundary-straddling
pairs. Its \(100u\) selected interior positions with \(u\ge4J+8\)
still cover the required adjustment through \(11u\). The many large
intervening costs must stay in the clock.

Only the two requested work directories were consulted. The original
external fixed-pair, movable-root, two-mark step and aligned-count
references were outside them. The new proof establishes the stated
variant without those references. The exact assertion of a **single**
step in the external two-mark theorem has not been independently
verified here. No search over host orders was used.
