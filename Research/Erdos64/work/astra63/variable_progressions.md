# Arbitrary prescribed numbers of terms as a function of the step

A dyadic is a power of two at least four. Lengths count
edges on finite simple paths or cycles. Use the
[one-defect minimum](terminal_comparison.md) \(N\),
with infinity allowed.

**Theorem.** Let \(f:\mathbb N_{>0}\to\mathbb N_{>0}\)
be **any** function. For sufficiently large order,
every connected dyadic-free graph \(X\) below \(N\)
with two distinct specified terminals of degree at least
two, all other degrees at least three, has the following
property for some positive integer \(s\). Among its simple
terminal lengths there are
\[
                  f(s)+1\ \text{terms in steps of }2s
\]
of **each parity**, with the same \(s\). There is no upper
degree bound. The step parameter can be bounded in terms
of \(f\). The two starts are uncontrolled.

Equivalently for each \(f\) there are constants \(M,H\)
such that for such a terminal graph of order at least
\(M\), **without** the order restriction, either the runs
occur for some \(s\le H\), or there is an actual
one-defect witness of order at most \(M\). For this
formulation in the case \(N<\infty\) one can just take
\(M\ge N\). The argument below uses comparisons only
in the order range where they are justified. No
effective threshold is claimed.

In particular at sufficiently large minimum order
there is such an **even** run through the defect, or
through any specified edge in the cubic branch.
This follows by deleting the defect and closing the
even terminal paths through it. In the cubic case
one can already take \(s=1\) by the
[bounded-degree result](terminal_progressions.md).
By taking \(f\) rapidly growing, the step can be
required to be small compared with the number of
terms. The run need not even have the right residue
modulo \(2s\) to meet any large dyadic. This last
issue is absent when \(s=1\), but the position of
the run is still a problem.

## Reducing to growing rigid skeletons

It is enough to prove the following subsequence
assertion. Along any growing sequence of the terminal
graphs below \(N\) there is a subsequence and a fixed
\(s\) on which the maximum number of terms available
in **both** parities at step \(2s\) tends to infinity.
Otherwise stated, if the theorem with bounds fails,
for each \(i\) take an example of order at least \(i\)
failing the required simultaneous runs for every
\(s\le i\). Such a sequence contradicts the assertion.

