# Bounded internal blocks with terminal difference gcd one or two

31 December 2026 UTC. This strengthens [the odd polygon
extension](two_hub_odd_blocks.md) of [the symmetric three-pole
theorem](two_hub_trees.md). It is a written argument with the
same finite residue test for odd polygons.

## Charge no bounded block with the following property

For each pair of distinct sites \(u,v\) in a nonbridge block
\(P\), take all simple \(u,v\) paths **inside P**, even if
they use other articulation sites.
The additional class consists of blocks of order at most B
in which this set has difference gcd one or two at every such
pair. No interval condition is required. In particular this
includes every square-free block with at most two bivalents
**in the block**, by the [fixed-pair step](fixed_two_spare_step.md).
An even cycle by itself does not belong to this class, since its
antipodal pair has constant length. In a nonbipartite block
of the new class every difference gcd is one. Both parities
occur by taking two disjoint links from the terminals to
different sites of an odd cycle, trimming at first contacts,
then choosing either arc.

In (1) of the odd polygon extension one may exclude this
additional class from the charged blocks, allowing it and the
eligible odd polygons simultaneously, along with the same
arbitrary bounded end blocks. Thus an unbounded two-hub family
with bounded residual degree must give either a linear
remaining block-rank charge or linearly many disjoint open
parts supplying the bounded three-pole construction. There is
no assertion about uncharged blocks of unbounded order.

Only three details in the bounded-piece proof need modification.
All arguments take place in the two recorded physical instances
with the common-apex license established there. Exceptional
sites at the piece boundary are avoided in the directions being
tested.

## 1. The route to a nearby mark

Use the same discovery process as in §2 of the polygon proof.
Treat an overlapping case by the polygon rule first. At a site
with a new kind of outgoing block, if that block is chosen, do
the following. Write \(u\) for the entry. Its other possible
contacts are sites carrying a direct mark or having some fresh
outward incidence, including to a terminal decoration.
There are at least two such distinct sites. Otherwise deleting
the entry and the sole other contact would trap a site, since
the two actual hubs are outside the block. The contact set,
including the entry, contains every bivalent of the block.
By [the marked-pair theorem](movable_marks.md) at least one
other contact has two passage prices from \(u\) differing by
one or two. The even-cycle exception cannot occur in the new
class.

* If such a contact has no outward continuation and is directly
  marked, stop at \(u\) with the two block passages and that
  contact's spoke. Thus the terminal data still have cost at
  most \(B+1\) and difference one or two.
* Otherwise choose two contacts with continuations if possible,
  with equal probabilities. A continuing contact has an
  outward edge besides this block's edges and any direct
  spoke to a hub. If only one contact continues, take it
  deterministically. There is then another, directly marked,
  contact within this block distinct from both entry and exit.
  At least one continuing contact exists by the first rule.

Use the length of a **shortest** route to the chosen contact
as the number of time steps for this transition. Put a flag
at departure, also for the deterministic case. All nonbridge
steps have bounded length. Treat the discovery tree as an
abstract tree of decisions, expanding a step into its number
of unit times. The two proposed shortest routes at one block
need not be disjoint. Section 2 below handles their actual
simultaneous use at a tested divergence.

Unbranched stretches have bounded length in the discovery tree.
To verify this, a run of bridge steps between nonbridge
transitions can only have a bounded number of consecutive
unary positions, by the direct mark and distance-two test.
Apart from the two partial ends, a long wholly unary run
would therefore contain arbitrarily many complete deterministic
block turns, every one of the new type, with uniformly bounded
spacing. Each of them has a directly marked third contact.
A long unary run is now impossible by the
argument of §3 below, which uses only these direct marked
contacts in this application. In particular the spacing of
the repeated-price class may be unbounded. The positive
density required there follows from the bounded stretches of
ordinary bridge steps. No instance of the depth estimate being
proved is needed to bound the unary runs.

Here is a uniform sumset fact used in both steps. With any
fixed finite list of nonnegative menus containing zero, each
of gcd \(g=1\) or 2, take any sufficiently long sequence of
them. At least one menu appears a positive linear number of
times. Its copies supply every sufficiently large even
increment up to that count. Indeed the semigroup generated
by one menu contains all sufficiently large multiples of g,
and amount T in that semigroup needs at most T positive
summands. The conductor is uniform by finiteness. For a list
consisting entirely of gcd-one menus this gives all integers
in the same range. For polygon steps in the discovery tree
use the two near-antipodal routes, with increment one.

## 2. The short-depth probability estimate

In the finite-depth test from §2 of the polygon proof, call
**all** positions from a flag through its arrival exceptional,
including the departure itself. The unflagged ordinary unary
sites away from the root are still direct marks. Choose \(L\)
greater than twice the maximum unary run plus four.
There are constants \(C_0,R\) depending only on B such that
any list of R complete flagged transitions can supply every
even increment from \(C_0\) through \(C_0+L+B+4\) above their
shortest prices. If there are R nonbipartite flagged transitions
available, all increments in that range are supplied. Here an
ordinary odd polygon step counts as nonbipartite.

