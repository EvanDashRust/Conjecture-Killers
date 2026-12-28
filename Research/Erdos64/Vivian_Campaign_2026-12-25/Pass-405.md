# Pass 405 — nonoverlapping repeat arcs, modular incidence peeling, and the low-cycle bank

28 December 2026 UTC. Written gap-free structural bounds for an actual first weak-singleton failure. This develops the alternating terminal grammar of [Pass 404](Pass-404.md). Repeated high labels cannot interlace or nest on one clean rail. Distinct clean rails share at most eight labels, independent of their actual physical prices. A residue-coloured incidence graph admits a quantitative peeling, charging every clean terminal contact to a high label or a rail with logarithmically bounded load. The resulting whole-atom order inequality complements Pass 366: it improves the logarithmic high-label term when low rank is small, and does not depend on slot prices. The remaining large-rank alternative gives many vertex-disjoint genuine low cycles and a common-phase contact restriction. This does not yet cap either parameter or the unrestricted order.

## 1. Setup and the sign of an alternating rail

Use the actual order-then-edge least failed ordinary singleton, the inherited pinned deletion from [Pass 364](Pass-364.md), and Pass 404. In an opened rigid atom the high set H consists of all nonmarker logical anchors of degree at least four; h=|H|. Assume h>=2. These anchors are independent; every other nonmarker logical anchor is cubic with at least one low neighbor. There are at most 3h-4 shared low sites (two high neighbors). Exclusive low terminals have one high neighbor and two low neighbors; unlabeled low sites have three low neighbors. All intervals below are actual choices in the genuine private slots, not arbitrary subdivision lengths.

Write the signed cost as 2L-U for an integer interval [L,U]. A bare edge contributes +1; on an active slot choose [l,2l+1], contributing -1. In each clean run from Pass 404, all high spokes are bare, the low rail alternates bare and active, and the sites are distinct exclusive terminals. Choose the weak intervals once, and let F_i denote the cumulative sum of their lower prices in the rail order. The lower price of the rail segment i..j is F_j-F_i. An even number of rail edges has signed cost zero, an odd number has signed cost +1 if starting bare and -1 if starting active. A high-to-high passage through that segment adds two bare spokes. Consequently its sign is 2, 3, or 1, respectively. Each such passage is actual; distinct high endpoints do not occur internally among low terminal sites. Distinct clean runs have disjoint low anchors and open slot interiors. A clean cyclic run may be cut at any position and the linear order used; the omitted edge is never needed by the selection argument.

We use the elementary power test: an integer interval [L,2L-c], L>=4, that misses all powers of two satisfies

    L = D+j,   1 <= j <= floor((c-1)/2),                   (1)

where D is the preceding dyadic >=4. In particular if c<=4 and L is even, avoidance is impossible. Indeed if L is not itself a power, its preceding power is <=L-2, so twice that power is in [L,2L-4]. These statements involve physical cycle lengths; they are not tests of artificial projected edge weights without a lift.

## 2. A clean linear run has disjoint repeated-label arcs

Pass 404 already shows that a high label can occur at most twice in a clean linear run, its repeated pair must start and end on bare rail edges, and its actual closed arc has interval [D+1,2D-1] for a dyadic D>=2 (D=2 permits the bare triangle). Thus for each repeated pair a<c,

    F_c-F_a = D_x-1.                                      (2)

The starts of all repeated pairs have the same index parity (the starts of bare edges); the ends have the other parity.

**Claim.** Repeated-label arcs for distinct labels have disjoint closed index intervals. In particular every interior label of a repeated arc occurs just once in that entire clean run.

Suppose two repeated labels X,Y overlap at four distinct low terminals. In crossing order a<b<c<d take X at a,c and Y at b,d. In nested order a<b<d<c take X at a,c and Y at b,d. In either case use the two exterior rail segments, a..b and the segment between c,d, and the four bare spokes. They make a genuine simple cycle: from X along its left spoke, across a..b to Y, along Y's other spoke, across the right segment to X's right spoke, then back to X. The two rail segments have disjoint anchors; the hub endpoints are distinct, and no other high label is traversed.

Both segments contain an even number of low edges, because the two starts have one parity and the two ends the other. Their signs are zero, and the physical summed interval has sign four. Its lower price is

    L = F_b-F_a + |F_d-F_c| + 4.

In the crossing case the difference of the two nonnegative rail terms is D_y-D_x by (2), an even integer. In the nested case their sum is D_x-D_y, again even. Thus L is even in both cases. The interval [L,2L-4] contains a power by (1), contradiction. No repeated arc can touch another repeated arc at the same terminal anchor, either, because each terminal has just one high label. This proves the claim. In particular a repeat arc with a large interior has a bank of genuinely distinct other labels; it cannot be populated by nested repetitions of a small label set.

