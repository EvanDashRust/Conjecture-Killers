# A first locally longest line already gives a contradiction

Assume X is finite simple and dyadic-free, and Z a set of sites.
Use (T3) of [localization](t3_localization.md) off Z and (T1)
there through all fixed orders eventually. That is, the excluded
one-defect graph may lose one vertex for the embedding and
the test threshold tends to infinity. In particular on sequences
of growing order one may use T1 below the order of X.
All lengths count physical edges.

**Theorem.** There is no sequence with a disjoint system of paths
on \(m\to\infty\) sites, \(o(m)\) paths, \(|Z|=o(m)\),
local longestness and localization (L) for every fixed tolerance.
Local longestness has the meaning in the
[common limit argument](line_closure.md#a-common-limit-argument).
In particular one may forbid another \(o(m)\) sites in testing
substitutions. The localization required here only refers to
the designated paths. No closure of the finite family under
restriction to long exterior paths, no second localization,
degree bound or restriction on the number of three-contact sets
is needed.

Two consequences are worth separating.

1. For every \(\epsilon>0\) some \(K,C\) suffice so that, under
   the above tests through order K,
   \[
           m\le\epsilon |X|+C(h+|Z|)
   \]
   for **every** system of h disjoint paths. Otherwise maximize
   its total order with at most h paths along a contrary sequence
   with both constants tending to infinity. All of X works in
   (L) with one constant \(1/\epsilon\). This also bounds the
   number of sites covered by disjoint paths of growing minimum
   length by \(o(|X|)\) if \(|Z|=o(|X|)\).
2. In particular, in a putative sequence of increasingly large
   examples satisfying the tests and damage condition, an optimal
   system with \(h+|Z|=o(m)\) must fail (L) along some subsequence.
   This does **not** bound m by a multiple of \(h+|Z|\).
   The density conclusion in [the three-contact theorem](t3_density.md)
   uses an additional argument for (L).

## Physical hypotheses of the two weighted estimates

Here we detail the comparison issues for this application, since
a physical theorem assuming \(|F|<N\) must not simply be applied
on the strength of embedded one-defect tests. Work in a locally
finite simple dyadic-free graph with every finite nonempty set
having at least three different outside neighbors and every T1
test holding. It may be infinite. We need

* [the proper exit estimate (6)](terminal_losses.md#proper-exits)
  in a finite physical region with all incidences of each interior
  vertex present up to its label edges. One physical start may
  have missing incidences.
* [the proper crossing estimate (9)](weighted_crossing.md#application-to-proper-crossings)
  with both ends sets of labels and all interior incidences present.

In both cases the estimates hold here with absolute constants
and the same logarithmic errors. They need only the **written**
outside-neighbor detour comparison
[marked detour](marked_detour.md), the T1 tests, the two
weighted proofs and the linear edge bound used in their
projections. The computational physical detour improvements are
unnecessary here.

Indeed collapse the label classes as in those proofs, keeping
one edge per incident site per class. Call a terminal *artificial*
if formed this way. All sites except the allowed start and
neighbors of artificial terminals keep their full physical stars.
Each neighbor of an artificial terminal retains an edge to that
terminal. A site may be a neighbor of both. The bound on the
packing of dyadic cycles through each artificial terminal and
avoiding the other is unchanged by the fixed-power projection.
Put an error parameter \(m_0=1+r+\nu\) for one artificial
terminal t, with \(\nu\) as in [weighted exit](weighted_exit.md).
Here r counts the neighbors of t different from the start
that are below degree three **after** the collapse. There are
\(O(\#\text{labels})\) such sites by the two-edge projection.

Apply the recursion with one physical start and one artificial
terminal. All subproblems inherited along this recursion before
the base case have this same full-star property, with the new
start allowed to be incomplete. Trimming to a terminal chain
cannot drop a hanging part at an internal site. It would have
all its original stars up to one physical attachment, since it
has no terminal incidence. The same holds within a chain prefix,
so a prefix before the last block has at most one edge. When
restricting to a parallel side or to a whole terminal arm,
all incidences of the open interior are retained. In particular
the new counts r are bounded by the old count and add across
disjoint interiors. A former start is never in a new open
interior.

At \(m_0=1\) the graph is dyadic-free and t has at most two
neighbors. Otherwise retain it and prune the physical start if
it is a leaf, obtaining a forbidden T1 test by deleting t for
the embedding. If the leaf's neighbor is t, that deletion of
the leaf still leaves t of degree at least two. For the last
edge pt with p different from the start, use the component of
the start after deleting t. It contains p when this last edge
is feasible. Its only possible physical incidence losses are the
start and the at most two neighbors of t. Thus [marked detour,
(1)](marked_detour.md) gives maximum at least twice minimum
minus 13 even allowing two exceptions. Appending pt costs
one unit and its weights cancel. The direct edge case costs
just one unit.

For larger parameters use the recursion of (5), increasing its
absolute base cost to 14. Its parameter split and arithmetic
are unchanged. In particular in two selected arms
\(m_1+m_2\le m_0+1\). The composition comparison (2) there
uses zero ordinary debit. Every interior charged in the physical
transport is off the artificial terminal and off its arms and
ports. Its incidences are intact. Every private two-contact
piece there is a bare edge since otherwise its entire interior
violates the three-neighbor condition. This also applies at the
physical end with its physical start as a possible contact.
The [local transport review](marked_transport_review.md)
applies directly, including the bare-edge test at zero debit.
The other inputs to the composition proof are geometry of the
pruned core, arm extrema with their two weight rules, and square
exclusion **inside** the physical core. They place no test on
an artificial square. A low neighbor of t is either an arm port
or in an arm interior, as in the proof of (5).
This verifies the one-sided estimate with error
\(14+12\log_2 m_0\).

With two artificial terminals, apply precisely (8) and the
block-chain reduction in [weighted crossings](weighted_crossing.md).
Any middle chain between distinct physical joints can only be
one edge by the same outside-neighbor argument. The two end
blocks or terminal arms now use the preceding one-sided bound.
Neither arm can contain a neighbor of the opposite artificial
terminal in its interior. The physical transport between arms
is identical, with zero ordinary debit. Cycles used in the
parameter on either side miss the other terminal.
This proves the required logarithmic versions, including their
use with weights on the edges. In each case restricting to one
contact per site per class suffices since lifting restores both
the physical edge and its exact weight.

## Proof of the theorem

Assume a sequence as stated. Use
[line tightness](line_tight.md) and
[the T1 transfer](fragment_n.md) to pass to an unmarked locally
finite law with at most two ends and the corresponding flags.
There are no finite nonempty sides behind two sites and all
finite T1 tests hold, by exactly the finite-neighborhood transfer
in [the three-contact proof](t3_density.md#first-path-law).
That passage uses neither a bound on the three-contact count
nor the conclusion about the absence of finite systems. A finite
improvement avoiding the remaining lines would transfer to a
forbidden substitution.

Use the two-ended exclusion and the first speed argument of
[line closure](line_closure.md#the-first-bound-on-speed),
as in [the three-contact application](t3_density.md#the-second-scale).
There is a single line L in a one-ended graph. The speed belongs
to \((0,1/2]\), the exterior components are finite, and we
have every line and tiling hypothesis of
[the phase argument](foot_phases.md) including its parity rule.
For \(v=1/2\) the mesh argument at the end of that note applies.
In using the one-sided estimate at r in W, take r plus one
component of \(W-r\), with the edges out to labels just from
that component. Only the start r has lost physical incidences.

For \(0<v<1/2\) use the two-sided estimate on each W. Thus
the compact limit of feet has a mixed pair by the phase argument.
[The middle window proof](mixed_window.md) rules it out. In
that proof a component off the longest passage P has all its
incidences to actual P sites or outside feet, so either
partition into two sets of labels uses the two-sided estimate
just justified. In the final window H replace the site-deficit
bound by [marked detour, (1)](marked_detour.md) with the
\(o(n)\) physical sites losing any incidence as exceptions.
All omitted incidences are at just the counted path sites or
at the two terminals. Therefore the same contradiction holds.
This completes the first-law proof.

This is a written implication. The principal technical inputs
are the cited line and transport arguments. The result alone
gives neither the initial localization nor a finite cutoff to
test the original conjecture.
