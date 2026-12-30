# Positive matching and the small-scale induction without raw intervals

30 December 2026 UTC. Written proof for the embedded case.
The [positive pair extraction](positive_matching.md) and the
small-scale step in [one-apex counting](one_apex_count.md) can be
made without (W) or (V). The relevant substitute is the two actual
incidences at the far end of each nontrivial one-contact restoration.
We also give the difference-gcd test needed at the rungs. The
large-scale end-arm question is separate.

## 1. Hypotheses inherited under refolding

Use a finite simple dyadic-free \(U^+\) of order strictly below
the one-defect minimum N. It consists of a graph U and an apex v.
In U mark d exceptional sites including the two connected roots
\(x,y\). Each other site has degree at least three in \(U^+\).
We require the following embedded data.

* U is an actual subgraph of an ambient graph. At every unexceptional
  site all ambient incidences are present, with those to a set of
  real labels outside U identified at v. These labels are different
  physical sites even if the present test has only one apex.
* Every nonempty set of unexceptional sites with at least three
  ambient sites outside it has at least three distinct ambient
  neighbors outside. This is [T3](t3_localization.md). The labels
  include at least one real site. In the applications here every
  use of this hypothesis also misses at least two sites in U.

For example the initial apex may be one actual vertex of a
3-connected host. The requirement of order below N licenses
comparisons involving fresh sites, not just deletions inside U.