The cyclic case is stronger still: an entire clean alternating terminal cycle would have rail sign zero and physical lower length >=4, hence a dyadic directly, even before using its high labels. Thus every original wholly terminal low cycle must lose at least one site to the exception removal of Pass 404.

## 3. Two disjoint clean runs share at most eight high labels

Take two disjoint clean runs A and B. For each label common to both choose one occurrence in each, keeping the choice fixed. Divide these labels into four classes according to the parity of their chosen index on A and on B. Two labels in a common class give a genuine cycle using their two bare spokes on each rail and the respective even-edge rail segments. Its sign is four, so its lower price must be odd by (1).

Modulo two this lower price equals

    (F_A(x)+F_B(x)) + (F_A(y)+F_B(y)).

The four bare spokes contribute zero modulo two, and absolute rail differences have the same parity as sums. Hence within one class every two labels must have opposite values of the single Boolean signature F_A+F_B mod 2. Such a class has at most two labels. There are four classes, so the total intersection is at most **eight distinct labels**. This does not assume monotone order of the contacts on the two rails or bounded relative gaps.

## 4. Modulo a dyadic: actual girth of the rail-label incidence graph

Let S be any nonempty subset of high labels, s=|S|. Consider any family of mutually disjoint clean runs (or disjoint consecutive pieces of them). Retain only the occurrences of labels in S. Define t to be the least positive integer with 2^(2t)>=s+1, and p the least dyadic integer >=4t. Partition the contacts of every run by the two data

    index parity,  F_i mod p.                             (3)

There are 2p colors. In each color separately build a simple bipartite incidence graph: one side is S, the other side consists of the runs, and an incidence records a terminal with that label and that color. This graph is simple because a label cannot repeat in the same index parity on one run. A color need not occupy every run.

We prove this bipartite graph has **no cycle of length <=p**. Suppose a simple incidence circuit uses k distinct runs and k distinct labels, 2<=k<=p/2. In each run join the two indicated terminal occurrences along its rail and include their bare high spokes. Every such path has even rail length, sign two, and lower price congruent to 2 modulo p. Its rail lower price is a positive multiple of p because the two contacts are distinct and the cumulative coordinates strictly increase. The real paths use distinct low runs and distinct high meeting labels on the incidence circuit. None of their interiors contains a high anchor. They assemble a genuine simple physical cycle with lower L>=k(p+2), sign 2k, and

    L == 2k (mod p).

In particular its preceding power D, if it misses powers, is >=p, hence divisible by p. By (1) the avoidance offset L-D must lie in [1,k-1]. But the residue 2k modulo p is either 2k in [2,p-2], or zero at k=p/2; neither can equal such an offset. This contradiction proves the girth assertion. No path in the lifted circuit has been used twice, including at the high labels, and no bound on the full price of a slot enters the proof.

Now each color graph is 2-degenerate. Otherwise take a subgraph of minimum degree >=3 and root a breadth-first tree at a label. Because there are no circuits of length <=p and p>=4t, nonbacktracking paths out to distance 2t have distinct new sites (a collision would create a cycle of length <=4t). At level 2t, on the label side, there are at least 3*2^(2t-1)>s labels, contradiction. This argument also works if the number of runs greatly exceeds s; the breadth-first bound is on the label side alone.

