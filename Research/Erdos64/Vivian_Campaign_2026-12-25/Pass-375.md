# Pass 375 — Near-cycle forcing on whole three-defect returns and on prescribed incidences

28 December 2026 UTC. **Written physical refinement, with exact numerical and graph-lift controls.** We sharpen the near-dyadic alternative from Passes 371 and 374. Except for an explicit small-width, three-hard-collar case, every active slot of the first failing singleton now forces a genuine cycle of length D+j, 1<=j<=6, either inside its true omitted-site chamber or through the actual outside return. At a single spare we also force several different incident directions of near-cycle witnesses, using two-sided contractions. This is not an exact dyadic cycle or an unrestricted size bound.

## 1. A phase lemma for bounded actual lifts

Let I=[a,b]=[a,2a+c] be an independent exterior interval of true path lengths between the designated ends of a turn, with width W=b-a. All resulting cycles are actual simple cycles of the original avoiding graph. Suppose a comparison menu contains [l,u]=[l,2l+e], and every q in this interval has an actual shorter-lift choice p(q)=q+delta(q), with 0<=delta(q)<=h. Assume W>=h and all combined cycle lengths are at least three.

The integer intervals I+p(q) for successive q overlap or abut: |p(q+1)-p(q)|<=h+1. Their union is an interval of actual cycle lengths. Since it avoids powers >=4, it lies inside [D+1,2D-1] for one power D (D>=2). With d=D-a-l we necessarily have

    ceil((c+e+1)/2) <= d <= h-1.                         (1)

Indeed the minimum is at most a+l+h and the maximum at least b+u. If another actual shorter lift of the same q has increment between zero and h, its translated interval overlaps the same union, so it must be in the same band. In particular **every** chosen shorter lift satisfies

    d+1-(q-l) <= delta(q) <= (u-q)+2d-c-e-1.             (2)

This is an exact phase restriction, not just a bound on spread. Formula (1) is infeasible if c+e>=2h-2. At c+e=2h-3, it forces d=h-1, every lift at q=l pays all h units and every shorter lift at q=u pays zero. At c+e=2h-4 it still forces d=h-1 but the upper endpoint may pay one. Thus for e=3 there is no band if c>=2h-5, and the all-short/all-zero boundary is c=2h-6.

In any feasible band, taking q=l and the shortest exterior a gives a *physical* cycle of length D+j with

    1 <= j=delta(l)-d <= h-d.                            (3)

This is an additional way to obtain the near-cycle even when every operation in the comparison was itself dyadic-free. In the boundary case it is exactly D+1, irrespective of which representation of l was used.

For the whole-block applications we need only the exact expressions (1)–(3). Their proof uses simultaneous physical independence of the exterior from the original turn, not from the compressed graph.

## 2. Whole-chain near-cycle alternative at every active slot

Use Mabel's [three-direction gap](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/three_direction_gap.md) and the genuine block-chain setup in [Pass 374](Pass-374.md). Work at a least-order weak singleton failure X below the one-defect minimum N. Every smaller ordinary body supplies raw interval [l,2l+3]. A nonbare slot f has a cubic endpoint v; choose another real direction g at v, with independent interval across f,g of width W0>=5 and excess c0>=0, meeting the remaining true chamber K only at its two ends. This may be done for any such pair with those interval bounds. The remaining turn has total truncated degree deficit k<=3 after exempting its ends (at a marker-end v, k<=1). No additional actual terminal no-hit hypothesis is used.

Keep its genuine block chain. Use A nonbridge blocks, J bridge edges, e0 paid leaf ends/consecutive bridge joints, r_i off-end bivalent spares as in Pass 374, so J<=A-1+e0 and e0+sum r_i<=k. If A=0 the fixed J<=2 edge cost added to I already forces a dyadic.

