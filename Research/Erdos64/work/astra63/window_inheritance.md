# Passing the window test to a three-contact interior

30 December 2026 UTC. This specifies the scope of
[the subpower window test](unbounded_window_moduli.md). It
does not require a fresh logical derivation of a chamber where
only three older contacts, rather than two poles, are available.

## 1. Local setup

Use one rigid opening G of an ordinary body B below the one-defect
minimum N with terminal maximum b tending to infinity. Its marker
is present only for connectivity. Take all the hypotheses of
[the narrow opening](narrow_return_cut.md#1-statement) so the
width w and the arbitrary-path bill on nonbare slots outside Z
are at most \(b^{1-\kappa}\). Here Z contains a bounded number
of logical slots.

Let U be a nonempty connected logical interior avoiding the
marker ends. Its entire exterior neighborhood is in a set
\(H_0\) of at most \(m^{1-\delta_0}\) actual sites, with
\(\delta_0>0\) fixed. Use two different exterior contacts
s,t as its terminals. Assume the following.

* Two disjoint exterior links in G from the marker ends to s,t
  allow **every** proper passage between s,t through U as the
  middle of a terminal route. There are two such exterior
  choices with total costs differing by one. Each choice
  misses U including its open slot supports. The choices
  may overlap one another. Other exterior contacts may lie
  on the links.
* No slot of Z touches U. Take an actual s,t passage X through
  U maximizing the **sum of the true slot maxima**, with
  value p. Suppose \(p\ge b^{1-\kappa\eta}/2\) for fixed
  \(0<\eta<1\). Write m for the number of bare logical steps
  on X. Thus \(m\sim p\) by the path bill. This is the m in
  the size hypothesis on \(H_0\).

Use any matching of proper X returns **inside U**. Each has
different nonterminal rail sites as tips, with its open interior
off X and missing all outside contacts. For any fixed
\(0<\delta<1\), allow deletion of \(O(m^{1-\delta})\)
specified sites for this matching test. Take an integer span
threshold \(d=m^{o(1)}\), in logical steps. Then if fewer than
\(m^{1-\delta}\) such returns of span at least d can be taken
disjointly including tips, there are \(\Omega_\lambda(m)\)
private three-contact interiors with
[the high-price properties](unbounded_window_moduli.md#1-result)
for any sufficiently small fixed \(\lambda>0\). The interiors
are **strictly internal to U**, and their three external contacts
may include old exterior contacts. At most the total number of
edges from U to \(H_0\) of the resulting interiors have such
an old contact. In particular for three old contacts with at
most four incidences we may discard these few exceptions.

## 2. Verification

Use [the width-window cut](width_exact_windows.md#2-the-cut-and-the-windows)
only in U, adding \(H_0\), the two ends and the deleted sites
to its label set H. One may discard a bounded end strip for
the matching test. The Menger test against the rest of Q is
unnecessary since no open return in U can meet the exterior
and the two ports are labels. All other separator charges are
as there. The number of labels satisfies \(|H|\le m^{1-\delta'}\)
for a fixed \(\delta'>0\). Each open piece used in a window
retains every original incidence to H. In particular no star
loss at a new interior site arises from working in U. A restored
group with a logical interior has at least two different label
neighbors besides its one joint, by 3-connectivity in the
**original** capped G. No minimum assertion about a modified
or compressed graph is used.


Every simple change to the rail by through passages in these
windows can be made in the indicated terminal route. Its
exterior unit change gives the reserved step wherever needed.
The original maximizing physical price p is used **only on bare
windows** in the local comparison. We already discarded all
windows incident with a nonbare spine step, losing
\(O(J b^{1-\kappa})=o(m)\) sites. Any longer bare passage
in a retained window would strictly improve the summed
slot maxima while using a proper s,t passage entirely inside U.
Thus the same window lengths are maximal and the same true
difference gcd conclusions apply. There is no assertion about
a larger number of bare steps on all alternative routes through
an omitted nonbare step. The sections of the new X obtained
by changing traversals have order \(\Theta(m)\) in total.
Indeed the cost contributed by all original nonbare steps
is \(O(b^{1-\kappa})\), and in the bounded-modulus case the
unchanged parity class of windows preserves a fixed positive
fraction of X.

The only growth comparisons required in
[direct window powers](direct_window_powers.md),
[subpower windows](subpower_windows.md) and
[the final cap calculation](unbounded_window_moduli.md#3-which-stations-can-defeat-the-summed-cap)
are \(T,w,|H|+1\le m^{1-\xi}\) at some fixed \(\xi>0\),
and \(O(\log m)\) possible powers and dyadic classes of
true prices. Here use \(T=b^{1-\kappa}\) as a path budget,
without requiring it to be a bound on slots of Z. Both
conditions hold by hypothesis on p and the physical
\(O(b^2)\) path bound. Any tested path on a section plus
its selected station arms is an actual logical path in G,
so the original path budget applies. The other payment
from [three-contact compression](three_contact_bill.md)
takes place in the full G as well. At an on-section label
every charged substitution remains within U, since the
changed part goes by one arm to an actual label site in its
own section. It therefore extends on the very same terminal
route. The two terminal sites s,t can be discarded at the
first and last sections if necessary. A label off the section
is used only for the separate projection or arbitrary-path
test. No concatenation along a repeated exterior contact is
needed.

These checks give the stated implication. The new high
interiors arose in proper hanging components off the selected
bare cores inside U. Their old boundary incidences, if any,
are different for different interiors. If a threshold
\(p^{1-\lambda}\) instead of \(m^{1-\lambda}\) is preferred,
apply the result with \(\lambda/2\). If a count
\(p^{1-\delta}\) of returns is required, apply it at the
stronger count \(m^{1-\delta/2}\), allowing the same deletion
bound. The same reasoning also permits a top section X of a
true-maximizing route with the other parts fixed, when the
ends of the section and the rest of the route are protected
and the sparse-boundary condition holds.