Let P be a longest \(x,y\) path in U, length m, and let K be
the nonnegative savings from m. Write \(q=|3K-K|-1\) and take L
as in [one-apex counting](one_apex_count.md#statement-and-comparison),
in particular \(2^L\ge8(2+\mu)\) where \(\mu\) bounds all simple
path lengths in U. Let L be sufficiently large and assume
\[
                      q+d+1<m/L^{200}.                        \tag{1}
\]
We use \(L\) unchanged under all refolds. As in the original
extraction, when keeping a component E off P and a set of fresh
feet, keep all edges incident to E and merge all other contacts
in the current label set to a new apex. For a successful fold
the new nonapex graph is still a real subgraph. Its exceptional
sites are the fresh feet. All incidences at E are preserved,
now representing the appropriate old labels together with the
newly named P sites. Thus the hypotheses persist on these children.
Removing unused labels from the bookkeeping is unnecessary.

Here is the local restoration rule used below. Given a through
core with two poles and full internal stars apart from decorations,
each bare internal bivalent gets a direct edge to the folded apex
or a whole private component hanging just there. In the latter
case all its interior stars are present and it has at least two
incidences into the apex. Indeed its other possible outside site
is its joint, so T3 requires at least two **distinct original
labels**. Simplicity after folding forbids identifying two edges
at one inward site. Retaining that component, the joint and the
apex shows both terminal degrees are at most two by the smaller
one-defect comparison, pruning a possible leaf. Pruning a leaf
joint if present gives a pole with both terminals of degree at
least two, all other sites full. Thus the two types are exactly
D and W with lead zero or one in
[short strands](unbounded_group_strands.md#physical-setting).
Here W denotes the physical **pole type** of that proof. No
interval on its menu is used.

We will use the conclusion [a finite congruent piece is a short
path](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path):
if the bare core is 2-connected on adding its pole edge and all
passages agree modulo some integer greater than two, it must be
a path of at most three edges. This includes a constant menu.
The tests used here omit all but at most twenty sites of the
current P before adding one apex. This leaves more than 100 sites
of order slack by (1), enough for the disjoint two- and three-pole
tests, splitting the common apex and adding the bounded connectors
in [folded spacers](folded_spacers.md). No unbounded replication
of a pole is needed.

## 2. Excluding a small matching

Use the [two elementary charges](positive_matching.md#two-elementary-charges)
unchanged. They use the [single-cut signed estimate](linear_signed_count.md)
and the [one-price theorem](linear_ear_signatures.md), with no
raw-menu input. Thus S includes \(x,y\), all exceptions on P,
all chord ends and all feet of exceptional or full components.
The greedy five-foot step gives
\(|S|+1\le10^6 L(q+d+1)\). The remaining components have at most
four fresh feet outside S, contain a neighbor of v and have no
internal exception.

Take a maximal set of pairs with distinct endpoints in distinct
components, each with a strictly positive saving by some proper
passage between its feet. Suppose their number is less than
\(m/L^4\). Enlarge \(S\cup\{v\}\) temporarily by all their feet,
giving \(H_1\) of order \(h_1=o(m/L^2)\). At every other component
all passages between remaining fresh feet are exact by maximality.
There are at most two, by joining any three through the interior
and comparing the leaf distances to those on P.

Fold at \(H_1\) on every component with two fresh feet. A failure
gives a power opening of length at least two between different
members of \(H_1\). For disjoint pairs these openings are private
off \(H_1\). At each power the projection is simple and 2-degenerate
by lifting cycles and using its strict order below N. Hence a
maximal disjoint family of failures has at most \(2Lh_1\) members.
Add both feet of every member to form \(H_2\), of size
\(h_2\le(1+4L)h_1=o(m/L)\). For every remaining two-foot component
the earlier fold succeeded. Its bare two-terminal core of through
paths, excluding the apex, has all prices equal to the foot span.
Omitted components have only one joint by the block-tree description
of a two-terminal core. Its internal bivalents therefore have the
restorations of §1. The core is a path of length at most three,
of length at least two because it enters the off-P component.
Length two closes a square with P. Every remaining pair consequently
has span **three**.

Two different such spans cannot strictly interlace. The two proper
exact paths would then allow the ordinary reversal on P, gaining
twice the overlap. Coincident endpoint pairs cause no problem.

Split the ordered P sites into disjoint groups of twenty. Drop a
possible incomplete group and each group touching \(H_2\). There
remain \(\Omega(m)\) groups. In each take a left cut site in its
first three positions and a right cut site in its last three,
neither strictly inside a surviving three-span. This is possible
since different spans have disjoint interiors of two sites, with
at least one end site between those interiors. Each resulting
interval I contains at least fifteen edges. A surviving two-foot
component incident with an interior site of I has both feet in I.

Keep the interval, all components having a fresh foot in its
interior, all edges at those components, and all direct incidences
from the interval interior to \(H_2\) apart from edges already in I.
No direct edge to a remote P site is possible because all chord
ends are in S. Every unmarked interior star in this test is
complete. Components used in different tests are disjoint and
their fresh feet stay in the corresponding intervals. Fold \(H_2\)
jointly within each test.

On success consider the core through the ends of I with the apex
deleted. All simple paths between them have length exactly
\(|E(I)|\). Indeed one-foot parts cannot be traversed, and a
two-foot crossing costs exactly its span. The triangle inequality
on the coordinate line gives the lower bound, and a longer path
would replace I in P. Apply §1 to this core. It is far longer
than three, a contradiction. Thus all the groups give actual
power openings on \(H_2\), private outside that label set. A
projection at a fixed power costs at most \(2h_2\) as before.
Every opening has at most two edges outside a simple path in U,
so the number of powers is at most L. This contradicts
\(2Lh_2=o(m)\).

We have proved the required \(m/L^4\) matching bound. Return to
the original S, undoing the temporary label enlargements. Everything
from [remote contacts](positive_matching.md#remote-contacts-cost-only-a-signed-signature)
through [the binning step](positive_matching.md#binning-before-cutting-at-h)
uses only actual substitutions, the signed counts, and the price
projection. This proves all the conclusions of that extraction
under §1, including the single bisection depth and, **at each
node of that depth**, the nested order of all the retained records
before binning. We may keep at least \(m/L^{15}\) records overall.

## 3. Removing the extra feet from a congruence test

Take a retained rung. Its connected interior is E, and its fresh
feet are in two nonempty groups, each of size one or two. Every
proper passage between two feet on the same side has length their
span, at most \(b=L^{10}\). For any two specified opposite feet
\(s,t\), there is a proper passage of length at least \(D/2\),
where \(D>L^{180}\) by (1) and the extracted lower bound on D.
All passages, allowing other fresh feet internally but excluding
the apex, cost at most \(6D\).

If s has a companion \(s'\), take the union of all proper
\(s,s'\) paths through E and let A be its vertex set inside E.
Every E-neighbor of either foot is in A, by connectivity of E.
The subgraph on A is connected: interiors of two proper paths
disjoint there can be joined by a shortest link in E, and that
link too lies on a proper path by using the two paths on opposite
sides of the link. Every component of \(E-A\) attaches to A at
at most one vertex, by the usual block-chain characterization
of the two-terminal core in \(E\cup\{s,s'\}\). Equivalently,
two distinct contacts admit disjoint approaches to the two poles
in the core by adding the pole edge and applying Menger, so a
detour between them already belongs to the core.

Every path in that core has length at most \(4b^2\). Indeed the
maximum transit lengths \(p_j\) of its successive blocks and
bridges sum to at most b. For each nonbridge block its circumference
is at most \(2p_j\), by disjoint approaches to any cycle and the
longer cycle arc. Each simple path there costs at most \(4p_j^2\)
by [the elementary path bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits).
Sum over the blocks, including bridges. If s has no companion
just use \(\{s\}\) as the left core. Define the right core in
the same way.

Take the given long proper \(s,t\) path Q. It meets the left core
in an initial segment and the right core in a final segment by the
single-attachment property. If the two nonsingleton cores meet,
the segments cover Q. In fact if the final E-neighbor of t is
outside A, its component off A touches A at just one joint.
Connectivity of the right core, which contains that neighbor and
meets A, puts that joint in the right core too. This rules out
an overlap of the cores, since \(8b^2<D/2\).

Let u be the last left-core site and w the first right-core site
on Q. Between them there are more than three edges. In E away
from the two cores take the connected component of the interior
of this middle segment. It meets the left core only at u and the
right core only at w. For a singleton core this is automatic.
In the other case use the single-attachment property and the fact
that every neighbor of the two feet is already in their core.
Keep this component with the two contacts and its original label
incidences. Its two-terminal core has all internal bivalents
restored as in §1. Thus its through lengths cannot all be
congruent modulo any \(g>2\). They extend by the two fixed end
segments of Q, disjoint from the open middle and one another.
In particular the full nonapex menu between **any** chosen
opposite feet has difference gcd one or two. This does not use
the two-step exclusion at arbitrary adjacent weak decorations
in [paired clean strands](paired_clean_strands.md).

## 4. The small-scale signed count

Use the function \(\Phi\) and k of [one-apex counting](one_apex_count.md).
Suppose
\[
      q+d+1<m/\Phi(m),\qquad D\le m^{.998}.
\]
For each record i at a given cut node I use its **outermost**
feet, the leftmost and rightmost fresh sites, with P-span \(b_i\).
Let \(R_i\) be its full menu after deleting the merged apex.
Every path of this menu substitutes in P. Its other fresh feet
are inside the omitted interval, so on retaining the two P ends
no extra P visit conflicts. In the local savings notation of
[the positive matching proof](positive_matching.md#two-elementary-charges),
\[
 b_i-R_i\subseteq K_I,\qquad
 2b_i-(3R_i-R_i)\subseteq 3K_I-K_I .
\]
Here \(K_I\) uses only the records assigned to this node. The
signed expression counts prices. No traversal of one component
multiple times is involved.

Suppose the inductive bound is available on the child between
these outermost feet. With \(F=\Phi(6D)\), the child maximum
in \([D/2,6D]\) and its at most four exceptions give
\[
                           |3R_i-R_i|\ge D/(2F)-4 .
\]
For large L, \(6D\le m^{.999}\), so \(F\le\Phi(m)/L^{300}\)
and \(D/F>L^{290}\). In the nested list the spans \(b_i\)
decrease by at least two per record. Each signed translate is
in \([2b_i-18D,2b_i+6D]\). Take the first record and every
\(20D\)-th thereafter. Their signed translates are disjoint.
If \(n_I>0\) records were used at I this gives
\[
             |3K_I-K_I|-1
                   \ \ge\ \lceil n_I/(20D)\rceil
                                 (D/(2F)-5)
                   \ \ge\ n_I/(60F).
\]
In particular there is **no loss of one record per short list**.
The local savings choices add independently across the disjoint
nodes of this depth. Elementary sumset addition therefore yields
\[
               q\ge\sum_I(|3K_I-K_I|-1)
                 \ge m/(60 L^{15}F)>m/\Phi(m),
\]
a contradiction. Equivalently at a failed small-scale parent
some outermost-foot child must fail its own bound. Neither an
apex-arm price bound nor the difference rule of §3 was needed
for this step.

## 5. What is actually bounded at an end

In the original one-real-apex setting, take a surviving E with
**all** its original P feet, before further identifications. Its
return core on those feet is E with the feet and their incidences.
In fact a component off the core would attach at only one joint,
with at most the original vertex v additionally outside, contrary
to T3. Thus there is a direct v mark in this core. From any
prescribed original foot one can reach v at price at most \(2m+1\)
without another P site. Use a proper passage through the mark and
an approach from that foot inside E to its first hit. The approach
extends to a proper passage to an endpoint different from the
starting foot, and costs at most m, as does the part of the
first passage to the mark. Both length bounds use longestness.
If the starting foot is already an endpoint just use the passage.
The same argument with only fresh feet gives price \(4D+1\)
when there is a direct mark in their return core.

More generally if the current v represents many labels, T3 gives
no analogous direct mark for free. A component hanging at one
joint can reach two different original labels represented at v.
The true W pole of §1 has no signed interval estimate in this
proof. This is precisely different from the one-incidence
obstruction of [the raw fan example](no_raw_fan.md), which does
not test these two-incidence decorations. The small-scale reduction
in §4 removes the need for an arm estimate there but does not
license a full induction on repeated refolds at the large scale.
