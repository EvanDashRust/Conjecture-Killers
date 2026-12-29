# Polynomial expansion with a fixed dyadic step

29 December 2026 UTC. Written argument generalizing [the polynomial crossing estimate](ShortRimQuotients.md#3-a-parity-refinement-of-the-polynomial-crossing-estimate). The new issue is that a turn in a tree need not be a sum of two contact colors modulo four or a larger power. Residues are imposed on actual complete circuits after the trees have been fixed.

## Theorem

Let H be a simple projection on disjoint logical trees of radius at most rho. Every tree edge gives a bare unit or a full true interval [l,2l+1]. Each projected edge is realized privately between two fixed contacts, with its interior disjoint from all trees and other supports. The following prices suffice for a fixed positive integer B.

* A crossing may supply a full integer interval of positive prices of width at least one and signed cost at most B.
* Alternatively, it may offer a nonconstant menu of positive integers at most B, with gcd of differences a power of two.

Assume that every simple projected cycle lifts with independent crossing and tree choices, including a trivial tree turn at coincident contacts, and all lifts miss the powers of two at least four. Then

    |E(H)| <= P_B(rho+1) |V(H)|

for a polynomial P_B depending only on B. The proof does not assert a useful numerical size for this polynomial.

## 1. Prices in a balanced clique

There are finitely many types. Keep a largest type, distinguishing every bounded menu. Let d be its difference gcd, with d=1 in the interval case. For a bounded menu, some fixed r>=1 copies have two realizable totals differing by d. Indeed write d as a signed integer combination of differences by Bezout, expand coefficients into repetitions and reverse signs by interchanging the two choices. For the interval case take r=1.

By [Luan, Tang, Wang and Yang](https://arxiv.org/abs/2204.12012), a sufficiently large constant depending on B times q^4 edges per vertex suffices for a balanced subdivision of a clique with q+2r binom(q,2) sites. Retain q sites and use 2r different private auxiliary sites per pair to form a balanced q-clique with p>=2r projected edges on every branch. We call the path between its two end contacts a link, including its internal tree turns and excluding the end turns. At the q end trees the different incident contacts are retained.

In each bounded-menu link group the p crossings into floor(p/r) disjoint blocks of r, fixing any leftovers. Each block offers two totals differing by d. For every tree slot use all prices of its chosen low residue modulo d, losing less than d from the upper price. For interval-type crossings keep the entire supplied interval. Thus links and tree turns have progressions of common step d, with the following bounds for M=8d(rho+B+1).

    Link low >= p,  width >= p/(2r),  signed cost <= Mp.
    Tree turn signed cost <= 2d rho.

A bounded menu group never costs more than rB in signed cost, and a rounded tree slot costs at most d. Width is upper minus lower. These choices may be coupled within a block, but different links have private projected interiors and the same end contacts in all choices. This is enough for every circuit below. Different walks are compared only as alternative price tests.

## 2. Costly links

Fix a constant Q depending only on d, large enough that on a clique of order Q any d-coloring of pairs and d^3-coloring of triples has a subset of size 4+6(2d-1) homogeneous for both colorings, by the finite Ramsey theorem. Put J=Q+binom(Q,2)+1 and T=16dMp. A pair is costly if its direct link has low at least T, or the route through one intermediate clique site has low at least T for at least J different intermediates. Include the intermediate turn and omit turns at the two ends.

There cannot be a costly clique of order Q. Otherwise realize each pair by a direct costly link or through one fresh intermediate outside these Q sites, different for every such pair. Each new link has signed cost at most 2Mp+2d rho<=3Mp. Order the Q sites. Color a pair by its new link low modulo d, and an ordered triple of increasing sites by the three turn lows modulo d using its three new links. On a homogeneous subset denote the common pair residue by a and the residues at the smallest and largest sites of a triple by b and c.

Take the first four sites as principals. Between each pair build an independent path of 2d new links alternating between high and low sites, starting and ending low. Use d different high intermediates and d-1 different low intermediates per branch, all different over the six branches. The high sites are above all low sites in the ordering. The principals are below every intermediate. Along the interior of a branch the turn sum has residue dc+(d-1)b. At each principal the turn costs b modulo d. Hence every triangle and quadrilateral on the principals, using the chosen paths, has low divisible by d since

    2da + dc + (d-1)b + b == 0 modulo d.

At each principal tree use the median of the three contacts. Its three arms are pairwise disjoint except there. This produces six real branches with additive lows at principal turns and no conflict. Each branch has signed cost at most

    2d(3Mp)+(2d-1)(2d rho)+4d rho <= 8dMp

and low at least T. On all seven circuits the attained step-d progression starts at a multiple of d well above d. The next power of two would be attained if it were at most the upper endpoint. The [seven-interval proof](disjoint_rails_loss.md#seven-intervals) thus applies without change with branch bound 8dMp, a contradiction.

## 3. Short links with endpoint costs fixed

Use constants

    s = 128dM,    t = 1600 d^2 r (s+1) M.

Thus s=8T/p, t=100dr(s+1)T/p and t>=6d. Let H0 depend only on d, large enough that a coloring of H0 vertices in d colors and their pairs in d^2 colors has a subset of 2d vertices homogeneous for both. Put

    b0 = H0 (t(s+2)+2),   a0 = 100J b0^2,
    q = binom(Q+a0-2,Q-1).

These are polynomial in rho+1 for fixed B. The two-color Ramsey bound and the absence of a costly Q-clique give a0 sites with no costly pair. Sample 2b0 of them uniformly. The expected number of pair-intermediate triples with route low at least T is at most

    J binom(a0,2)(2b0/a0)^3 < b0.

Discard one member of each bad triple. On b0 remaining sites every link low and every turn low is below T. The next step uses these particular prices and their genuine progression widths.

Make H0 disjoint paths, each with a skeleton of sites

    x, a1, b1, a2, b2, ..., at, bt, y.

Every slot aj,bj may either use its direct link or go through s private additional sites, different for every slot on all paths. In measuring the change include the two turns at aj,bj. The links outside the slot do not change, so these cost changes are independent even at consecutive slots. Each change is at least (s+1)p-3T>=5T, and at most (2s+3)T. Inside a path use only the original skeleton for the moment. Its low includes the links and every interior turn, but excludes the end turns. It is less than (4t+1)T.

Color each path by its skeleton low modulo d. For each pair of paths take the residues of the cost of joining their two x ends and of joining their two y ends. Include both end turns in each joining cost, which is less than 3T. The neighbors of x and y on a path are fixed, independent of slot options. Thus the residues are fixed. Choose 2d paths homogeneous for both colorings. Traverse them in any cyclic order with alternating orientations, joining y to y and x to x in alternation. There are d joins of each type, and 2d equal path residues. The starting lower price L is divisible by d, and

    L < 2d (4t+4)T.

On each path partition the t slot changes greedily into nonempty groups of at most d with sum divisible by d, leaving fewer than d unused. Among d changes the d+1 partial sums give such a group. Turn on one group at a time. These are genuine simple projected circuits, with a lower price divisible by d at every stage. The total increase is at least 2d(t-d+1)5T>L. An individual increase is at most d(2s+3)T. At every stage the current circuit uses at least 2d(2t+1) links and so has step-d width at least

    2d(2t+1)p/(2r) > d(2s+3)T.

The first power strictly above L is crossed in this sequence. The preceding circuit realizes it, since that power is a multiple of d and lies within its width. This is the final contradiction. The required clique order was polynomial in rho+1, so the balanced-subdivision density threshold and the initial finite-type thinning give the claimed polynomial.

Only the selected ordinary link and turn systems are assembled. In particular the medians used on four principal sites are not assumed to work at the same time on the full clique. The argument with all low residues zero would not supply a power of two at a step having an odd divisor.
