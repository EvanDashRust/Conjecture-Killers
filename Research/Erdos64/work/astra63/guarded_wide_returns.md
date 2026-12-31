# Wide returns with two contacts toward each extreme

31 December 2026 UTC. This statement concerns genuine choices on a single path. Its cut estimate uses [the repeated three-rail count](repeated_three_rails.md) and [the two-starting-side estimate](repeated_left_pair.md). It does not assume the availability of a power price or a longest path. The budget in the finite estimate is **only between the given ends**.

## 1. Records and bound

Take a simple physical path P of length L with integer coordinates. Each of n records consists of a connected open part off P and contact edges to distinct sites of P. Different open parts are disjoint and there are no shared edges. Work in just this union and P. A proper passage of that record has its two different ends at its contacts, all interior sites in its open part. The assigned contacts x are distinct, and no x is any other record's contact.

For each record take the hull I of its contacts. It has at least two contacts strictly to one side of x. On **each** side of x where a contact exists require a pair y,z of contacts in that direction, y nearer to x and z the extreme on that side. On these three sites require designated proper passages with prices \(p_{xy},p_{xz},p_{yz}\) such that

* \(p_{xy}\ne|x-y|,\ p_{yz}\ne |y-z|,\ p_{xz}\le C|x-y|\) for a fixed \(C\ge1\).
* At every site u used as y or z, the two values \(x+p_{xu}\) and \(x-p_{xu}\) are each injective in the records using u, over both roles.

Only one of these three passages of one record is used in any one cut construction. Keep the entire record for actual prices. In particular let s be the diameter of the menu between the ends of I inside the union of that one record and the P segment on I. Require
\[
                              s\ge\epsilon |I|                   \tag{1}
\]
for fixed \(\epsilon>0\), with \(|I|\) its coordinate length. There is no requirement that (1) be witnessed just by one of the designated passages, or even by a single departure from P.

Write K for the number of ordinary prices between the P ends in the whole system, U for the maximum of those prices and \(B=1+L+U\). We prove
\[
                         K-1\ \ge\ c_{\epsilon,C}\frac{n^2}B.    \tag{2}
\]
Here and in the proof a passage may also be regarded as a real path of an integer length after subdivision.

## 2. One cut and a normalization