In every nonbridge block perform the real spare reductions of [Pass 371](Pass-371.md), stopping if a dyadic is created. Its actual shorter lift into the original block pays between one and 2r_i units, giving the desired near-cycle wholly in K. If none is created, let tau_i=1 if its final reduction ends at the fixed edge of a triangle, and zero otherwise. In a final triangle stop just before eliminating its last spare, retaining its actual turn interval [1,2] (excess zero), not a fictitious ordinary weak test on a bare edge. In all other blocks there is an ordinary interval [l_i,2l_i+3] in the smaller graph, including the already ordinary blocks. Every price lifts back into its original block paying between zero and h_i, with h_i<=2(r_i-tau_i), and more precisely h_i is the sum of the shorter-lift costs (one for an ordinary suppression, two for a hard two-cubic collar; zero when deletion merely keeps the old triangle edge). Each previous modification has its own private deleted material, so these are actual simple lifts, not paths with repeated vertices.

Sum the comparison intervals and J fixed bridge edges. This comparison has an integer interval [l,2l+e] with

    e=3(A-tau)-J >= 2A+1-3tau-e0 >= -2,
    tau=sum tau_i,     h=sum h_i<=2(sum r_i-tau)<=6.    (4)

For the last inequality on e, use A>=tau and tau+e0<=3. Every comparison price is realized by an independent set of component choices and has an original simple turn lift of extra cost at most h. Equivalently one can absorb the lifted menus block by block: a block whose shorter lift bound is h_i has successive chosen lift gaps at most h_i+1. An already ordinary block contributes a genuine integer interval and increases width before any problematic block is processed. If W0>=h, or if each individual h_i<=W0, this fills an actual interval in the sum of I and all lifted turn menus; its minimum is at most a0+l+h and its maximum at least 2a0+c0+2l+e. Every such selected complete combination lies in this interval, including one lifting the all-minimum comparison choice. The phase argument (1)–(3) therefore applies to the entire chain. Since c0+e>=-2, d>=0. Avoidance gives a real D+j cycle through the selected f,g exterior with 1<=j<=h<=6.

There is exactly one width issue in this proof: W0=5 and some single h_i=6. This requires all three spare reductions in that one block to be hard, no terminal triangle ending, and e0=0. If there is any other nonbridge block it is ordinary; absorb its interval first, raising the width above six. Otherwise A=1,J=0. We conclude:

**For each such active-slot direction, either there is a near-dyadic D+j cycle (1<=j<=6) in its true chamber or in a true cycle through the independent f,g return, or W0=5 and the true chamber is a single marked 2-connected block, with all three spare eliminations hard and no other paid losses.** At a marker-end slot, h<=2, so the exception cannot occur; the stronger chamber-only D+1 or D+2 result is already in Pass 374. We do not require that the Mabel stopped-menu algorithm have succeeded, or a bounded relative gap, to get this alternative. If choosing the full interval on f and any other nonbare g (each width>=5), the width exception is impossible. A slot with two or more ordinary children likewise supplies width>=10, irrespective of identifications. Thus absence of all such near-cycles throughout X would force every active slot to have just one child, chosen width exactly five, no marker-end occurrence, and the very specific hard-chamber exception for every chosen qualifying cubic endpoint. This is a restriction under absence of near-cycles, not an assertion that X has that absence.

## 3. Exact signatures on the lone stuck marked block

There is a useful complementary band test for the returned block i of Pass 374 when f=1 (only one unabsorbed marked block). If it has r internal spares, the actual exterior excess c satisfies the slightly sharper inequality c>=-floor(3(k-r)/2), using e0+sum of other spares <= k-r in the proof of (5) of that pass. Thus c>=-3,-1,0 for r=1,2,3 respectively. Take width W>=5.

