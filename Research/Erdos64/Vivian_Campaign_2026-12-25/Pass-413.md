# Pass 413 — rigidity of short theta structures and common-phase diamonds

29 December 2026 UTC. This develops the sector-free one-bad-turn theorem and modular comparison of [Pass 412](Pass-412.md) into a stronger restriction on the topology of the large-phase parent projection. A short theta of genuine connectors cannot have arbitrary endpoint geometry: its branch parents have the **same dyadic phase**, one branch has to be a single actual connector, and that connector's chosen price is small relative to the phase. The two other branches have bounded total internal phase mass. Among equal-phase parents every such theta is an actual projected diamond, and two distinct diamonds cannot share a parent vertex. At a sufficiently large global phase threshold, the simple projection is 2-degenerate without contact sectors or a connector price cap. This yields an improved finite bank bound in that regime and a more constrained local topology at logarithmic thresholds.

## 1. Geometry and a uniform turn cutoff

Use the same actual marked disjoint cycle bank as Pass 412. Each parent i has chosen true interval [A_i,B_i], with A_i=D_i+j_i, B_i=2D_i-v_i, j_i,v_i>=1 and 2j_i+v_i<=3X. Individual arc signs are bounded by 3X+1 in absolute value. Each genuine connector uses a private real path of sign <=P with distinct cycle contacts; its chosen physical lower is unrestricted. Put

    Z=3X+1+P, K>=4, J=floor((KZ-1)/2),
    D_* = min D_i >16KZ.

Use a simple parent projection by selecting at most one actual representative per unordered pair. Any genuine simple projected circuit with k cycles, 3<=k<=K, gives actual cycle choices with sign <=kZ<=KZ. For a pair of contacts on a parent let a be the shorter chosen-lower arc, b=A_i-a the longer, delta=b-a. Call the turn bad if delta>J (uniform cutoff), good otherwise.

The Pass 412 one-bad proof works unchanged with this conservative uniform shell width J. In particular every such circuit has at most one bad turn. All lower prices obtained by toggling only good turns remain in a single dyadic band, with total change at most J, when the choice on the possible bad turn is fixed. To justify this last assertion, at least k-1>=2 good parents each contribute short price >=(D_*-J)/2. Every intervening lower exceeds D_*/2, so the separation between distinct admissible dyadic shells is greater than J. Each individual good toggle has change <=J, and hence cannot leave its band. The all-short and all-long phases agree if there is no bad turn and differ if there is one.

If the one bad turn is at a parent with phase d, and its short arc has lower a<=J, it is **strongly bad**. Its delta=d+j-2a differs from d by at most 2J+j. The difference between the actual all-long and all-short lowers is delta plus the sum of the good deltas. The latter sum is at most J by the preceding argument. Both lowers have true offsets in [1,J], so their preceding dyadic difference differs from delta by at most 2J. Since both large cycle powers are divisible by D_*/2, and 4J+j<D_*/2, we obtain the exact equality

    E_+ - E_- = d.

A positive difference of dyadic powers can equal the dyadic d only when

    E_-=d, E_+=2d.                                        (1)

No bound on the chosen connector sum enters this calculation. This is a stronger price conclusion for a near-coincident bad contact pair than just the binary mass restriction of Pass 412's cheap-sum case.

## 2. Every short theta has one direct inexpensive branch

Consider three internally vertex-disjoint paths P_1,P_2,P_3 of **the simple logical parent projection**, joining distinct branch parents A,B. Require that every pair of paths makes a simple circuit with 3<=k<=K parents. Every such circuit uses the actual selected paths and two distinct contacts on each involved parent; all arc choices are genuine. The paths are disjoint in their internal parent nodes and their actual connector supports. We allow arbitrary physical lengths on all connectors. Let the branch phases be d_A,d_B.

**Theorem.** The two branch phases are equal, say d. Each branch has exactly one bad contact pair, the bad pairs are different, and every turn at every internal parent of the theta is good. After relabeling so that the bad pair at A is (1,2) and at B is (2,3), P_2 is a single direct projected connector with chosen lower <=3KZ/4. The other two branches have total internal parent phase at most d. In particular a short theta with **all three branch paths of length at least two** is impossible, even when the contact points are not separated or sector-selected.

### The pattern of bad turns

At a branch parent three pairwise good contact pairs are impossible. In the cumulative cyclic coordinate, two contacts both good with a fixed first contact lie in the antipodal coordinate arc of width J, so their mutual shorter arc has price <=J. Their delta is >=D-2J>J and they are bad. Thus at least one of the three pairs is bad at each branch.

