# Every fixed distance sphere has bounded simple paths

31 December 2026 UTC. This uses stationarity and a three-position calculation. Every passage used on the final cycle can be chosen in a separate part of the path. There is no simultaneous use of two conflicting prefixes.

## 1. Claim and exact scope

For any fixed nonnegative r and finite k, there is a constant \(L(r,k)\) as follows. In any finite simple graph with no cycle of dyadic length, take a set Y of at most k sites. In the graph induced by all sites of distance **exactly r** from Y every simple path has at most \(L(r,k)\) vertices. Degrees, the order of the graph and the number of vertices of the sphere are unrestricted. The estimates in this proof are qualitative.

It suffices that a path has a system of r-step arms to Y outside its own sites, following a rooted forest at successively lower levels, with every path site at the same level. Thus if two arms meet they meet at equal heights above the path and agree thereafter. For a sphere, choose one shortest-path parent for every vertex at every positive distance. The arms are proper since distances strictly decrease.

This does not hold for the entire ball in place of a sphere. On an arbitrarily long path put a private three-edge arm to one common root at every third position, including both ends. Every path position lies within distance four of the root. Every cycle uses two full arms and has length divisible by three. The example tests only the no-degree version, since it has bivalent sites.

We may take \(r\ge1\) and \(k\ge1\). The proof will pass to a bi-infinite path with the equality patterns of its finite arms. We first isolate the numerical fact used after the geometric selection.

## 2. A three-position calculation

Let \(\mathbb Z\) be partitioned into countably many nonempty colors, at least two. Suppose each color has a positive ordinary density along the positive half-line, with densities summing to one. Give each color a fixed positive integer height \(h_a\). Between distinct colors a,b allow every price
\[
                  h_a+|i-j|+h_b,\qquad
                   i\text{ of color a},\quad j\text{ of color b}.
\]
Assume the prices from successive color pairs can be used independently, including the two copies of a pair on a circuit of two colors.

A circuit on distinct colors then offers **every sufficiently large even total**. More precisely, one fixed finite set of colors suffices, with the order and the prices allowed to change. Choose a finite set of at least two colors of total density greater than two-thirds. Let D be a large even target and put
\[
                              d=D/2-\sum_a h_a,
\]
summing over this selected set. Among the d disjoint triples \(i,i+d,i+2d\) with \(1\le i\le d\), some triple has all three sites colored from the selected set. Otherwise there would be at least d omitted sites in the first \(3d\) positions. Also each of its two open intervals of length d contains every selected color. Indeed if one color has density \(\alpha>0\), its counting function through n is \(\alpha n+o(n)\). The error is uniformly \(o(d)\) over all \(1\le n\le3d\), and the list of colors is fixed.

* If two adjacent sites **of the triple** have different colors, use them as the two ends of an interval of length d. Choose one representative of each other selected color strictly inside. Visit all these positions in increasing order and return directly to the initial color. The total horizontal distance is \(2d\).
* Otherwise all three sites have one common color. Use the outer two positions as the two visits at that color. Choose a position of each other selected color in between, and take them in increasing order. This is already a closed circuit of the color names, and the total horizontal distance is again \(2d\).

Each color contributes its height twice. Thus the total is exactly D. In particular the result does not require that the two prices incident at one color come from the same position.

## 3. Stopping each arm at the first positive-frequency class

Suppose paths of unbounded length existed. For height \(j=0,\ldots,r\) record the equivalence relation on positions of the path of having the same ancestor after j steps. The relation at zero is equality of positions and the relations are nested. At height r there are at most k classes.

Root each finite path at a uniformly chosen position. Along a subsequence the distributions of all finite windows of these relations converge by diagonal selection, defining a random family of relations on \(\mathbb Z\). This uses only consistency on nested finite windows. End effects have vanishing probability, so the law is invariant under integer translations. Each finite window in the resulting family almost surely has a pattern realized by finite examples: exclude all the countably many zero-probability cylinders. Consequently any simple cycle using finitely many positions and vertices on their arms is forbidden at a dyadic length. Recover the actual arm graph on those positions by identifying equal ancestors at each layer, with the path edges also retained. There are no identifications across layers. Other edges that might be present in a finite realization do not affect simplicity of the selected cycle.

