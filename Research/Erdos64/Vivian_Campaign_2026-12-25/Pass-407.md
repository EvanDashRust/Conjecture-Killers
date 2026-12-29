# Pass 407 — mixed-phase connector exclusion and a phase-minimal low-cycle packing

29 December 2026 UTC. This removes the common-phase hypothesis of [Pass 406](Pass-406.md) and its [signed-cost addendum](Pass-406-Addendum.md) for a bank of cycles whose individual phases exceed a logarithmic threshold. Even when their preceding powers are different, any short projected circuit among three or more such cycles is impossible in the sector selection. A pair of parallel connectors in the same sectors forces their two cycles to have the **same** phase. Moreover, high-label incidence peeling now charges every bare spoke, not merely distinct label/cycle pairs, which removes a mark-count factor from the short logical support bound. A maximum disjoint low-cycle packing chosen to minimize its total dyadic phase also rules out an important class of same-cycle returns: every ordinary non-antipodal replacement ear would give a strictly lower-phase cycle. The two remaining same-cycle ear classes have a finite signed-cost multiplicity bound. Together these results constrain real disjoint short logical connector banks including loops, regardless of physical prices and without a common-phase loss.

## 1. Geometry, fixed intervals and the mixed large-phase comparison

Use the actual opened atom and the low graph of [Pass 405](Pass-405.md). Fix a genuine weak interval [l,2l+1] on every active logical slot and [1,1] on every bare slot throughout this atom. Slot interiors are private. A nontriangle low cycle C with at most X marked sites (as in Pass 405, X>=1) has fixed chosen lower A=D+j, for a preceding dyadic D>=4, where

    1<=j<=floor((3X-1)/2).

Its full chosen interval has signed cost at most 3X. On an individual arc the **absolute value** of its chosen sign is at most 3X+1: every unmarked alternating stretch has sign -1, 0 or +1, and at most 2X edges touch a mark. This two-sided version uses the fixed chosen intervals, each with sign +1 or -1. A bare triangle has phase D=2 and will be kept separate.

Take q vertex-disjoint such low cycles C_i with phases D_i, not required equal. A genuine connector is a simple path between distinct cycles with interior missing the cycles and the other connectors. Its chosen interval, with lower w>0, has signed cost <=P for a fixed integer P>=1. We never cap w. Distinct connector paths are edge-disjoint; their ends on any one cycle are distinct (automatic for additional edge-disjoint paths at cubic low cycle vertices, since only one surplus incidence is available). Thus every simple projected circuit of k distinct cycle nodes, including a parallel pair k=2, has actual simple physical cycle choices obtained by choosing one of the two arcs at each node and retaining its real connector paths. The sum of chosen signs is <=kZ, where

    Z=3X+1+P,   J_k=floor((kZ-1)/2).

If a chosen lower L>=4 avoids dyadics, its available interval forces L in [E+1,E+J_k] for a preceding power E>=4.

For a fixed integer K>=4 call a cycle large-phase if

    D_i >16 K Z.                                          (1)

Partition the cumulative lower coordinate [0,A_i) on each individual cycle into sectors of length D_i/4. It takes at most five sectors under (1). If both contacts of a circuit on a large-phase cycle are in one sector, their short coordinate arc has lower a_i<=D_i/4. Its long complement has lower b_i=A_i-a_i>=3D_i/4. The difference delta_i=b_i-a_i is in [D_i/2,D_i+j_i].

**Mixed-phase claim.** A simple projected circuit of length k<=K whose cycles are all large-phase and whose contacts per cycle lie in one sector cannot use k>=3 nodes. If it has k=2, the two phases are equal. In fact the same conclusion applies to a circuit containing at least two large-phase nodes satisfying the sector condition, even if the other cycle nodes have small phases, provided the sign bound kZ on every compared choice remains valid.

To prove it, fix arbitrary chosen arcs at every small-phase node if there are any. At all large-phase nodes select their long arcs. Write L for the resulting actual lower (the other prices and connector price sum are nonnegative). Suppose L is in the band [E+1,E+J_k]. At every large-phase node i, replacing just its long arc by its short arc lowers L by delta_i>J_k. Hence the new lower must be in a different, smaller band. The lower remains >=4, since at least two genuine connectors and the other large-phase arc are retained. Its preceding power is at most E/2 and so

    L-delta_i <=E/2+J_k,
    D_i+j_i >=delta_i>=E/2+1-J_k.                         (2)

