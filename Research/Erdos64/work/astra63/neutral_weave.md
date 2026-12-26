# Nearly neutral rungs and translation of a physical power

This lemma supplies a missing case of [the traversal argument](thin_traversals.md). It needs no variation in the parity of the rungs and no lower bound on how many prices each one offers beyond one bounded menu. The large connector comes from **moving crossings along the rails**. We work on one actual packing path, never across a formal join.

## An interval on one parity

Write \(P\to\infty\), \(L=\log_2(2P)\), and
\[
       r=\lfloor P/L^{40}\rfloor,\qquad
       A_*=\lceil P^2/L^{45}\rceil .
\]
Two rails X,Y occur in this order on one path, with increasing coordinate on that path. Rung i joins \(x_i\in X\) to \(y_i\in Y\), with x strictly increasing and y strictly decreasing in rank. Rungs have private interiors off the path and distinct tips. Put \(s_i=y_i-x_i\). Assume
\[
          P\le s_i\le 3P,\qquad
     0\le s_i-p_i\le 3P/L^{1000}                               \tag{1}
\]
for every price \(p_i\) on its menu. Each menu has bounded diameter and difference gcd one or two. One may more generally use diameter \(P^{o(1)}\). Require two fixed sites on X, left and right of all the rung tips on X respectively, at mutual distance at most P. With at least \(8r\) intervening rungs, the simple paths between these sites using the rails and those rungs contain **every price of their rail parity** from \(A_*\) to \(C_0 A_*\), for any fixed \(C_0>1\). Only sites between the prescribed X endpoints and between the extreme used y positions on Y are needed.

Thin by the menu gcd and the parity of \(s_i-p_i\) for the minimum menu price, retaining r rungs. Pair successive ranks. Starting on X, an arbitrary subsequence of the pairs can be used. Cross to Y on the first rung of a selected pair, move forward in rank on Y to its second rung, cross back, and advance on X to the next choice. Thus distinct pairs occupy disjoint rail segments, and the gain at the minimum prices in pair \(i,j\) is
\[
        h=p_i+p_j+(y_i-y_j)-(x_j-x_i)
          =2(y_i-x_j)-(s_i-p_i)-(s_j-p_j).                             \tag{2}
\]
It is even and between P and \(6P\) eventually. Other menu options increase it by exactly their price increments. In particular the leading distance is the mixed span from the second x to the first y of the pair. It lies between their two original spans.

Use the first \(u=2\lfloor P/(2L^{60})\rfloor\) rungs in pairs. By the [menu grid](variable_projection.md#the-grid), their prices have even increments in a grid of width at least \(u/2\). The lower cost including the straight segment is \(O(uP)\). Set aside \(\lfloor r/8\rfloor\) further pairs for the next step and leave all remaining pairs for extending the grid.

In the set-aside ordered list, successive h's differ by at most \(u/10\) except in \(O(P/u)\) places. Indeed a larger jump in absolute value requires a drop in the mixed span of a pair of at least \(u/30\), since the two error terms in (2) total \(o(u)\). The spans decrease over a range of at most \(3P\). Thus some consecutive list of at least \(\Omega(ru/P)\) pairs has all jumps small. Use \(2v\) successive pairs there for \(v=\lfloor P/L^{105}\rfloor\). Select **exactly v** of them.

Go from the last v choices to the first v, moving one selected pair at a time by one adjacent position into a vacancy. Such a sequence exists by moving the leftmost choice all the way left, then the next, and so on. All partial selections are ordered subsets. A move changes the total by at most \(u/10\), always evenly. The two extreme totals differ by at least \(v^2\): the mixed spans of corresponding pairs differ by at least \(2v\) by strict integer order, while \(P/L^{1000}=o(v)\). The first grid therefore gives overlapping translates on one parity, even if the intermediate totals are not monotone. The resulting width is at least \(v^2\gg P\), and its lower cost is \(O(uP+vP+P)=o(A_*)\).

Use the remaining pairs one at a time, choosing zero or their h gain. Each even jump costs at most \(6P\) and the available gains total \(\Omega(rP)\gg A_*\). This proves the interval claim. Only the minimum prices are used outside the first u rungs. The case of equal **minimum** prices on a long linearly sized ladder is not being assumed to disperse: (1) forces actual variation of the leading spans on our retained scales.

## Giving both ends the same power

Now use the order comparisons from [exterior caps](exterior_caps.md), in an unbounded-order contradiction with \(N=\infty\). At each possible end rank i take an actual module B with the degrees of the [folded-spacer construction](folded_spacers.md#physical-reading-for-private-records). In particular its folded two-pole \(F_i\) is simple and dyadic-free with terminals of degree at least two, and all other degrees at least three. One pole is the spare, the other the folded label. An actual simple path within the module from the spare to a label is available for every through price of \(F_i\), with its last edge determining the real label. Assume each such price is at most \(M_i\), with \(\log_2(2M_i)\le O(L^3)\). From \(x_i\) to the spare there is a fixed access of length \(e_i\le 3P\).

All accesses are private from the other ranks, meeting the packing only at their own tip. The actual module interiors are off the packing, labels on it outside the rail intervals being used. At a rank we use either its access and module or its rung. They need not work simultaneously at that rank. Suppose a group has \(\lfloor P/L^{30}\rfloor\) ranks, the X interval has length at most P and (1) holds. Then the group supplies a physical opening of power price between **different actual labels**, with price logarithm \(O(L^3)\).

Use one fixed finite comparison pole F with terminal extremes d,b. One exists if the forthcoming unbounded family of folded poles exists. Fix it once along the sequence, as in [closing at the same power](nested_exit_ladder.md#closing-at-the-same-power). For each i separately connect the two terminals of \(F_i\) by a serial chain of
\[
                          \lceil 5A_* /(1+d)\rceil
\]
disjoint copies of F with unit joins at both ends and between copies. The resulting simple graph has minimum degree at least three. Every comparison dyadic goes all the way around this ring, since no pole has an internal dyadic. Consequently \(F_i\) supplies an arm of price
\[
               Q_i-t_i,\qquad
               5A_*\le t_i\le C_F A_*,                          \tag{3}
\]
where \(Q_i\) is a dyadic and \(C_F\) a fixed constant. No artificial chain will be used physically.

There are \(O(L^3)\) possible \(Q_i\), since \(Q_i\le M_i+C_F A_*\). Group also by the bit of \(t_i-e_i+x_i\). The extreme ranks i,j of a largest class have more than \(8r\) intervening ranks. The price
\[
                            t_i+t_j-e_i-e_j
\]
has the parity of \(x_j-x_i\), and lies in \([A_*,2C_F A_*]\) eventually. Use the first part between the two X tips and append the two accesses and unfolded arms. This gives length \(2Q_i\). Equal labels would already give a physical simple dyadic, so the labels are different. We obtained one opening at its actual price. No equality of the two label pairs, no opposite-parity alternative and no successful fold of the entire ladder were used.

If the groups are disjoint also on their rails and avoid the full set Z of used labels in their interiors, all such openings can be charged together. At each price two equal unordered pairs would give a doubled dyadic, and a logical dyadic cycle would lift. By the one-defect comparison on the label graph this costs \(O(|Z|)\) groups per power, hence \(O(|Z|L^3)\) in all. There is no such projection if a rail internally visits other endpoints in Z.

This is a written argument with the earlier comparison inputs. [Local checks](check_neutral_weave.py) · [receipt](check_neutral_weave.txt).
