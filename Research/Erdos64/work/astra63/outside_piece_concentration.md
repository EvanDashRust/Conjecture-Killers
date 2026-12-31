# Most contacts with a sparse list of connected outside pieces concentrate on a bounded number

31 December 2026 UTC. This version of [off-path concentration](offpath_tightness.md) allows an arbitrary connected piece as a common receiver. No grade of an arm or bound on the number of contacts is assumed. The price is a longest-path condition and a separate progression hypothesis.

## 1. Statement

In a finite graph take a simple **longest** path P between its prescribed ends, with n edges. Suppose \(n\to\infty\) and its end-to-end price menu contains no arithmetic progression of width \(\Omega(n)\) and fixed bounded step, even along a subsequence. The latter follows, for example, when all choices can be closed up to the same root terminals with the same independent consecutive interval of diverging width and the root has interval width \(o(n)\).

Take \(h=o(n)\) disjoint connected vertex sets off P. At distinct P vertices choose one incidence per vertex into these sets. We call such vertices stations. If every set has \(o(n)\) assigned stations uniformly, the total number of stations is \(o(n)\). Thus for every fixed \(\epsilon>0\), a bounded number of the sets captures all but \(\epsilon n\) of the assignments. This assertion also holds for arbitrary sublists and choices of the assignments.

No dyadic comparison is needed here. The open pieces can be disjoint subsets of the **same** component. When used as forest resources only actual paths inside them and the chosen incidences are used.

## 2. The subbin test

Consider a family of disjoint rail intervals of lengths at most \(T=\lceil n/j\rceil\), at most \(Cj\) in number, where j is arbitrary and fixed before n grows. Assign each outside piece to at most one interval. Take a spanning tree in it and append all its stations in the assigned interval as pendant leaves, trimming unused parts. Forests of distinct intervals are disjoint. In each use the full path-length menu between its ends in the corresponding union with its attached forest.

Each such menu has diameter at most T by longestness. In one interval with u stations and v pieces used, its excess cardinality is at least \(c(u-4v)\) by [grouped trees](tree_normalization.md#an-ordinary-terminal-count). Indeed group successive leaves of each tree in fives and take the first, third and fifth of each five. For any two of these the path through the tree is strictly shorter than the rail gap. Use the intermediate leaf and the two nonlengthening substitutions to its sides, whose tree paths together overcount at least the pendant edge twice. Thus there are at least \((u-4v)/5\) eligible triples. The argument uses longestness only in the system used for that interval.

The menus add independently. By [free-step interpolation §3](free_step_interpolation.md#3-use-on-terminal-paths) the total number of assigned stations over these intervals is at most
\[
                         C_1 T+4h
\]
for n sufficiently large depending on j, with \(C_1\) absolute. Indeed the bound on step in that proof would be a fixed constant for fixed j. No common divisor hypothesis entered this test.

## 3. Reversing with different pieces

Suppose on the contrary we have \(\delta n\) stations with all loads uniformly \(o(n)\). Take the bins, L subbins, four ordered groups, guards and X sets of [off-path concentration §§3–4](offpath_tightness.md#3-finding-four-ordered-groups-inside-many-bins), with the labels now the outside pieces. The subbin bound just proved replaces (1) there at \(j=kL\); the coefficient 4 on h is harmless because \(k,L\) are fixed first. Keep \(\Omega_\delta(k)\) bins, each of at most \(B=\lceil n/k\rceil\) sites and each with a set X of \(\Omega_\delta(B)\) candidate starts. Each guard has a fixed genuine transit through its assigned piece from a to b between the first and third subbins. Each x has a transit through its own assigned piece to a station z in the fourth subbin. These use different pieces in a single test. The two paths of §4 there remain simple and give the same \(2x-a-b-g\) difference with g the price of the guard.

Assign the non-guard pieces randomly to the kept bins as in [§5 there](offpath_tightness.md#5-a-single-allocation-works), with probabilities \(1/4\) for each of two dense end bins and the remaining mass divided equally among the rest. In the bin menus allow all forest uses of the assigned pieces with all their own leaves there, using the spanning-tree transits for the price comparison. In the two dense bins the retained candidates number \(\Omega_\delta(B)\) with high probability, so §2 gives that many menu prices since \(h=o(B)\). The same popular-difference and greedy disjoint-pair argument yields
\[
                    |2(A-A)|\ge c_\delta B
\]
for every other retained bin menu A simultaneously. The constants are independent of k despite the small allocation probabilities.

Every bin menu lies in \([0,B]\) by longestness. Thus for each interior bin its difference gcd is a positive integer at most \(4/c_\delta\), by counting multiples in \([-2B,2B]\). Take a common gcd on a fixed positive fraction of the bins. Keep a largest residue class in each dense end bin modulo this gcd. Translate the chosen menus individually to start at zero, divide by the gcd and apply [bookend interpolation](bookend_interpolation.md#2-full-central-interval), with the same step restored afterwards. For sufficiently large fixed k this gives a progression of fixed bounded step and width \(\Omega(B)\), hence \(\Omega(n)\), a contradiction. The bounded-list conclusion follows by deleting a diverging number of the largest pieces in a contrary sequence, as in [§6 there](offpath_tightness.md#6-tightness-and-the-power-test).

## 4. A uniform packing consequence

For every \(\epsilon>0\) some fixed \(r=r(\epsilon)\) suffices for the following. In any disjoint collection of connected sets off P, each assigned exactly r different stations and with no station repeated among sets, fewer than \(\epsilon n\) stations are assigned in all, for all sufficiently large n. Otherwise take \(r\to\infty\) arbitrarily slowly on a violating subsequence with \(r=o(n)\). There are then at most \((n+1)/r=o(n)\) pieces and each load is \(o(n)\), already excluded.

The statement concerns how many assignments can live on a disjoint collection. It supplies no automatic bound on the total sizes of such connected sets or on the cost of a vertex cut hitting all of them.
