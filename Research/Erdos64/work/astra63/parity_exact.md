# Charging the remaining exact pairs

Use the setting, notation and one-free-label argument of
parity_hulls.md. Suppose \(l\le r\) and use the three groups
\[
    L_0=[0,l),\qquad M_0=[l,r],\qquad R_0=(r,m].
\]
Fix odd-saving anchors with intervals \([a,l]\) and \([r,b]\).
Exclude their components here. Let C be a set of P sites.
The following statement is for full W with exactly two labels
\(x<y\) outside C, both in the same group, such that **all**
proper x,y passages through W have price \(y-x\). Require W to
meet all three groups. The same proof works with just a designated
third group meeting W, as specified below. Take a family in which
the x,y pairs are site-disjoint and the W distinct.
Its size is
\[
             O_e(L|C| + L^2 \Phi_e(2K)),                         \tag{E1}
\]
where \(K\) is the chosen-parity terminal menu size,
\(L=1+\lceil\log_2(m+1)\rceil\), and
\(\Phi_e(q)=L^{C_0/e^2}q^{1+e}\).
A maximal such matching therefore adds only this many labels
to C up to a constant. To reach the hypothesis of just two free
labels, it suffices already to know they are all in one group
and every pair is exact. Three labels cannot be mutually exact,
by the strict triangle inequality for three pendant leaves of
a connecting tree in W.

For pairs in \(L_0\), the third group is \(M_0\), and the right
anchor can be used for parity correction after exiting to that
group. For pairs in \(M_0\), the third group is \(R_0\), and the
left anchor works before entering the middle. Reflect pairs in
\(R_0\). Closed spans meeting the anchor in just the common end
are allowed. Thus from here on all pairs are in one interval I,
all prescribed exits in a disjoint later interval J. A single
passage to J of either fixed saving color can be charged, with
a common additive constant for odd color. The fixed anchor is
in a different component, or a chord.

## Exposing an exit of short-list price

In each selected W fold the C labels to one apex, keeping both
x and y, with no P edges. As in parity_hulls.md, a duplicate or
a dyadic gives a power-priced passage between distinct C labels,
now possibly split by x and y into at most three proper ears.
The price is \(O(m)\) by large_odd_ear.md. The projection at a
fixed power is still simple and dyadic-free. The paired tips
are distinct and off C. Thus these cases cost \(O(L|C|)\).

Take the remaining simple dyadic-free folds. In the graph of W
and its incidences to x,y, the union Y of the x,y passages is
exactly their block chain. All components off the chain attach
at one chain vertex. No such component can attach at x or y
because W is connected after deleting x,y. In particular every
incidence to x,y belongs to the chain.

Choose a contact to J. If some such contact directly reaches Y,
take the corresponding internal vertex u of Y, with a unit edge
to its actual J label z. Otherwise choose a component off the
chain having a J contact, and call its one attachment u. It
has no exterior contacts except u and C. The branch with poles
u and the folded apex is simple dyadic-free with all interior
degrees at least three. Thus at most two incidences reach the
apex, by N after pruning u if a leaf. Delete the apex to prescribe
the neighbor of the desired J incidence. The argument of
parity_hulls.md with u as the free label now gives a proper u,z
path in the branch with price p within six of zero or of a power.
There is one detail if a particular incidence is required. When
u is a leaf at the very neighbor of that incidence, use the
two-edge path without prescribing parity. Otherwise that same
incidence can be the prescribed p or q neighbor in the proof
there. In particular when u's leaf neighbor coincides with the
other apex contact, that proof reaches the desired contact after
the extra pruning. Only one parity is needed here.

Fix a simple x,y passage through u and put t equal to x plus
the distance along it to u. It has total length \(y-x\), so
\(x<t<y\) and its two pieces have lengths \(t-x,y-t\).
Each continued by the exit reaches J with no other P visit.
In particular p is \(O(m)\) by large_odd_ear.md and there are
\(O(L)\) possible p. The saving color of either continuation
is \(z-t-p\) modulo two.

## Laminar clusters and their two orientations

