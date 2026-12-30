# Two-step rungs in completely separated first regions

30 December 2026 UTC. This covers a short prefix alternative
where the forward separator is the actual far tip, including
occupied labels, with no direct requirement on the third
incidence at the middle site.

## 1. Hypotheses and result

Use a stopping rail A of parameter m with the same protected
steps, allowed domain and preliminary cut as in
[the first private prefix](far_prefixes.md).
Take \(D=2^{(\log_2 m)^a}\), \(0<a<1/2\) fixed,
\(F=2^{(\log_2 D)^{1/10^8}}\), and a cut H including
the preliminary one and any unavailable boundary contacts.
Use \(|H|\le m/U_0\) with
\[
                  (\log D)^2=o(\log U_0),\qquad U_0=m^{o(1)} .
\]
Consider disjoint two-edge bare returns \(x,u,t\)
of span at least D on A with contacts off H.
Suppose that in the complement of H and the two tips
the component U of u has just those two neighbors off H,
misses all rail sites and is private to the record.
Use disjoint U's, all slots at U genuine and all edges
to H present for the fold, as in
[the separated prefix construction](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces)
when the second separator site is t. At a nonzero
stop omit any such region incident to an outside
label beyond the stopping domain at cost at most
four, as usual.

Suppose first that the proper x,t passage lengths in each
record avoiding H are congruent modulo some \(g>2\),
possibly different per record. This includes exact
passages, and the common residue is two.
Then fewer than \(4m/F\) such records are possible.
In §5 we give a short-maximum alternative removing
the congruence hypothesis.

Every tested passage avoiding H before folding
is bare in the through core, by the preliminary
cut. All x,t proper passages in this proof stay
in the indicated support.

## 2. What a branch at u can supply

Individual fold failures lose \(O(|H|\log m)\)
records by fixed-power projection, so work on
the simple dyadic-free folds. Their common
terminal representing the actual labels is z.
Let F' be the bare x,t through core before
the label incidences are used. Every interior
bivalent has the private restoration described
in [the first-site test](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label).
One can use a direct logical slot to H,
or a full hanging side meeting this core at
one joint. Every such side with a logical
interior sees at least two different labels,
by 3-connectivity in the original skeleton.

