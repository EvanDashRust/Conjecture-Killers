# Deleting vertices increases any surviving distance by at most actual damage plus a charge per deletion

2 January 2027 UTC. This uses [the aggregate protected-price theorem](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) on genuine blocks. The leading coefficient on the original distance is **one**. The number of sites already low after deletion is charged once, even if the original shortest path enters and leaves the deletion many times. In particular this gives an additive-damage version of [the turn degree test](radial_direct_turn_degree.md), without a private activation assumption.

## 1. Result

Let X be simple and dyadic-free of order \(n\le2N\) under strict numerical one-defect comparison. Take any set Y and write \(H=X-Y,\ h=|Y|\), \(z_H=\#\{w\in V(H):\deg_H w<3\}\). For any x,v connected in H, at every fixed \(c>0\),
\[
        \boxed{\displaystyle
          0\le d_H(x,v)-d_X(x,v)\ \ll_c\ z_H+h n^c .}           \tag{1}
\]
Use the stated guarded aggregate inputs, including either the weighted crossing choice or [the separate unweighted choice](restart_unweighted.md). With [the quantitative assumptions](expander_forward_spacing.md#5-a-quantitative-consequence) one can instead use
\[
                d_H(x,v)-d_X(x,v)
                        \ll z_H+h\exp(C\ln^{3/4}(3n)).           \tag{2}
\]
Neither graph needs to be 2-connected. One may count only Y sites on a chosen shortest X path for h. The number \(z_H\) counts sites, not lost incidences; vertices remaining of degree at least three do not contribute. We always have \(z_H\le z_X+|N_X(Y)-Y|\). The sum over many pairs is a separate question, since (1) may spend the same original losses at different pairs.

At one vertex y, for any two neighbors x,v still connected after removing y, this gives
\[
                    d_{X-y}(x,v)\ll_c z_X+\deg_X(y)+ n^c.      \tag{3}
\]
The quantitative replacement from (2) holds as well. Thus every polynomial turn at bounded damage costs a proportional degree at its own vertex. The stronger requirement of a linear cut of active approaches is specific to [the portal proof](radial_direct_turn_degree.md).

## 2. One graph containing exactly the needed added incidences

Take a shortest x,v path P in H and a shortest one Q in X. Assume the ends are different and Q uses at least one Y site. Form G by adjoining the actual Q edges and vertices to H, without any other Y incidences. Retain the component under consideration. Every Y site in G has degree two there, and the low count is at most \(z_H+h\).

Use the chain of blocks of G between x and v. Both P and Q use exactly these blocks with the same successive joints. In each block B write p,q for their two local portions, with lengths \(|p|,|q|\) counted in edges. Then p is geodesic even in H and q even in X at these ends. A block with no Y site has \(|p|=|q|\), since q then lies in H. At each Y site on Q the two incident Q edges lie in one nonbridge block. Indeed Q bypasses the deletion, but **P avoids every Y site**. In particular the two Q neighbors of that Y site are connected in G without it by the two Q portions and P, so its two incidences are on a common cycle.

Call the blocks with \(b=|B\cap Y|>0\) special, and write \(z_B\) for their own low counts in B. Then
\[
                       \sum_B b\le h,\qquad
                       \sum_B z_B\ll z_H+h .                   \tag{4}
\]
Sums are over special blocks only. Indeed pay for at most two chain endpoints per block and all sites low already in G. Other new lows are joints of parts off this block chain. Each such joint can be charged to a separate hanging part with an original G low site away from the joint or at least \(N-1\) sites away from it. Otherwise adjoining the joint and pruning it if a leaf gives a forbidden strict comparison. There are \(O(1)\) separate large parts since \(n\le2N\), absorbed by \(h\ge1\). This proves (4).

Take a common integer r sufficiently large, of order \(O_c(n^c)\) or \(O(\exp(C\ln^{3/4}(3n)))\) as appropriate. In B apply [the one-scale aggregate test](metric_damage.md#4-application-to-damage). At geodesic distance r ask for the integer interval from \((1+\epsilon)r\) through \((2+\mu)r\), with \(\epsilon<\mu/10\), using simple paths with open sites in both strict r-balls **in B**. Over any family of disjoint such domains the total failed distance is \(O(1+z_B)\). This applies at the common r using the global-log choices at order \(|B|\le n\) and taking a sufficiently high fixed rank exponent, or using the quantitative step there. If a block is too small for an r-window no such test is needed.

## 3. Replacing only the close portions of q

Keep one special B. The endpoints of p and q are in H. Remove the b Y sites of q, leaving at most \(b+1\) runs. A run means a consecutive sequence of surviving vertices and the intervening edges of q. Within each run call a site near if it has H distance at most \(10r\) to p. For any run with at least one near site take its **first and last** near sites and connect each to p by a shortest H approach. Trivial approaches are allowed. They lie in B since both ends lie there and a simple path in G between B sites cannot leave B.

Replace the entire part of that run between the two chosen near sites by the first approach, the p segment joining the two landings and the reverse of the other approach. At coincidence take the same approach twice if needed. This makes a walk between the same two block ends. It is for counting only. The approaches cost a total \(O(br)\). The sum of the lengths of the inserted p segments is at most
\[
                            |q|+20r(b+1),                      \tag{5}
\]
since each is geodesic in H and the corresponding old q section lies there. Count with multiplicity even if these segments overlap or run backwards. This replacement of whole sections will keep coefficient one in (1).

The remaining old q edges form at most \(b+2\) consecutive pieces of q. Their surviving vertices apart from chosen near sites have H distance greater than \(10r\) to p, with infinite distance allowed. Write E for the binary edge sum of p and the new walk. This is an even subgraph of B. We prove
\[
                             |E|\ll br+z_B+1.                  \tag{6}
\]
It implies the claim in this block. In fact every p edge belongs to E or was used by the new walk. No old retained q edge is also a p edge, since both of its ends would be near in one run and the entire edge would have been replaced. Thus (5), (6) and the direct approach charge give
\[
                              |p|\le |q|+O(br+z_B+1).
\]

## 4. A disjoint price test for both sorts of surviving windows

Use the following list of exceptional sites:

* all Y sites of q and their q neighbors;
* the sites of all the chosen approaches, including both ends;
* the two common endpoints of p and q.

Tile p and each retained q piece separately by r-edge windows with a final remainder shorter than r. Drop a window on p if any of its sites has H distance at most \(3r\) to an exceptional site in H. Drop a window on a q piece if any of its sites has B distance at most \(3r\) to an exceptional site. These rules discard \(O(br)\) steps **in total**. Indeed each approach has length at most \(10r\) in H and B. Sites of p reached within \(3r\) of that one approach have p-coordinate range at most \(16r\) by H geodesicity. The identical bound holds on the **whole** q in B. Single exceptional sites are cheaper. Expanding these coordinate ranges by r covers all dropped windows. The remainders cost \(O(br)\) altogether as well.

Every kept p window is geodesic in B. Any path of cost below r from one of its sites cannot reach Y since first entry would require a q neighbor of Y in H. Every kept q window is geodesic in B and is more than \(3r\) from Y there. For either type its open-ball witnesses stay in H and miss all exceptional sites.

All open replacement sites at one window miss the rest of its own original rail outside that window. On p use H geodesicity and on q use B geodesicity. Consecutive windows on the same rail are independent by these same distances and the two strict open balls. Between a kept p window and a kept q window the H separation exceeds \(10r\). Thus their replacements cannot touch one another. They also miss the entire opposite **retained** rail: the only retained q sites of H near p are on the exceptional list. All p segments inserted in (5) lie on p itself. No approach can meet a kept replacement. These checks apply to every available price choice. For a test on p, even if crossing a long interval of p also used in (5), we shall only use its original constituent edges if present in E.

The tests can be split into a bounded number of disjoint-domain families in B. For p take alternating windows in its original order. Their strict two-ball domains with restored ends are disjoint by H geodesicity and the clearance from Y. For q use the order on the entire geodesic, for instance grouping windows greedily in three colors with separation at least r between their nearest endpoints. Such a coloring exists since their original interiors are disjoint in q order. Their domains are disjoint within a color by B geodesicity. Thus the cost of failing windows over both lists is \(O(1+z_B)\).

Every kept window lies wholly inside E or has no edge there. On p its internal sites avoid all ends of inserted p segments, all approaches and the old retained q pieces. Along a kept q window all its vertices are off p and all approaches. Consequently whenever a kept window occurs in E every **internal** vertex has degree two there.

## 5. One simple cycle at a time

Decompose E into edge-disjoint simple cycles. Every included successful window belongs in its entirety to one such cycle by the degree-two check. On one cycle vary just its own included successful windows. Distinct included p windows have disjoint edge ranges along the original geodesic and their open changes stay separate even at consecutive joints. No change can revisit an original p site lying on some other portion of the cycle, by the two-ball check. The same holds for the q pieces, and §4 checked the mixed case. Thus each price in the resulting interval occurs on a **single simple physical cycle**.

Each successful window contributes upper price minus twice lower price at least \(\mu r/2\) including rounding. On each such cycle the total of these contributions is at most its fixed cost, since otherwise its integer interval contains a forbidden power of two. Cycles without windows only increase the fixed charge. Add the separate inequalities. The total fixed cost is \(O(br+z_B+1)\): the approach edges, uncovered positions and remainder on p and the retained q pieces, and failed windows. Inserted p segments add no additional edges outside p. This proves (6).

Sum the resulting block comparisons using (4), and the equal lengths in the other blocks. This proves (1)–(2). The argument measures the actual low count after the deletion and gives no bound by the number of labels alone when their neighborhoods are large.

See [the multiple-contact test](radial_terminal_tree.md) for a related estimate on one whole tree. The [finite controls](radial_damage_check.py) and [receipt](radial_damage_check.txt) verify the replacement walk parity, projection prices and whole-window splitting on actual graphs. These checks use synthetic instances without imposing dyadic exclusion.