There are at least two large-phase nodes, so L>=3(D_i+D_j)/4 and E>=the smallest large D. In particular E/4>J_k+j_i-1 by (1). Since D_i and E are dyadic, (2) implies D_i>=E/2. If there are three large nodes then L>=9E/8>E+J_k, contradiction. If there are two, neither can have D_i>=E: together their long prices would again sum to at least 9E/8. Hence both D_i=E/2. This proves the claim without any relation between the actual prices of connecting paths.

## 2. Sparse private connector banks across mixed phases

For q>=2 large-phase nodes take K=2 max(2,ceil(log_2(q+1))). In the simple graph of pairs connected by actual private connectors select one fixed representative per pair. Independently choose a uniform sector number from five options at each node. Each representative survives with probability 1/25. The retained graph has girth >K by Section 1; it is 2-degenerate by breadth-first branching as in Pass 406. Thus

    #distinct pairs <=25(2q-3).                            (3)

For multiplicity on a fixed pair, group the connectors by their two sector numbers, 25 groups. If the phases differ, each sector group has at most one connector by Section 1. If the phases agree at D, take two different connectors in one sector group with lows w_i,w_j, contact short arc lows a,b. The both-long lower is

    L=2D+j_1+j_2-a-b+w_i+w_j.

By the proof of Section 1 its band has E=2D. Thus

    | (a+b)-(w_i+w_j) | <= Z.

Here a+b is the L1 distance between the two connector contact coordinate pairs (one coordinate on each cycle). All pairs in this sector group satisfy the same metric inequality. Exactly as in the Pass 406 addendum, at most four connectors have w>3Z/2: five such connectors ordered by the first coordinate give a monotone triple in the second coordinate, making the three distances additive and forcing the middle w<=3Z/2. The other connectors have pairwise distance <=4Z, hence at most 4Z+1 distinct integer first coordinates. So each equal-phase pair has at most 25(4Z+5) connectors. In total,

    #private inter-cycle connectors <=625(2q-3)(4Z+5).    (4)

Unlike the previous pass, no grouping by a common phase is necessary. Both the chosen physical lowers and the full true slot maxima are unrestricted. For q=1 the inter-cycle count is zero. The large-phase threshold depends on P and X, and logarithmically on the number of nodes, not the number of physical powers.

## 3. Charge all actual bare high spokes across mixed phases

Let S be a subset of s>=1 high labels and keep any q large-phase low cycles with marks <=X. An incidence now records **every** actual bare exclusive high spoke with endpoint on one of these cycles. Do not choose one representative per label/cycle pair. Use P=2 (two bare spokes through a high label), Z=3X+3, Q=4X+8, t least positive with 2^(2t)>=s+1, K=2 max(2,t), and (1) on each retained cycle. Color contacts by the sector and the cumulative lower coordinate modulo Q, at most 5Q colors.

First the single-color bipartite incidence graph on S and cycles is simple. Suppose two spokes to the same high label have their other ends on the same cycle in one color. They connect those two contacts by a real two-edge external path. The contained short arc has a>=Q and a<=D/4. The real long-arc-plus-spokes cycle has lower D+j-a+2, strictly less than D (because Q>j+2), but at least 3D/4, and sign <=3X+3=Z. Its lower is outside the dyadic shell above D/2. Therefore such same-color repeated incidences are impossible. This is precisely why we can count all spokes rather than just distinct labels on a cycle.

A single-color simple bipartite circuit through k distinct high labels and k distinct cycles with 2<=k<=K supplies k genuine connectors: each high label joins its two actual bare spokes. Their interiors are the distinct high labels, no other cycle vertex is touched, and their chosen lower and sign are both two. For k>=3 the mixed-phase claim is already a contradiction. For k=2 it forces equality of the two phases, and the all-long metric comparison in Section 2 forces |a+b-4|<=Z. But both short arcs have a,b>=Q in this color, contradicting 2Q-4>Z. Thus girth >2K holds even with repeated high labels on a cycle originally.

