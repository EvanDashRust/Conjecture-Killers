# Mean detour when a separating pair disperses the bivalent sites

Let H be a finite simple 2-connected graph with no square or octagon. Let P consist of *all* its p bivalent vertices and let every other vertex have degree at least three. For different x,y in P write e(x,y)=b(x,y)−2d(x,y), using the longest simple path and ordinary edge distance. A cycle of length five gives mean 1/2, and a cycle of length six gives mean 3/5.

**Theorem.** Consider a sequence with p tending to infinity. Suppose there are two vertices U,V for which the largest number of ports in a single component of H−{U,V} is o(p). Then the lower limit of the mean of e over unordered pairs of ports is at least **3/2**. There is no diameter, order, maximum-degree or transit-length bound. The constant is sharp, even if every cycle of dyadic length is forbidden.

For the sharp example take m internally disjoint three-edge U–V paths. It has 2m bivalent vertices and every cycle has exactly six edges. Two ports in different arms give e=2 at equal positions and e=1 at opposite positions. The two in one arm give e=3. The total is 3m² and the mean is 3m/(2m−1). Thus the all-port mean need not diverge. The proof below covers unequal components and gives the exact cross-component bound 3/2 when there are at least three identical components and two distinct copies are sampled uniformly. It leaves open graphs in which a positive fraction of the ports stays together after every two-site deletion.

## Physical comparisons

Each component K of H−{U,V} attaches to both poles. Its graph with the poles and an added end edge is 2-connected by the single-deletion test. Every vertex of K therefore lies on a simple U–V path through K. Choose a component K* maximizing the length L of such a path. Omit from P the ports in K*, the poles themselves, and those in a component containing a neighbor common to U,V. There is at most one such neighbor by square exclusion. Write A for the remaining ports and a=|A|. With M the largest component port count, p−a≤2M+2. The retained components contain all their original bivalents.

For port i in a retained K, write u_i,v_i for its minimum simple path length to U,V respectively in K plus that single pole. Let U_i,V_i be the two corresponding maxima, and put W_i=U_i−u_i+V_i−v_i. We have u_i+v_i≤L because a U–V path through i exists. For ports i,j in different retained components, direct routes via one pole and routes through K* give

    d_ij ≤ min(u_i+u_j, v_i+v_j),
    b_ij ≥ L + max(U_i+V_j, V_i+U_j).

The two end routes and the long middle transit have disjoint interiors, so each long comparison is a simple path. For identical components comparison through any third copy works without discarding K*.

To use sampling without a price bound, clip the signed differences to [−2,2]. Define

    R_i = min(2,L−u_i−v_i),      w_i = min(4,W_i),
    X_i = clip(u_i−v_i),         Y_i = clip(U_i−V_i),
    alpha_i = R_i+|X_i|.

Then |X_i−Y_i|≤w_i and alpha_i≥min(2,L−2min(u_i,v_i)). For different components the physical comparisons imply

    e(i,j) ≥ f(i,j)
           = (R_i+w_i+R_j+w_j)/2 + |X_i+X_j| + |Y_i−Y_j|/2.

Indeed clipping is odd and 1-Lipschitz, so it cannot increase either absolute value. The lower bound is between zero and twelve uniformly, even when L grows.

## A uniformly centered port

Identify U,V in one retained component to a new w, omitting UV. The result D is simple since the component contains no common neighbor. Deleting w leaves connected K. After deleting any one ordinary vertex a path in H with that vertex removed reaches w by first hitting a pole. Thus D is 2-connected. The degenerate two-vertex simple network cannot retain a bivalent vertex. Distance from w to i is min(u_i,v_i). Every edge or vertex lies on some simple w–i path by 2-connectivity. All internal degrees are physical.

If X_i=w_i=0 then all first-pole paths from i have the same length h. They are geodesics in D; each other vertex of D lies at distance at most h−1 from w. Such a port is unique in its component. It cannot be the sole port there, since its folded block would have two ends, every interior degree at least three, and all end-to-end paths geodesic. That is impossible by [first merge](aggregate_common_cycle.md).

One further elementary count will be used when h≥3. A uniformly centered port in that case needs at least four *additional* bivalents in K. Choose internally disjoint w–i rails in D. Their interiors cannot be connected in D−{w,i}, since a connector would increase the sum of the lengths of the two switched routes. Hence there are at least two components after deleting the ends. Each component with the two ends is a series chain of blocks, with all w–i path lengths h. A rigid nonbridge block has at least two bivalents away from its own ends. In fact at its first merge in distance order choose two predecessors. Each has just one predecessor, neither is the starting end, and neither can have an additional successor: entering the merge from the other predecessor, traversing the edge backwards, and exiting through that extra successor gives a longer simple path. These two vertices have degree two also in the component, since only the ends of a block on the chain can meet other blocks. If the chain has only edges then it contains h−1≥2 internal bivalents. Thus each of the two components contributes at least two ports.

## Independent port sampling

Take independent uniform ports i,j in A, allowing them to come from the same component **only in the arithmetic evaluation of f**. For any integer random variable X with independent copy X', put q_k=Pr(|X|≥k) and s_k=Pr(X≥k)−Pr(X≤−k). Then

    E|X+X'|−E|X| = sum over k≥1 [q_k(1−q_k)+s_k²] ≥ 0.