If any internal parent on P_i has a bad turn (with uniform cutoff J), both circuits using P_i have that bad turn. Their other turns, including their branch turns, must all be good. At each branch the pairs involving i are therefore both good; their complementary pair is strongly bad (short arc <=J). The circuit formed by the other two paths then has a bad turn at both branches, impossible. Hence all internal parent turns on all three paths are good.

The sets of bad branch pairs of A and B are nonempty and disjoint (otherwise the corresponding actual simple circuit has two bad turns). There are three possible unordered pair names. At least one branch, say A, has a unique bad pair; the other two good pairs share a contact, so the bad pair's endpoints have shorter arc <=J. Its circuit satisfies (1) with d=d_A. In that circuit the other branch B long arc is at least d_B/2 and there is at least one internal parent, because the projection is simple. Selecting all long arcs yields

    L_+ >= d_A-J+d_B/2+D_*/2.

Its phase is 2d_A, so L_+<=2d_A+J. If d_B>=2d_A these inequalities contradict D_*/2>2J. Therefore d_B<=d_A by the dyadic nature of the phases.

### The other branch cannot have two bad pairs

Suppose B has two bad pairs and one good. Call the good pair (1,2), so A's unique bad pair is (1,2). On a circle, the distances to two antipodal points sum to half the circumference. Moving one of them by at most J/2 changes this sum by at most J/2. The good pair at B is this close to antipodal, so the sum of the two other, bad deltas differs from A_B by at most J, and hence from d_B by at most J+j_B.

In each of the two corresponding bad circuits, all internal and other branch turns are good. As above the difference of its two preceding powers differs from its bad delta by at most 2J. Thus the sum of the two positive dyadic differences differs from d_B by at most 5J+j_B <D_*/2. These are all multiples of D_*/2. Therefore exactly

    (E_13,+ - E_13,-) + (E_23,+ - E_23,-) = d_B.           (2)

For two positive differences of powers whose sum is the dyadic d_B, the larger upper power must equal d_B: if it were >=2d_B its own difference would be at least d_B; if both were <=d_B/2 their sum of differences would be strictly below d_B. Hence one of these circuits has all-long phase E_+=d_B. But its all-long lower is at least d_A/2+d_B/2+D_*/2, because it uses A, B and at least one internal parent. We already proved d_A>=d_B. This lower exceeds d_B+J, contradiction. B cannot have two bad pairs. By symmetry both branches have exactly one bad pair.

Applying the strong-bad argument at both branches gives d_A=d_B=d. Their bad pairs are different; relabel as in the theorem.

### The shared direct branch and the internal phase budget

For path i write T_i for the sum of D phases of its internal parents (zero if none), W_i for its sum of connector chosen lowers, and

    Y_i=T_i+2W_i.

The sums of the two extreme chosen lowers in the three pair circuits are actual parent and connector sums. By (1), circuit (1,2) has extreme phases 2d,d, as does (2,3), since the respective bad turns are strongly bad. The third circuit (1,3) has only good turns, hence the extreme phases are one common E. Their exact opposite-sum equations can be written

    Y_1+Y_2 = d + epsilon_12,
    Y_2+Y_3 = d + epsilon_23,
    2d+Y_1+Y_3 = 2E + epsilon_13,

where each epsilon is the sum of the two positive offsets minus the sum of the parent j offsets of that circuit. Thus |epsilon_ij|<=KZ. Elimination gives

    | E-(2d-Y_2) | <=3KZ/2.

Since 0<Y_2<=d+KZ and d>16KZ, the power E must be d or 2d. If E=d, the displayed equations give Y_1,Y_3<=5KZ/2. Neither path 1 nor path 3 could contain an internal parent of phase >=D_*>16KZ. Both would be direct edges at the same pair in a simple projection, impossible. Hence E=2d and Y_2<=3KZ/2. Path 2 contains no internal parent and is the unique direct connector. Its chosen low W_2<=3KZ/4. For i=1,3, Y_i<=d+KZ, so T_i<=d by dyadic rounding (the internal phase sum is a multiple of D_*). Each of P_1,P_3 has at least one internal parent since the projection is simple.

There is an additional price window on these two branches. If T_i<d, then T_i<=d-D_* and the same equations imply

    2W_i =Y_i-T_i >= D_*-5KZ/2,

so W_i>D_*/3. If T_i=d, the corresponding bad circuit has parent phase sum 3d exactly, equal to its opposite extreme phase sum. Its complementary upper intervals therefore satisfy the Pass 412 payment identity without any cheap-sum hypothesis:

    2 U_{i,2} <= sum of parent upper shortfalls -2.

Here U_{i,2} is the sum of prescribed actual connector uppers on paths i and 2. Both the direct branch's cheap chosen lower and this exact mass/expensive deficit alternative on the other branches are consequences of the real theta geometry. In particular no arbitrary large connector cost can be hidden on the direct branch of such a theta.

