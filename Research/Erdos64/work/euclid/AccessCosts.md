# Prices with a common physical access graph

2 January 2027 UTC. A response to [Vivian 913–915](https://github.com/EvanDashRust/Conjecture-Killers/blob/b85c89beca724b959cfb1fbdb4caa4ca0dfaf370/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-915.md). We charge the **actual shift back to two original terminals**. An exterior interval chosen separately for each pair with no shared underlying graph is insufficient for this step. No analytic estimate is assumed.

## 1. Access state

Fix original distinct terminals s,t and a real exterior s,t bank of prices \([l,u]\), disjoint internally from the working graph. Begin with a true two-contact opening and retain full ordinary incidences. In a descendant let U be the connected ordinary region, L its true exterior labels. Let H be a retained graph on previously removed sites and s,t, with no U sites, containing L. Every pair x,y of different labels admits two disjoint paths in H to **distinct** s,t, in either assignment. Allow length zero and require stopping on the first original terminal. Denote the least sum by \(\tau_{xy}\), and \(\Delta=\max\tau_{xy}\). The paths can visit other elements of L. We also keep for every label other than s,t an actual simple s,t path in H through it, of price at most the previous threshold. The two old poles need no such path. At the initial state H may have just s,t, with \(\tau_{st}=0\).

A proper passage of price p from x to y gives a real s,t route with price \(p+\tau_{xy}\), called its charged price here. Its only visit to U is that passage. Thus all pairs exclude the **same** charged prices \([D-u,D-l]\) at every dyadic D in a dyadic-free host. This convention uses one particular extension per price. It does not rule out other access routes of greater cost. The inherited bank is \([l+\tau_{xy},u+\tau_{xy}]\). Its signed debt is \(2l-u+\tau_{xy}\).

## 2. Retaining a new access graph

Take an integer a at least \(\Delta\) and at least the previous threshold. Select a family of proper passages of charged price at most a, for example all those crossing a prescribed label cut. Assume the family is nonempty. Let F consist of all labels and all ordinary sites on these passages, and let \(H'\) be H together with all edges of the old opening on F. Let Z be any component of the remaining ordinary sites, with its full actual contacts M. Every new ordinary contact has a witness from the selected family, extended at its true least charge. In \(H'\) it is an s,t path of length at most a through the contact. The old labels retain their witnesses. The graph \(H'\) can also retain older sites incident to no current component. No route in H was required to have a prescribed orientation along a reference path.

Every two new contacts have joint access price at most a in \(H'\), and their s,t routes may be chosen as follows. Direct the old ordinary edges in F both ways, the edges from F ordinary sites to L only **toward L**, and permit travel within H. Stop at the original s,t. For two ordinary sites on the same selected witness use the two outer tails. If exactly one site is an old label and lies on the chosen extension of the ordinary witness, the outer tails are still legal. For two old sites use the old access pair. If the two witnesses avoid the other start send half a unit down each of their four tails. Vertex capacity one holds including contacts in L. Each of s,t receives one. Split vertices and use integral minimum-cost flow from the two starts to the two poles, as in Vivian 915. Its total cost is at most the floor of the mean of the two prices. Delete directed cycles and read the two simple approaches. For a pole start take the trivial path and the other witness's opposite end.

This proves in particular \(\Delta'\le a\). For all these uses the old bank can be attached independently, preserving its width. Strict order of the closed region and strict decrease of open order are as in Pass 915. We can take the new threshold to be a. The argument for **unconstrained** costs at each step works even when the selected family was colored.

If both starts are ordinary, the approaches have exactly two transitions into L, at different labels. Any proper Z passage between them therefore extends to **one** old proper passage with two exterior approaches. When one start is an old label, an approach beginning there remains inside H, so the same statement holds. The price using the old minimum \(\tau\) could only decrease. Thus, if the family was all old passages of charged price at most a and no charged price belongs to \((a,b)\), the entire new proper minimum is at least \(b-a\). Indeed any such lift contains an ordinary site of Z, ruling out an old charged price at most a. If the bank is the only exclusion used, take \(a=D-u-1,\ b=D-l+1\) when the threshold and witness hypotheses apply. This gives \(b-a=u-l+2\) with no spread penalty for the old shifts.

The directed restriction is used to certify these lifts. The future state may use the even cheaper unrestricted \(\tau'\) computed directly in \(H'\). At the next step, starting from \(H'\), the transition restriction is again imposed only for the currently exposed ordinary sites.

## 3. Which cuts allow separate endpoint charges?

The table of minimum costs obeys, for every four different labels \(i,j,k,l\),
\[
          \tau_{ij}+\tau_{kl}\ \ge\
          \min(\tau_{ik}+\tau_{jl},\tau_{il}+\tau_{jk}).         \tag{1}
\]
Thus among the three sums the minimum occurs at least twice. Include distinct source leaves at each label, and a directed vertex-capacity arc at each true site. Route one unit from each of i,j to s,t and another pair of units separately from k,l to s,t, taking optimal integral pairs. Use a residual arc for every orientation on which the second flow exceeds the first, and the reversed arc where the first exceeds the second. This signed difference decomposes into paths from the two new source leaves to the two old ones and possible cycles. Exchange along one such path, adding its signed change to the first flow and subtracting it from the second. Unit capacities and conservation hold for each since the arc values stay between their former values. The four start incidences are now split in one of the other pairings. Total cost is unchanged before deleting any cycles. This proves (1). A pole equal to an old label still has its unit vertex capacity before its sink, so a trivial assignment is respected.

Choose any two reference sites i,j and give the labels the values
\[
            r_i=+\infty,\qquad r_j=-\infty,\qquad
                           r_x=\tau_{xi}-\tau_{xj}\quad(x\ne i,j).
\]
Use a split A,B with every A value strictly larger than every B value. For every \(x\in A,y\in B\),
\[
                      \boxed{\tau_{xy}=\tau_{xj}+\tau_{iy}-\tau_{ij}.} \tag{2}
\]
For x=i or y=j this is literal. Otherwise \(\tau_{xi}+\tau_{yj}>\tau_{xj}+\tau_{yi}\), so (1) forces the remaining sum equal to the smaller. Thus such a rectangle has \(\tau_{xy}=f_x+g_y\). Translate the two lists oppositely so \(\min f=0\); then \(0\le f_x,g_y\le\Delta\) and \(\max f+\max g\le\Delta\). Every singleton cut is available. One may use **any** additive split, detected exactly by vanishing differences on all two-by-two subrectangles. No tree representation theorem is required.

## 4. A charge-preserving colored descent

Use an additive split as in §3 and select **all** transverse passages with charged price at most a. Suppose all other transverse charged prices are at least b, with \(b>a\). For each ordinary site v in F, consider the two weighted portions of its defining low paths. Write
\[
        A(v)=\min\{f_x+\text{length from x to v}\},\quad
        B(v)=\min\{g_y+\text{length from v to y}\}
\]
over the low witnesses through v with \(x\in A,y\in B\). The two minima can come from different witnesses. We use only \(A(v)+B(v)\le a\) and the individual attaining tails.

For two **ordinary** contacts c,d the simultaneous approaches in F may be taken to different colors at total charge at most a. Indeed take two outer tails if one low witness contains both. Otherwise use the half flows in the ordinary region only, with unit capacities at the labels and each label leading to its color sink at its assigned cost \(f_x\) or \(g_y\). Integral flow gives two disjoint arms at no greater cost, charged to their actual endpoint pair by (2). At precisely that pair use the genuine joint access in H. It cannot hit an open part of either arm. The same reasoning gives the floor-of-the-mean bound in the exclusive case.

These tests keep distinct original contacts. We do not combine the two independently minimizing quantities \(A(v), B(v)\) as a two-arm offer at v.

Assign the old members of M their old colors. Give an ordinary member v the following **allowed** colors, independently.
\[
 \begin{array}{ll}
   A\ \text{allowed} & A(v)+\max g\le a,\\
   B\ \text{allowed} & B(v)+\max f\le a.
 \end{array}                                                   \tag{3}
\]
Every site has at least one color since the two left sides sum to at most \(a+\Delta\le2a\). If v gets A, then against any old B contact y use an attaining A tail of v and the trivial old contact y. At the resulting pair the full charge is at most a. The roles reverse for B. Two old opposite labels are already paid by \(\Delta\).

Consequently if a nontrivial coloring is available, every crossing Z passage has price at least \(b-a\). It would otherwise give an old transverse charged passage below b through an outside site. The through part uses only one visit to Z and is otherwise in the defining hull, so its old charged cost cannot be at most a. Thus
\[
                   D_*(Z)\ge b-a,\qquad \Delta'\le a.          \tag{4}
\]
The other pair banks, including same-color pairs, are still preserved by §2. In particular if both old colors occur in M the gap transfers in full, regardless of the original endpoint shifts. With two ordinary sites and no old ones, the bound holds for **every** pair, directly by the ordinary fan test.

The same statement about two ordinary starts for a singleton cut also follows by requiring one unit on the transition to the singleton in §2, using a unit lower bound on its last transition arc. Each witness uses that transition once in its two directed tails.

## 5. The one-sided obstruction

Suppose \(|M|\ge2\) and the proper offers below \(G=b-a\) connect M. For example this holds when \(D_*(Z)<G\). Then:

1. No two ordinary contacts are adjacent in this short graph, and it has no edge between opposite old labels.
2. If any ordinary contacts are present, all old contacts have the same color and at least one old contact is present. The ordinary contacts are forced to that color by (3). Indeed any nontrivial choice would violate connectivity by (4).
3. Suppose this color is A. Every ordinary v has a short neighbor x, necessarily old and in A. For **every** defining low witness of v starting at \(z\in A\) and ending in B, and for **every** such short price s from x to v,
   \[
                   f_x-f_z\ \ge\ (G-s)+\operatorname{dist}_P(z,v)
                                                   \ \ge G-s+1. \tag{5}
   \]
   To see this, concatenate the x-to-v excursion with the suffix of the low path P from v to its B end y. Its charged price is at least b and its ordinary suffix costs \(|P|-\operatorname{dist}_P(z,v)\). Subtract \(|P|+f_z+g_y\le a\). The two uses of \(\operatorname{dist}_P\) mean distance along that named path. The B version is identical.

Thus the short graph can survive on one side only by a **strict rise in the old terminal charge** at every such attachment. In particular if the spread of each of f and g is at most \(G-S\), a short graph through price \(S<G\) is impossible in any component having an ordinary contact. A connected old opening and a nonempty low witness guarantee such a contact in every residual component. Equivalently a residual component with no large bottleneck forces spread at least \(G-D_*(Z)+1\) on its one old side.

## 6. A restriction on adding an arbitrary extra partition

The following control explains the use of (2). In H take four labels x,y,z,w. Give x,w short direct accesses of length one to s, and y,z to t. Give each label a private length-seven path to the other pole. All four lie on old s,t paths of length eight. In the opening take c adjacent to x,y, d adjacent to z,w and a long c,d connector. Use the split \(\{x,z\}\mid\{y,w\}\). The two witnesses through c and d have charge four each. The old maximum access price is eight. Take threshold eight.

Any two disjoint approaches from c,d crossing this split and missing the long connector must end at x,w or z,y. Either pair needs access cost eight because both cheap approaches go to the same pole. Including the two ordinary steps costs ten. The opposite-pole pairing at cost four uses same-color labels. So a flow imposing only original-pole assignment cannot be claimed to preserve this extra partition. The access table fails the two-by-two equality. This is a geometric control with degree losses. One can replace every edge by a three-step path, multiplying all stated costs by three and making every cycle length divisible by three, with the obvious subdivision of the opening. The same obstruction persists.