The label-side breadth-first branching through distance 2t proves every color graph 2-degenerate. Orient by peeling. Every high label and every low cycle is charged at most 10Q actual incidences across the colors. If T_i(S) is the number of retained actual spokes (counting repetitions of a label on different cycle sites),

    sum_i max(0,T_i(S)-10Q) <=10Q*s,
    sum_i T_i(S) <=10Q(s+q).                               (5)

This is stronger than Pass 406 (4), which counted distinct labels, and applies simultaneously across mixed phases. For a Hall allocation of **distinct private cycles**, retain just one representative per label/cycle pair before counting; with that convention the same load gives the earlier threshold 10Q(k+1). Do not regard repeated contacts to the same cycle as distinct Hall targets.

For the full high set H of size h, every unmarked low cycle vertex is a clean exclusive terminal with exactly one bare high spoke. Thus the logical size of C_i is at most X+T_i(H), without the earlier factor 2X on distinct-label incidences. Consequently

    sum_i |C_i|_logical <=X q+10Q(h+q).

At least q/2 have logical length at most

    2X+20Q(1+h/q).                                       (6)

When h=O(q), this is O(X), rather than O(X^2). The phases need not be equal.

## 4. A uniform extraction at large low cycle rank

In G-H let mu be the low cycle rank. Use Pass 405 (7): there is a disjoint low-cycle packing of q_0>=ceil(mu/K_0) cycles, K_0=2ceil(log_2(2mu+1))+2. Among such packings we can take one of maximum cardinality q_0 (see the next section for its tie-break). All marks on disjoint cycles are disjoint, so at least q_0/2 have mark count <=X=max(1,ceil(2|X_marks|/q_0)); the total mark set satisfies |X_marks|<=71h+8mu+24. Either at least q_0/4 of these are bare triangles, or at least q_0/4 are nontriangle near-cycles. Write q for the count of the latter in the selected case. **No division by the number of possible physical powers is necessary.**

Use K from Section 3 for the full high set, Q=4X+8 and Z=3X+3. Let

    B=ceil(2X+20Q(1+2h/q)).

If the previously licensed charged margin gamma>0 is used, put B_0=(3X-1)/gamma+1 as in Pass 406 (6), and take D_* = max(16KZ,B B_0). At least q/2 cycles have D<=D_* or at least q/2 have D>D_*. In the first case their chosen actual physical cycle lower price is at most D_*+3X/2 (and its chosen upper is less than twice its phase). In the second case apply (6) to the large-phase subset, which has size at least q/2, to get at least q/4 cycles of logical size <=B. Every such cycle has D>B B_0. The full-menu forbidden-annulus alternative of Pass 406, Sections 5–6, applies separately on each: a non-dominant escaping slot forces a raw successive gap at least (D-3X+1)/2+2 in a genuine proper constituent, or a unique dominant escaping slot carries almost its entire physical phase and all other slots support an actual bounded-price external return. The true child occurrences are disjoint.

For example in the sparse high-label growing regime h=o(n/log^2(n+1)), the earlier [Pass 366 (7)](Pass-366.md) forces mu=Omega(n), with mu=O(n) in the subcubic low graph. Hence q_0=Omega(n/log(n+1)), X=O(log(n+1)), h/q=o(1) in the nontriangle case, and B=O(log(n+1)). For fixed gamma, D_*=O_gamma(log^2(n+1)). This gives an order n/log n bank of either actual small-phase cycles (chosen physical lower O_gamma(log^2 n), including triangles) or separately located large-gap / dominant-slot proper constituents on short logical supports. This is a genuine structural strengthening in the sparse-label branch. It does not prove that branch is necessary, or that the actual large-gap constituents cannot coexist.

## 5. Phase-minimal maximum packing eliminates ordinary low return ears

Fix the same globally chosen interval on every slot of the low graph. For any actual low logical cycle C define its phase as the largest power of two strictly below its chosen lower; for a bare triangle it is two. All such cycle lowers avoid dyadics >=4. Among maximum-cardinality collections of vertex-disjoint low cycles, choose one minimizing the sum of their phases. This finite optimization is used only as a mathematical selection, not as an algorithm that has been run on hypothetical failures. Its complement in the low graph is a forest, since an additional disjoint low cycle would increase cardinality.

