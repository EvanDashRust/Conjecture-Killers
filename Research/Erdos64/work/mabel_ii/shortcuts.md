# All distances together on a single path

1 January 2027 UTC. We combine [two-rail sparsity without clipping](two_rails.md) with the direct construction of a consecutive interval from short subpaths. This treats the case of an actual hub **on** the rail, including many different such hubs. The guards used for one test are allowed to be completely different in another.

## 1. All inexpensive private passages

In a simple graph without dyadic cycles use a physical path P of L edges. At distinct vertices x offer menus of paths from x to another vertex \(y_x\) of P, with no other P visits, no P edges and disjoint open supports off P. Different menus may share contacts, including an end coinciding with another start. Let \(d_x=|x-y_x|\), \(p_x=\max A_x\). Assume uniformly
\[
          p_x\to\infty,\quad p_x\le C d_x,\quad
          |I\cap A_x|\ge |I|/2-o(p_x)\quad(I\subseteq[1,p_x])
\]
at fixed C, with a unit difference in each menu. Then the number of starts is **\(o(L)\)**.

This result includes a passage going to a far site already on the path at very small cost compared to that distance. The path need not be longest. It can have parts with no switches of any kind.

For a qualified opening of logical circumference \(\Omega(M)\), let P be a realization of a simple logical path of length \(O(M)\) in physical steps. The number of distinct P starts of **direct logical chord slots** with diverging maxima and the indicated moving estimates is \(o(M)\), **without any price restriction**. To see this, with \(\Omega(M)\) starts either a linear fraction satisfies \(p_x\le C d_x\) for fixed C, or a linear sublist has \(d_x=o(p_x)\) uniformly. In the latter case use [the clipping and high-star tests](chords.md#4-at-a-qualified-opening). The latter case does not need the moving estimates. Realization at true minima always has length \(O(M)\) under that qualification.

## 2. A local count and a consecutive interval

In any r consecutive sites the starts with \(r\le d_x<2r\) number \(o(r)\), uniformly over r and position. Indeed both tips lie in a range of length at most \(5r\). Divide into a bounded number of disjoint intervals of diameter below r, and apply [the two-rail theorem](two_rails.md) to each ordered pair. Here \(p_x\le 2Cr\). This is the only use of the order between the two tips in the local count.

We will also use the following interval fact. Take a system of private passages on a path B of length at most \(\zeta w\), \(\zeta=10^{-4}\), with \(\Omega(w)\) distinct starts, \(w\to\infty\). Suppose \(\max(d_i+p_i)=o(w)\), each menu has a unit change and \(|A_i|-1\ge c p_i\) at fixed \(c>0\), and \(\min A_i=o(p_i)\). Assume a private \(O(w)\)-price closure between the B ends disjoint from all these passages and the open rail, so that any B-end route in this system closes simply. Then the actual B-end menu contains a **consecutive interval of width \(\rho w\) inside \([0,w/32]\)** for a uniform \(\rho>0\).

Indeed, along one route the sum W of the used passage maxima is \(O(w)\), by closing it and applying [uneven interpolation](../astra63/uneven_sumsets.md#an-uneven-sumset-test) if \(W/w\to\infty\). If \(W\ge w/100\) on some route, its own independent sum has endpoint losses \(o(w)\), summed minima \(o(w)\), and rail cost at most \(\zeta w\). This gives the interval. Otherwise *all* routes cost below \(w/32\).

In this remaining case divide B into vertex-disjoint intervals of h integer sites, with a final shorter interval, where \(h=o(w)\) and \(h\gg\max(d_i+p_i)\) with ratio tending to infinity. Drop the \(o(w)\) starts whose tips are not in their own interval. On each interval with at least one retained start the local set of end-to-end prices has a unit change (use one passage), and cardinality minus one at least a fixed multiple of the number of retained starts by [dense ears on an arbitrary path](../astra63/dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path), with all weights one. One may use just one orientation of the designated tips at a loss of at most half. Repeated other tips are allowed. Different intervals combine independently with the fixed intervening steps. The sum of their maximum prices is therefore \(O(w)\). Disregard intervals with maximum above \(\sqrt{hw}\), fixing them at the straight price. They cost at most \(O(h w/\sqrt{hw})=o(w)\) starts. The remaining independent sets have summed excess cardinality \(\Omega(w)\), summed widths \(O(w)\), largest width \(o(w)\) and individual difference gcd one. Apply uneven interpolation **to these whole local sets**, proving the interval fact. This proof has no modular loss or frequency selection.

## 3. Ensuring an interval near a long shortcut

Assume there are \(\Omega(L)\) starts. By [the comparable-distance bound](chords.md#3-summing-all-distances-without-losing-a-logarithm), after passing to a sublist of linear size we can suppose \(p_i=o(d_i)\) uniformly. In particular all distances diverge.

Use the [one-sided covering argument](several_hubs.md#2-many-short-mates-near-a-regular-site) with the auxiliary radii \(r_i=\lceil\zeta d_i/20\rceil\) in place of its prices. We keep a list R of \(\Omega(L)\) regular starts, at each of which on either side every interval of length \(m\ge4r_i\) starting there and fitting the path contains at least \(\xi m\) original starts with \(r_j\le m\), for some fixed \(\xi>0\). This use of regularity does not involve any prior mates. In the cited proof the covering estimate uses only integer coordinates and the inequality between each failed start's radius and witness length.

Take any regular chord I of length w and work from its designated end towards the other, reversing the path if necessary. In its first \(\lfloor\zeta w/2\rfloor\) positions there are \(\Omega(w)\) starts with \(d_j\le 10w\). For every fixed \(a>0\) only \(o(w)\) of them have \(d_j\ge a w\), by the local count of §2 on boundedly many scales. Thus keep \(\Omega(w)\) with \(d_j=o(w)\) uniformly by a slow diagonal choice. At cost \(o(w)\) more discard starts within the largest retained distance plus one of the first endpoint of I. Both tips now lie strictly inside its first \(\lfloor\zeta w\rfloor\) steps. The chord of I and the unused rail tail provide the required closure of that initial portion. All the retained passages are private even relative to that chord. Section 2 supplies the consecutive interval there with a uniform \(\rho>0\), by applying the argument to any contrary sequence of chosen I.

## 4. Geometric summation

In any such regular I of length w a family of disjoint closed regular chord spans of length at most \(\epsilon w\) inside I has summed length **less than \(3w/4\)** for sufficiently small fixed \(\epsilon>0\). Otherwise discard those meeting the initial portion, and also any touching the final endpoint of I. This loses at most \((\zeta+3\epsilon)w\), so more than \(.70w\) is left. Close I by its own true chord. Keep the consecutive interval of §3, and perform the remaining substitutions one after another using any fixed price on each. At every stage we have one simple cycle with that full interval. Each substitution decreases the price by at most \(\epsilon w\) and by at least \(1-o(1)\) times its span. Initially the lower end exceeds \(.8w\), and finally the upper end is below \(.4w\), since the chord of I costs \(o(w)\). Taking \(\epsilon<\rho\), a power in \((.4w,.8w]\) is attained. No substitution visits an endpoint used elsewhere, except for the prescribed joint between the fixed-end initial portion and the surrounding path.

Now use the [greedy summation](chords.md#3-summing-all-distances-without-losing-a-logarithm) on R with contraction factor \(3/4\). At length w the cost of all starts crossing either boundary of a chosen span and having distances at most w is \(o(w)\) by the geometric sum of the local counts. The contained spans longer than \(\epsilon w\) cost \(o(w)\) as well. The maximal disjoint selection from the remaining contained spans gives the next parents, of summed length at most \(3w/4\). Across the recursion total parent length is at most \(4L\). This gives \(o(L)\) regular starts, the contradiction.

This is a single-rail result. It does not place a hanging component at a vertex of P or turn a collection of paths ending near P into private chords without a disjointness argument.
