# Aggregate terminal coverage with just one active crossing per cut

This is a finite coverage test for **any** family of marker cuts containing at least one nonbare slot. It uses the actual physical menus in the regions between the cuts. The proof does not assume that the terminal target \(2^j-2\) is absent.

Take an actual rigid opening below N with omitted marker e between the bivalent roots s,t. Assume every nonbare slot is built over children supplying raw through intervals of excess at least three, as at every node in the derivation of a [least weak failure](bounded_gap_singleton.md). For each nonbare slot use the sum of such raw intervals with the actual joins, before any truncation. The lower endpoint on each child is at least two in this setting by the parallel exclusion. For l children and z identifications the supplied slot excess c is at least \(2l-1+z\), and its width is at least \(5l\). In particular
\[
                      c=1\quad\Longrightarrow\quad a\ge4       \tag{1}
\]
for a chosen interval starting at a, since then there is one child with two ordinary leads.

Select any k distinct three-edge cuts of the restored skeleton containing e with **at least one** nonbare real crossing each. There is no requirement of gaps in their order. At each cut designate a preferred nonbare crossing, with chosen width \(w_i\). Let U be the sum of the \(\lfloor k/2\rfloor\) smallest of these widths.

**Claim.** For integers \(T\ge3,\ k\ge224T\), at least one of the following occurs.

* An integer interval of raw terminal prices has excess at least T.
* A real turn in one of the end or intervening regions has consecutive prices
\[
                  z<z',\qquad z\le 2d+1,\quad z'-z\ge U+2 ,      \tag{2}
\]
  with d the actual distance in that region.

