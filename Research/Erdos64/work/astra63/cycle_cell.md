# Which contacts on one cycle admit fixed turn prices?

30 December 2026 UTC. Use one physical cycle of length n as a [turn cell](turn_models.md). Each selected contact is a different site. For every pair the price must be one of its two arc lengths. We ask for fixed incidence values (possibly signed) making the sum at that pair equal to a permitted price. By [the incidence converse](turn_converse.md) this is necessary for all-circuit exact scaling at a 3-connected quotient with one fixed price per turn. It is not necessary if only a smaller family of circuits is tested or the price can change between tests.

## Classification

At most four sites can be selected. For any three one may specify either arc at each pair, since the three equations determine signed half-integers uniquely.

Four sites are possible **exactly** when n is even and two of the sites are antipodal, with each open semicircle between those two containing one of the other sites. In every solution pick one such antipodal pair. One receives zero, the opposite site receives \(n/2\), and each other site receives its distance to the zero site. Conversely these values work on every such choice. Thus all four-site solutions are integral and nonnegative even though neither restriction was imposed.

Indeed the distance from the zero site to either intermediate site is its own charge. Between the other two intermediate sites take the arc through the zero site. From either of them to the high site take the long arc through zero. These are alternative actual routes in the one cell, not simultaneous claims on intersecting arcs.

## Necessity by two positions

Give a selected site coordinate i in \(\mathbb Z/n\) and incidence value \(t_i\). Work modulo n with half-integer positions. Draw the formal arrow
\[
                             i-t_i\longrightarrow i+t_i .
\]
For every two arrows one head is the other's tail. This follows because the pair sum \(t_i+t_j\) must equal either directed distance, with no zero distance allowed.

Among the nonloop arrows, each head can meet at most one other tail. Two distinct nonloop arrows with the same tail cannot follow one another. For the same reason each tail meets at most one other head. Thus there are at most three nonloops. If there are three they form an oriented triangle. No loop can meet all three in the required way.

All loops must occur at one common position. Each such site satisfies \(2t_i=0\bmod n\), so relative to that common position it is either coincident or antipodal. Thus at most two loops occur. If two occur, n is even and their pair price is \(n/2\). Since both must have sums strictly between zero and n with any third incidence, their values differ by less than n. They are multiples of \(n/2\) with sum \(n/2\), hence exactly zero and \(n/2\). The two remaining nonloops have values strictly between zero and \(n/2\), thus their own shorter distances to the zero site. They cannot both be on the same semicircle since both arrows would have the common tail or both the common head. This proves necessity.

## Consequences for a fixed multiplier

At multiplier D with nonnegative values everywhere and positive seam lengths a four-contact cycle must have \(n\le2(D-1)\). In particular, for fourfold growth the only such dyadic-free cycle is a hexagon, since a square is already excluded. The two intermediate values on a hexagon are in \(\{1,2\}\), and its seam at the opposite vertex with charge three has length one with opposite charge zero. For signed values, the parity agreement in the converse still forces integral charges throughout a connected quotient containing such a cell.

There is also a bound when negative charges are allowed. Suppose all contacts at every cell are distinct, every cell has at least three incidences and the equations have been imposed on **every pair** and seam. Let \(M\) be the number of incidences, and let \(f(a)\) be the number whose charge is at least a. If \(a>D-1\), each such incidence faces a negative one at the opposite end of its seam, of charge at most \(D-1-a\). No two of those opposite incidences belong to one cell, by positivity of the physical turn. At each of their cells the other incidences have charge at least \(a-D+2\). Hence
\[
                             f(a-D+2)\ge2 f(a).                 \tag{1}
\]
At D=2 this rules out every charge above one. A negative incidence would then need every neighbor in its cell to exceed one, also impossible. A cycle cell with three distinct contacts must therefore have length at most six or have all three contacts clustered on a path of length two. Indeed its pairwise shorter distances must all be at most two. If the three cyclic gaps are not all at most two, the complement of the longest is at most two.

At \(D>2\), writing \(T\) for the maximum charge, iteration gives
\[
                    T\le D-1+(D-2)\lfloor\log_2 M\rfloor .
\]
Otherwise one could start at \(a=T\) and apply (1) more than \(\lfloor\log_2 M\rfloor\) times. At \(D=4\) a four-contact cycle of length n therefore needs \(M\ge2^{(n/2-3)/2}\) even with signed incidence values. A large local value forces a large population of other high incidences. These necessary tests apply to exact fixed-turn models only.

[Finite controls](check_cycle_cell.py) and [receipt](check_cycle_cell.txt) compare the full four-contact price lists to direct enumeration on small cycles.
