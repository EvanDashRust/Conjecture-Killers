# A forced response through the identified port of a thin junction

30 December 2026 UTC. This concerns **actual** pieces with one common vertex and another connecting edge. It is independent of how many high sites each piece has.

## 1. One external incidence

Let W be nonempty, bipartite and dyadic-free, of minimum degree at least two with four bivalents. Its order is at most the one-defect minimum N. Choose any two distinct bivalent ports f and t. Use the side containing f as branches, the other as middles. At t prescribe one extra selected external incidence. There is a selection of internal edges such that, counting this external incidence,

* each middle has selected degree zero or two,
* each branch different from f has selected degree zero or at least three.

The degree at f is unrestricted. If t is a branch both old incidences at t are used. If t is a middle exactly one old incidence at t is used.

Indeed by [weighted capacity](capacity_stars.md#application-to-four-units-of-deficit) both orientations are tight. In this orientation trim every middle of degree above three to an arbitrary triple. Every branch retains at least two neighbors by tightness, so if t is a branch it still has both its original incidences. For example, removing a lower branch would lose at most one unit of weight and violate capacity. Both parts have size at least two since every vertex has at least two neighbors.

On the trimmed incidence bits let T be the space of masks even on every middle. With a branches the dimension is \(2a-2\). Write
\[
                     P(x)=\prod_{i\ne f}\Big(1+\sum_j x_{ij}
                                    +\sum_{j<k} x_{ij}x_{ik}\Big)
\]
in the binary field, with j,k at the corresponding branch i. This product is zero if a nonfree branch uses one or two edges. The [one-free projection](capacity_stars.md#physical-license-for-a-free-branch) implies that only the empty selection in T can contribute one. Thus for every shift x,
\[
                                  \sum_{u\in T}P(x+u)=1 .
\]
In fact after parameterizing T, the only surviving monomials must use all \(2a-2\) parameters. None can involve x, since P has degree at most \(2a-2\). This is the [shift argument](forced_two_defects.md#shift-the-incidence-polynomial).

If t is a middle, shift by any incidence at t and retain a contributing \(x+u\). Its odd count at t must be one because t is bivalent. All other middle counts are zero or two. If t is a branch, shift by **both** its incidences and retain a contributing u. The shifted word vanishes at this bivalent branch, so both incidences are selected in u. Everything else is tested without a shift. This proves the two claims even if f and t are adjacent or share a neighbor.

## 2. Two actual bodies

Take two such pieces \(W_1,W_2\), with just \(f_1=f_2\) identified, and add one unit seam \(t_1t_2\). Assume their union is a physical subgraph of order at most N. Let \(\epsilon_i=0\) if \(f_i,t_i\) belong to the same part of \(W_i\), and one otherwise.

**If \(\epsilon_1\ne\epsilon_2\), the union forces a dyadic cycle.** Use the common vertex as a branch on both sides. Then the seam joins a branch and a middle. Apply §1 on each piece, using the same seam as the external selected incidence. All middles now have zero or two selected contacts in the genuine bipartition. Every used branch except possibly the shared one is full. There is a nonempty selection since the branch end of the seam is full. Each used middle gives one edge of the physical projection. Parallel edges would force a square. Otherwise any dyadic would double, and after pruning a possible leaf the smaller graph would contradict N. Counting bare deficits alone would still leave four losses in this union.

The same argument works if both \(\epsilon_i=0\) and the second connection is a private two-edge path, using its internal site as a middle.

## 3. Application to consecutive layers

In [the thin parity case](half_linear_prices.md#6-the-only-possible-parity-change), let e be the upper mark and g the lower slot of an atom, both with two bivalent endpoints in its bare part W. The color parity between the e endpoints equals that between the g endpoints, since the four bivalents have an even number on each side. Call this bit the type of the layer. Two consecutive such layers in the actual decomposition meet by one identification and one unit lead, with no other common interior. Section 2 forces their types to be equal. Thus any contiguous run of these exceptional layers has constant type.

The argument does not rule out a constant-type run. At equal type the actual unit seam cannot be treated as a selected incidence between the two required classes when the shared site is a branch.