This follows by writing |x+y|=|x|+|y|−2min(|x|,|y|) when signs differ, with no deduction otherwise. In particular E f≥E(alpha+w).

If L is even then every alpha is zero or at least two. At alpha=0 the port has u=v=h=L/2 and every physical U–V path through it has length L, with the port exactly at its midpoint. If an alpha=0 port has w_i≤1, any other center in its component must be adjacent to it: a simple folded w–i path through the other center has length at most h+1, and spends at least h reaching that center. But adjacent bivalents must both occur consecutively on any physical U–V path through either, so they cannot both be exact midpoints. Thus every other alpha in that component is at least two. If such a center exists, h≥3. For L=2 or 4 its L-edge transit and the selected transit in K* would make C4 or C8; the replicated version uses another identical copy.

A center with w_i=0 has at least four other ports by the preceding count. When w_i=1 it suffices that the component has at least one other port. To prove this, suppose i is its only port. First-pole costs are uniform at h on one side, say V, and have spread one on the U side with minimum h. In K plus V consider the chain of blocks from i to V. Any branch off this chain has a single attachment x≠V, since K is connected. Its other exterior contact must be U by 2-connectivity of H. As a two-terminal network on x,U its proper routes have spread at most one, by extending an i–x chain prefix avoiding V. All its interior degrees are at least three. The [span-one lemma](apex_width_one.md) with an isolated extra vertex excludes any nonbridge block of this network (the triangle would have a bivalent interior), and a chain of bridges with nonempty interior also violates the degree condition. Therefore K plus V is just its chain. Every nonbridge block is rigid by uniformity to V, with any internal bivalents adjacent to U. Applying the same span-one lemma with this actual U rules out every such block. Hence K plus V is a bare path, i is adjacent to U by bivalence, and h≤1, a contradiction.

Consequently for even L each retained component has average alpha+w at least 3/2. With a unique center of contribution one it has at least two ports and all others contribute at least two. With a center of contribution zero at least four others contribute at least two. In all remaining cases every contribution is at least two.

If L is odd then every alpha≥1. A port with X=w_i=0 lacks one unit in the following calculation. Each such port has another port in its own component with min(u,v) at most h−1, so L−2min(u,v)≥3 there and its clipped alpha≥2. There is only one such exceptional port per component. Hence

    E alpha ≥ 1+Pr(X=0 and w_i=0).

Write q=Pr(|X|≥1), s=|Pr(X>0)−Pr(X<0)|, z=1−q, and m=(q−s)/2. In estimating the Y difference, first clip Y to [−1,1]. On X≠0 replace that clipped value by sign(X), using at most w_i in absolute change. The average loss in the half-difference term is at most the mean of the spent w_i on those sites. On X=0 there is still a unit of w_i except at the exceptional ports just paid for by E alpha. Denote the resulting signed variable by Z. Its positive and negative sign masses already fixed by X≠0 are q−m and m. Thus E|Z−Z'|/2≥2m(1−m): opposite fixed signs contribute 2m(q−m); for a remaining value v in [−1,1], its weighted distances to the two fixed signs contribute at least 2m. Applying the k=1 term of the preceding identity yields

    E f ≥ 1 + z + q(1−q) + s² + 2m(1−m).

The expression after the initial 1 is 1+q−3q²/2−(1−q)s+s²/2. For q≤1/2 its minimum over 0≤s≤q is 1, at s=q. For q≥1/2 it is 1/2+2q(1−q) at s=1−q, at least 1/2. This proves E f≥3/2 for odd L too. For two distinct identical copies, their independent uniform ports have exactly the sampling law above, and e≥f always, giving the exact 3/2 cross-copy bound.

## Restoring all pairs

The probability that two independent sampled ports in A have the same component is at most M/a. Dropping these trials loses at most 12M/a in E f. Hence the sum S_cross of actual e over unordered different-component pairs in A satisfies

    2S_cross ≥ a²(3/2−12M/a).

Taking arbitrary three sites of a 2-connected graph gives e(x,y)+e(x,z)+e(y,z)≥0 with no conditions on other sites, by the [cycle or theta comparisons](three_port_total_detour.md). Thus the internal sum for each component with at least three ports is nonnegative. For a two-port component {x,y}, average this inequality over a−2 other sites z to charge any deficit to different-component pairs. All of those are nonnegative. Every cross pair gets charged at most twice. Hence S_A≥(1−2/(a−2))S_cross when a>2.

Finally put B=P−A and b=|B|. The sum C of all e between A,B obeys C≥−b S_A/(a−1) by summing the three-site inequality on two A sites and one B site. If b≥3, the internal sum S_B is nonnegative; for b=0,1 it is zero. If b=2, the same three-site inequality with each site of A gives S_B≥−C/a. Since a=p−o(p), all three cases give the stated lower limit. This restoration makes no assumption that e is bounded or positive within the removed or repeated components.

The [physical replay](replica_port_mean.py) enumerates all labelled two-pole branches through six sites with nonempty connected interior, simple cap and at least one bivalent, for which three parallel copies avoid C4/C8. It directly enumerates simple paths in the actual three-copy graphs. It also checks the sharp examples and a branch with a private triangle. [Actual outputs](replica_port_mean.txt). These are finite checks of the physical formulas, in addition to the written general argument. No Lean formalization is asserted.
