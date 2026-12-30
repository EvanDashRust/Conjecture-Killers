# A ratio test for disjoint returns at a narrow opening

30 December 2026 UTC. Written argument conditional on the
occurrence and high three-contact exclusion specified below.
The key point is to separate only returns at the current
scale. A cut site on the rail is kept there as a damaged
vertex. The argument does not charge a whole window for
every cut site. We use
[direct window powers](direct_window_powers.md),
[the three-contact bill](three_contact_bill.md),
[tiered cap service](tiered_cap.md) and
[the local decomposition](ratio_window_structure.md).

## 1. Scope and conclusion

Use either the setting of
[the maximal-bare section](width_exact_windows.md#1-setting-and-conclusion)
or of [a priced three-contact interior](window_inheritance.md).
In the first case take returns with at least one end on X as
in the cited setting. In the second take returns entirely in
the indicated interior. Write m for the number of bare steps
of X. Thus true \(b\ge m\) is polynomial in m, there is a
reserved exterior unit, every fully bare section of X is
maximizing against bare through replacements, and the following
bounds hold with some fixed \(\xi>0\).

* The width w, the path bill on nonbare slots off the bounded
  exceptional set Z, and the initial exterior label count in
  the interior version are at most \(m^{1-\xi}\).
* Up to \(m^{1-\xi}\) specified initial deletions may also
  be imposed for the return tests. Include the marker ends
  and ends of exceptional slots as labels. The section still
  has its original edges and has at most \(O(m^{1-\xi})\)
  nonbare steps of total cost \(O(m^{1-\xi})\).

Write \(k(d)\) for the maximum size of a family of proper
returns of logical span at least d disjoint including all
tips, after the specified deletions. Fix any \(c>0\) and a
sufficiently small fixed \(\lambda>0\), say \(0<\lambda<\xi/4\).
Suppose
\[
                          k(d)\le m d^{-c}                    \tag{1}
\]
at all the following scales, rounding up to integers. For a
large enough **fixed** number A use
\[
                  D_i=2^{(\log_2 m)^{a_i}},\quad
                  0\le i\le A,\qquad
                  0<a_{i+1}<a_i/3,\qquad a_0<1 .
\]
Also use two more scales \(L=2^{(\log_2 m)^{a_*}}\) and
\(L'=2^{(\log_2 m)^{a_{**}}}\),
\(0<a_{**}<a_*<a_A/3\). Constants multiplying (1), or fixed powers
of \(\log m\) there, are harmless. A depends on the fixed
width and price exponents. The \(a_i\) need not depend on m.

Then there is a family of \(\Omega(m)\) three-contact interiors
with the [high-price conclusion](unbounded_window_moduli.md#1-result),
at threshold \(m^{1-\lambda}\) and bare prefixes of length at
most \(4L^2\) up to absolute rounding. Their labels lie in an
auxiliary set of size smaller than \(m/\log^B m\) for every
fixed B. In the interior version the new interiors are strictly
inside the given one and we can omit those meeting one of the
old contacts when the old boundary has bounded incidence.
In particular, if these high interiors are excluded, (1)
must fail at a tested scale.

## 2. Retaining a marked rail and obtaining nested windows

Use the following cut for threshold D, first \(D_0\).
As in [the width-window cut](width_exact_windows.md#2-the-cut-and-the-windows),
separate X from the rest of Q by vertex Menger, adding
its first and last D positions to the cut before this test
in the first setting. This costs \(O(k(D)+D)\) sites.
The test is unnecessary inside an already separated interior.
On X use just bins of lengths \(D,2D,4D,\ldots\) with the
modulo-six tests there. This hits every remaining proper
return of span at least \(2D\), at cost
\(O((k(D)+1)\log m)\). We require no distance-by-distance
tests. Actual deleted sites are allowed as terminals of a
separator. In building the window graph we keep a cut
site on X only as a rail site, with just its rail incidences,
separating all its other incidences out to the label system.

All optimality and price assertions are in the ambient
opening **before** any deletion. The specified initial
deletions are only for demanding the return matching.
Choose X first in the original order and at its original
prices. In the interior version use
[the true maximizing passage](window_inheritance.md#1-local-setup)
and the original exterior choices. Their independence
of any proper replacement through U is unaffected.
A section of that passage with only bare steps is
maximizing against every bare replacement missing the
remaining passage, including any replacement in a
surviving window. At every cut keep the original route,
including the sites of initial deletion on it as damaged
rail sites. None of those sites can be a proper return
tip in the retained F, since only their rail incidences
remain. Off-rail deleted sites are not in F. Thus every
proper return used in a later matching count avoids
the deletions, in the original X coordinates. A dyadic,
linkage or terminal price test can still use original
labels and all original slots, since no deletion was
imposed on such comparisons. In particular the proof
does not assert that any particular optimal price or
exterior unit persists inside a vertex-deleted graph.

Use consecutive disjoint windows of
\(J_D=\lceil D^3\rceil\) logical sites, keeping their original
rail. Discard incomplete tails and windows incident to a
nonbare rail edge. In each window take chords and components
off X and the labels, including their contacts with X,
whose surviving contacts lie in the window and are nonempty.
As in the earlier proof keep every incidence from the interior
to a removed label, with its entire physical slot, as an
**external** incidence. Do not use any rail edge as such an
incidence. Use the ordinary through core between the two
window ends without the labels. All old nonlabel contacts
of a component are at separation less than \(2D\).
Consequently all interior stars are retained up to label
incidences except at the first and last \(2D+2\) positions
and at cut sites of the rail. Call these positions damaged.
Sites other than cut sites in these end strips may retain
their existing edges. A cut site's copy on the rail is
a genuine original vertex for through pricing. An external
incidence to its name is not used in that through graph.

A window with a nonbare step in its through core gives a
unit change. The losses to discarding these windows are at
most \(wJ_D=o(m)\) since replacements in separate windows
are simultaneous. We are left with bare through graphs,
one of which will be called F. A discarded side within the
window meets its through core at just one joint. At an
undamaged bare bivalent one may keep a direct slot to a
label or one whole such side, as in the
[earlier exact-window proof](width_exact_windows.md#3-exact-windows-cannot-account-for-almost-all-sites).
At this stage **no common fold** of all these arms is assumed.
An arm meeting a logical interior outside the through core
must see at least two different actual labels, by original
3-connectivity. All interior pieces retained in this way
have their full stars including their external incidences.


At each finer scale \(r=D_{i+1}\) make the same bin cut
**inside the preceding bare through graphs only**, without
their exterior arms. For measuring the matching number
these graphs in distinct preceding windows are disjoint.
Thus the sum of the per-window matching counts is bounded
by \(k(r)\). Each new cut site is in one parent window,
and each new crossing edge to it was a bare edge there.
Use separate groups of \(J_r\) consecutive rail sites
within each parent. Discard fine windows meeting any old
damage, but still allow new damage. Keep all inherited
exterior incidences, including entire old hanging pieces,
at sites retained inside. An old hanging side has only one
joint and cannot supply a new through edge. A new hanging
part can include such sides, and retains all their contacts.
The resulting through graph is a subgraph of the parent
through graph and still bare. Every through choice extends
by following the old rail outside the fine window. This
also shows that choices made independently in different
fine windows extend on one terminal route.

At scale \(D_i\), the entire accumulated label set \(H_i\)
has size at most \(m/D_i^{c'}\) for some fixed \(c'>0\),
for instance \(c'=\min(c/3,1/2)\). Damage has this order
as well, since \(O(D_i)\) end sites per window cost
\(O(m/D_i^2)\). The cut charge of a bounded extra number
per parent and per scale of bin lengths is negligible.
The end-strip cost and the new damage are **not** multiplied
by \(J_{D_i}\). Old damage may be multiplied by \(J_{D_{i+1}}\),
with negligible loss since the scales are separated.
Likewise incomplete tails in all refinements cost \(o(m)\).
We have all but \(o(m)\) of the rail positions at each of
the fixed number of levels.

In any family of windows at a level, with the intervening
portions fixed, one can use the reserved exterior unit
at the same time. Thus windows with true difference gcd
one or two have total length \(o(m)\) by the
[uneven interpolation test](uneven_sumsets.md#an-uneven-sumset-test)
used in [subpower windows §2](subpower_windows.md#2-positive-density-of-windows-with-offers).
Discard those windows and their descendants. All remaining
windows are exact or have gcd greater than two. An exact
window has only exact descendants, and on each chain of
variable windows the difference gcd of an ancestor divides
the difference gcd of its descendant.

## 3. Eliminating a direct offer to an older label

Fix a large constant G. Consider successive scales \(D,r\)
where \((\log r)^2=o(\log D)\). Write \(H_{\rm old}\)
for the accumulated D labels. Focus on fine windows with
one fixed true gcd \(g\in[3,G]\) which is also the gcd
of their parents. An eligible old offer means a real
passage in that fine window with an off-passage power c
from one of its sites ending by a single logical slot at
a label of \(H_{\rm old}\), with a bare initial part of
length at most \(4J_r^2\) and \(2^{\nu_2(g)}\mid 2c\).
The bare initial part is inside the fine through graph.
The power arm is disjoint from the passage except at its
own start. In addition it avoids the rest of the baseline
including old labels except possibly its actual label.
As in [direct powers §4](direct_window_powers.md#4-power-stations-and-step-packets)
these support properties hold for all offers obtained in
a clean subpiece strictly away from marked rail sites.
More explicitly the changed window rail includes just
its selected traversal. The prefix can visit sites of the
original unselected passage, but it misses all other windows
and the rest of X. Its length bound follows by prepending
the traversed prefix of the passage, oriented to avoid
the opposite terminal, and using [the prefix bound](residue_prefix.md#a-through-network).
The final indicated slot is a direct label incidence.
The fine windows avoid preceding damage, so none of their
rail sites is an old label.

Only \(o(m/J_r)\) such fine windows have an eligible old offer.
We check the rates of the
[angular station proof](direct_window_powers.md#4-power-stations-and-step-packets).
If a positive fraction do, take one original parity class
of windows in each parent and group one offer followed by
\(2J_r\) change windows as there, keeping all choices in one
fine window fixed except for the indicated role. One can
concatenate the lists over all parents, retaining unaltered
windows between consecutive offers. This yields
\(m/r^{O(1)}\) stations on a new actual physical rail of
order \(n=\Theta(m)\). There is a genuine g-step between
any successive stations. The changed windows for each step
lie strictly between those two stations. All actual label
targets are in \(H_{\rm old}\).

Take complete sections of order
\(N'\sim n/D^{c'/16}\), trimmed to logical anchors.
Put \(K_0=r^{100}\). Keep powers at most \(K_0\)
without any auxiliary prices. For the others use
[the sparse label calculation](direct_window_powers.md#5-pricing-a-sparse-list).
The number of on-section high stations is
\(O(N'+w+1)\) in total by the linear two-ended count.
All used nonbare costs outside Z total \(O(m^{1-\xi})\)
on any simple path, and the extra prefixes cost at most
\(4J_r^2\) per such use. This is \(o(N')\) in total
on each test, as required. Omit any use of Z at the
bounded price in number of stations. All other stations
above \(K_0\) have largest-price sum per label, added
over the labels in each section, at most \(n^{1-\xi/2}\)
for large n. Indeed take doubling classes of the final
slot maxima from \(K_0/2\) up and use the bin-label
projection and matching of that calculation. Singleton
loss per section is
\(O(N'/K_0+(1+|H_{\rm old}|)\log n)\) by a crude sum.
To check the rates without a dependence of \(\log n\)
on r, note that **every fixed power of** \(\log n\)
is negligible compared with r. The \(O(m^{1-\xi})\)
matching bill per class proves the cap. The total loss
including matching and trimming is negligible compared
with the original station count, which is at least a
constant times \(m/J_r^2\).


In some section take \(N'/r^{O(1)}\) stations of one
common power c and one coordinate residue modulo g.
The loss for powers is only logarithmic after omitting Z.
At \(c>K_0\) use the entire section, with at most
\(n^{1-\xi/2}/c\) different labels exterior to it.
[The integer and disjoint-span test](direct_window_powers.md#6-the-angular-test-at-the-actual-power)
has \(\Omega_g(\log n)\) eligible exponents and loses
\(O(\log^2 r)\) by discrepancy. This gives the same
projection contradiction. For \(c\le K_0\) use pieces of
\(\lfloor D^{c'/8}\rfloor\) sites free of old labels.
There are \(N'/(D^{c'/8}r^{O(1)})\) such pieces with
density at least \(1/r^{O(1)}\), since those meeting
old labels cost at most \(D^{c'/8}|H_{\rm old}|\) sites.
Each has \(\Omega_g(\log D)\) eligible levels, more than
the \(O(\log^2 r)\) possible losses. One power opening
per piece contradicts the \(O(|H_{\rm old}|\log n)\)
projection count. In this test **only the old labels**
must be absent internally. New cuts on X are actual rail
sites, not obstacles to the horizontal passage. This
proves the claim for each fixed g and hence for their
finite union.

## 4. Selecting a level and paying for the actual stations

Take one constant G and number of transitions A, to be
fixed below. On the successive window memberships of
any original rail position, at most
\(1+\lceil\log_2 G\rceil\) transitions can end with a
variable gcd at most G different from the parent's gcd.
Therefore at one transition the fraction of positions
in those unstable windows is at most
\((1+\lceil\log_2 G\rceil)/A+o(1)\).
Keep its fine level and exclude those windows and the
negligible loss of §3. Every remaining fine window is
of one of the following kinds.

* It is exact or has gcd larger than G.
* Its gcd lies in \([3,G]\), equals the parent's gcd
  and it has no eligible old offer.

Apply [the local structure result](ratio_window_structure.md).
It gives one true traversed rail of the same length, and
power stations on all but at most
\[
          C m\log(2G)/G + m(1+\lceil\log_2 G\rceil)/A + o(m)
                                                                  \tag{2}
\]
sites. The leading constant C is absolute. All arm
prefixes cost at most \(4L^2\) up to rounding. Besides
the labels H of the fine level there is a set Y of at
most \(m/(L')^{c''}\) auxiliary labels on the rail, with
\(c''>0\) fixed. The only stations ending in \(Y-H\)
have powers one or two, or have bounded prices depending
on G as specified in the local proof. We describe below
the small modification when that bound is larger than two.
The station supports are private off their labels with
the permitted one-sign pairs. They have the true single
slot or three-contact last-part structure used in
[the high-modulus calculation](unbounded_window_moduli.md#3-which-stations-can-defeat-the-summed-cap),
except for the separately indicated short Y offers.
In particular each station with price above \(L^{10}\)
ends in H and the bare prefix is negligible compared to
the tested price.

If the conclusion fails along a subsequence, omit all
stations using a final three-contact passage at price
\(\ge m^{1-\lambda}\). These are \(o(m)\), since at
least half would otherwise give the required private
family. Omit the bounded number using exceptional
single slots. Let \(n\sim m\) be the total order of
the physical rail. Use complete sections of order
\(N'\sim n/\log^{10} n\) trimmed to logical anchors.
Repeat [the two price tests](unbounded_window_moduli.md#3-which-stations-can-defeat-the-summed-cap)
with \(L^{10}\) in place of \(J^4\), and clipping at
\(n^{1-\lambda/2}\). Here are the details of the
changed scales.


1. The local power-only menus on chords of price above
   \(L^{10}\) still have diameter \(O(N')\), since all
   ordinary path bills are \(O(m^{1-\xi})\) and the
   three-contact uses cost
   \(O(n^{1-\lambda/2}+w\log n)\) by
   [three-contact compression](three_contact_bill.md#3-the-path-bound).
   Pairing each first menu with a unit from the second
   gives \(O((N'+w+1)\log n)=o(n)\) high-price
   on-section stations globally. This pairs different
   sections. Only one use is made of any section.
2. For other high stations use actual terminal maxima P
   in dyadic classes \([D,2D)\), starting above \(L^{10}/4\).
   Bins are measured with \(D'=\min(D,n^{1-\lambda/2})\).
   The final restoration dominates each prefix and supplies
   the margin, cardinality and unit step at that same outlet.
   Thus at most \(O(1+N'/D'+|H|)\) singleton bin-label
   pairs are lost at this scale. A maximal matching of
   higher multiplicity costs \(O(1+(m^{1-\xi}+w)/D)\)
   pairs, since two arms per matched label can be installed
   at once. Removing matched bins loses
   \(O(D'+m^{1-\xi}+w)\) positions and bounds the sum of
   the remaining power caps in this class by the same
   quantity. There are \(O(\log n)\) classes and at most
   two conflict colors. Since \(L\) dominates every fixed
   logarithm power and \(|H|\le m/r^{c'}\), the resulting
   loss across all sections is \(o(n)\). At each section
   the cap sum on labels with power above \(L^{10}\)
   is at most \((N')^{1-\lambda/4}\).

Consequently apply [tiered service](tiered_cap.md) in
each section at \(\alpha=\lambda/4\), using \(Y-H\)
as the first group with its fixed price bound depending
on G. Count H names in the second or third group according
to whether their largest actual power is at most \(K=L^{10}\).
The middle count fits with \(U=r^{c'/2}\) since
\((\log L)^2=o(\log r)\). Pair images remain valid upon
restriction. The resulting fixed unserved fraction
\(c_\alpha\) is independent of G, A and the chosen scales.
Choosing G sufficiently large first, then A sufficiently
large, makes (2) strictly smaller. This contradiction
proves the result.


## 5. Result at the bounded-depth stop

Use [the exact stopping section](far_bare_returns.md#1-result-and-placement)
selected after the initial minimizing restriction of
[three-contact descent](three_contact_descent.md). At that section,
for any fixed \(c>0\), after the indicated common nonbare cut
and any further fixed-power-small deletion, there is a scale
among those of §1 at which
\[
                               k(d)>m d^{-c}
\]
for **bare** proper returns. The scale may depend on the graph
and on the extra deletion. The fixed number of scales can
depend on the deletion exponent.

Indeed choose \(\xi>0\) sufficiently small for all the initial
estimates of that section at once. At level zero the maximization
of score keeping f permits exactly the required bare comparisons,
since a substitution on an entirely bare window misses f and
the other protected steps. At a nonzero stop use §2 and
[window inheritance](window_inheritance.md). All surviving
returns are bare by the common preliminary deletion.
If (1) held at every scale, §1 would give a linear set of
private interiors whose high actual prices exceed the next
stopping threshold, choosing \(\lambda\) also sufficiently
small in terms of the stopping exponents. The auxiliary label
count h of the final window test is \(o(m)\), which suffices
for the [\(O(h+1)\) stopping bound](three_contact_descent.md#5-application-to-sparse-label-restorations).
At most four openings can reach old contacts from a nonzero
stop and the bounded number of permanently damaged inner
neighbors can be omitted as in that argument. Each remaining
base has its two other genuine bare incidences on its through
core, even when this is inside an unused parallel alternative.
The contradiction proves the claimed ratio version. This does
not give a prescribed exponent on a polynomial span matching
or a numerical bound on the unrestricted logical circumference.


## 6. A stronger scale comparison

Fix \(0<\zeta<1\). In §1 one may replace the k hypothesis by
\[
    k(d)\le C(\log m)^C\,m\,2^{-(\log_2 d)^\zeta}               \tag{3}
\]
for fixed C, provided the scales satisfy
\[
   0<a_{i+1}<\zeta a_i/4,\quad
   0<a_*<\zeta a_A/4,\quad 0<a_{**}<\zeta a_*/4 .
\]
Here A can remain unchanged. In particular at the stop of §5,
for any fixed \(\zeta>0\) however small, at least one such
scale has a **bare** disjoint return matching larger than
\(m\,2^{-(\log_2 d)^\zeta}\).

Here are the substitutions to verify the rates. For each of
these scales put \(Z(d)=2^{(\log_2 d)^\zeta/4}\), which
dominates every fixed power of \(\log m\). If d is immediately
followed by e, then \(\log^2 e=o(\log Z(d))\). At the D-cut in
§2 one can use \(m/Z(D)\) for both the damage and the label
count by (3) and the end-strip calculation. In §3 use
\(N'\sim n/Z(D)^{1/16}\) and small-label pieces of
\(Z(D)^{1/8}\) sites, so the low-price coordinate test now
has \(\Omega_g(\log Z(D))\) levels. The losses
\(O(\log^2 r)\) still fit, and the older label charges are
at most \(O(m\log m/Z(D))\). All true large-price bounds
in powers of n are unchanged.

In the local structure proof the total earlier mark count a
is \(O_G(m\log^{O(1)}m/Z(r))\), giving \(aLL'=o(m)\).
The terms \(O_G((1+L')(k(L)+h)\log^{O(1)}m)\) are \(o(m)\)
by \(\log L'=o(\log Z(L))\). The auxiliary terminal count
is at most \(m/Z(L')\). Finally §4 uses \(K=L^{10}\) and
\(U=\sqrt{Z(r)}\) in tiered service, so
\((\log K)^2=o(\log U)\) as required. The high terminal
caps still have the same fixed exponent improvement.
No uniformity of \(c_\alpha\) in \(\alpha\to0\) was used.
