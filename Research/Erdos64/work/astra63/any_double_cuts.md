# Any two cuts with two real interval crossings

[Prescribed continuation](cut_continuation.md#consequence-for-all-double-crossings) below strengthens this to excess at least \(\max(3,k)\) for **every** \(k\ge2\) using the same U. The separate proof here gives the contact classification and does not need the row inequality.

We remove both the spacing and the common contact-degree restriction in [the earlier cut test](double_cut_coverage.md). In particular **two** such cuts already give a terminal interval test, even when an anchor persists between consecutive cuts. The argument uses the [positive four-contact crossing](positive_cross.md), with its earlier detour dependencies, and a separate analysis for a middle with a cut vertex or repeated contacts. There is no assumption about a missing \(2^j-2\) in the whole body.

Use the actual rigid opening below N with formal marker e between the two bivalent roots s,t. Take k distinct three-edge cuts of the restored skeleton containing e, with **both** real slots of each cut nonbare. Use true intervals \([a,2a+c]\), \(a\ge2,\ c\ge1\), available on each of these slots. At a first failed singleton take the child-supplied intervals before truncating. Assume also that every other nonbare slot has an interval of positive excess. Write \(w_i\) for the smaller width in cut i, and \(U=\sum_i w_i\).

For \(k=2\) or \(k\ge4\), one of the following holds:

1. The raw terminal spectrum contains an interval with upper minus twice lower at least \(\max(3,\lceil(k+1)/2\rceil)\).
2. In one of the outer or intermediate physical regions there is a turn (terminal to crossing at an end, or left crossing to right crossing in a middle) with two consecutive costs
\[
                   z<z',\qquad z\le2d,\qquad z'-z\ge U+2,        \tag{1}
\]
where d is the true distance of this pair within its region.

At \(k=3\) the argument gives either excess at least two or (1). To test a weak failure use the two heaviest cuts instead. This keeps at least \(2U/3\) in the width budget, with the regions recomputed. A cut costs no physical change here. The price on a logical crossing is its physical slot price with its actual joins.

## Three contacts on a piece

For any turn write \(G=M-2d\) with M the maximum simple length between its ends. Use zero for a trivial turn. The following facts concern connected subgraphs below N, all sites full off the indicated set.

* With two distinct ends of degree at least two and one respectively, the gain is at least two. Without a leaf this is [the three-edge theorem](full_third.md). Otherwise strip the leaf at cost one. Its neighbor if different from the other end still has degree at least two. If they coincide, what remains gives a forbidden one-defect comparison, pruning again if necessary.
* With three distinct named sites all of degree at least two, every pair has nonnegative gain by [site deficit](site_deficit.md). Unless the graph is the unit triangle, for **any** pair of zero gain one of the other two gains is at least two. In particular there is a positive pair unless the graph is a triangle.

To check the second fact, if precisely two named sites are bivalent the turn between them has gain at least three. Fewer than two is impossible by N. In a 2-connected graph with three bivalents use the [total gain of at least three](three_port_total_detour.md). Otherwise take a leaf block containing just one bivalent x off its attachment u. Such a block exists, since a leaf with none violates N, there are at least two leaves, and their interiors are disjoint. The leaf cannot be a bridge. Its x,u gain is at least three. The attachment is full in the whole graph, so both other bivalents y,z are on the remaining side. For either turn from u to y or z on that side the site charge is at most two, hence the gain is at least minus two. Concatenating through u gives gain at least one on both x turns.

For at least one of those turns the gain is at least two. If u retains two incidences the remaining-side charge is at most one. If u is a leaf with neighbor y or z use this one-edge turn. Otherwise strip u. Its neighbor retains degree at least two and the other named sites are y,z. Thus both remaining-side turns including their initial unit have gain at least minus one. This proves the second fact, including the possibility of articulations elsewhere in the graph.

## A middle with no positive turn

The selected cuts are nested as in [the cut geometry](double_cut_coverage.md#why-the-regions-are-usable), sharing only e. Each middle is connected, has two distinct contacts on each side, and the two pairs can now meet. Each boundary incidence costs at most one in the degree test by counting surviving logical directions. The open slots of the selected cuts are outside the regions. In particular a contact in both pairs can be a leaf. The charge for a nontrivial turn is always at most two, since its two endpoints each use one incidence free. Thus every gain is at least minus two.

We claim that unless **some** turn has gain at least one, the table of four distances has one of the following forms, up to interchanging contacts within each pair and transposition:
\[
 \begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 \begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad
 \begin{pmatrix}0&2\\2&1\end{pmatrix},\qquad
 \begin{pmatrix}1&t\\t&1\end{pmatrix}\quad(t=2,3).                \tag{2}
\]
In every listed case the diagonal gains are nonnegative and all four gains are at least minus one.

**Two shared contacts.** The middle has no other logical site since deleting the two shared sites in the restored skeleton would separate any remaining interior. Its single logical edge must be bare, since a nonbare edge offers a positive interval excess and hence positive gain. This gives the first table, with two trivial diagonal turns.

**One shared contact v.** Denote the others by x,y. With at least two incidences left at v the three-contact fact and absence of a positive turn force the unit triangle. If v has just one physical neighbor w, remove v. When \(w=x\) or y the first fact gives positive gain between x,y. Otherwise w still has at least two incidences. In the remaining graph \(G(x,y)\ge0\), so it must be zero. The two w turns have gains at most one since the extra edge toward v costs one in gain. The second fact forces a triangle on w,x,y. This gives respectively the second and third tables. In the last, the v turns have gain minus one.

**Four distinct contacts.** If the expanded middle is 2-connected, [the positive crossing theorem](positive_cross.md) contradicts the hypothesis. Otherwise the logical middle must have a bridge or a cut vertex, since replacing edges on cycles by private chains preserves 2-connectivity. Take a bridge if one exists, removing its whole slot for the moment, and otherwise split at a cut vertex, retaining that vertex in both pieces.

On either side are exactly two contacts, one from each boundary. Indeed at a bridge the completed skeleton needs at least two cut contacts on either side by edge-connectivity. At a cut vertex every open component needs two contacts by vertex-connectivity, so the cut vertex itself is not a contact and there are two components. In either case pure left and right groups would disconnect the restored skeleton on omitting the separating bridge or site and e. This is impossible since after one vertex deletion the skeleton is still 2-connected, and two edge deletions cannot disconnect it either.

In a bridge split the joining sites are the ends of the removed slot. They must be different from both contacts on their respective sides. Otherwise just the two contacts may be low there, and even at the repeated site at least one incidence remains, giving positive gain for the within-side crossing by the first fact. For a split at a vertex both copies of the joint retain degree at least two because there is no bridge. Thus on each side apply the three-contact argument with that side's joining site as third contact. Its two other sites have gain zero between them, and the joining turns have nonnegative gains.

Between the two sides a turn adds the gains on the two pieces and that of the joining slot, using zero when the joint is shared. The latter gain is at least minus one. Each joining turn on either side participates in one of the two cross-side turns. A gain of two on even one joining turn would give a positive crossing. Therefore both pieces are triangles by the second fact. Any joining slot is bare since it cannot have positive gain. This gives the final tables of (2), with zero diagonal gains and cross-side gains zero or minus one.

Every reference here is to paths within the given physical piece. The table is a necessary list, with no assertion that every case occurs in an admissible host.

## Putting the turns on one terminal route

Suppose (1) never occurs. At each pair of possible crossings the turn can be stopped at the first price reaching \(\min(M,2d+1)\). Every step up to this point is at most \(U+1\) since its lower price is at most \(2d\). The initial sum of k crossing intervals has width at least U. Thus for any assignment of the k binary choices the [absorption argument](double_cut_coverage.md#from-independent-turns-to-a-whole-interval) gives a raw integer interval. Its lower end is exactly the sum of the crossing lowers and the chosen turn minima. Its excess is at least k plus the sum of the gains capped above at one. The outer turns always contribute nonnegatively by the site estimate, with zero for a singleton. Contacts shared by adjacent cuts use a trivial turn when selected twice. No other region can reuse that contact, and each slot has its own open interior. These are physical simple routes.

For every middle with no positive entry require its nonnegative diagonal matching. Each such constraint merely relates two consecutive bits by a permutation. Collapse these constraints into groups of bits determined by a single binary choice per group. If p remaining transitions have a positive entry, choose the first, third, fifth and so forth in their order on this new chain. These transitions have disjoint pairs of variables, so can all realize a positive gain at once. The other transitions cost at most two each. The interval excess is at least
\[
                 k-2p+3\lceil p/2\rceil\ \ge\ (k+1)/2 .
\]
This gives at least three for \(k\ge4\), and for \(k=2\) when its only middle has a positive entry.

In the remaining two-cut case allow **all four** choices in its table. Each interval has excess at least one. The lower endpoints are
\[
                   T_{ij}=p_i+q_j+d_{ij},\qquad p_i,q_j\ge2,
\]
where \(p_i,q_j\) contain the corresponding crossing lowers and the respective outer minimum. Some two entries have distinct values \(x<y\le2x\). Otherwise the maximum must tie a neighbor, since it cannot exceed the sum of the two adjacent entries by (2) and the lower bounds on the costs. Assume the tie is in a column, transposing if necessary. In the other column the difference in absolute value now equals
\[
                      |d_{00}+d_{11}-d_{01}-d_{10}|.
\]
This is between one and four in every table, and the smaller entry is at least four. This proves the assertion. The two chosen intervals overlap and their union has excess at least \(2(y-x)+1\ge3\), completing the proof.

## Consequence for the first failure

At any least weak failure, take **all** cuts with two nonbare real crossings if their number k is two or at least four. If there are exactly three, keep the two widest as described above. No distribution of high contacts, adjacency of the cuts, or assumption about whether an individual terminal target is present is required. In (1) either \(z'-z>R_*z\) or \(d\ge(U+2)/(2R_*)\), for any fixed \(R_*>0\).

The [three-direction](three_direction_gap.md) and [four-cut](four_cut_gap.md) tests cover other placements, including no such double cut. The extra incidences missing in the turns matter in all these arguments. None of these early gaps need yet occur in an ordinary two-terminal body. The proof uses [the earlier review](four_start_audit.md) only for the indicated background comparisons. The stronger four-contact result uses its separate written proof and finite tests.