We give the frequency details since it would not suffice merely to call two exceptionally long arms independent. Almost surely **every** equivalence class has an ordinary density on the positive half-line. To see this, conditionally on the relations, give the classes at each level independent fair signs. The signed process is stationary, so Birkhoff's theorem gives convergence of the signed averages at every level. For almost every family of relations this convergence holds for almost every sign assignment. Reversing just the sign at a single class preserves the conditional sign law, so both averages converge, simultaneously for all the countably many flips. Their difference is twice a sign times the empirical frequency of the specified class, proving the assertion.

Give classes independent continuous tie-breakers in the same way. At each level name the positive-density classes in decreasing order of density, breaking ties by those values. Every positive class has finite rank since any finite set of disjoint classes has summed density at most one. These names, including the level, are translation equivariant. Stop the arm at i at the first height \(h_i\ge1\) at which the class of i has positive density. Such a height exists almost surely for every i: at the last level there are finitely many classes. Their zero-density union has density zero, and by stationarity and bounded convergence the probability that any given site lies in that union is zero. Use the name of the stopping class as the color of i.

This is a stationary sequence on a countable alphabet. It satisfies the density assumptions of §2 almost surely. In addition, every color pattern at finitely many specified offsets that occurs at all occurs with positive density of translations. Indeed, for any color pattern at finitely many offsets, Birkhoff applied to the shift gives a frequency equal to the conditional expectation of the pattern indicator on the corresponding invariant sigma field. That expectation is positive almost surely wherever the event occurs, by integration on its zero set. Intersect over the countable list of patterns and starting positions. The color frequencies sum to one by countable additivity of the conditional expectation at the origin. In particular an actually used color has positive frequency. A stopped color c specifies a single actual node of the arm forest and has a fixed height \(h_c\). All open vertices of a stopped arm lie in classes of density zero.

There cannot be just one color. If there were, let h be its height, take a fixed dyadic \(D>2h\), and put \(t=D-2h>0\). For every i, the arms from i and \(i+t\) agree at level h. They must already agree at level \(h-1\), since otherwise their two disjoint prefixes and the path interval give a simple cycle of length D. At \(h=1\) this is impossible at level zero. Otherwise each of the earlier classes contains an entire arithmetic progression of difference t and has positive density, contradicting the stopping rule.

## 4. A single physical cycle

Fix a typical such family and the distinct colors selected in §2. Two arms stopped at different colors cannot have a common site. A meeting at a common height entails agreement thereafter, so the same first positive class would be reached. No stopped arm uses any other positive terminal internally.

For any particular pair of positions giving a price \(h_a+d+h_b\), with a and b distinct and d the distance on the line, the specified two-color pattern occurs with positive density. Its passage can therefore be chosen away from any finite family of prior passages, except for the intended common terminals. First require the occurrence to be wholly beyond the previously used line intervals. At its two ends avoid the zero-density classes of the previously used internal arm vertices, at their own respective levels. The excluded starts have density zero, a finite union of translates. This leaves an available occurrence. Its two open arms have the required disjointness, and they meet the original line only at their own bases.

Apply this selection successively to the circuit in §2, using the actual physical paths to the named terminals. We obtain one simple cycle. The two incidences at a color meet at its common physical vertex and nowhere else, even when the numerical calculation uses different positions for them. For two colors the two passages have disjoint interiors by exactly the same construction. By §2 all sufficiently large even lengths can be realized, in particular a power of two. Each asserted cycle is finite and so exists in an actual finite example by §3, a contradiction. This proves the claim.

The proof does not compute \(L(r,k)\). For a fixed r,k it also shows the existence of a finite list of initial dyadic prohibitions sufficient for a bound: if not, take the unbounded examples with the forbidden range also tending to infinity and use the same finite-window argument. One could in principle enumerate nested equality patterns at each order because the number of levels is fixed. [The small outer-layer check](check_outer_diagrams.py) is an independent illustration at one small height, not a verification of the general limiting argument.
