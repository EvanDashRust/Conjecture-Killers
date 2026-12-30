# From one cut to linear cardinality at a longest path

30 December 2026 UTC. Written use of [unequal power rungs](power_rail_count.md) and the residue argument of [Chen, Hao and Shan, §2.3](https://arxiv.org/pdf/2612.39949#page=6). The common-price case also follows from [the earlier volume estimate](volume_spectrum.md#two-ways-to-pay-for-marked-positions). The main bound concerns the **ordinary** menu, before any addition of sets. It applies at actual finite orders. We give a consequence without any cap on the size or degree of a two-contact restoration. A many-contact component can still obstruct the inference for a general graph.

## 1. Two kinds of private ears

Let P be a longest simple path between specified sites in a simple dyadic-free graph. Take n ears, each joining different tips on P, with distinct **left** tips. An ear may consist of one path or a private graph offering several paths with the same two ends. Open supports miss P and each other, and no edges are shared. Let K consist of all savings from the length of P achieved by simple paths between the same ends in this union. Write \(k=|K|-1\). Either of the following hypotheses gives
\[
                           \boxed{n\le 10^{18}k}.             \tag{1}
\]

1. Each ear offers the **same** power price p, possibly 1 or 2. A price-one ear must be a chord.
2. Each ear offers a power price, possibly different for every ear, and a unit step somewhere in its menu. Its shortest option has length at most three quarters of its span on P.

The conclusion is also valid with distinct right tips, by reflection. A subfamily inherits the hypotheses. We use edges for all lengths and count each visited tip only once. The bound is not a count of paths with multiplicity.

### Width divided by a common divisor

For any nonempty subfamily work on P with only those ears, and write M for the maximum saving using them. There is a positive saving since an equality of span and power price closes a dyadic, apart from the impossible doubled unit edge. If a positive integer g divides all savings for this subfamily of size r then
\[
                              M/g\ge r/512 .                 \tag{2}
\]
In case 1 keep just the indicated single paths and use [the fixed-price divisor bound](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor). The gcd of their attained savings is a multiple of g. In case 2 changing one full passage by one forces \(g=1\). Greedily keep disjoint closed spans in decreasing order of span. Every rejected one meets a retained span of length S at least its own, so its left tip lies within S steps on either side of the retained left tip. Charge at most \(2S+1\le3S\) positions to this span including itself. The retained substitutions can be performed together at their shortest prices, hence \(M\ge\sum S/4\ge r/12\). All these width estimates concern a subfamily's full menu, with every outside step fixed to P.

### The two halves

Suppose there is a smallest n violating (1). As \(k\ge1\), \(n>10^{18}\). Cut P between its middle two ranked left tips, making the two left-tip counts differ by at most one. All c rungs crossing that cut allow genuine distinct-length paths by the [two-rail theorem](power_rail_count.md#1-statement-and-the-only-pair-test), whence
\[
                           c\le 10^{14}(k+1)<.001n .
\]
The two remaining subfamilies entirely on opposite sides have sizes \(n_1,n_2\ge .49n\). Their savings sets, containing zero, add inside K, by using the fixed cut edge. The sets can be computed locally by removing the compulsory portions of P outside the corresponding half. Write A,B for these sets, ordering them by \(a=\max A\ge\max B=b\). Both maxima are positive.

Take their sum modulo a and let H be its stabilizer in the cyclic group. Write bars for projection and \(k_A=|A|-1,\ k_B=|B|-1\). Then
\[
                   k\ge k_B+|\bar A+\bar B|.
\]
Indeed above every residue of B, its original elements and their translates by a give at least one more than the number of original elements there. Take one element in every other attained residue. This also works at \(a=b\).

If \(\bar B\subseteq H\), then \(g=a/|H|\) divides B. The sum contains H, so by (2) \(k\ge |H|\ge b/g\ge .49n/512\), impossible. Otherwise \(|\bar B+H|\ge2|H|\). By [Kneser's addition theorem](https://arxiv.org/abs/1303.3539),
\[
            |\bar A+\bar B|\ge |\bar A+H|+|\bar B+H|-|H|
                  \ge k_A+k_B/2 .
\]
Here reduction loses at most one element of either set. By minimality,
\[
                         10^{18} k\ge .49n(1+1.5)>n ,
\]
which proves (1). The division estimate (2) is indispensable in this proof. A large saving alone would say little about the number of residue classes.

## 2. A physical application including arbitrary two-contact sides

Now let the original graph G have order at most the one-defect minimum N. Use the full end-to-end menu to define K. A full component W off P has degree at least three at every vertex of W, including its edges to P. Choose at most one pair of distinct feet x,y on P per full component. Use only pairs with an actual power-priced proper passage through W. Include any chords individually. For fixed \(a\ge1\), allow either

* W has **only two distinct feet**, with no incidence bound, or
* at most a edges from W to P end outside \(\{x,y\}\).

With n the count after keeping distinct left tips, one has for some absolute C
\[
                      n\le C\log_2(2+a)\,(|K|-1).              \tag{3}
\]
For two-foot W the power is automatic. More generally each full W touching P has some pair with the desired power. Indeed a single foot would give a smaller one-defect graph after pruning a possible leaf. Merge all feet into one vertex, retaining all incidences and no P edges.
A duplicate gives price two. Otherwise the merger has degree at least two, the order is strict and a forced dyadic opens at different original feet, as in [power selection](length_growth.md#5-counting-all-full-connections).

For a chosen pair keep W and **all** its incidences to x and y only, with no edge of P, calling the result U. Its order is strictly below N since the existence of the proper passage ensures at least three vertices on P. Every through path in U is a proper passage. At most a sites inside W have lost degree. Count the terminals too, so at most \(a+2\) sites are marked. Denote the maximum, minimum and chosen power prices by \(b,d,p\), respectively. By the [connected deficit inequality](site_deficit.md), \(b\ge2d+1-3(a+2)/2\). In fact the total internal degree deficit is at most a by counting deleted edges, and the terminal deficits are at most one each. Therefore \(d\le 3b/4\) for \(b\ge 4(a+2)\). Also \(b\le y-x\) in P coordinates by longestness. By the [physical unit test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) the menu has a unit step when \(b>C_0(a+2)\) for a sufficiently large absolute constant, since its through core has at least \(b+1\) sites. All such terms can be taken together under case 2 of (1). For the other terms there are \(O(\log(2+a))\) powers \(p\le b\), and case 1 applies to each separately. Chords use price one. This proves (3). No new menu at some other pair is counted in it.

Two consequences follow.

* If m is the longest terminal price, z counts sites of P below degree three including the terminals as possible losses, and h counts distinct sites of P touching any component outside the full two-foot class, then
\[
                           m\le C'(k+z+h+1).                  \tag{4}
\]
Indeed every uncharged internal site is covered by a chord or a full two-foot component. Use (3) in both directions with \(a=1\), taking one per distinct left or right tip respectively. Neither the degrees on P nor the number of poles charged at a common high vertex are restricted in (4).

* Fix \(D\ge1\). Suppose at most D edges go off P at any one path site. Count by z' the number of all vertices of G below degree three, and let \(A_{\ge t}\) be the number of **distinct** P sites touching a full off-path component with at least t edges to P. For \(a\ge 3\),
\[
               m\le C''\big(z'+aD\log(2+a)k+A_{\ge a+1}+1\big)
                         +\sum_{\rm nonfull\ W}|\partial_P W| . \tag{5}
\]
Here \(\partial_P W\) means the set of its P feet. Choose a power pair for every full W of at most a incidences. At most D components choose the same left tip and each covers at most a P sites. This and the chord bound prove (5). If one restricts the incidence count of **every** component to a, the last sum is at most \(az'\). More precisely, without that restriction, when D is bounded, \(z'=o(m)\) and \(k=o(m)\), the number of off-path components touching P is \(o(m)\). Indeed the small full ones cost \(O(D\log(2+a)k)\), the nonfull ones cost at most \(z'\), and the large ones number at most \((m+1)D/a\) for each fixed a. Take a arbitrarily large.

The payoff of actual linear cardinality is that a **constant** number of independent comparable menus can now open an interval of their own scale. In particular a body with \(p\to\infty\) and \(|K|=o(p)\) must pay a positive fraction of its longest path at many-contact sites or deficiencies under (4). In a full ordinary body below N, components off the path are all full since both bivalent vertices are the prescribed ends. If D is bounded, almost all its path sites must see components of unbounded arity in the sense of (5).

For precision, if a disjoint batch consists of integer menus of gcd one for their differences, each with price at most H and size at least \(cH\), use any \(0<c\le1\) and \(\lceil 16/c\rceil\) such menus, with \(H\ge16/c\). By [Lev, Corollary 1](https://arxiv.org/pdf/0806.4580#page=4) with \(n=\lfloor cH\rfloor\) their ordinary sum contains an interval of width greater than H. For a real application the joint use of the batch still needs a physical traversal and the difference condition, for example the unit step on ordinary bodies. Equations (4) and (5) do not yet handle arbitrary high-arity components. They also do not imply that a large interval is available in any one input.

[Finite controls](check_power_ear_count.py) and [receipt](check_power_ear_count.txt) give direct checks of the cut, divided-width and residue steps. The physical degree and additive theorem inputs are separate written dependencies. There is no new graph-level formal proof.