If all reductions are nonhard, finish at an ordinary graph and never create a dyadic, then h<=r and e=3. For r=1,2 the band criterion is impossible. Consequently a truly lone stuck block with at most two spares cannot have all nonhard successful ordinary reductions: it must contain a near-cycle, a hard collar or the explicit terminal triangle case. For r=3 the only nonhard ordinary possibility has c=0,h=3 and d=2. Every comparison path at the lower endpoint l must pay all three shorter-lift increments, while every one at the upper endpoint 2l+3 pays zero. These are the actual three smoothing operations (their effects may accumulate on one final edge); we do not assert three distinct artificial edges if operations were nested. The original cycle through the lower endpoint and shortest exterior has length D+1. For one hard spare with ordinary outcome (h=2), the only possible c values are -3 or -2, d=1; every path at l uses the hard replacement edge, while every path at 2l+3 avoids it. This provides exact incidence tests even in the knife-edge avoiding phase.

## 4. A one-spare chamber: prescribe the two directions of near cycles

Now K is a genuine simple 2-connected marked block with ends x,y, one spare z, all other sites full. Assume the independent exterior has width>=5 and excess c>=0, as holds in the marker-end case. Suppose z has nonadjacent neighbors A,B. A nontrivial square-free graph then has disjoint other-neighbor sets S=N(A)-{z}, T=N(B)-{z}. A,B need not have equal degrees, but for the comparisons in this section require that any neighbor being removed is not x or y. A spoke s in S is called clean here if it is adjacent to none of S-{s}; analogously for t in T. This holds for all spokes at a triangle-free A or B. The absence of squares also implies B is not adjacent to s and A not adjacent to t. All selected directions below are actual edges.

**One-sided quotient.** For a clean s, contract the path z-A-s to s. Equivalently delete z,A, attach B and the other members of S to s, retaining the original other edges of s. Simplicity follows from the clean-spoke and square tests. Both roots remain distinct, degrees of surviving sites other than s are unchanged, s gains |S|-1 incidences, and the quotient is connected. If the quotient is dyadic-free, by N and the smaller-body block-chain comparison it supplies raw ordinary interval of excess three: a dyadic-free graph with fewer than two bivalents is impossible, no hanging branch is allowed, and consecutive nonbridge blocks pay at most one bridge. The quotient is smaller than X. All its simple paths and cycles lift into K: at s, joining two new spokes can use A directly; joining a new and an old incidence uses A-s; the B-spoke uses z-A. In a root path beginning or ending at s, retain s as the end. The price increase always lies in [0,2]. The clusters have disjoint internal material from every other used site, so every lift is simple. The phase theorem for h=2,e=3,c>=0 closes a dyadic-free quotient. Thus the quotient itself must have a dyadic D. On its lift, a cycle not using z has increment at most one. A cycle using z has increment one if its A-side spoke differs from s, two if that A-side spoke is s. Zero is impossible. We obtain, for every clean s, one of:

* a real D+1 cycle in K avoiding z;
* a real D+1 cycle through z using some other A-side spoke;
* a real D+2 cycle through z using the specified A-side spoke s.

The symmetric statement at B is independent. Simple suppression of z alone similarly forces a D+1 cycle through z (comparison lift bound one). Not all these witnesses need the same D.

**Two-sided quotient.** For clean s in S and t in T, with A,B both removable, contract A-s and B-t, then suppress z. Equivalently delete A,B,z, attach S-{s} to s and T-{t} to t, and add st if absent. The neighbor sets S,T are disjoint, so the new two stars are disjoint except for this connection. If st is already present, keep the old edge, with no parallel edge and no attempted overpriced lift. Degrees at s,t are at least their original degrees (each loses one and gains at least one new spoke), all other surviving stars preserve degree. The quotient is simple and connected, roots distinct. Each visited contraction cluster is joined exactly once, through its edge A-s or B-t when needed. If new st is used, its inter-cluster physical link is A-z-B (two edges instead of one). Hence any path or cycle lifts with extra price at most three; if old st was present, at most two, and never using z. For a cycle using new st the increment is exactly

    1 + 1{A-side spoke is s} + 1{B-side spoke is t}.       (5)

