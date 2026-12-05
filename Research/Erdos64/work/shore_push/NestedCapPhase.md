# Dyadic scales in nested physical two-arm separations

Consider a dyadic-free ordinary two-pole inside a globally least generalized narrow graph H. A two-arm separation here consists of disjoint left and right ends L,R containing the two roots and two private arms joining their tips in matching order. A nontrivial end is connected, cubic internally except for the bivalent root and two bivalent distinct tips. A root alone counts as an end with both tips there. An arm is a nonempty ordinary two-terminal network with a single joining edge at each end. All four pieces are otherwise disjoint. The root-to-root path through an arm and prescribed root-to-tip paths in the two ends is simple. Between the two tips of a nontrivial end take actual simple paths, called turns; a root alone has only the zero turn. These hypotheses hold at a longitudinal stage of the physical weighted chain.

Let P_i denote all lengths in arm i, including its two joining edges. For either i and either end E, join the raw arm (both joining edges removed) by separate unit edges to the two tips of E. Assume that this comparison is simple, all its nonroot vertices have degree at least three, and that attaching a triangle at its root gives fewer than |H| vertices. These are automatic for ordinary raw arms with distinct attachment vertices and a large opposite arm, including a root alone. Its end and raw arm are dyadic-free. By leastness there is a dyadic in P_i+turn(E). Any new cycle uses the two joins once each. This also works for a raw arm consisting of several blocks in series. In the actual parent any independently chosen lengths in

    P_1 + turn(L) + P_2 + turn(R)

form one simple cycle. The tips are distinct on each nontrivial end, the end turns are disjoint from each other, and the interiors of the two arms are private. Consequently the dyadics forced in P_1+turn(L) and P_2+turn(R) must be *different*. The other assignment of the ends to arms has the same property. This uses no assumption on which side of the cycle a prescribed terminal lies.

For arm i let l_i and u_i be the sums over the two ends of the shortest and longest root-to-its-tip distances respectively (the latter means longest simple path length). For a chosen assignment of each arm to one of the two different ends, put

    Kminus = max(0, max_i(l_i − min turn(E_i))),
    Kplus  = max(0, max_i(max turn(E_i) − u_i)).

If the parent terminal window lies in [h,B], the comparison dyadics both lie in [h−Kminus,B+Kplus]. Indeed every arm path extends through the two ends by l_i or by u_i. Therefore **there is a power P≥4 in [h−Kminus,(B+Kplus)/2]**: take the smaller of the two forced distinct powers. This last conclusion need not exhibit P as a length in either raw arm on its own.

### Transport down a selected branch

Let the top two-pole have actual distance h and maximum B=2h+w. Descend at each step to an ordinary subblock of one of the two arms. Suppose every simple terminal path in that subblock extends to an actual path in its parent with either a fixed offset s or a fixed offset t, with 0<s≤t, by private exterior choices. For example the entry and exit joins are compulsory, shortest or longest routes in both outer ends can be chosen, and any other series blocks in the arm can also be traversed at their shortest or longest. Let S_j,T_j be the cumulative offsets down to a stage j, with S_0=T_0=0. Composition works because the extensions never reenter the descendant. Write Kminus_j,Kplus_j for its two end discrepancies. At every tested stage a power of two lies in

    [ h−S_j−Kminus_j, (2h+w−T_j+Kplus_j)/2 ].

Both endpoints are certified physical bounds. In particular, if its lower endpoint exceeds P_0/2 and its upper endpoint is below P_0, the stage is impossible for the power P_0 supplied at depth zero.

### A bounded run with arbitrary side branches

Assume the two ends of every tested stage are single roots or actual terminal triangles. The two children at that stage can be entirely unrelated. Follow one raw arm as the next ordinary two-pole, so the followed raw arm is 2-connected (an unfollowed arm may be a block chain). For c=0,1,2 triangle ends the offsets down the chosen branch are s=2+c, t=2+2c. At a triangle the turn menu is {1,2}; at a root it is {0}. For every combination of end types Kminus≤1 and Kplus=0. No assumption on the depths, spectra or constructions in unfollowed branches is needed, beyond the actual cap comparisons above.

Suppose w≥0 and h>5w/2+18. Then **at any tested depth j, T_j≤w+2**. Otherwise let j be the first tested depth with T_j>w+2 along a chain tested at every level. The step is at most six, hence S_j≤T_j≤w+8. The depth-zero power P_0 lies in [h−1,h+w/2]. The lower endpoint at j is at least h−w−9>P_0/2. Its upper endpoint is strictly less than h−1≤P_0. There is no power strictly between P_0/2 and P_0, a contradiction. Since T_j≥2j, such a chain has at most floor((w+2)/2)+1 tested nodes. This is a local finite-depth obstruction even for a single descending branch with unrestricted siblings; it uses no common leaf spectrum and no identical-copy assumption.

In the more general bounded-end version use uniform Kminus≤m, Kplus≤p and t≤tmax. The same proof gives T_j≤w+p+2m if h>(5w+5p)/2+6m+2tmax as a sufficient threshold. Indeed at the first violation T_j≤w+p+2m+tmax, the lower endpoint is ≥h−w−p−3m−tmax and P_0≤h+(w+p)/2.

The remaining extraction problem is to obtain enough consecutive qualifying separators or exploit a failed level: a large independent series transit inside one arm, several long stages in the same torso, or an end whose turn costs cannot be controlled. Mere existence of a long arm gives none of these bounds on its iterated surroundings. The scope is a physical separation that admits the smaller cap comparisons, including the corresponding order-free conditional result under an affirmative original conjecture. This is a written graph argument.