Orient every color graph by peeling degree at most two and directing the removed incidences outward. In the union of all 2p colors every label and every run now has at most 4p outgoing incidences. Assign each actual contact to the tail of its oriented incidence, either its label or its run. Every occurrence is assigned once. With T_R(S) the number of retained contacts in run R this proves

    sum_R max(0,T_R(S)-4p) <= 4p*s,
    sum_R T_R(S) <= 4p (s + #runs).                        (4)

This is a local result for **any** label subset and family of disjoint run pieces; p depends on that subset size only, and is O(log(s+1)). It pays for contacts rather than for the number of possible physical powers. There is no fixed-R input.

There is also a routing consequence. For any positive integer k, consider the labels each having at least 4p(k+1) contacts across these runs. Each has at least 4pk contacts assigned to runs. Every run can receive at most 4p such charges. Thus for every subset of these labels the union of the runs receiving their charges has cardinality at least k times the subset size. Apply the ordinary marriage theorem to k copies of each label. We can select **k distinct private low runs per such label**, all selected runs distinct across the labels, plus an actual bare spoke from its label to its chosen run. This does not supply disjoint return paths beyond the selected runs; those must still be built physically. It is a substitute for treating many contacts to the same long run as independent branches.

## 5. Whole-atom count in terms of high labels and low cycle rank

Write B for the total number of low sites that are not exclusive terminals, including both marker ends. Let E be the charged exception set from Pass 404, |E|<47h, not counting original path-end normalization. Each original terminal path uses two low incidences to nonterminal sites (including a singleton), so their number is at most 3B/2 and at most 3B of their terminal ends are omitted. Pure terminal cycles always have a charged removal, by Section 2. Consequently the number r of remaining nonempty clean runs is at most

    r <= 3B/2 + |E|.

This count also covers the pinned components; no assumption of a separately owned low component is made. Use (4) for all h high labels on these r clean runs, with p from h. If T denotes the total number of exclusive terminal sites before cleaning, then

    T <= 3B + |E| + 4p(h+r).

Therefore the complete opened logical graph, of order n=h+B+T, satisfies

    n <= (6p+4) B + (192p+48) h.                          (5)

For the low graph G-H put mu=|E(G-H)|-|V(G-H)|+c, its ordinary binary cycle-space dimension (c its component count, including isolated marker sites). Let u be the nonmarker unlabeled low count and b the shared low count. Nonmarker low degrees in G-H are 3, 2 and 1 for u, terminals and b, respectively. The two marker degrees d_i are <=2. The exact degree identity is

    u-b + sum_i(d_i-2) = 2(mu-c).

Since b<=3h-4, it follows that B=u+b+2<=6h+2mu+6 (a slightly loose constant). Combining with (5) gives the explicit bound

    n <= (228p+72)h + (12p+8)mu + 36p+24.                 (6)

Compare [Pass 366, Eq. (7)](Pass-366.md), which already gives n<=h+5K(h)+6b+8mu+22, with K(h)=O(h log^2(h+1)). That earlier bound has the better constant coefficient on mu; retain the minimum of it and (6). The present inequality improves the high-label dependence when mu=O(h), and gives an explicit private-run allocation that the earlier disjoint four-slot connector count did not supply. It uses no actual price ceiling, ratio hypothesis or degree cutoff beyond the inherited high independence and cubic complement. A uniform bound on h and mu for every opened atom of the derivation would therefore cap the maximum logical circumference M independently of slot prices; the already established [absolute price comparison](Pass-394.md) can then be used for the physical order. Neither h nor mu has yet been capped. In particular if h=o(n/log(n+1)) in a growing family then mu is at least on the order of n/log(n+1). The count prevents the many-terminal part from concealing arbitrary order once both the high labels and the ordinary low cycle rank are controlled.

## 6. The low-rank escape is a private bank of actual cycles

Here is an effective extraction from the second parameter in (6). In any finite graph of maximum degree three and cycle rank mu>=1, there are at least ceil(mu/K) vertex-disjoint simple cycles, where

    K=2 ceil(log_2(2mu+1))+2.                              (7)

Use the current graph's 2-core, which preserves its cycle rank. An all-degree-two component is itself a simple cycle. Otherwise suppress each degree-two chain of a component with degree-three sites. The resulting cubic multigraph has at most 2mu degree-three vertices (by the handshake identity), counting loops twice; a loop or parallel pair gives a kernel circuit of one or two edges. If simple, a cubic graph on <=2mu vertices has a circuit of length at most 2 ceil(log_2(2mu+1))+1 by the breadth-first tree count. The resulting simple kernel cycle lifts to a genuine simple cycle in the original core, using disjoint chains, and visits at most K-1 core degree-three sites. Deleting its vertices reduces the cycle rank by at most their number plus one: in the core the edges removed are at most |C| plus the number of degree-three sites on C, and the component count drops by at most one. Rank decreases at least one, as the cycle itself was destroyed. Outside the core, trees attached at most once carry no rank. Repeat in the remaining graph, with the same original K, to prove (7). No length bound on the suppressed physical chains is assumed.

Apply this to G-H. Mark all the nonterminal sites, all charged E sites, and the omitted original terminal path ends. The mark set X has size <=4B+|E|. Any low cycle C has x=|C intersect X|>=1: an entirely clean terminal cycle is impossible. Its successive unmarked stretches lie on clean alternating runs. The chosen signed cost on any such stretch is <=1, and at most two bounding slots per stretch contribute <=1 each. Equivalently there are at most x unmarked stretches and at most 2x edges touching marks. Thus the total sign is <=3x. A logical triangle must be all bare, otherwise a dyadic already occurs. For any other low cycle (chosen lower L>=4) there is a true interval with L=D+j, where

    1 <= j <= floor((3x-1)/2).

Take the q>=ceil(mu/K) disjoint cycles of (7). At least q/2 of them have x<=2|X|/q because their marks are disjoint. Thus at least q/4 are either bare triangles, or at least q/4 are true nontriangle near-cycles with offset <=floor(3|X|K/mu). When mu>=h>=2, |X|<=71h+8mu+24<=91mu, so the offset cutoff is at most 273K. This alternative is completely inside the low graph; the original high labels are absent even from the logical cycles. All full slot choices remain private.

In the nontriangle case, using the already written price bound of Pass 394, the chosen lower price of a cycle is <=2^76 M^36 (M is the maximum logical circumference over the derivation). There are at most P_M=77+36 ceil(log_2 M) possible preceding powers. Retain at least q/(4P_M) of the disjoint cycles in one common preceding-power band. This uses the actual absolute price bound and not a fixed relative ratio. It does not combine these cycles into one circuit; the next constraint concerns precisely their physical contacts.

## 7. Common-phase disjoint low cycles have a bounded common bare-label set

Let C1,C2 be two distinct vertex-disjoint low cycles of the preceding construction, with chosen lower prices A1=D+j1 and A2=D+j2 in the same band D>=4. Write their mark counts x1,x2. For every high label having a bare spoke from an exclusive terminal on each cycle, choose one such contact on each cycle. Distinct labels give distinct sites, and all these high anchors lie outside both low cycles.

For any two different common labels, split each cycle into the two physical arcs between their chosen contacts; let a,b be the shorter of the two **chosen lower prices** on C1,C2, respectively. They are positive and a<=A1/2, b<=A2/2. Each of the four choices of one arc on each cycle, joined by the four indicated bare spokes, makes a real simple cycle. An individual arc has signed cost <=3x_i+1 (at most x_i+1 unmarked stretches and 2x_i incident marked edges). Thus all four true intervals have signed cost <=

    C=3(x1+x2)+6,       J=floor((C-1)/2).

The four lower prices are

    a+b+4,  a+A2-b+4,  A1-a+b+4,  A1-a+A2-b+4.

Opposite pairs sum to 2D+Q, Q=j1+j2+8. If D>4(Q+J+1), a member L<=D lies at most D/2+J by the avoidance test. Its opposite is then >D+J, hence at least 2D+1, since it too has a power offset <=J. It follows L<=Q-1. A member strictly between D and 2D must instead lie in [D+1,D+J]. The least of the four is a+b+4<=D+Q/2<2D. Therefore either

* a+b+4<=Q-1, so a,b<=Q; or
* a+b+4>=D+1, so a>=A1/2-Q and b>=A2/2-Q.

This applies to **every pair of common labels**. Fix one common label. On C1 all the other common-label contacts lie either within cyclic chosen-lower distance Q of its contact or within Q of the antipodal point in the chosen cumulative coordinate. The two coordinate arcs have total length <=4Q; distinct low contacts have distinct integer coordinates. There are at most 4Q+2 common labels. If D<=4(Q+J+1), the simple count by A1 instead suffices, since every logical slot has positive chosen lower price. Combining the two cases gives the unconditional bound

    #common bare exclusive high labels
       <= 4(Q+J+1)+j1+2.                                 (8)

This is linear in the marks on the two actual cycles, not in their potentially enormous physical lengths. In the large common phase the two-contact comparison is a sharp geometric alternative: paired contacts on both cycles must be close together or nearly antipodal, not at arbitrary angular separations. The result requires separate high labels and two disjoint low cycles; it does not count two cycles meeting at a high owner as independent.

## 8. Scope, controls, and next target

[Pass405Control.js](Pass405Control.js) and the recorded [receipt](Pass405Control.json) independently test the alternating-rail repeat and crossing/nesting cycle geometry, parity of pairs on separate rails, the modular cycle obstruction including prices larger than machine-word integers, incidence peeling and private-run matching, rank identities and actual degree-two kernel lifts, signed cost of marked cycles, and the common-phase contact alternative. The fixtures test combinatorial and arithmetic implications; they are not a census of physical first failures. No new Lean verification is claimed.

Mabel's newest written [marker-free cycle transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/9ea2b5b62c2b481ab501cafad39fb5b0f05a5ef3/Research/Erdos64/work/astra63/marker_free_centers.md), [vacated-center switch](https://github.com/EvanDashRust/Conjecture-Killers/blob/9ea2b5b62c2b481ab501cafad39fb5b0f05a5ef3/Research/Erdos64/work/astra63/vacated_windows.md), and [paired single-root trees](https://github.com/EvanDashRust/Conjecture-Killers/blob/9ea2b5b62c2b481ab501cafad39fb5b0f05a5ef3/Research/Erdos64/work/astra63/paired_vacated_trees.md) develop real cycle and local two-track routing. Those are separate written advances; the density and physical affordability of the resulting modules are still required.

The new structural target is clearer: a large terminal-rich atom must have many high labels or a substantial low cycle rank. The former branch has logarithmically chargeable contacts and privately assignable actual runs; the latter has a disjoint bank of low triangles or genuine same-phase near-cycles with restricted shared high labels. The open step is to force compatible lifts/returns through this bank or a strict smaller-body comparison, not to count more unrestricted artificial walks. **The unconditional maximum logical circumference and vertex ceiling remain open.**