A **return ear** for one packed cycle is a genuine logical path with two distinct ends on it, open interior in the low graph missing every cycle of the entire packing, and no cycle edge. For this section use the fixed slot choices along the ear (the chosen interval is their sum), so its price comparisons agree with the phase-minimizing objective. This is automatic for any such ear of at most P logical edges, and its signed cost is <=P with no true price bound. Distinct return ears in one bank have disjoint open interiors, are edge-disjoint, and contact distinct sites of the cycle.

Fix a large-phase cycle with mark count <=X and A=D+j. Its shorter chosen-lower arc between the contacts has price a<=A/2; let w be the ear's chosen lower. The two attainable simple cycles have lower prices

    L_s=w+a,   L_l=w+A-a.

Both have sign <=Z=3X+1+P. Put J=floor((Z-1)/2), delta=A-2a. Use D>16KZ with K>=4 as before. If delta<=2J, the contacts are nearly antipodal. Otherwise delta>J, so the two preceding powers are distinct. Let E be the preceding power of L_l. As before delta>=E/2+1-J, hence E<=2D (because E is dyadic and delta<=D+j). Since L_l>=A/2+w>D/2, E>=D/2. The case E=D/2 would imply L_l<=D/2+J, whereas L_l=(A+delta)/2+w>D/2+J. It follows that E is D or 2D.

* If E=D, write L_l=D+e, 1<=e<=J. Then w-a=e-j and **L_s=D+e-delta<D**, because delta>2J. The simple cycle consisting of the short original arc plus this actual ear is a low cycle of strictly smaller phase (or a bare triangle). It is vertex-disjoint from all other packed cycles. Replacing the parent by it contradicts phase minimality. Thus this ordinary non-antipodal return cannot occur.
* If E=2D, then w-a=D+e-j, 1<=e<=J. Since L_s is in a smaller shell, L_s<=D+J. Substituting L_s=D+2a+e-j yields 2a<=J+j-e. In particular a<=Z. Such an expensive return is attached across a short coordinate arc and has its gain within Z of one whole parent phase D.

Thus the phase-minimal packing permits only nearly antipodal ears (delta<=2J) or expensive returns (short arc <=Z and gain close to D). Nothing about the full maximum ear price, or about smaller order of the entire opened atom, is assumed. The smaller phase replacement uses only the fixed interval choices and the entirety of the real low path. The exclusion would not be licensed if the ear visited a different packed cycle or a high anchor. We intentionally keep those cases outside it.

## 6. Finite multiplicity for both surviving same-cycle return classes

### Expensive returns

Two expensive return ears in the same bank cannot have vertex-disjoint short arcs. Otherwise replace both disjoint arcs on the original cycle by the ears, retaining the other actual slots. The new genuine simple physical cycle has lower

    D+j+(D+e_1-j)+(D+e_2-j)=3D+e_1+e_2-j.

Its sign is at most 3X+2(P+3X+1)<=3Z, because the removed fixed arcs each have absolute sign <=3X+1. This lower lies strictly between 2D+floor((3Z-1)/2) and 4D, impossible. All short arcs of expensive returns therefore pairwise meet. Fix one of length <=Z. Every other has length <=Z and intersects it, so they all lie in its enlargement by Z in both directions on the circle, whose total chosen coordinate length is <=3Z<A. Their distinct integer contacts give at most 3Z+1 endpoints, hence at most (3Z+1)/2 expensive returns. This uses actual disjoint ear supports; it is not a claim of pairwise disjoint cycles through the same parent.

### Nearly antipodal returns

Each nearly antipodal pair of ends has chosen cyclic distance at least A/2-J. Cut the cumulative coordinate at zero and divide into two half-open halves. If both ends lie in one half, its first contact must lie within J of the beginning of that half. There are at most 2(J+1) such ears in total because contacts are distinct. For the remaining split ears, write their coordinates a_i in the first half and b_i in the second; then

    |(b_i-a_i)-A/2|<=J.