Suppose the subsequence assertion fails. For each
fixed \(s\) the simultaneous count is then bounded
along the whole contrary sequence, by a bound that
can depend on \(s\). Use the
[terminal decompositions](terminal_progressions.md#assembling-the-finite-graph).
Arbitrarily many blocks give arbitrarily many unit
changes by [the unit lemma](unit_passage.md), so
a nonbridge block must grow. Both runs in any piece
lift to both in the whole by fixed choices in all
other parts. The two parities may be interchanged.
Bounded rigid orders are impossible by the same
bounded menu and aligned-tree arguments as there.

As in [the bounded substitution reduction](marked_skeleton_limit.md#why-a-lowest-dense-node-has-bounded-substitutions),
it suffices to consider growing rigid skeletons with
either at most two nonbare children or uniformly bounded
substitutions. In detail, if a growing skeleton has
at least three nonbare children and an unbounded child,
pass to a growing such child. Its independent step
count \(r\) in that reduction is bounded since any
nonbare child can be accompanied by another one and
arbitrarily many steps would give long runs of step
two of both parities. A growing nonbridge block in
that child is again a contrary sequence, with bounded
\(r\). Among such sequences minimize the uniform
bound on \(r\). Another growing child with two or
more nonbare siblings would strictly decrease the
bound, an impossibility. This reduction uses the
bound for \(s=1\) for the descent, and passes
failure at every other fixed \(s\) by lifting.

Pass to a growing rigid skeleton \(R\) opened at
the parent \(e=ab\). No cycle through \(e\) uses
unboundedly many nonbare links, since each such
link supplies a unit change. Thus in the bounded
substitution case all cycles have a bounded number
of marked links by the richer-arc argument.
For this case with at least one nonbare link take
the [dense reduction](dense_hub_progressions.md)
with a short cycle \(Z\) through \(e\) and a fixed
nonbare link. For all other cases take the
[sparse reduction](hub_progressions.md), marking \(e\)
and the at most two nonbare links exceptional.
Short cycles \(Z\) through \(e\) are available with
each parity on \(Z-e\), using the
[attainability argument](terminal_progressions.md#assembling-the-finite-graph).
One may freeze different lengths on the exceptional
links for the two parities.

## Simultaneous use of the reductions

In the sparse case include **both** short cycles
in the initial deleted set, along with all exceptional
endpoints. The sum of their orders is still sublinear.
Use the nested-set construction off this union.
A successful rerouting argument applies separately
to either cycle. In particular a long enough chain
of nested sets gives both desired parities at step
two. The guards, feet and physical step constructions
inside the first set need no choices on exceptional
edges. The outer connection and parity adjustment
are made separately for each prescribed cycle.
Likewise the [small connected subgraphs](compact_spine.md)
can be built for either prescription. The same enlarged
hub set suffices. In the dense case one cycle is
enough, as a retained unit change gives both parities.

Use the bound for step two and the two reductions.
At each sampling, positive probability of an unflagged
component, or a flagged component with three disjoint
rays and change gcd one or two, would give the forbidden
runs. The case of two rays with gcd one or two is also
excluded by [one escape at actual hub ends](compact_spine.md#using-one-escape-at-the-actual-hub).
If the finite groups can be made arbitrarily large,
sample again inside one with a spare group in the
surrounding layer. The nested-set bounds force a stage
with uniformly bounded group orders, just as in the
two reductions. Thus we may take a flagged limit with
a bare one-ended infinite block \(B\), bounded groups,
and change gcd \(g\) different from one and two.

## Use a finite positive gcd at its own step

By [large congruent pieces](large_congruent.md) exact
preservation on double rays is impossible, so \(g>2\).
Condition on a fixed such value of positive probability
and one of the two ray cases. A finite set of actual
changes has gcd \(g\). In the extension constructions
using independent changes, the Bézout batching argument
therefore gives arbitrarily long progressions of step
\(g\). Put
\[
                       2s=\operatorname{lcm}(2,g).
\]
For odd \(g\) keep either parity as needed in a longer
progression. For even \(g\), \(B\) is bipartite by the
[odd cycle escape argument](one_end_marks.md#removing-the-extension-requirement-at-small-gcd).

If there are three disjoint rays, use the
[three-region construction](hub_progressions.md#handling-every-vertex-as-a-potential-entrance).
For each pair the same construction gives the new
step, with parity the sum of the bipartition colors
for even \(g\). For odd \(g\) use zero colors and
select the even terms after the final extension.
The three-link arguments work unchanged, since
they require only a common step and the binary
color rule in the sparse case. Retaining the nonbare
link in the dense case gives two runs of opposite
parities, without claiming they interlace into a
full interval at this step.

If there are only two disjoint rays, use
[the finite configuration with five tips](compact_spine.md#a-finite-configuration).
When \(g\) is even the proof of two starting arms
of opposite color values uses just bipartiteness,
two rays and the bounded comparisons, so still holds.
Their extension with a single escape now gives a
long run of each of the two parities at step \(g\),
possibly starting far apart. For odd \(g\) a
single starting incidence gives both parities at
step \(2g\). Thus every selected approach carries
a long run at the new step. If one actual hub can
use both designated approaches in a configuration,
it gets both parities there.

In the [final routing](compact_spine.md#routing-to-the-short-cycle),
the arguments using three approaches require one
long run on at least two of them. This preserves
a prescribed parity by the tree labels or retains
the unit change. The case using just two approaches
needed the full interval at one hub only to supply
both parities after adding a fixed length. The two
new runs suffice. All contacts are actual incidences
in the finite skeletons. As in that proof the
finite configuration for each fixed number of
terms transfers with positive probability, hence
occurs eventually along the subsequence off the
small connecting subgraphs. The two sparse reroutings
are separate and need not coexist disjointly.

Thus both parities have unbounded simultaneous
counts along a subsequence at this **fixed** step
\(2s\), the final contradiction. No restriction
on the original maximum degree has been used.
