# Paying for an arbitrary permutation of rungs by the unused terminal lengths

This is an elementary width estimate on ordinary finite simple graphs. It does not require a path to be geodesic or the graph to exclude dyadics.

Let X and Y be internally vertex-disjoint simple paths from s to t, with positive integer edge lengths and prices x and y. Let b be an upper bound on the prices of all simple s,t paths. Let m mutually vertex-disjoint rungs join internal sites of X to internal sites of Y, meeting the rails just at their ends. Use the **physical** lengths in the graph. Then
\[
                     m\le 3(2b-x-y).                         \tag{1}
\]
No order on the matching is required. In particular if X,Y maximize the sum of the two lengths, the cost is paid by the shortfall in that sum, not by the lengths of the rails.

## Nearest neighbors on either side

For a single rung exchange tails in both directions. The two prices add to x+y plus twice its positive length. This proves (1) for \(m=1\), and \(m=0\) is immediate. Assume \(m\ge2\). For each rung i find its nearest other rung j on **either** rail in terms of rail distance, breaking ties arbitrarily. Treat the choices made on X as one class and those made on Y as another. First use the X class.

For each such i the closed X interval to its chosen j has length r and no rung tips inside. Its closed Y interval has length \(s'\ge r\) and, measured **in number of rung tips**, size at most
\[
                             s'-r+2 .
\]
Indeed in the direction from i to j on Y, even the first other tip is at least r away. Let h be this number of tips, including both ends. Replacing the X interval by the two rungs and the Y interval, in the appropriate direction, gains at least \(s'-r+2\ge h\).

Greedily pick a remaining record with largest h and delete every record with either interval meeting its corresponding closed interval. On X a conflict uses one of at most three consecutive gaps, with at most two records per gap. On Y use the ranks among **all** m tips. Each deleted interval meeting this one has at most h ranks, so its starting tip lies in a set of at most \(h+2(h-1)=3h-2\) ranks. There is just one record per starting tip. Among the X records sharing the chosen gap, both directions are already counted on Y. Of the other two X gaps only the records starting **outside** the chosen gap need to be added, at most two. Thus \((3h-2)+2=3h\) suffices.

Every chosen replacement is simultaneous on X, since the closed intervals are disjoint on each rail and only disjoint rungs are used. Even a reversal on a Y interval is legitimate since only its two rung ends return to X. This bounds the X class by \(3(b-x)\). A separate terminal path bounds the Y class by \(3(b-y)\), proving (1). The use of ranks on Y avoids any logarithm from the number of physical gap scales.

## A cut and one retained rail

Use unit costs. Work in a connected two-terminal graph G with terminals s,t and two internally disjoint terminal paths. Take X,Y maximizing x+y and name them so \(x\le y\). Suppose there are m rungs in a maximum family as above. Write d,b for the terminal minimum and maximum of G and \(w=b-d\). By vertex Menger in \(G-\{s,t\}\) take a separator T of size m, allowed on the two rails. Every path from one rail interior to the other can be trimmed to a rung.

In \(G-\{s,t\}-T\) keep the components meeting the surviving X interior. Restore \(T-Y\) and s,t with all induced edges. Take the component containing X, which is intact, and denote it by U. No interior vertex of Y belongs to U. The maximum terminal price in U is exactly x, since a longer one can be used alongside Y. Its distance is at least d. In particular
\[
                    w(U)\le w-m/6 .                         \tag{2}
\]
If m is positive all incidence losses off the two terminals can be paid at at most m additional marked vertices and at most m external labels. Mark the restored separator sites and take as labels the separator sites on Y. In fact the sum of these two counts is at most m. Any lost neighbor at another internal site would have to be a removed separator site, by the component definition. If a surviving path is just the edge st, use it alone in this description. In that case m is zero.

## Scope

This estimates a cut **at a pair of rails**, not the cost of all further serial and parallel choices. With \(m=0\) the interiors are in different components after s,t are removed, or one branch is a direct edge. One can lose no terminal width at all on choosing a parallel branch. A long iteration can also expose the current terminals as bivalent when discarded parts incident with them are needed. Summing (2) without accounting for those losses would not prove a linear lower bound on w.
