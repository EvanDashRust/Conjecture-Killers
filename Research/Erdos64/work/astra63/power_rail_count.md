# Linearly many actual lengths across two rails with unequal power prices

30 December 2026 UTC. Independent proof of the [earlier unequal-power theorem](power_rails.md), with a three-term signature in §4, coefficient \(10^{-14}\) and an explicit application to complementary prices. The original property (1) is the same. Both proofs extend [Chen, Hao and Shan, Lemma 2.1](https://arxiv.org/pdf/2612.39949#page=4). We use their two order lemmas, division into four successive regions and the induction via addition of length sets. The unequal prices need a different separation argument for the two-ended traversal. The earlier four-term argument and [shared-arm variant](shared_power_rails.md) remain applicable. The result counts real simple paths, without taking any sumset of their final prices. It has no graph-order comparison and no maximum price.

## 1. Statement and the only pair test

Take two vertex-disjoint finite paths X,Y with one specified end on each. Singletons are allowed. Take m additional simple paths, called rungs, going between the two rails and meeting them only at their respective ends. The open rungs are private and all their edges are different. The X ends are all distinct. The Y ends may coincide arbitrarily. Write \((i,j)\) for a rung's coordinates on the rails in edges, \(p_e\ge1\) for its actual length. Suppose that for every two different rungs e,f
\[
            |p_e-p_f|\ne |i_e-i_f|+|j_e-j_f|.                 \tag{1}
\]
Then between the two specified ends the union has at least
\[
                    \rho m,\qquad \rho=10^{-14},             \tag{2}
\]
different simple path lengths. In particular (1) is automatic for rungs of any power lengths, including 1 and 2, in a simple dyadic-free host. Equality would close a cycle of length twice the larger power, using just the two rungs and their rail gaps. The larger is at least two since the X gap is positive. This remains a simple cycle for zero Y gap.

More generally, each rung may have a private second path with the same two ends whose length adds to \(p_e\) to give a power of two of size at least four. The alternative in a rung may overlap the first path, and all open supports must still be disjoint across rungs and avoid the rails. In a dyadic-free graph, equality in (1) would use the alternative on the **larger** rung with the specified path on the smaller one. The sum with the two rail gaps gives that power exactly. This test needs no order license for making copies. It suffices to have a single such complementary pair in each menu.

As a consequence, at any cut of a path, a family of m private power ears across the cut, with distinct starts on one side, gives at least \(\rho m\) lengths between the ends of the path. Use the two parts on deleting its cut edge as rails. In particular no logarithm is needed for the number of distinct powers in this one-cut test.

## 2. Set-up

Induct on m. The assertion is immediate for zero rungs. In a counterexample let \(k<\rho m\) be the number of lengths. Direct X from the prescribed end and temporarily direct Y from its prescribed end. All rungs at one Y position give different lengths by using one rung, by (1). Therefore fewer than \(\rho m\) rungs use any Y position. In particular the one-rung case is covered.

We use [Chen, Hao and Shan, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2612.39949#page=9) for the *ordered endpoint pairs alone*. Put \(\eta=10^{-3}\). With a possible reversal of Y there exist four collections \(F_1,F_2,F_3,F_4\), each of at least \(\eta m\) pairs. The closed coordinate ranges on each rail are disjoint and occur in that order. For a collection, its two rail ranges together with its rungs are its working graph. Use a minus or plus superscript for the first or last vertex of a range. Denote by J the working graph from the beginnings of the two ranges of \(F_2\) through the ends of those of \(F_4\), including all their intervening rail edges.

The second order lemma gives in any collection F some blocks, likewise strictly ordered on both rails. Each block has a pivot f and a set T of other pairs, possibly empty. The pivot takes first X and last Y or last X and first Y in that block. With t blocks we have
\[
                       t+4\sum |T|\ \ge\ |F| .                \tag{3}
\]
These facts allow repeated Y ends and do not use lengths. Induction in a smaller working graph can prescribe either end independently on either rail, since (1) is hereditary and orientation invariant.

When the path lengths contain a translate of \(A+B\), the [Plünnecke–Ruzsa inequality](https://arxiv.org/pdf/1101.3507#page=2) yields
\[
            k^2\ge |A|\,|B-B|,\qquad k^3\ge |A|^2\,|2B-B| . \tag{4}
\]
Only the ordinary \(A+B\) prices are used as paths.

## 3. The specified Y end is last

Take A to be the passage lengths from first X to last Y in \(F_1\), and B the lengths from first Y to last Y in J. The Y rail between the two pieces concatenates any such choices, with fixed X and Y flanks outside. Thus (4) applies and \(|A|\ge\rho\eta m\) by induction.

Use the blocks (3) in \(F_3\). Any three successive pivots in this order have two giving a nonzero change by detouring on Y instead of X between their X ends. For i before j that change is
\[
                   p_i+p_j+(y_j-y_i)-(x_j-x_i),
\]
where x and y denote coordinates. If the first two successive changes are zero, the change on the outer pair is minus twice the middle price. The detours in consecutive disjoint triples are independent on a path going along X to one fixed rung of \(F_4\), then to the end along Y. By ordinary integer addition \(k\ge1+\lfloor t/3\rfloor\), whence \(t<3\rho m\). Thus \(\sum |T|\ge\eta m/8\).

Discard empty T blocks. Take either the odd or the even blocks in the remaining order, retaining at least \(\eta m/16\) nonpivot records. Each consecutive selected pair has a spare intervening rung. Within one selected block, reverse both rails if necessary to have the pivot from X coordinate 0 to the last Y coordinate b in local coordinates. Let a be the X range length. For \(e=(i,j)\in T\) take these two families of paths, with price sets U,V respectively.

* Go over f, back along Y to j, over e and forward along X to a. The price is \(p_f+b-j+p_e+a-i\).
* Follow X to i, go over e and finish on Y at b. The price is \(i+p_e+b-j\). Include the pivot alone in V as well.

The paired differences \(a+p_f-2i\) distinguish all e, and V has at least two elements by (1). Thus \(|U-V|-1\ge |T|/2\). Both paths are simple also at \(j=b\). Undo a reversal by traversing each path backwards. The entrance rail and the exit rail of each family are fixed.

First visit all selected blocks using the U families. For each gap use the appropriate rail or change rails once at the spare rung. The two end gaps have the same freedom via \(F_2,F_4\). This gives a translate of \(\sum U\) inside B. Do the same separately for \(\sum V\). The shifts can be different. We obtain \(|B-B|\ge\eta m/32\) by adding the difference sets. Now (4) contradicts \(k<\rho m\).

## 4. The specified Y end is first

Put \(\lambda_e=i_e+j_e+p_e\). It is attained using a single rung. On any list with X ends strictly increasing and Y ends weakly increasing, these values are **distinct**, even though they need not be increasing. This follows from (1).

Let A be the sums of lengths of two vertex-disjoint paths across the working graph of \(F_1\), from the two first sites to the two last sites in either pairing. Allow a trivial path. Take B to be the lengths from first X to first Y in J. Using both rails as fixed connectors up to \(F_1\) and between \(F_1\) and J gives one simple physical path after any two choices. Indeed the B path joins the far ends of the two distinct paths from the prescribed sites. This proves the needed translate inclusion.

Two rungs with \(i_f<i_e,\ j_f>j_e\) can swap the two rail exits in their block. Use f from X to Y with the outer rail portions leading to and following it, and e from Y to X in the other direction of crossing. Relative to the sum of straight lengths the **decrease** is
\[
              D(f,e)=|i_e-i_f|+|j_e-j_f|-p_e-p_f .            \tag{5}
\]
It may be negative. The strict inequalities keep the two paths disjoint.

### An inductive contribution in A

Apply (3) in \(F_1\). There are at most k pivots by distinctness of their \(\lambda\)'s. Discard from all T the rungs tying their pivot in Y. There are at most k in total, by the same distinctness on their combined list. Discard also those with zero decrease against the pivot. There are again at most k. Indeed within a block orient locally with pivot first in X and last in Y. At every remaining zero decrease we have
\[
                       p_e=i_e-i_f+j_f-j_e-p_f .
\]
If two such e in increasing X order have nonincreasing Y, the difference of their prices equals the sum of their rail gaps, violating (1). Thus they increase on both rails and this order property persists after reversing both rails back. Across the blocks they therefore also give distinct \(\lambda\)'s. This removal is needed with arbitrary prices.

Keep the blocks with nonempty remaining T. In total \(\sum |T|\ge(\eta m-k)/4-2k\ge\eta m/8\). In each block the menu of two-path totals has at least two values by (5) and the straight choice. It also has at least \(\rho |T|\) values. Indeed use f as one path. The remaining T avoids both its ends, and its own rail ranges include the other two required endpoints of the trimmed block. Use the induction hypothesis on T between these ends. The calculation refers to the block **after** the discards. The remaining intervening rail intervals outside the trimmed blocks are fixed.

The menus add physically, since the two tracks may be exchanged independently at each block before closing by B. Thus \(|A|\ge \rho\eta m/16\), using that a size of at least two gives excess cardinality at least half the size.

### The power prices cancel without an ordered price hypothesis

Scan the rungs in \(F_3\) in order of increasing i. Those with j at least the previous maximum, including the first, number at most k by the \(\lambda\) test. For every other e choose an earlier f with maximum j. Then (5) is usable in J.

Fix any rung g in \(F_4\) and let c be the total coordinate offset of the first two sites of J. The three numbers
\[
     \lambda_e-c,\qquad \lambda_f-c,\qquad
                         \lambda_g-c-D(f,e)
\]
belong to B. The first two use just one crossing. For the third, swap the two paths by f,e and connect their ends by g. Taking the first two plus signs and the last minus gives
\[
       \lambda_e+\lambda_f+D(f,e)-\lambda_g-c
                        =2(i_e+j_f)-\lambda_g-c .               \tag{6}
\]
As i strictly increases the running maximum \(j_f\) never decreases. Hence \(|2B-B|\ge\eta m-k\ge\eta m/2\). There is no tie problem even when many rungs have the same Y endpoint. The second inequality of (4) gives the contradiction since \(\rho<\eta^3/512\).

This proves (2). It requires neither exact price recovery on an auxiliary quotient nor any extension of the external order lemmas to weighted graphs. In particular, no signed sum in (6) is claimed to be a physical passage. The test does not cover arbitrary rungs violating (1) or overlapping internally.

[Finite checks](check_power_rail_count.py) and [receipt](check_power_rail_count.txt) test the variable-price arithmetic, ties and physical choices. They are separate from the written proof and do not supply an unrestricted dyadic cycle.