Group paths by baseline depth n and terminal data \(p,p+w\)
as before. The arm of effective price one or two at arrival
in an odd polygon uses the same convention as before. For a
power D write \(i=D-p\). Increase the fixed lower cutoff for
D so it exceeds \(100(C_0+L+B+2)\). Declare a test late if
at least R complete flagged transitions have departure heights
strictly below \(i-C_0-L-2B-5\). A test is rich when at least R
nonbipartite flags lie below the same threshold. The rich tests
are a suffix of the late tests. In a late test use the L heights
\[
           i-C_0-B-L-1,\ldots,i-C_0-B-2 .
\]
At a late test that is not rich discard the whole test if its
window contains the departure of a nonbipartite step.
At each height t where there is a branch the chosen child must
be unique among successful continuations in this class.
For two bridge children the paths separate immediately.
For two children in a nonbridge block use a genuine two-fan
from the entry to the two chosen child contacts inside their
block. Two such internally disjoint routes exist by
2-connectivity. Their respective changes from the nominal
shortest lengths are integers \(e\) between zero and B.
All descendants of the two contacts lie in disjoint outward
components. The required further increment on either side is
\(i-t-e\), in \([C_0+2,C_0+L+B+1]\), and the additional choices
are strictly below that block. In a rich window use these
increments exactly. Otherwise both values of e are even by
bipartiteness at the split, or zero for bridges. If \(i-t\)
is even use the exact increments again. If odd, subtract one
on one side and add one on the other, giving lengths \(D-1\)
and \(D+1\). In every case these two disjoint approaches have
total length \(2D\), impossible. The argument works even if
the two shortened prices scheduled originally would use
intersecting portions of the block. We use at most two children
and do not require a simultaneous fan to every contact.

There are at least two forced branches in such a late window.
For the early tests keep the original positions, dropping the
windows touched by any exception, also on the extra position
for the adjacent-unary case. Every surviving forced split is
now across bridge children. The terminal path may use its last
polygon change or the chosen terminal pair, since all tested
positions are far earlier. The number of drops is bounded
as in the polygon proof. Before the last early test each
dropped exceptional position is explained by one of fewer
than R flags, since the height of the flag is within B of its
exceptional position and the powers double. Likewise before the
last nonrich test the dropped nonbipartite departures are among
fewer than R such flags. Record both thresholds and all the
dropped indices in the trajectory classification. The group count
is still polynomial in \(1+\log n\), and the same summable
bound \(n^{-\log_2(8/3)}\) times that polynomial proves a
uniform root-to-label access bound. The argument requires
the full stars only in the downward region being explored.

For an explicit tail procedure the probability for one depth
with \(J\ge1\) tested powers is bounded above by
\[
        2(B+1)(J+1)^{2R+10} (3/8)^{J-2R-6}.
\]
Indeed each of the early and nonrich lists loses at most
\(R-1\) windows to flags before its last member and at most one
more at that member. The optional adjacent-unary outcome and
its successor cost two more. The ordered list of lost indices
may be padded by zeros, and the three classification indices
are chosen from \(0,\ldots,J\). With the lower power cutoff
fixed, the number of depths n giving J doubles as J increases
by one. Thus the ratio in the resulting numerical majorant
tends to \(3/4\). It suffices to start the tail where this
ratio is at most \(9/10\) and the first term times ten is
below one. This computation requires no estimate on the number
of leaves.

## 3. Removing a positive density of traversals

In the two-copy piece take a path of the block tree as in the
polygon proof. At all but at most two of its nonbridge centers
neither boundary projects onto that center. At each such center
of the new type, 3-connectivity of the physical host gives at
least one other contact besides the entry and exit. This site
has a bounded arm to a label avoiding the block afterwards,
by §§1–2 on its outward direction, or directly. Join the site
to either one of the two joints inside the block as alternative
uses. These need not be disjoint from one another.

If there is positive density of the new type, restrict to a
positive-density list with one value \(g\in\{1,2\}\) giving the
difference gcd. The two endpoint prices of an occurrence
include the same chosen arm to the mark, using a path to each
of the two joints as separate alternatives. Let \(c\) be their
sum minus the shortest passage price. When \(g=2\), the block is
bipartite by the observation above, so \(c\) is even.

Thin to equal \(c\) and to the same residue modulo g of the
entry coordinate on the shortest baseline. Keep every N-th
remaining occurrence for a sufficiently large fixed N. Between
retained ranks \(i<j\), use the skipped occurrences for the
sumset argument of §1. One of the finite menus of gcd g
occurs at least \(C'+g(j-i)\) times, for a fixed common
multiple \(C'\) of g above every conductor. This is ensured
by choosing \(N-1\) at least the number of menu types times
\(C'+g\). Using the exit arm at the first rank and the entry
arm at the second rank gives all lengths
\[
           F_j-F_i+c+C'+g u,\qquad 0\le u\le j-i ,
\]
where F denotes the entry coordinates. The marks are on
separate occurrences. The [integer selection lemma](discrete_scales.md#integer-selection-lemma)
forces a dyadic, since every eligible large power has the
required residue. In the unary-run application in §1, each
deterministic turn already has the necessary directly marked
third contact, so this proof there uses no bound on downward
access. For a positive density of odd polygons, use their own
residue test with all new turns fixed at their shortest prices.
Thus every long passage still has \(o(m)\) nonbridge
traversals uniformly in its physical length m.

Now apply the height and disjoint-support count in §4 of
[the polygon proof](two_hub_odd_blocks.md) with the maximum
uncharged block order B in place of 31 and nonbridge density
cutoff less than \(1/(32B)\). At a core edge the entire block
is retained, with all the side subtrees at the other corners.
A longest simple path uses only one passage inside each
crossed block. In taking its coordinate services ignore the
entirety of every crossed nonbridge block. At each remaining
position, every pure arm to a hub through an unused direction
still costs at most the shorter distance to an endpoint plus
\(B+1\), by substituting its prefix in place of one side of
the longest path. The two-color argument and the count are
unchanged.