A direct incidence to H at u gives the
[short-price test](negative_turn_bank.md#6-arbitrary-short-costs-at-the-center)
if bare or [the paid test](paid_five_windows.md)
if nonbare. A hanging restoration at u works
as well. Here and below an arm via an interior
site is allowed to use different outlet labels
in different tests. If it has a genuine nonbare
slot on one of its u-to-label passages, we have
a unit step to a single specified label. The
finite end comparison gives donor prices at
some actual label by
[the individual donor rule](folded_t3_count.md#2-a-finite-end-test).
If no passage has a nonbare slot, every edge
of the hanging side is bare. Indeed the fold
is a single connected interior attached only
at u,z with all its interior stars full.
Any part off the through core would hang by
one joint, contrary to the smaller-order
comparison. Thus every edge is on a through
passage. There are at most two incidences at
z after the fold by the one-defect comparison.
The original bare side including u and the
at most two actual H contacts therefore has
bounded order by
[embedded loss](embedded_loss.md), marking just
those at most three sites. It gives a bounded
price in the short-price test.

We may thus suppose u has another bare neighbor
in F' besides x,t. We will construct a suitable
arm from u missing **both** x and t.


## 3. The middle site is a cutvertex

Suppose u separates x,t in F'. Its two sides
are through pieces and include the respective
unit edges ux and ut. One side is nontrivial;
say it is the x side. Its u,x lengths are
all one modulo g by substitution.
In its parallel opening a nontrivial alternative
has just one incidence at each pole by the
[clean pole comparison](large_gcd_service.md#through-expansions-and-their-pole-incidences).
Indeed a nontrivial alternative costs at least
four since the actual direct edge also exists.
Every such alternative requires at least three
internal bivalents by its length for a path and
by the fixed two-spare test for a nonpath. Thus
z is full and the pole comparison applies.

Keep the nontrivial alternative and selected
restorations at its internal bivalents. An
internal T in the D,W,T terminology of
[direct powers](direct_window_powers.md#1-a-clean-piece)
must exist. Otherwise the D,W strand comparison
reduces this congruent alternative to a path
of at most three steps, impossible. This T
is a genuine nonbare logical slot into H,
since a nontrivial logical hanging interior
would see at least two actual labels.
On a through path seeing that bivalent take
the prefix from u, then the T. It gives the
required unit step at its specified label.

For the donor test remove the leaf x of this
alternative. At most its former neighbor loses
one degree. Prune also the leaf u and restore
its unit lead in the final price. Its neighbor
is different from that of x because the alternative
has length at least four. Thus the inward terminal
and z have degree at least two, and at most one
additional site can be bivalent. All other
sites are full. The
[one-extra-bivalent donor rule](ordered_donor_turns.md#3-an-individual-end-arm-allowing-one-extra-bivalent)
supplies prices at u as required by
[paid five §7](paid_five_windows.md#7-a-paid-support-instead-of-a-single-slot).
The passage never needs the opposite tip t
or the pruned x.

## 4. The middle site does not separate

In this case F' is itself 2-connected.
Any cutvertex of a through graph must separate
the two terminals, and the given two-step
path leaves only u as a candidate. The
[clean pole bound](large_gcd_service.md#through-expansions-and-their-pole-incidences)
gives degree two at x and t in F', since the
piece is not a simple path. Indeed there are
at least three internal bivalents by the
fixed two-spare test, and they have disjoint
restorations to the merged z.

Take C to be the x,t through core of \(F'-u\).
No other neighbor of u in F' lies in C.
Otherwise let d be one, and take a passage
through d in C, of lengths A,B on either
side. The three through lengths
\[
                           A+B,\qquad A+2,\qquad B+2
\]
cannot all equal two modulo g, since this would force
\(A\equiv B\equiv0\) and \(g\mid2\).

Take a component E of \(F'-u-C\) with a
neighbor of u. In \(F'-u\) it has just one
joint r in C by the through-core property.
It exists by connectedness and r cannot be
x or t because each of them already uses both
its incidences, one to u and one in C.
Every edge at E in F' is on a u,r passage
through E. Indeed the original x,t traversal
visiting this edge must enter and exit by the
two different sites u,r. Every u,r passage
through E extends to an x,t route by the
edge xu or ut and one of the tails from r
in C. Thus the u,r lengths are congruent
modulo g. The internal bivalents of the
expansion are original bivalents, with
their restorations intact.

For a nonpath or maximum at least four the
D,W strand argument of §3 again gives an actual
T, hence a fixed-label unit variation at u.
For the donor test take this expansion with
its restorations. The vertex z is full by
the fixed two-spare test in a nonpath, or
the number of bivalents on a longer path.
In a nonpath the maximum is at least three,
since the expansion has open interior,
every through length has the same residue
modulo g, and a repeated two-step path
would give a square. Now
retain r if its degree is at least two, and
otherwise prune r, losing at most one degree.
Use u and z as the donor terminals, pruning
u if needed. The inward neighbor of a unary
u cannot also be the neighbor of a pruned r,
since their then mandatory distance would
be two. We are here considering the case
of maximum at least three. The donor
comparison with one extra bivalent applies. This time
r may be used internally since r lies off
the rail and is not a label.


In the remaining literal path of two or three
steps from u to r use any one of the interior
restorations. It is reached at cost at most
two without either original tip. The calculation
of §2 gives a short option or a fixed-end unit
and the required donor prices after including
this bounded prefix.

The original regions were disjoint. Thus the
arms obtained in §§2–4 are private off H
across records, and they miss the original
two-step support except at u. No arm needs the opposite rail
tip, and no paid slot has been counted as a
power by adding its initial edge. By [the short-center proof](negative_turn_bank.md#6-arbitrary-short-costs-at-the-center)
and [the paid-center proof](paid_five_windows.md#7-a-paid-support-instead-of-a-single-slot)
each of the two lists has fewer than \(m/F\)
members. Together with the initial losses this
proves §1.


## 5. Arbitrary through lengths

Omit the congruence hypothesis. At this same D
there are fewer than
\[
                       m/2^{(\log_2 D)^{1/10^{9}}}
\]
records eventually.

It remains to bound records with true through
difference gcd one or two. At maximum price at
least F use [the low-gcd tail](menu_projection.md#2-a-tail-for-arbitrary-low-gcd-menus),
retaining the entire bare menu for each.
These are private regions between the two actual
tips. The cost \(O(n F^{-\xi'}\log^{10}(2n))\),
with \(n=O(m\log^{O(1)}m)\) and \(\xi'>0\)
fixed in that proof, is negligible here.

For smaller maxima we give the changes to
[the short initial proof](private_prefix_changes.md)
at this D, with all other scales as in that note.
They bound this class by \(m/F\) eventually.

* For each attained integer retain one actual
  through passage. The size of this union need
  be only \(O(F^2)\) sites. The original
  projection at the stated multiplicity works
  by [menu projection §1](menu_projection.md#1-a-projection-for-private-link-menus),
  since an odd prime dividing all prices
  would also divide the differences.
* In every five-pattern row there is a selected
  crossing. Hold the other selected parts fixed
  and let just this crossing take its menu.
  The diameter of the change is at most F
  with gcd one or two. Choose a row preserving
  the terminal route and use a common gcd on
  a positive fraction. Normalization and
  [uneven interpolation](uneven_sumsets.md) give
  at most \(O(F+w+1)\) disjoint patterns
  instead of \(O(1+w)\).
* All paths in a record stay in its single
  private component and every off-A link,
  working after the cut, meets at most one
  such component. Thus the matched reserves
  and the conflict thinning of the short
  initial proof work, with at worst \(O(F^2)\)
  factors. A moving portion may use a single
  crossing if a switch is needed or a pair
  if not. Varying the passage on one of them
  gives the same gcd and diameter bound.
  Thus the new \(O(F+w+1)\) factor applies
  to the disjoint activating strips as well.
* Before the final two-turn test, preserve
  complete crossing supports. An off-rail
  component meeting the open part of one of
  the retained passages contains that whole
  open part when the passage avoided the
  cut, so both rail tips are local.
  A hit on any of the chosen options
  can discard the whole rank at unit cost
  per cut site. For the small moving middle
  take \(O(F+1)\) disjoint paired detours
  in the gap of \(P^4\) potential local
  corrections of [the short calculation](private_prefix_changes.md#4-using-the-actual-two-turns),
  with a sufficiently large absolute factor.
  A positive fraction have common gcd one
  or two on varying just one crossing in
  each. Diameter of these variations is at
  most F, irrespective of the fixed flanks.
  Uneven interpolation supplies an actual
  two-step change. The deviation of the
  resulting baseline from the straight path
  is at most \(O(F(P+F))=O(P^2)\) per such
  gap, since every detour is inside its own
  good neighborhood and \(F=o(P)\).
  The lifted disjointness and final full-star
  argument are unchanged.

This proves the asserted short count and then
the result for all maxima.

## 6. Scope at the first rank test

Every original two-step proper return retaining
its first low-rank separator has that separator's
forward contact equal to its actual far tip,
since there is no intervening site. Thus the
hypotheses of §1 hold on these records by
[the first inner lemma](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces).
With \(V_j\) as in [the far-prefix proof](far_prefixes.md)
one may take \(D=V_{27}\) after the first cut of
cost \(O(m/V_{26})\), obtaining loss at most
\(m/V_{36}\) up to the stated earlier costs.
In particular the label frequency is measured
against the count of real chambers, even if
several terminate at one occupied label.
No comparison here requires equality of the
different true last labels of a donor application
and of the corresponding piercing wire.
