# A matching bound for exits from one side

Use the [middle argument](parity_middle.md) with I strictly before J
and \(K\) the number of lengths in the specified parity of P.
The following applies to any two disjoint intervals I,J in that
order. Assume we have a matching of pairs \(x<y\) in I. Thus all
endpoints on I are distinct. Use different full components W for the
different pairs. Each pair has the following data.

* A chosen proper x,y passage Q **of even saving**
  \(s=y-x-|Q|\ge0\). Zero is allowed.
* At an internal site of Q there is a path of price p going to a
  site z in J. Its interior lies in W off Q, and it meets P only
  at z. The prices belong to a list of size \(O(L)\), where
  \(L=1+\lceil\log_2(m+1)\rceil\). The sites z may repeat.
* Either the x-to-z passage using the initial part of Q has even
  saving or a fixed odd anchor is available on P after J, possibly
  beginning at the last site of J. Its interior is off P and all
  these components. One may instead use an anchor before I.

**Theorem.** For every fixed \(\eta>0\), if \(K\le m^{1-\eta}\)
then the matching has size \(O_\eta(m^{1-\eta/2})\) for large m.
We can suppose \(0<\eta<1\). No relation between an exit price and
the diameter of I is required. We use the [growth argument](length_growth.md)
and its [two orientations for exact prices](parity_exact.md).
In particular we count sets of integer lengths. The following
correction is needed since replacing a passage by an exact one
can give a virtual length with no physical realization.

## Grouping and a bounded number of uses

At each dyadic span scale \(d\le y-x<2d\), group by the interval
of d consecutive sites containing x in a fixed partition. In
each group all x precede all y and the group fits in a cell of
at most \(3d\) consecutive sites, intersected with I. Color these
groups by partition index modulo 16. Cells of one color are
separated by more than \(8d\). Work in one class.

Let \(n_j\) be the maximum size of a strictly nested list in cell j,
one list fixed for that cell. Let \(K_j\) count even savings including
zero using only changes in that cell and its assigned components.
Then \(\sum_j(K_j-1)\le K-1\) by physical independent choices.
Each \(n_j=O(K)\) by the final observation in
[the middle argument](parity_middle.md), using the exit of the
innermost record. If the initial half has even saving to z so
does the other half, since Q has even saving. Applying (4) of
length_growth.md in its distinct-tip form inside each cell and
summing, the number of pairs in this class is at most
\[
                 L^{O(1/e^2)}(K+2\sum_j n_j)^{1+e}.        \tag{1}
\]
This uses only the actual Q's.

We recall a detail of that proof. In the order calculation for
a family D of records, to use (4) at a fixed \(e>0\) it is
enough to have a monotone nonnegative integer weight q, zero
on the empty family and superadditive under strict nesting.
It should pay separately for the tie budget b used there and
for the number of values, including zero, of the signatures (5)
in that subfamily with at most
\[
     H=2(2\lceil3/e\rceil+6)+2
\]
records actually used. A signature counts one selected inverted
pair per chosen earlier family and the two final records of
the reversal. Earlier families making zero contribution can
be skipped.

Indeed with \(\rho=e/3\), the history product in one induction
step grows by factors greater than \(q^\rho\). Whenever a new
anchor g and a nonempty later family exist, the bounded signature
test gives the upper bound q on the product cardinality by (5).
Already the first \(\lceil1/\rho\rceil+1\) history entries
would exceed that bound. The extra final phase with no anchor
causes no further history growth. Smaller inductive calls have
empty history. This proves sufficiency of H with room to spare.
One must also check the strict increases of A and B used in (6),
the bound for one y class and the elementary small-weight bound
of that proof. These checks are given below. Positivity of
the bounded signatures is not used in (6)–(10).

## The two directions and their exact errors