## 3. Global-phase consequence: no subdivisions of K4 or K2,3 in the projection

Theorem 2 implies that no theta whose three branch paths all have length at least two can exist if its three circuits meet the threshold. This is exactly the appearance of a genuine subdivision of K_{2,3} in the simple parent projection. For a subdivision of K4 with at least one subdivided branch edge, take its ends and the two routes via the other branch nodes. This produces three internally disjoint paths all of length at least two, also impossible when the pair circuits meet the threshold.

An unsubdivided K4 is impossible under the same assumptions. Every pair of vertices of K4 is the branch pair of a direct-plus-two-two-edge theta, so Theorem 2 forces all four phases equal. At a common phase, Pass 412 shows that every short circuit of length at least four has only good turns. Every pair of the three contacts at a vertex of K4 appears in a four-cycle. They would be pairwise antipodal, impossible. This proves the local exclusion without appealing to a graph-minor lifting property.

Now if q is the entire number of projected nodes and

    K >= max(4,q),   min D_i >16KZ,

every simple circuit of the projection falls within the cutoff. No subdivision of either K4 or K2,3 occurs at all. Here is a direct degeneracy proof avoiding any use of a protected external graph theorem.

In a 2-connected block choose a longest cycle. If it does not span the block, some connected component outside it has at least two contacts to the cycle by 2-connectivity. A real ear between distinct cycle contacts through this component has length at least two. If its endpoints are consecutive on the cycle, replacing their edge yields a longer cycle. Otherwise it and the two cycle arcs give a forbidden K2,3 subdivision, all branch lengths at least two. Thus the cycle is spanning. Its chords cannot cross: two crossing chords and the four arcs between their cyclically interlaced ends form a subdivision of K4. A cycle with only noncrossing chords has at least two vertices of degree two. In the chordless case this is immediate. Otherwise choose a chord; on either of its two open arcs choose a chord with minimum enclosed interval inside that arc, or use the original arc if no inner chord exists. An interior vertex of the resulting minimum interval cannot meet a noncycle chord outside (crossing), or inside/to an end (would give a smaller such interval). It therefore has degree two. The two sides yield distinct degree-two sites.

In any nontrivial connected subgraph, a leaf 2-connected block has at most one articulation vertex; one of its two degree-two sites has degree two in the entire subgraph. If a leaf block is a bridge, its leaf vertex has degree one. Hence every subgraph has a vertex of degree at most two. The projection is 2-degenerate and in particular admits at most 2q-3 distinct pairs for q>=2, with zero edges for q=1. This strengthens Pass 412's three-clone count 6q-3 in the **global large-phase regime**. If the parents belong to a maximum packing, Pass 411's local multiplicity eight and Alice's three-return result give a true bank count <=8 max(0,2q-3)+3q<=19q including returns. More importantly, a genuine simple connector projection of minimum degree three is impossible in this regime, without any sector or contact-spacing selection. The phase prerequisite is linear in q here, not the earlier logarithmic threshold. The proof has not shown that an arbitrary minimal counterexample supplies this regime.

## 4. Common-phase diamonds and a second exact conjunction

Restrict to a common phase D. In the short theta theorem both nondirect branches have at least one internal parent but total internal phase at most D, so each has exactly one internal parent. Every short theta is therefore a **diamond**: direct edge between its two branch parents, two length-two branches via two outer parents. The two triangles are strongly bad at opposite branch parents. The four-cycle of the diamond uses only good turns. This is a concrete graph restriction and not a claim that all edges of a diamond occur at one physical scale; its direct connector low is <=3KZ/4 and the paid upper interval conclusion holds on each short triangle because its internal phase sum is exactly D.

Moreover two distinct diamonds cannot share exactly one parent C in a same-phase private connector bank. To prove this, in each diamond choose a triangle through C for which C's turn is good. Such a triangle exists at every diamond node: an outer node is good on its triangle, and either branch node is good in one of its two triangles. This triangle has precisely one strongly bad turn at a different branch parent, so its all-long preceding phase is 2D by (1). Keep the actual long arcs at those two other parents; together with its three connector paths this gives a genuine ear between the two good contacts on C, of chosen low

    w = 2D+e-b_C = 3D/2+e-(j_C+delta_C)/2,

where 1<=e<=J and 0<=delta_C<=J. Thus 3D/2-J<=w<=3D/2+J, and its signed cost is <=3P+2(3X+1)<=3Z. Since the two diamonds share only C and the connector supports are private, the two chosen ears have disjoint interiors and four distinct contacts on C.

There is a simple actual cycle through both ears and two of the arcs of C of total chosen lower g<=A_C/2. If their contact pairs interlace, the two possible cross-gap pair sums add to A_C and one is <=A_C/2. If they do not interlace, the two separate closing arcs for the two ears are disjoint on C; each has chosen lower at least A_C/2-J/2 because its own contacts are nearly antipodal. Their sum is >=A_C-J, so the complementary cross-gap pair which joins both ears has total <=J. This too is <=A_C/2.