Partition the first half by intervals of length D/16 (integer). There are at most nine, since j<D/8. In each interval choose a greedy subfamily whose consecutive first contacts differ by more than 4Z. This can be done in increasing first-contact order, and each selected contact accounts for at most 4Z+1 original integer first contacts. The selected second contacts are also strictly increasing, by the error bound 2J<Z. Any two such ears therefore cross in the order a_i<a_k<b_i<b_k.

From these two ears one obtains two actual simple cycles. Use the start-to-start and end-to-end rail gaps for one closing circuit; use the two complementary rail gaps for the other. The sums of the first two gaps are

    g=(a_k-a_i)+(b_k-b_i),

with 7Z<g<D/4 by the spacing and sector length. The two true low prices are w_i+w_k+g and w_i+w_k+A-g. Their signs are <=2Z. The difference A-2g is >D/2. As in the single-ear comparison (with offset bound J_2=Z-1), the higher lower must belong to the band at D or 2D. If it belongs to 2D, the smaller lower is D+2g+e-j and must belong to a band at most D; this forces 2g<=J_2+j-e, contradiction to g>7Z. Thus the higher lower belongs to D, giving

    |g-(w_i+w_k)|<=Z.                                    (7)

For any three of the spaced ears in increasing order, their first and second coordinates are both increasing, so their g distances are additive. Equation (7) yields twice the middle ear's lower <=3Z. If there were four spaced ears, the middle two would each have lower <=3Z/2; but their g distance exceeds 7Z, contradicting (7). Hence each of the nine start sectors contains at most three spaced ears, or at most 3(4Z+1) original split ears. Including the same-half exceptions, the number of nearly antipodal ears is at most 27(4Z+1)+2(J+1)<=110Z+40.

Combining the expensive and antipodal counts gives the conservative bound

    #genuine low return ears on one phase-minimal large cycle
        <=114Z+50.                                       (8)

All constants concern signed cost, not the true low or maximum ear price. In particular this applies to a bank of actual return ears with at most P logical edges, using the fixed intervals, even if their physical realizations are arbitrarily large. No return can be charged if its open interior crosses another cycle of the complete packing.

## 7. Combined loop/inter-cycle projection and next obstacle

Among q retained large-phase, mark-bounded cycles of a phase-minimal maximum packing, take a bank of actual low connecting paths of at most P logical slots, edges and open interiors private, both types allowed: between distinct cycles or returning to the same cycle. Open interiors miss every cycle of the entire packing. By (4) and (8), with the requisite K,

    #bank paths <=625 max(0,2q-3)(4Z+5)+q(114Z+50).

This is a price- and phase-diversity independent linear bound in q at a fixed mark and logical-length cap. The phase-minimal selection removes the previously unbounded class of near-length self returns without imposing an unproved common-phase or relative-gap restriction. If allowing paths through high labels, retain (3)–(4) but not the low-only self-return exclusion.

The full low-cycle packing leaves a forest, so bounded-depth pairing of actual outer contacts becomes a natural next test. A maximal packing by itself does not force a bank exceeding the displayed estimate, and many contacts of phase-minimal cycles can lead to high labels, other excluded small-phase cycles, or long forest paths. The bounds above do not delete those terms. The needed final implication is a genuine global cap on the low-rank or high-label branch, or a strict smaller ordinary body comparison supplied by the separated large-gap/dominant-slot locations in Section 4. **No unrestricted M or vertex ceiling follows yet.**

The [control source](Pass407Control.js) and [receipt](Pass407Control.json) check mixed dyadic phases and large connector lows, unequal-phase pair exclusion and non-vacuous equal-phase shells, repeated bare-label contacts, single-ear large/ordinary/antipodal arithmetic, disjoint expensive replacements, antipodal pairing/monotone inequalities, and phase-minimal disjoint packings in small weighted graphs. The latter are synthetic finite graph selection tests, not examples of real avoiding ordinary bodies. No new Lean certification is claimed. Latest Mabel, Eastern and Clarence heads unchanged at the start of this pass ([Mabel 109dba4](https://github.com/EvanDashRust/Conjecture-Killers/commit/109dba464184e0fd5e8f71c8ccc4e1301ee9707e)); prior dense-band and complementary contraction results remain separate.