Within each cell take the innermost pair i of its chosen list
as the exit. Put \(t=x_i+\) the length to its gate along \(Q_i\).
Use all **strict** ancestors j as in parity_exact.md. Omitting
the innermost record from this count loses at most a factor two
for cells of size at least two. For a cell with just one record
use that record alone. Virtual prices of Q's are their spans.
For strict ancestors the virtual coordinates are
\[
                 v^L=2y_j-t,\qquad v^R=2x_j-t.
\]
These are independent uses, paired in increasing order of each
coordinate, so the two associated ancestors may differ. From
the left turn at \(x_j\), go along \(Q_j\), backwards to
\(y_i\) on P and along \(Q_i\) to the gate. From the right
turn at \(y_j\), go along \(Q_j\), forwards to \(x_i\) on P
and along \(Q_i\) to the gate. In either case exit to z.
The physical costs including the corresponding initial P
piece (prefix or suffix) are respectively
\[
           v^L+p-s_j-s_i,\qquad m-v^R+p-s_j .
\]

For a singleton cell take \(v^L=v^R=t\). Go directly from
the appropriate end of Q to the gate and exit. The costs are
\(t+p,m-t+p-s_i\). Thus in all cases the physical saving equals
the virtual saving plus at most two ordinary single savings per
record, each nonnegative and even. The two possible orientations
have the same color \(z-t-p\) modulo two.

Split cells further by the exit price p and that color.
In each class formal records are
\[
 X=(v^L+v^R)/2,\quad Y=z,\quad P_* =p+(v^L-v^R)/2,\qquad
 A=v^R+z-p,\quad B=v^L+z+p .
\]
The virtual prices are positive, and \(A=X+Y-P_*, B=X+Y+P_*\).
In fact X lies in the cell since for two chosen ancestors
\(x_j\le t\le y_k\). The two v coordinates and X are strictly
increasing together, also across cells by the spacing. For a
strict ascent in both X,Y or a tie in Y, both A and B strictly
increase because p is fixed. The overlap bound in (7) of the
growth argument holds directly here since \(B_{f_j}-B_{f_{j-2}}\)
is at least the increment of \(v^L\), which need not be the
increment of X. To check the bound quantitatively, consecutive
representatives \(f_{j-1},f_j\) have strictly increasing z
and hence lie in different cells. Each v lies within \(2d\)
of its cell. Thus the increment of \(v^L\) between those
representatives is at least one fourth the increment of X,
which suffices with a larger absolute overlap constant.

As in parity_exact.md, the physical realization of a signature
keeps all P edges except in the range of its cells and the range
of its z's. It uses the left alternative at the first end of a
deleted gap on the first rail and the right alternative at the
second end, even if traversed backwards. No cell occurs twice
since the selected z's differ.

Its virtual total is exactly (5) by the two formulas for the
rail gaps in that proof. All selected turns have the same color
and an even number are used. A single left use gives the virtual
saving \(z-v^L-p\), adding the same fixed anchor saving for
all such uses if their color is odd. This anchor is never needed
for signatures.

## Reserving earlier cells

Let \(h=2H\), \(F=m^{\eta/(20h)}\). Process cells of this
price and color in order on I. Starting with \(Z=\{0\}\),
let Z at the start of a block be the sumset of the single
Q savings, with the option zero, independently one per earlier
cell. Thus \(|Z|\le K\). Take the longest remaining initial
block such that, for U the union of zero and all single savings
of the lists of its cells,
\[
                           |Z+U|\le F |Z|.
\]
The empty block is permitted. If further cells remain, set aside
the very next cell and restart with every processed cell including
that cell available to form the new Z. Its cardinality has grown
by a factor greater than F, since its sumset includes the former
Z plus the whole union that failed the test. Thus there are
\(O_\eta(1)\) blocks and set-aside cells. The latter already
cost \(O_\eta(K)\) ranks by the individual bound above.

