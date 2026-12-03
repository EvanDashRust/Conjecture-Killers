# Integer differences for cycles through the two mate edges

Fix one socket at each physical mate end in the simple orientation of `ActiveMateCuts.md`. Let K be the cubic graph obtained by subdividing these two socket edges and adding the edge e between the new sites. Write f for the other marked edge. Let G be the gcd of all differences of lengths of simple cycles of K containing both e and f. Each such cycle realizes twice its length in the physical pole with these same selected sockets. The spare edge is allowed throughout.

K is simple and 3-connected even when the selected sockets share an original endpoint. The marks are disjoint. If K−{e,f} admitted a bipartition, restricting it to original sites would give L−f a coloring with at most two monochromatic edges, excluded in this minimum two-mate setting. Apply Theorem 1.1 with every edge signed negative. The parallel-edge and incident-mark exceptions are impossible, and the graph after both deletions is unbalanced. Thus each fixed socket choice has marked cycles of both parities, so G is positive and odd. [DeVos and Nurse](https://arxiv.org/abs/2306.05574)

## Cyclic three-edge cuts

No proper cyclic three-edge cut of K contains e. Its two remaining edges would separate original vertices in a subdivision of the 3-edge-connected graph L, or the shore would contain only a new singleton. Since the two marks are nonincident, no three-edge star contains both. Consequently every third edge of K is on a simple cycle with e and f. [Liu, Yu and Zhang, Lemma 2.2](https://doi.org/10.1016/j.jctb.2017.08.008)

If any proper cyclic three-edge cut has a shore U containing neither mark internally, then G=1. Indeed, the cut has three distinct ends in U. Capping U with a cubic hub gives a simple cubic 3-edge-connected graph, hence a 3-connected graph, so U is 2-connected. Choose any internal edge of U and a marked cycle through it. The cycle uses two cut edges and one internal path between the corresponding boundary sites. All internal sites besides the three boundary sites have degree three in U. With the two path ends fixed, the third boundary site is the single allowed exception in the rooted admissible-path theorem, giving two replacement paths of lengths differing by one or two (directly for a triangular shore). These produce two marked cycles with the identical exterior and seam edges. Thus G divides one or two, and G is odd. This covers cuts with f on the seam as well. [Chiba, Ota and Yamashita, Theorem 3](https://arxiv.org/pdf/2008.09783#page=3)

## Two integer identities

Orient both rails of a marked cycle C from e to f. Suppose three vertex-disjoint exterior links from one rail to the other have their feet in order 1,2,3 on the first and 3,2,1 on the second, and write l_i for their lengths. Using just links i,j and deleting the two intervening rail intervals gives one simple marked cycle. Its length increment is

    d_ij = l_i + l_j − (the sum of the two intervening rail lengths).

Hence d_12+d_23−d_13=2l_2. The same identity holds for the three arms of a tripod attached to three sites on a single rail in linear order: in that case reroute the single rail interval along the two selected arms. In either case G divides l_2, since G is odd. In particular a unit middle link or a unit middle tripod arm proves G=1.

## A cycle disjoint from the marked cycle

Let Z be a vertex-disjoint induced cycle of length h such that K−V(Z) is connected. For either rail P of C, call a rim site available when it has a path to P internally avoiding C and Z. For two sites require disjoint paths to distinct rail sites. Linkability defines a matroid on the rim sites: use vertex-disjoint paths to P with the other rail and rim edges deleted and forbid traversing any rim vertex except a source. Every rim site is available to some rail. Indeed its third edge leads outside the induced rim, and connectivity of K−V(Z) provides a continuation to the first contact with C.

If both rails have linkage rank at least two and h≥9, then G=1. Suppose an odd prime p divides G. For linked sites x,y, reroute the intervening interval of P by the two links and either arc of Z. The resulting marked lengths differ by h−2d, where d is the clockwise distance from x to y. Hence 2d≡h modulo p. Write S for the available sites of this rail.

* If p divides h, any linked pair have the same residue in a cyclic numbering modulo p. Parallel sites have the same residue too, by comparison with any site in a different parallel class. Thus |S|≤h/p.
* Otherwise there are precisely two parallel classes on S. Three pairwise nonparallel members in cyclic order would give 2d(x,z)=2d(x,y)+2d(y,z) and thus h≡2h. Four successively alternating members x,y,x′,y′ of the two classes are also impossible. Comparing clockwise distances from x and x′ to y gives d(x,x′)≡h, whereas comparison to y′ gives d(x,x′)≡0. The classes therefore form two runs in the circular order on S. Each within-run gap is a multiple of p, by comparing distances to any member of the opposite run. The two between-run gaps are positive. This gives |S|≤2+floor((h−2)/p).

The two supports cover h sites and each has size at most 2+(h−2)/3, forcing h≤8. At h=6 each support has at most two sites, by the first bound when p=3 and the second when p≥5. At h=7 the only feasible prime by the bound would be 3, in which case both between-run gaps are 2 modulo 3 and each rail has at most three sites. At h=3 any linked pair gives difference one. In the active projection h=4,8 are impossible on such an unmarked rim, because each of its edges uniformly doubles into the dyadic-free physical pole. Thus if G has an odd prime divisor, every such rim of length other than five has a rail of linkage rank at most one.

Without assuming any ranks, the same proof settles every rim with a full linkage from all of its sites to distinct sites on C, including a rim with direct spokes everywhere. Each rail then has pairwise linkable support. A rail holding at least three sites forces p|h, and supports with at least two sites then lie in one residue class each. A singleton has that same cardinality bound. Their union cannot cover h sites. With h=3 or 4, direct inspection of clockwise separations gives the same conclusion (for h=4 and a 2+2 split into antipodal pairs the physical uniform lift already forbids the square).

These are conditions for G=1. They do not assert the existence of either a mark-free three-cut shore or the required disjoint rim in every K. Even G=1 would not by itself force one marked cycle of power-of-two length.