The exact intervals are laminar. A strict crossing
\(x<x'<y<y'\) permits the two-ear reversal of even saving
\(-2(y-x')<0\), impossible. Work at one dyadic scale
\(D\le y-x<2D\). Its maximal intervals are disjoint and
each contains a chain of nested intervals: two disjoint
descendants of the same scale cannot fit. Call the records
of each maximal interval a cluster. Color clusters periodically
in their P order with eight colors and use one class. The
enlargements of its maximal intervals by \(2D\) on either side
are pairwise disjoint.

In a cluster take the innermost record i as the exit, with
parameters \(x_i,y_i,t,z,p\) as above. For every interval j of
the cluster the following two alternatives exist.

* From the left, turn at \(x_j\) to \(y_j\) on its exact
  passage, go backwards along P to \(y_i\) and leave via the
  right part of i and the exit to z. The cost through this
  portion **including the P prefix up to the turn** is
  \[
                     v^L_j+p,\qquad v^L_j=2y_j-t.
  \]
* From the right, turn at \(y_j\) to \(x_j\), go forwards
  to \(x_i\), and leave via the left part of i and the exit.
  The cost **including the P suffix from the turn** is
  \[
                     m-v^R_j+p,\qquad v^R_j=2x_j-t.
  \]

For j=i use just the direct left or right continuation,
respectively, giving \(v^L_i=v^R_i=t\). These are two alternative
uses, never simultaneous in the same cluster. Each route enters
from just one end of the cluster and leaves it for z.
It touches no P site outside the cluster except z on that turn.

Pair the L values and R values in **independent increasing order**,
so the two ancestor lists have opposite nesting orders. This
gives one virtual record per original rank, all sharing z.
Thin by the innermost p and by the color \(z-t-p\bmod 2\),
keeping whole clusters. The cost across classes is \(O(L)\).
For a virtual record put
\[
  X=(v^L+v^R)/2,\quad Y=z,\quad
  P_* = p+(v^L-v^R)/2,\qquad
  A=v^R+z-p,\quad B=v^L+z+p .
\]
Thus \(A=X+Y-P_*, B=X+Y+P_*\).
We have \(v^L\ge t\ge v^R\), so \(P_*>0\).
Both v's are congruent to t modulo two, hence X is integral.
The three coordinates \(v^L,v^R,X\) strictly increase together,
including across clusters by their spacing. In fact \(X=x_j+y_k-t\) belongs
to the physical cluster since \(x_j\le t\le y_k\), though
no turn at X itself is asserted.

## Growth with virtual records

Apply the proof of (4) of length_growth.md to the virtual records.
Here are all the changes to the hypotheses and realization checks.
For E use even savings of physical routes retaining the whole
middle. For the x range use the full extent of the physical
clusters touched by the subfamily, and for the y range use
the actual z range. The two orientations are allowed, with zero
always included. Take
\[
                b(D')=|\{z-v^L-p\text{ in }D'\}|.
\]
These single savings are real by the left use, corrected if
necessary by the same fixed anchor. Therefore \(b\le K\).
The anchor is not used to realize any member of E.

For a gap in the first rail from an earlier to a later cluster,
at its first end use the left alternative and at its last end
use the right alternative, reversing traversal when necessary.
The change contributed by this gap and its two turns is
\(v^R_{\rm last}-v^L_{\rm first}-2p\), before adding the
omitted distance on J. This follows by taking the actual turn
sites and subtracting the costs above. The left alternative uses
P only on the deleted side of its turn, as does the right one.
Different clusters are disjoint. The reversal for a strict ascent
therefore has even saving \(A_{\rm last}-B_{\rm first}\ge0\).
For an inverted pair c,f the signed contribution is
\[
      \delta_{cf}=v^R_f-v^L_c+z_c-z_f-2p
                 =(Y_c-X_c)-P_{*,c}-(Y_f-X_f)-P_{*,f}.
\]
In the additive inclusion (5) of length_growth.md all chosen
records have distinct z, hence belong to distinct clusters.
The two forward rails, joining ear and final reversal have the
same physical trace, with precisely the displayed gap corrections.
There is no crossing of any retained P edge inside a cluster
by its own alternatives. Each selected turn has the common
saving color, so the even number of turns gives an even saving.

For equal z both A and B strictly increase in X order at fixed p.
For strict ascents this follows from the reversal, and
\(A+B=2(X+Y)\) as required in the low-growth estimate.
The values counted by b are distinct on a tie class, while
at a fixed value of \(z-v^L-p\), z strictly increases with X.
The elementary \(2q^2\) bound follows by reversing from the
first member of each such list. For strictly nested families
the b ranges are disjoint, and the E menus add. Indeed the
z ranges are disjoint so no cluster is split between them,
and physical cluster ranges follow the X ordering. An outer
route retains the whole inner section, exactly as required.
Thus \(q=b+|E|-1\) has all the same monotonicity and nesting
properties and \(q\le2K\). The rest of the growth estimate is
algebraic, in particular
\(A_i-\delta_{if}=B_f-2(X_f-X_i)\) still holds.
The bound per class is \(\Phi_e(2K)\). Summing over scales,
colors, prices and group choices proves (E1).