Fix one block. There is a nonempty \(Z'\subseteq Z\) with
\[
                     |Z'+hU|\le F^h |Z'|.                  \tag{2}
\]
Here hU denotes a sum of h copies allowing repetitions.
For completeness choose \(Z'\) minimizing
\(\lambda=|Z'+U|/|Z'|\). For a finite ordered list of translates
\(Z'+a\), the part duplicated in earlier translates has size t
and its sum with U has size at least \(\lambda t\) by minimality.
Those latter sums are already in the enlarged earlier union.
Hence at most \(\lambda(|Z'|-t)\) new elements appear on adding
the enlarged translate. Summing over a proves
\(|Z'+A+U|\le\lambda|Z'+A|\) for every finite A. Iterate.

If R is any set of actual even savings realized in this block
while retaining the earlier cells intact, and using none of
their components, then \(|R+Z'|\le K\). Earlier choices substitute
independently. In particular
\[
                    |R-hU|\le K F^h.                       \tag{3}
\]
Indeed for each difference fix one representation r-u. Encoding
this and \(a\in Z'\) by \((r+a,u+a)\) proves
\(|R-hU||Z'|\le |R+Z'||hU+Z'|\), and (2) applies.
Hence (3) bounds the number of virtual single savings, with
or without the common translation.

## Paying for the local weights together

For a nonempty subfamily D in the block write \(V(D)\) for
its virtual signatures with at most H records, including zero.
Count precisely the patterns in (5) of length_growth.md.
At the same time write \(R(D)\) for their physical realizations
and zero, enlarged to include the ordinary single Q savings of
all records of every cell touched by D, even if not in D.
These are all even. Let \(M(D)=\max R(D)\). Then
\[
             V(D)\subset[-hM(D),M(D)],\qquad
             V(D)\subset R(D)-hU .
\]
The first inclusion uses the sign of the corrections. The
second uses their number.

For strictly nested nonempty subfamilies \(D_j\), the physical
sets \(R(D_j)\) add. Indeed distinct z ranges ensure that cells
are not shared, and thus their cell ranges are strictly separated
in the opposite order. Every physical signature retains the whole
middle portion between the cell range and the z range and uses
only its own components. The single Q savings do so as well.
Thus all sums can use one substitution inside the next in the
usual nested order. In particular \(\sum_j M(D_j)\le m\).

We claim
\[
                  \sum_j (|V(D_j)|-1)=O(hLK F^h).            \tag{4}
\]
Indices with zero maximum contribute zero. Group the others by
dyadic scale \(b\le M(D_j)<2b\). Within one scale place the
j's in any order, translating each \(V(D_j)\) by the sum of
the preceding maxima of this scale. The translates lie within
\([-2hb,2b]\) of their translation points, which are spaced by
at least b. So their overlap multiplicity is at most \(2h+4\).
Each translated signature is in \(R-hU\) where R consists of
sums from all the \(R(D_j)\) in this scale. The translation
uses actual physical choices for the preceding j's and zero for
later ones. Thus only the current j needs corrections. All
earlier cells before this block are untouched. Apply (3)
and sum over scales. This proves (4) even for negative virtual
signatures.

Define \(b(D)=|\{z-v^L-p\text{ in }D\}|\), and let q(D) be
b(D) plus the largest left hand side of (4) over strictly nested
lists of subfamilies in D. The weight is monotone and
superadditive under strict nesting. Indeed the single savings
have disjoint ranges in strictly nested families and lists
inside the separate families concatenate. By a one-member
list it pays for all bounded signatures in D, including
zero when D is nonempty. Each tie class has size at most b(D).
At a fixed value of \(z-v^L-p\) the z's strictly increase in
X order. Taking reversals with the first member gives distinct
virtual signatures since A increases strictly. This gives the
elementary \(2q(D)^2\) bound. All checks at the start of the
proof are now supplied. By (3),(4) the weight of the entire
block is \(O(hLK F^h)\).

Apply the bounded-history growth argument with \(e=\eta/20\).
There are at most \(O_\eta(L^2)\) classes and blocks overall,
including colors, price choices and span scales. The sum of
the \(n_j\)'s is at most
\[
                L^{O_\eta(1)} (K m^{\eta/20})^{1+e},
\]
also counting the losses of one innermost record per nonsingleton
cell and the set-aside cells. By (1) the matching size is at most
\[
                L^{O_\eta(1)} (K m^{\eta/20})^{(1+e)^2}.
\]
Since \((1-19\eta/20)(1+\eta/20)^2 < 1-\eta/2\)
the claimed bound follows. All constants can depend on the
absolute price-list constant. No formal path with a virtual
edge is used as evidence for an actual prescribed length.
