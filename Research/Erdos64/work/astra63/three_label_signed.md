# A moving power contact and the signed count for three-label resources

29 December 2026 UTC. Written addition to [bounded signed prices](bounded_signed_prices.md), with the same finite and additive dependencies. In this note \(G\) is finite simple connected dyadic-free, of order at most the [one-defect minimum](terminal_comparison.md). P is a longest simple path between specified distinct terminals, with m edges. The actual savings K between the terminals include zero. Put \(q=|3K-K|-1\).

## A charge using just three positive terms

Take distinct positions x on P. Each is assigned **one different** component off P with a designated ear of power price p and endpoints a,b in either order. The assigned x is another label of that component or one of a,b. No restriction is made on coincidences of endpoints across records. Require the power ear to have price at least two. Its interior lies in its assigned component. The record hull is the closed P interval spanned by \(x,a,b\).

**Cut claim.** At any cut between consecutive P sites, at most \(16q\) of the record hulls cross. This does not require full stars or an order comparison. It holds in any subsystem retaining the power ear and a tree linking x to this ear through the same component, disjoint between records off P.

Count x's on the left first. If a,b are both on the right, order them with \(a<b\). Scan by increasing x. When b is greater than the least a of any earlier such record, say w, the arms from that earlier assigned label to w and from the current x to b interlace. The reversal gives the strictly decreasing positive charges \(2(w-x)\) in \(3K-K\). In the remaining records the power intervals on the right are pairwise disjoint except for possible common ends. Their positive savings add physically, giving at most q more records.

