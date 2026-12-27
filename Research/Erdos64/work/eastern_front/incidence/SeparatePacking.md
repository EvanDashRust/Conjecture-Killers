# Separate packings for the two lengths

**Written theorem with a finite induction certificate, 27 December 2026.** Use the unrestricted order and size minimum and the projection budgets of [NearTree](NearTree.md). Every single mixed group satisfies
$$
 \boxed{T\ge2.}
$$
There is no rank restriction. The proof concerns one group at a time, independent of the choice of assignment. It uses Section 1 of NearTree and does not use the second-witness comparison of its later sections.

The key change is to maximize free triples for the four-edge projection while separately testing direct paths and legs for the eight-edge projection. The two packings may overlap arbitrarily. No cycle with incompatible lengths is used.

## 1. The three cases at cost one

[EqualityTree](EqualityTree.md) excludes $T=0$. Suppose $T=1$. With $A$ the blank count, $k=u+L$, $M$ the ordinary marked packet weight and $\nu=M-K-u+X$, [NearTree, equations (2) and (3)](NearTree.md#1-mixed-singles-at-cost-one) leaves the cases in the table below. The lower bounds on $p$, the maximum number of disjoint seven-vertex paths with marked ends in the chosen tree, follow from its [finite output](check_near.txt).

|$d$|$A$|$C$|$k$|Lower bound on $p$|
|---:|---:|---:|---:|---:|
|1|12|1|0|4|
|2|5|0|0|2|
|2|13|1|0|4|

We have $0\le\nu\le C$, $p\le g+2$, $g\le d+C-\nu$ and $f+g=M+C+d-2-\nu$. In particular, the first row forces $\nu=0$. In the last row, if $\nu=1$ then $g=2$ and $f=M-2$.

### Twelve positions

We give a direct proof of the twelve-position check of [the interval search](../review/check_intervals.py). Suppose $\nu=0$. Since $k=0$ we have $M=K-X$. The first paragraphs of [EqualityTree, Section 3](EqualityTree.md#3-six-blanks) thus give an extended path or cycle of $A$ positions, each with a fully marked arm. The ordinary packing of $M$ triples leaves all these positions and the first two arm sites $s_i,b_i$ at each position unused.

On any twelve consecutive positions there are two vertex-disjoint direct eight-edge routes on the unused vertices, counting only the interior sites of the routes. To see this, consider all pairs of arm sites at distance six along the twelve-position segment with free contacts at both ends. They give direct routes. Each pair spans an interval of positions. Every seven consecutive positions contain such an interval by the odd cycle argument in NearTree. If there are no disjoint intervals, the intervals have a common position, by taking the largest left end. The first seven and last seven force a common position of six or seven. By reflection take six.

Thus on positions one through five and separately on positions seven through twelve each pair of sites at distance six along the segment must have opposite types. One sees the owner and has no free contact, while the other has a free contact and does not see the owner. Indeed two owner contacts would give an octagon. Now $b_1,b_3,b_5$ alternate, and $s_4$ is opposite $b_1$. So exactly one of $s_4,b_5$ sees the owner. Likewise $b_7,b_9,b_{11}$ alternate, and $s_8$ is opposite $b_{11}$. Exactly one of $b_7,s_8$ sees the owner. These two owner contacts are each at distance three from position six, on opposite sides. They give a forbidden octagon.

The two disjoint routes, together with the ordinary packing, give $f+g\ge M+2-\ell$ by [VirtualZeros, equation (3)](VirtualZeros.md#2-a-tree-packing), where $\ell=1$ at $d=1$ and zero at $d=2$. This contradicts $f+g=M+1-\ell$ in the first and last rows with $\nu=0$.

### Five positions

Here $\nu=0$ and $f+g=M$. Use the same extended path or cycle and ordinary packing. No direct route is possible on the unused vertices. Every $b_i$ has a partner two positions away along the segment, at tree distance six. A dual contact at $b_i$ would force the partner not to meet the owner by octagon avoidance. Both ends would then have free contacts, impossible. A first site $s_i$ has two cubic neighbors, so cannot be dual.

Thus both designated dual leaves occur in packed triples. They must be outer sites in distinct triples. Each of these triples gives a leg to the owner and also retains two free contacts. Consequently $g\ge1$, so at least one more triple must lack a free choice at one of its ends or else $f\ge M$. This supplies a third disjoint leg, giving $g\ge2$. Since $f\ge M-2$, again $g=2$ and $f=M-2$.

## 2. The common finite test

In both surviving cases $d=2,\ A\le13,\ g=2,\ f=M-2$. The weight $W_0$ of the first tree packing of NearTree satisfies $W_0=f+g=M$. Let $m_F$ be the maximum number of disjoint triples in the tree with two free-colored ends. These give disjoint four-edge labels, so
$$
 W_0-m_F\ge2 . \tag{1}
$$
Take any disjoint packing of the following two objects in the tree, independently of the free triples.

* A direct path has seven cubic vertices and free-colored ends.
* A leg has three cubic vertices, with a free contact at one end and an owner contact at the other.

We only need owner contacts on owner-only marks and the two designated dual leaves. With $j$ direct paths and $l$ legs we require
$$
 j+\min(2,(l-1)_+)\le2. \tag{2}
$$
Indeed the direct paths each give a length-eight label. Any two legs give an additional label joining their free terminals through the owner. Three legs give a three-terminal label of weight two by using any two at a time. Equal proposed free terminals on a pair would yield a simple physical octagon. Only the single common length eight enters this projection.

The [checker](check_separate.cpp) proves that no tree in the deficit-three transitions of NearTree with $d=2$ and at most thirteen blanks can meet both (1) and (2). It uses the full set of those first-table transitions, before the second-table refinement in NearTree. All that is needed for the additional distance test is the exclusion of owner pairs at distance two and six.

### Free-triple field

Track the exposure mask for $m_F$ at depths zero and one. A bit is present if some optimal free-triple packing leaves the path from the current root to such a free mark unused. When joining children, gain one exactly for exposed child roots on both sides or a free new root and a child exposed at depth one. This is the ordinary path recurrence proved in PhaseTree. Gain one clears the mask. Otherwise inherit the shifted masks truncated at one, including a new free root at depth zero.

Track also the difference $W_0-m_F$. Its update adds both child differences and the recorded first-table gain, then subtracts the free-triple gain. It is nonnegative since all free triples are allowed in $W_0$. After a value of at least three anywhere, forget this entire field and accept (1) at the final root. This is safe even as an exact test. Across the cut between that subtree and its complement at most one free triple of an optimum crosses. On each side $W_0$ dominates $m_F$, and the separate $W_0$ packings on both sides can be combined. A difference of three in the subtree therefore implies at least two in the whole tree.

### Direct paths and legs

For each exact direct count $j=0,1,2$, store the maximum leg count capped at three. Additionally store the same maximum subject to leaving free an entire path from the root to a free mark at each given depth zero through five, or to an owner contact at depth zero or one. A zero in the program means impossible, all feasible entries are stored with one added. Different entries may use different optimal choices.

If the root is unused, combine the unrestricted entries by adding the counts. For an exposed path inherit the corresponding child entry at one lower depth, leaving the other child unrestricted. At depth zero test the root's own contacts. If a leg or direct path uses the root, only the unrestricted entry can result. Combine the appropriate exposed child entries and add the object. For a leg, the ends lie at child depth zero on both sides, or at the root itself and child depth one. For a direct path the two child depths sum to four, or one end is the root and the other at child depth five. This exhausts the choices, since each object meeting the root precludes any other one there. No transition may produce a violation of (2).

### Induction and output

The other fields are the blank count up to thirteen, the extra designated dual count up to one, and the distances zero through five to owner-only and designated dual contacts. The second designation can be any free-colored leaf other than the final root. Check forbidden distances exactly as in EqualityTree. At the final root a designated dual contact is both a free mark and an owner contact.

For fixed first-table state, blank count, extra designation count and free-triple field, a row covers another whenever its owner-distance mask is a subset and every direct-and-leg entry is weakly smaller. A smaller mask passes every future distance test passed by the larger one. Weaker direct-and-leg entries cannot increase a new entry or cause a new violation of (2). Both orders persist through transitions. Thus a table containing a covering row for each possible transition suffices by induction, even though the bounds recorded on the possible leg counts may understate them.

The checker constructs the table and verifies closure again on the final table. Its [output](check_separate.txt) gives 825 first states including absence, 2,840 transitions, 19,118 refined rows, 101,200 refined transition checks and **zero** surviving final roots. This excludes both remaining cases, proving the theorem.

## 3. Replay

~~~sh
g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_separate.cpp -o /tmp/check_separate
/tmp/check_separate | diff -u check_separate.txt -
cd ../Lean
lean ../incidence/SeparatePacking.lean
~~~

The [Lean file](SeparatePacking.lean) checks conditional numerical and parity steps. The C++ induction and physical labels are separate arguments.
