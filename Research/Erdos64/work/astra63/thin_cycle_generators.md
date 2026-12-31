# Short logical cycle generators at the width scale

31 December 2026 UTC. Consequence of [the thin-rail theorem with sparse damage](fan_thinness.md#8-sparse-damage-and-auxiliary-terminals). It applies even to a remaining block which no longer has any terminal path through it after the deletions. All distances in the generator argument count logical edges.

## 1. Statement

In a rigid opening of an ordinary derivation strictly below the one-defect minimum N, let \(G=R-e\) where e is its marker. Let M be the maximum marker-free logical circumference in the derivation and w the longest consecutive width of the starting physical terminal menu. Increase M to at least three. Take **any** subgraph H of G, and let z count the vertices of H missing any incidence of R. In particular, deleting k arbitrary logical edges from G costs at most \(2+2k\) marks, independently of the order.

For each \(\eta>0\), some finite \(C_\eta\) works simultaneously for the following assertions, with
\[
                         U=C_\eta(1+w+z+M^{1/2+\eta}).
\]

* Every simple cycle C in H of length m satisfying
\[
                d_C(a,b)\le K d_H(a,b) \quad(a,b\in C)
\]
has \(m\le K^2 U\), uniformly for real \(K\ge1\). In particular all isometric cycles have length at most U.
* Every simple cycle in H splits recursively in H into cycles of length at most U, by shortcuts giving two strictly shorter children. Thus cycles of length at most U generate the binary cycle space and, with orientations, the integer cycle lattice. If oriented edges have labels in any group with reversal giving inversion, trivial ordered product on these generators implies trivial product on every cycle.
* For any \(T\ge64U\), if the length limit is relaxed to \(2T\), the sum of resulting lengths can be taken at most
\[
                      \frac{m}{1-4\sqrt{U/T}} .                 \tag{1}
\]
This controls **all** additional edge occurrences, including repetitions of the same edge across different descendants. No distinctness of the final cycles is asserted.

## 2. A block has its own physical terminal test

Let B be the block of H containing C. Distances between its sites measured in H agree with those in B. Indeed an external path returning at a different site would enlarge the block. At most \(2z\) sites of B lose an incidence of R. Apart from the z possible marked sites, any such site has an attached component outside B in H, connected to B only there. That component contains an original marked site or its whole stars would violate 3-connectivity of R. Different attachment sites give different components.

Choose two disjoint approaches in **the original G**, from the two ends of e to two different vertices s,t of B. Simple 3-connectivity of R implies 2-connectivity after the single edge deletion. Thus Menger gives the approaches, trimmed at their first visits to B and permitting trivial approaches. Consequently the entire real s,t menu in B lifts up to one common translation to the ordinary menu of the opening and thence to the starting menu. Use w as its width bound. No price in a deleted edge is needed for any generator. Exterior approaches can of course use original slots absent from H.

Let \(L_B\) be a bound on all simple logical path lengths in B and \(P_B\) one on slot maxima. We may use \(L_B=O(M+w+1)\) by [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw) and \(P_B\) polynomial in M by [circuit pricing](nearly_linear_prices.md). Thus by [thinness §8](fan_thinness.md#8-sparse-damage-and-auxiliary-terminals), any subpath X of an s,t route in B, geodesic in B with a bounded union F of paths removed which covers the rest of that route and misses X, satisfies
\[
     \max_{h\in X}d_B(h,F\cup\partial X)
                  =O_\eta(1+w+z+M^{1/2+\eta})                   \tag{2}
\]
for any fixed bound on the number of covering paths. Indeed failure on a sequence at distance d gives \(z=o(d)\), \(w=o(d)\) and \(L_B\le d^{2-\epsilon}\) for some fixed positive \(\epsilon\).

## 3. A bounded-stretch cycle exposes a distant rail site

It suffices to work for \(m/K^2\) larger than a fixed absolute constant. In B choose disjoint approaches from s,t to different sites a,b of C, minimizing their summed logical length, with no other C visits. Let c be a middle site of the longer a,b arc I. It has cyclic distance at least \(m/4-1\) to either end.

The B distance from c to the union of the two approaches is at least \(m/(32K)\). Otherwise on a shortest path from c to that union take the last C site y and the first approach hit h. Then y is different from a,b by the stretch inequality. Replacing the suffix of the hit approach by the h,y part would give another allowable pair. Thus the old suffix has length at most \(d_B(c,h)\). Following the new path from c to h and the old suffix yields B distance to one of a,b below \(m/(16K)\), impossible.

Take sites x,y at \(r=\lfloor m/(1000K)\rfloor\) steps on either side of c along I, with x nearer a. Use as F the two approaches with the portions of I from a up to but excluding x and from b up to but excluding y. This is the union of two paths. In \(B-F\) take a shortest x,y path X. It has length at most \(2r\), and extends to an actual s,t route by the portions just designated. Every X site lies within \(2r\) of c in B, via its nearer end.

Thus every X site has distance greater than \(2r\) from the approaches. It also has distance greater than \(2r\) from C sites outside the cyclic ball of radius \(m/8\) around c, by stretch. The remaining sites of \(F\cup\partial X\) lie in the two groups with cyclic coordinates between r and \(m/8\) from c on the two respective sides. These groups contain x,y respectively and have B separation at least \(2r/K\). On X between x and y some site has distance at least \(r/K-1\) from both groups, by the unit bound on the change of distance to the first group.

This gives \(m/(1000K^2)-2\) as a lower bound for the left side of (2). The first assertion follows with one coefficient independent of K.

## 4. Recursion and total added length

For the length limit U alone take \(K=1\). Any longer cycle admits a shorter path between two of its sites than their shorter rim distance. Split this path at visits to the cycle. At least one piece is shorter than its own cyclic displacement by the triangle inequality. It is a proper splitting ear, including the possibility of a chord. Both new cycles are simple and strictly shorter. The generation statements follow by cancellation of the two opposite traversals of the splitting path, exactly as for [short generators](short_generators.md). For the group statement base both loops at the same split point and order them to cancel those traversals.

For (1) split whenever the current length m exceeds \(2T\), taking \(K=\sqrt{m/(2U)}\) at that node. Again use the triangle inequality. For rim arcs \(x\le y\) and splitting path of length r,
\[
                      r<x\sqrt{2U/m},\qquad x+y=m .
\]
Consider the potential
\[
       F(q)=\min(q/\sqrt T,\sqrt q),\qquad
       V(q)=q-4\sqrt U\,F(q).
\]
Here \(y\ge m/2>T\), and \(F(x)\ge\sqrt2\,x/\sqrt m\) since \(x\le m/2\). Thus
\[
 F(x+r)+F(y+r)-F(m)\ge
 \sqrt2\,x/\sqrt m-x/(\sqrt m+\sqrt y)
 \ \ge\ (2\sqrt2-2)x/\sqrt m .
\]
Four times the last coefficient exceeds \(2\sqrt2\). Therefore \(V(x+r)+V(y+r)\le V(m)\). At the leaves use \(V(q)\ge q(1-4\sqrt{U/T})\) and at the root \(V(m)\le m\), proving (1).

This argument supplies an upper bound on logical generators and controls their aggregate overhead. It does not assert reconfiguration of simple terminal paths by these cycles, or turn a logical length into a physical one.

The [numerical control](check_thin_cycle_generators.py) and [receipt](check_thin_cycle_generators.txt) check 64 synthetic cycle and approach layouts with real subdivisions, plus 100,000 numerical substitution checks for the split potential. These are separate from the written comparison proofs.

## 5. Edge pressure across every intermediate band

Here is a consequence for the [three-arm setup](three_rail_diameter.md), with no minimality of the fan needed. Use two or three arms from a cycle C through e to v. Let f be an integer-valued 1-Lipschitz function on G, for example distance to C. Consider a strip of heights
\[
                            j-r\le f\le j+r+1
\]
strictly above every site of C and strictly below v. Use **all** the visits of the arms in this strip. Suppose along a sequence
\[
             r\longrightarrow\infty,\qquad w=o(r),\qquad
                       M\le r^{2-\epsilon}
\]
for a fixed \(\epsilon>0\). For each partition of the arms into two nonempty classes the strip contains \(\Omega(r)\) edge-disjoint paths from one class to the other, internally avoiding all arms. No edge of a fan arm is used. Tips and intermediate vertices may repeat between paths.

Indeed otherwise, contracting each class of visits and applying edge Menger with parallel edges retained, delete \(o(r)\) non-arm edges in the strip to separate the two classes along a subsequence. Let W be the union of the resulting strip components meeting the first class. Mark edges of the residual graph between heights j and \(j+1\) in W. Every cycle shorter than r has an even number of marks. If it has a mark it lies wholly in W by the unit height bound, and crosses the level an even number of times.

By §1 with \(z\le 2+o(r)\) and \(\eta\) sufficiently small, cycles shorter than r generate the residual cycle space. But two arms from opposite classes and the arc on C avoiding e give an actual remaining logical cycle with an odd mark count. The first arm crosses the level an odd number of times, the second contributes none and C is below the level. This contradiction proves the assertion. It does not bound the number of disjoint interiors at high-degree sites.