In all other crossing records put a on the left and b on the right, so x and a are on the same side. One scan removes at most q records where b strictly exceeds a preceding minimum b, as in [the elementary sweep](linear_signed_count.md#a-single-cut-for-arbitrarily-many-feet-per-component). Thus the remaining b's are nonincreasing in x and equal b groups are consecutive.

For the next step call a record j invaded if there is a record i in an **earlier distinct b group** with
\[
                         x_i<x_j<a_i<b_j<b_i .
\]
Take a tree on record i containing the actual power path from \(a_i\) to \(b_i\), with \(x_i\) attached by a path to a first hit in its open interior. Such a connection exists by connectedness off P. Let A,B,C be the three leg lengths to \(a_i,b_i,x_i\) respectively. In particular \(p_i=A+B\). Use any arm of price t from \(x_j\) to \(b_j\) in its component. The interlacing \(x_i<x_j<a_i<b_j\) gives a true saving
\[
             H=x_j-x_i+b_j-a_i-C-A-t .
\]
Writing \(s(v,w)\) for the individual ear savings on these designated trees, we obtain
\[
       s(x_i,b_i)+s(a_i,b_i)+s(x_j,b_j)-H
                            =2(b_i-x_j-B)\in 3K-K.              \tag{1}
\]
There is a second reversal for \(x_j<a_i<b_j<b_i\), using the power ear and the t arm. Its nonnegative saving implies
\[
             p_i+t\le a_i-x_j+b_i-b_j .
\]
Consequently the half-signature in (1) satisfies
\[
                         b_j-a_i\le b_i-x_j-B\le b_i-x_j .      \tag{2}
\]

For each i let \(r_i\) be the last x in its b group. The invaded positions are exactly the records j in the open intervals \((r_i,a_i)\) for \(a_i>r_i\). Cover their union by two lists of pairwise disjoint intervals, keeping the index i on each. Indeed take an inclusion-minimal subcover of the union. With increasing left endpoints the right endpoints increase strictly, and a triple overlap would make the middle interval redundant. Alternate the two lists.

In one interval the values in (1) decrease strictly in the invaded x. Between an earlier and a later disjoint interval, say from records i and k, any j in the former satisfies \(b_j\ge b_k\), because \(x_j<a_i\le r_k\). For any l in the latter, \(x_l>a_i\). Thus (2) puts every earlier signature strictly above every later one. All are positive. The two lists together lose at most \(2q\) invaded records.

For a record i of a later distinct b group whose a lies **to the left** of an earlier \(x_j\), use the interlacing
\[
                             a_i<x_j<b_i<b_j .
\]
This gives \(2(b_i-x_j)\) by the reversal. For each j with a witness use the **last** eligible i. The chosen indices are nondecreasing in j: a previous witness remains good at a later j until its group is reached, after which any new witness has a later index. Thus the signatures strictly decrease. This costs at most q. Both invasion tests may be applied to the same original ordered list, discarding their union.

In the survivors, from an earlier b group to a later one,
\[
                              a_i\le x_j,\qquad a_j\ge x_i .
\]
Keep alternate surviving groups in each of two lists. Within one list an intervening surviving group gives \(a_i\le a_j\). Thus all designated powers are nested, allowing shared tips and arbitrary order within equal-b groups. Two equal savings would give a simple cycle of twice the larger power by joining the ears with the two rail gaps. Therefore at most \(2q\) records survive this last test.

We have counted at most \(2q+q+2q+q+2q=8q\) with x on the left. Reflection gives **\(16q\)** overall. This argument never places the two different traversals of record i together in a physical path.

## A logarithm-free count for the whole system

In every record keep P, its assigned component C, and **all** edges from C to labels within its record hull. Drop the other labels' incidences to C for this record. Require at most two sites in C to have degree below three in this retained graph. The assignments continue to use different components and distinct x's. Then the total number of such records is at most
\[
                               20000q .                          \tag{3}
\]

First consider a record where exactly two labels remain and every through length is two. Then the assigned x is a power endpoint. All such records at once cost at most \(8192q\) by [the fixed-price result](linear_ear_signatures.md), using both directions.

For every other record, and every nonempty subfamily of them, redefine K using just P and their indicated graphs. Every included power saving is positive. We have
\[
                         g=\gcd K\le70 .                        \tag{4}
\]
Here are details of the small-gcd qualification. For two labels, take the core of all passages between them. An internal bivalent there is either one of the at most two low sites retained in C or is paid by a separate hanging component with a low site. Without such a site the hanging component and its joint would violate the one-defect comparison after possible leaf pruning. All edges from either label into C are on the core by connectedness of C. Thus a nonbridge block has at most two internal bivalents off its chain contacts. Its through differences have gcd dividing two by [the fixed-pair theorem](site_deficit.md#a-fixed-pair-and-two-internal-bivalents), and those differences pass to K. An all-bridge chain would have length at most three. Its designated power then forces length two, already counted.

With at least three labels suppose \(g>8\). Apply [the interior-label proof](bounded_signed_prices.md#1-contacts-of-a-single-component) to this component with at most two low sites in the retained graph. It uses no degree hypothesis at the labels. The attachment of an interior label to the core of the two extreme labels must be through a component U off the core. Its nonempty terminal core between the joint and the merger of all interior labels it sees is square-free with through lengths divisible by \(g/\gcd(g,2)\). There are at most two internal bivalents after charging disjoint hanging losses as in that proof. Hence the [congruence lemma](../shore_push/UnboundedDegreeRigidPoles.md) bounds its order by \(17\cdot2+2=36\). A positive through length is at most 35, proving (4).

A hull of span S with k retained labels supplies an actual saving at least \(S/60\) inside it. For \(S\ge20k\), keep the k labels and the edges at C, omitting the P edges. The graph is connected, strictly smaller, and every passage between the extreme labels is at most S by substitution. Its [site deficit](site_deficit.md) is at most \(2k+4\le4k\), giving a minimum below \(3S/4\). For shorter spans use the \(k-2\) gain from the tree on pendant labels, or the positive power saving if \(k=2\).

If there are e records, disjoint closed hulls chosen greedily in decreasing span therefore give
\[
                       \max K\ge e/240 .
\]
Indeed a selected span S accounts for at most \(3S+1\) distinct assigned positions, since all discarded intersecting spans are no longer. Substitutions on the selected hulls are simultaneous. Thus \(\operatorname{diam}(3K-K)/g\ge e/4200\).

Now use [the bisection proof](bounded_signed_prices.md#4-bisection) with \(A=10000\) and \(\Delta=1\), cutting by the median assigned x. A smallest failure of \(e\le10000q\) has at most \(16q\) records across the split by the cut claim. Each whole-side size is at least \(.49e\); their signed menus add inside the parent signed menu. The normalized diameter constant is \(1/4200\), so \(Ac\ge2\) as required there. This pays the ordinary records. Adding back the two-step exception proves (3).

## Three distinct labels

For every full component C with exactly three distinct labels, choose a power as in the [one-cut argument](ordinary_cut.md#1-ordered-groups-at-the-cut). The third label, even if it has **arbitrary** incidence into C, is a valid assignment: its record hull contains all labels, retaining full stars.

If that third label has at most two edges to C, either powered endpoint is also a valid assignment, since even dropping the third label would leave at most two low sites. More generally the same holds if the third label lies between the powered endpoints, at arbitrary degree. To count the union of all eligible positions take one choice per position and split into three lists with the assigned components distinct, using (3) on each list.

Consequently in [the bounded-multiplicity theorem](bounded_signed_prices.md) the parameter \(\Delta\) can ignore all three-label full components having such a power pair. The increase on the right side is at most \(60000q\). This includes arbitrary numbers of three-label components with at most two edges from each label into its component. At unrestricted incidence there remains the case of a heavily attached unpowered exterior label with both powered labels on the other side. No claim about such a component or arbitrary larger label sets is made here.

The [small order and price controls](check_three_label_signed.py) and [output](check_three_label_signed.txt) test the two-list covering rule, the monotonicity and surviving groups, and the exact signed identity with both reversal inequalities. They do not verify the comparison and congruence inputs.