A cycle missing new st avoids z and pays at most two. In the rooted path formula, an endpoint at s or t counts as entering along its original side. The path along an old edge and the path along a new spoke are not treated as independent intervals.

If c>=1, h=3 and e=3 give impossible phase for a dyadic-free quotient, so this comparison necessarily forces a dyadic. If st was already present, h=2 and c>=0 suffice as well, forcing a D+1 or D+2 in K avoiding z. If st was absent and c=0, a dyadic-free quotient instead has the boundary d=2: at every lower endpoint l its lift pays all three units. By (3) and (5) for the path (where both old sides are physical at s,t or the corresponding actual end), combining with the shortest exterior produces a real D+1 cycle through z and the chosen spokes including when s or t is a designated end of the turn: the exterior continues from that end and the lifted cycle still uses A-s and B-t exactly as its two spokes.

For c>=0 define F_j as the set of pairs of spokes at A,B realized by true D+j cycles through z in K, D a power at least four. Define E_1 as the corresponding D+1 cycles through the given independent exterior (one is enough for each pair). In the absence of D+1/2 cycles in K avoiding z, clean s,t cannot be adjacent. The two-sided comparison now proves, for every allowed pair (s,t), at least one of:

* (s,t) in F_3;
* (s',t) in F_2 with s'!=s, or (s,t') in F_2 with t'!=t;
* (s',t') in F_1 with s'!=s and t'!=t;
* c=0 and (s,t) in E_1.

Assume in addition no near D+2/3 cycle through z in K, and A,B are cubic, not roots, all four spokes clean. Each one-sided test forces F_1 to use **both** spokes at its end. For c>=1 each two-sided test forces the opposite pair to lie in F_1. Thus all four possible directional pairs occur as D+1 cycles inside K. For c=0 the same tests force at least three different directional pairs in F_1 union E_1: if F_1 has two pairs, they must be a matching since both projections are full. For each of the other two pairs the opposite pair is also missing; its exterior witness must occur, giving all four globally. If F_1 has three or four, the conclusion is immediate. This isolates an exact multi-witness geometry at a single spare. These near-cycles can overlap and have different powers. We have not merged them into a dyadic.

## 5. Controls and collaborator audit

The independent [JS control](Pass375Control.js) and [record](Pass375Control.json) evaluate 37,459 integer phase ledgers, 2,147 feasible bands (158 all-short/all-zero boundary rows), 115,415 allowed lift positions, 22,411 closed ledger rows; also 11,031 aggregate chain ledgers. The graph control generates 100 synthetic square-free cubic-base graphs with one subdivided edge, builds 400 one-sided and 400 two-sided physical quotients (80 of the latter with an existing st), and individually lifts 43,819 simple paths and 82,392 simple cycles, checking physical edges, no repeated vertices, price shift, and the exact directional formulas. The synthetic graphs are not asserted dyadic-free. Finally 112 cubic pair-mask cases independently check the incidence-cover conclusion (56 allowed, minimum three pairs, eight two-internal-pair cases with all four). No new Lean claim and no claim of a real failing graph.

Mabel's latest [787a901](https://github.com/EvanDashRust/Conjecture-Killers/commit/787a901fb63219c1a10edceab0b591f777c58a4c) makes two useful repairs to her four-contact proof: the fixed-start rule expressly includes both-full targets, and the one-active statement counts truncated lost degrees, not literal physical incidences. The present argument uses exactly the latter type of deficit charge, and does not require her complete four-contact transport argument. Eastern 55ced8d and Clarence 83e9975 are unchanged at this check.

The next goal is to turn the several near-cycle directions into an exact physical dyadic, or use them to bound the amount of surviving graph. Neither the presence of D+j itself nor the bounded shift of a path menu licenses exact cycle closure. **Unrestricted vertex ceiling remains open.**