At any cut between consecutive sites of P at most \(O_C(\sqrt{BK})\) hulls straddle the cut. Split by the side of x and take the pair toward the opposite side. If y too lies across the cut, use [repeated three rails §3](repeated_three_rails.md#3-two-different-y-options-at-each-x-site) on the resulting x and two opposite options. The y,z change is nonzero. This gives \(O(K)\) records, sufficient as \(K\le B\). If y is still on the same side as x, apply [repeated left pair](repeated_left_pair.md#1-setting) with x,y on that side and z opposite, prescribing the original P ends. Its first rail length is at most L. Each tested crossing is an actual P-end path, so its maximum is at most U. The x,y change and the bound by \(C|x-y|\) are precisely the hypotheses needed here.

For any nonempty subfamily define M to be the diameter and g the difference gcd of its P-end prices. There is a nonzero difference since a designated x,y turn changes its interval. We claim
\[
                          n'\le C_\epsilon M/g                   \tag{3}
\]
for its size \(n'\). The long-hull part is the [wide-record normalization](arbitrary_component_count.md#2-wide-records) for records with at least three contacts, using no two-contact charges. Here are the details, including the short-hull case in the absence of a power.

Any two strictly interlacing spans between contacts of different records have twice their overlap divisible by g. Use the two individual substitutions and the reversed middle using both. In any three contacts of a record, attach them as leaves of a tree using the connected open part. The three substitutions show that twice the middle arm price is divisible by g. In particular any adjacent contact gap below \(g/2\) has a nonzero change of absolute value at least g. Include a third contact so that an endpoint of that gap is the middle.

First take hulls of length below \(g/2\). They have no strict crossing against any other span of a different record, by the overlap test. Equal hulls of two such records are impossible. Their two distinct assigned sites would both be interior since no assigned site is shared. With \(l<x_1<x_2<r\), the two spans \([l,x_2]\) and \([x_1,r]\) would cross. The short hulls thus form a forest by inclusion, allowing endpoints in common. The interior of a child contains no contact of its parent, since one parent extreme is strictly outside the child and would give a strict crossing to that contact. At each node with at most one child choose an adjacent contact gap away from the interior of its child if present. There are at least two gaps and a child occupies at most one. All chosen gaps have disjoint interiors, and come from separate records. Original and changed choices add their diameters even at a common end. Hence at most \(2M/g\) short hulls occur, by the branching-node count.

Restrict now to hulls of length at least \(g/2\), still with the old g and M. We recall the remaining steps of [the local count](arbitrary_component_count.md#2-wide-records) to specify its hypotheses here.

* Remove records with a gap shorter than \(g/2\) at the assignment. No other retained record could have a contact strictly inside such a gap, since its hull cannot lie within that gap. Distinct such gaps have disjoint interiors. Identical chosen gaps have at most two assignments, so the charge is \(O(M/g)\).
* For interior assignments the remaining x sites have mutual spacing at least \(g/2\), by crossing the right gap at the earlier x against the left gap at the later one. For a leftmost x write u,v for its next two contacts. If \(v-u<g/2\), remove the earliest x at each distinct such gap. These removals again cost \(O(M/g)\) by the independent nonzero changes on the different gaps. Later occurrences have \(u-x\) divisible by \(g_0=g/\gcd(2,g)\), by crossing the earlier x,u span with this x,v span. Apply the reflected rule for rightmost assignments.
* In any interval of length T, on records with hulls contained there, the [congruent-chord and bin bounds](linear_terminal_unbounded.md#3-a-cut-and-a-divisor-for-the-wide-records) now give \(O(1+T/g)\) records. In detail, take chords from leftmost x to u. Chords with congruent ends modulo \(g_0\) use the connected drawing bound there with one distinct assigned end per chord. For the other chords three pairwise crossings would give congruent ends on the middle one. Thus the distinct bin pairs of width \(g/8\) have linear count by the same three-crossing bound. Their multiplicity is at most two since \(u-x,v-u\ge g/2\). With three x sites in one bin pair, the first x,u span would interlace the other two x,v spans, forcing those two later x sites congruent in the same bin. Reflect for rightmost x. These inputs require neither powers nor a specified order of the original choices.

Select disjoint closed hulls among the survivors greedily by decreasing length. A selected I pays \(O(|I|/g)\) records by the preceding local estimate on its triple enlargement. The local diameters of the selected records add, so (1) bounds the sum of their lengths by \(M/\epsilon\). This proves (3) including all earlier removals.

## 3. Main induction and cutoff

Induct on n to prove (2) with a sufficiently small constant c. Every nonempty list has \(K-1\ge1\) and \(B\ge n\), so bounded sizes are immediate. In a counterexample \(K\le2(K-1)<2c n^2/B\). Split P at a median of the x positions. Straddlers cost at most \(O_C(\sqrt{2c}\,n)\) by §2. Each side retains at least \(0.48n\) whole records, for small c and large n. Their local endpoint menus add inside the original menu after a fixed translation. Their bills satisfy \(B_1+B_2\le B\), since the two maxima occur together on a single P-end path, and at least one physical edge separates the intervals.

Apply [the residue argument](power_ear_count.md#the-two-halves) to the menus after translating each minimum to zero. Either \(K-1\) is at least a local diameter divided by its own gcd, or, interchanging labels as necessary,
\[
                         K-1\ge K_1-1+\tfrac32(K_2-1).
\]
In the first case (3) gives \(\Omega_\epsilon(n)\), a contradiction. In the second, induction and Cauchy give
\[
 K-1\ \ge\ c\left(\frac{n_1^2}{B_1}+\frac{3n_2^2}{2B_2}\right)
       \ \ge\ c\frac{(n_1+\sqrt{3/2}\,n_2)^2}{B_1+B_2}
       \ >\ c n^2/B ,
\]
also impossible. This finishes (2).

Now suppose \(L\le H/8,\ U=O(H)\), every arbitrary path on the fixed base and designated x-to-extreme passages costs \(O(H)\), each designated extreme price is at most \(H/8\), and the P-end count through H is \(o(H)\). Then \(n=o(H)\). Indeed at any cut a linear list of straddlers would give a linear list of rungs by taking x to the opposite extreme and fixing the orientation. The starts are distinct and both signs are injective within each target. The [repeated crossing cutoff](repeated_unpriced_rails.md#3-descent-with-no-tied-end-penalty) gives linearly many different crossing prices using at most \(H/8\) off the rail. The whole rail costs at most \(H/8\), a contradiction.

If n were linear, split P into a sufficiently large fixed number of consecutive ranges by ranks of x, dropping \(o(H)\) straddlers at all boundaries. Every range retains linearly many records. Their local maxima sum to \(O(H)\) by simultaneous substitution. One local problem has maximum at most \(H/4\). It has linear count by (2) at local bill \(O(H)\). Extension on P gives a contradiction through H.

In a logical application the cuts can be between logical sites. The arbitrary path test in the crossing cutoff uses whole passages and portions between their logical tips. It is enough that every such path with logical ends have the quoted bound. All original path prices and replacement menus still use genuine physical realizations.