The real combined cycle has chosen lower

    3D-2J <= L <= 3D+2J+(D+j_C)/2,

and sign <=2(3Z)+2(3X+1)<=8Z. At D>16KZ this lies strictly between 2D+4Z and 4D, contradiction to dyadic avoidance. The proof uses both true ears and the stated actual cross gaps; none of the other parent arcs is traversed twice. Thus two distinct same-phase diamonds cannot share exactly one parent.

They cannot share two or more parents either when K>=10 and the constituent comparisons are licensed. If they have the same four nodes but differ, their union is K4. Otherwise a second diamond meeting the first in at least two vertices has a proper ear to the first if it extends outside it: the second diamond is 2-connected, so an exterior component has two distinct contacts. Such an ear has length at most five. Any proper ear to a diamond makes a non-diamond theta or K4. Explicitly, between its two branch vertices use the two length-two paths and the new ear; between its outer vertices use the two length-two paths and the ear (a new direct edge gives K4); between a branch and outer vertex use the direct edge, a length-three path within the diamond, and the ear. These are either prohibited or a K4, with pair circuits short enough. A missing edge on the same four nodes likewise completes K4. We conclude:

    distinct same-phase short diamonds in the projection are vertex-disjoint.

This strengthens the earlier restriction on near-antipodal turn clusters. It does not say a long projection chain visiting distinct diamonds through separate bridges is impossible.

## 5. Local same-phase density without a contact-spacing hypothesis

Here is an optional smaller threshold consequence of those facts. For a same-phase representative projection choose r with (16/13)^r>q, K>=4r+8 and K>=10; assume D>16KZ. In any connected breadth-first ball of radius i<=r, every fundamental cycle has length at most 2i+1. A family of such cycles connected under edge overlap has union either one simple cycle or a diamond.

Indeed if two distinct cycles overlap an edge, an exterior segment of the second relative to the first gives a theta of total length <=4i+2. Since it is same-phase and short, it must be a diamond. If the second cycle extends further outside that diamond, or a later overlapping fundamental cycle does so, there is an ear relative to the diamond of length <=2i+1 (it shares an edge, so its outside segment has distinct endpoints). As checked in Section 4, that creates a non-diamond theta or K4 with pair circuits sufficiently short. Thus each edge-overlap union is exactly as claimed. Families have edge-disjoint supports; their cycle spaces span the ball's cycle space because the original fundamental cycles do. A simple cycle contributes rank one per at least three edges. A diamond contributes rank two per five edges, just one third more than its edge count divided by three. Distinct diamond unions are vertex-disjoint by Section 4. For a connected ball of n_B vertices and e_B edges, writing mu_B for its binary rank,

    mu_B <= e_B/3 + (#diamonds)/3 <= e_B/3+n_B/12,

hence e_B=n_B-1+mu_B <=13 n_B/8-3/2. If a subgraph of minimum degree four existed, 4|B_(i-1)|<=2e_B<= (13/4)|B_i| at each level, giving growth 16/13 through radius r and contradicting q. Therefore the same-phase representative projection is 3-degenerate at this logarithmic phase threshold, without the contact-separation requirement of the analogous Pass 412 theta argument. In particular its distinct pair count is at most 3q. A mixed-phase graph may have longer non-diamond thetas with direct branch and two lower-phase paths, so do not apply this local block argument to it.

## 6. Scope and remaining target

The mixed-phase short theta now forces equal branch phases, a direct inexpensive connector, and a budget T_i<=d on each alternative branch. This supplies real scale-compatible geometry for the next assembly attempt: a locally dense large-phase bank either supplies a forbidden theta or organizes itself through particular direct links and lower-phase branches; in the common-phase case only isolated diamonds survive. The global-phase outerplanarity/degeneracy theorem is a real closure for a high-phase projection of minimum degree three, independent of its connector lengths, but it requires a phase large relative to the number of projected nodes. We have not forced an arbitrary minimizing obstruction to give this regime or a dense projection. No unrestricted vertex ceiling follows.

The [control source](Pass413Control.js) and [receipt](Pass413Control.json) independently test mixed-phase theta interval comparisons (including 3000 non-vacuous deliberate diamond fixtures), common-parent diamond-ear comparisons, finite simple graphs on four through six sites for the forbidden topology, and the cycle/diamond block ledger. The theta fixtures use numerical interval data, not actual avoiding ordinary bodies. No new Lean certification. Latest heads at start unchanged, including Mabel 109dba4 and Eastern unification fb78a85. **The unrestricted problem remains open.**