For example, at the least failed root this forces (2) for any such list of at least 672 cuts. Every one of these crossings may have a bare alternative. For double-active crossings use [the shorter test](cut_continuation.md#consequence-for-all-double-crossings). The constants below give a convenient linear comparison and are not optimized.

## A lower score on all assignments with enough active choices

Use [the region geometry](any_double_cuts.md), permitting contact coincidences and trivial turns. Encode the preferred crossing by 0 and the other one by 1. A choice of k bits gives one simple terminal routing with independent slot choices and one turn per region.

Assume no gap (2). In any assignment with at least \(\lfloor k/2\rfloor\) zero bits the chosen crossing intervals start with width at least U. For each nontrivial turn of maximum M stop at the first price reaching \(\min(M,2d+2)\). All intervening steps are at most \(U+1\). Absorb the entire stopped span into the interval, using the overlapping or abutting translates. The lower endpoint of the resulting interval is the sum of the actual chosen crossing lows and the shortest turn distances for this assignment.

For middle i between crossings i and \(i+1\) write \(g_i(a,b)\) for the turn gain (maximum minus twice minimum), capped above at two. By [prescribed continuation](cut_continuation.md), every entry is at least minus two and both the row and column sums are at least minus one. Capping maintains the latter property. The outer gains are nonnegative. Give state 0 a lower credit of one and state 1 a lower credit of minus one, using the true qualifying interval even if that second crossing is active. The actual interval has excess at least
\[
             E(z)= k-2\sum_j z_j+\sum_{i=1}^{k-1}g_i(z_i,z_{i+1}).
                                                                  \tag{3}
\]
Every preferred slot of excess above one adds its extra units. Every used active alternative adds at least two. Suppose the terminal interval conclusion fails. In particular \(E(z)\le T-1\) and the same bound holds after these extra credits.

## Almost every middle would have a forced table

Write \(A=E(0,\ldots,0)\). At each middle put
\[
 x_i=1+g_i(0,0),\quad
 r_i=x_i+g_i(0,1),\quad s_i=x_i+g_i(1,0).
\]
Both r and s are nonnegative. We have \(A=1+\sum x_i\). For the two alternating assignments \(z,\bar z\), including both parities of k,
\[
                 2A+E(z)+E(\bar z)=2+\sum_i(r_i+s_i).
\]
It follows that \(2-T\le A\le T-1\) and \(\sum_i(r_i+s_i)\le4T\).

Let \(e_j\) be the change of (3) from all zeros on switching just one interior index \(2\le j\le k-1\). Then
\[
              e_j=-2(x_{j-1}+x_j)+r_{j-1}+s_j .
\]
Nonadjacent switches are additive. Switch all indices with positive change of one parity and then do a **separate** test of the other parity. Each time at least \(\lfloor k/2\rfloor\) zeros remain, so the sum of all positive changes is at most \(2(T-1-A)\le4T\). The total of all changes is at least
\[
              -4(A-1)+2(x_1+x_{k-1})\ge -4T .
\]
Consequently at most \(12T\) of the integer changes \(e_j\) are nonzero.

Exclude a middle i from the next test if it touches the first or last index, if one of \(e_i,e_{i+1}\) is nonzero, or if \(r_i+s_i>0\). This excludes at most \(2+24T+4T\le29T\) middles. For any other i, switching **both** adjacent bits at this middle changes (3) by
\[
             g_i(0,0)+g_i(1,1)-g_i(0,1)-g_i(1,0)
                       =3x_i-1+g_i(1,1).
\]
The row lower bound gives \(g_i(1,1)\ge x_i-1\). Thus this change is positive if \(x_i\ge1\), or if \(x_i=0\) and \(g_i(1,1)=2\). Fewer than \(6T\) unexcluded middles can meet these conditions. Otherwise take \(2T\) of one residue class modulo three. Their switches are additive, use just \(4T\) bits and raise A by at least \(2T\), impossible.

Outside at most \(35T\) middles, therefore, \(x_i\le0\) and at zero \(g_i(1,1)\le1\). We have \(x_i\le3\), and \(x_i=3\) costs at least two in \(r_i+s_i\). Thus the total of its positive values over the whole list is at most \(2(35T)+2T=72T\). The lower bound on A now shows that at most \(73T\) indices have \(x_i=-1\). Hence outside at most \(108T\) middles,
\[
             g_i(0,0)=-1,\qquad g_i(0,1)=g_i(1,0)=0,\qquad
                            g_i(1,1)\le1 .                       \tag{4}
\]

## Tight tables still give a change of real starting price

Call an interior index available when **both** adjacent middles obey (4). At least \(k-2-216T\) indices are available. Switching any one of them has score change zero. This property persists simultaneously for any subset of pairwise nonadjacent available indices.

The total extra credit on the all-preferred assignment bounds the number of preferred slots of excess greater than one by \(T-1-A<2T\). Fewer than \(2T\) available indices can have an active second choice. Otherwise T nonadjacent switches would contribute at least \(2T\) extra units with no score loss. Retain only the available indices with preferred excess one and a bare alternative. Excluding also one chosen index of globally largest preferred lower price leaves at least
\[
                      k-3-220T\ge4T-3
\]
such indices. Take T pairwise nonadjacent ones.

At a retained index j write a for the preferred lower price. By (1), \(a\ge4\). Since the actual uncapped gains in (4) coincide with the displayed data, [the tight-table distance bound](cut_continuation.md) applies on both sides. Changing to the bare choice **decreases** the terminal interval's lower price by an integer r satisfying
\[
                          a-3\le r\le a+3.
\]
Indeed the crossing price goes down by \(a-1\) and the changes at the two adjacent turn minima each belong to \([-2,1]\). The same inequalities apply after any previous switches in the list. Their affected middle regions do not overlap.

Start at all zeros and perform the T switches in turn. Each resulting assignment has its own full terminal interval of excess at least A. After a switch the new lower start p still counts the unchanged global maximum preferred lower price, and at least one per other crossing, so \(p\ge a+k-1\). In particular \(p+A+1\ge r\) by the bound on A. The new interval reaches at least one below the preceding lower endpoint \(p+r\). Consequently these intervals overlap or abut, even if A is negative. The final union has excess at least \(A+2T\ge T\), by keeping the old top and using the decrease of at least T in the bottom. This contradiction proves the claim.

## What transfers

At a least-order weak failure, \(T=3\) suffices. The early turn is a physical passage in a proper region with at most four missing logical boundary directions and hence at most four units of truncated degree deficit. An identified contact can lose two physical edges for one omitted direction. Any conversion to ordinary bodies must account for all those losses. The [spare-elimination test of Vivian 371](https://github.com/EvanDashRust/Conjecture-Killers/blob/9e6fe49a553b2810392e96a076cf4efc4ad2bd24/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-371.md) gives an ordinary gap up to a bounded loss **or** a near-dyadic cycle under its hypotheses. A repeated contact may be a leaf and requires the corresponding chain reduction. A cycle of price one or more above a dyadic is not itself an exact contradiction. If the turn is in a middle or an outer region and the gap ratio never exceeds \(R_*>0\) there, (2) instead implies
\[
                          d\ge\frac{(U+2)/R_*-1}{2}.
\]
A bound at ordinary bodies has not been interchanged with one on these turns.

This gives a uniform test for one-active marker cuts without an order estimate or a global circumference hypothesis. It does not force a large number of such cuts at every hypothetical failure.

## Checks and related coverage

Run `python -B check_row_gain.py` and compare [the receipt](check_row_gain.txt). This checks the row and continuation assertions on 2,400 ordered rows and 1,152 joined-piece orientations. It also checks the score identities on 279 allowed arrays and 204,150 orientation vectors of 1,050 schematic chains. The long neutral tests separately compare the terminal intervals at 69 switches. These are finite controls. Some tight tables tested in the arithmetic are not asserted to have physical realizations.

The [positive-cross tests](check_positive_cross.txt) exercise the two target scores and the equality cells. In the written [positive-cross proof](positive_cross.md) the initial start selection has been restricted explicitly so a high terminal is never inadvertently used twice in the disconnected case. For the case without any long sequence of marker cuts, use the [three-direction](three_direction_gap.md) and [three-real-edge cut](four_cut_gap.md) tests with [their receipt](check_direction_gaps.txt). Those require a real price gap locally but need not provide the aggregate bound U here. The proof inputs include the earlier computer-assisted detour estimates. No new Lean certification is asserted.
