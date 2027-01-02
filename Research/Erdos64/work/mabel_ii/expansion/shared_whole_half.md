# Whole-menu half density alone bounds the number of real stations

2 January 2027 UTC. The two [five-station calculations](shared_five_stations.md) combine at **different** dyadic targets. This removes the prefix and suffix assumptions. The only density input is a lower bound on the number of distinct prices in each **whole** actual menu. No interval width, upper gap, maximum degree or parity assumption is used in the finite estimate.

## 1. Result

Let h distinct integer positions have span at most \(R/8\) for a dyadic \(R\ge4\). Let \(A_i\) be nonempty finite sets of positive integer prices, \(p_i=\max A_i\). Assume
\[
  \frac{3R}4\le p_i\le\frac{3R}2,\qquad
    |A_i|\ge p_i/2-E,\qquad
   (A_i+A_j+|i-j|)\cap\{4,8,16,\ldots\}=\varnothing
                                                 \quad (i\ne j)           \tag{1}
\]
for \(E\ge0\). Then at absolute constants
\[
 \boxed{\displaystyle
        h\ll (E+1)\ln^2(2+R/(E+1))+\sqrt R\ln(2R).}               \tag{2}
\]
If at each i at most C of the prices in \(A_i\) have a partner in the same menu giving a dyadic sum, including a possible equal partner, then
\[
 \boxed{\displaystyle
                 h\ll K\ln^2(2+R/K),\qquad K=1+C+E.}             \tag{3}
\]
In particular \(E=o(R)\) suffices to exclude a positive density of such stations, uniformly even if the maxima accumulate just below a dyadic.

The argument improves the dependence on a small deficit in [the earlier three-reflection count](../../astra63/no_raw_prices.md#4-local-quantitative-three-reflections). Even for zero deficit it does not force a bounded number of positions independently of R.

## 2. Paying for the reflection at any cap

Write \(C_i\) for the number of prices having a dyadic partner in \(A_i\). There is no presumption of being able to use these two choices together. For every integer \(t\ge0\)
\[
                          |A_i\cap[1,t]|\le t/2+C_i+1/2 .         \tag{4}
\]
Remove all the \(C_i\) prices once. For \(t\ge2\) let H be the largest power at most t. The suffix \([2H-t,t]\) is closed under reflection at H and the remaining prices never use both members of any pair. The center H itself is absent. Repeat on the shortened prefix of length \(2H-t-1\). There is only a possible final cost \(1/2\) at length one. This proves (4).

At a distinct pair of sites i,j, fix target D dyadic and put \(s=D-|i-j|\). Whenever
\[
                          1\le s-p_j\le p_i,\qquad
                          1\le s-p_i\le p_j ,
\]
the pair test compares the two integer intervals
\[
                 J_i=[s-p_j,p_i],\qquad J_j=[s-p_i,p_j]
\]
by \(x\leftrightarrow s-x\). Write \(D_{ij}\) for the number of integers \(x\in J_i\) where both \(x\notin A_i\) and \(s-x\notin A_j\). The intervals have the same cardinality. A reflected pair cannot be occupied twice. By (1), (4),
\[
 \begin{aligned}
 D_{ij}
 &=p_i+p_j-s+1-|A_i\cap J_i|-|A_j\cap J_j|\\
 &\le 2E+C_i+C_j+1.
 \end{aligned}                                                    \tag{5}
\]
Indeed the two discarded prefixes have lengths \(s-p_j-1,s-p_i-1\). This is why it suffices to know the **whole** menu bound even if the maxima are different.

Both five-station arguments apply with these two different windows as soon as all the queried pairs are in them. This requires just positive queried prices at most their own station maxima. The multiplicity proofs count an omitted pair, which is specified by either one of its prices at fixed ends.

## 3. Dense groups at the lower target

Assume \(C_i\le C\) throughout, and set \(k=\lceil100K\rceil\). Divide the stations in order into consecutive disjoint groups of k, discarding fewer than k at the end. For each full group G let v be its actual position span, so \(k-1\le v\le R/8\). Then at least half its members satisfy
\[
                               p_i\ge R-v .                       \tag{6}
\]
Indeed on the sites violating (6) use target \(D=R\). For every pair in this sublist the lower endpoints in §2 are at least one since the station distance is at most v. The offsets in [the first five-station computation](shared_five_stations.md#1-the-finite-test), added to \(R/2\), give positive prices at most \(R/2+v\le3R/4\le p_i\). The two-window version of (2) there gives at most \(20K+4\) such sites by (5), proving (6).

## 4. Three separated groups at the upper target

Fix a dyadic l and keep just groups with \(l\le v<2l\). Call a station in such a group good if it satisfies (6). Choose good stations a,e in the first and last retained groups respectively. If there are fewer than three groups, no argument is needed. All remaining groups are strictly between a and e.

There cannot exist an interval I with distance at least \(d\ge 16l\) from both a and e, length at most \(d/2\), and three ordered retained groups inside it with mutual separations at least \(2l\). Otherwise take \(r=\lfloor k/2\rfloor\) good positions in each, giving \(r^3\) choices of \(b<c<f\) in that order. Use the [suffix five-station computation](shared_five_stations.md#3-a-second-test-using-only-suffixes-below-the-midpoint) at the target \(D=2R\), with f in place of its fourth station. Its five offsets at \(a,b,c,f,e\) are
\[
                  a-b-c+f,\quad c-f,\quad b-f,\quad b-c,\quad c+f-b-e .
\]
The two outer ones are at most \(-d/2\), the inner ones at most \(-2l\), and all have magnitude at most \(e-a\le R/8\). Thus each queried price \(R+x_i\) is positive and at most \(R-2l\le p_i\) by (6). The lower endpoints in §2 are always positive since \(p_i\le3R/2\). Formula (5) therefore gives \(D_{ij}\le2K\) on each pair tested. The suffix count gives at least \(r/5>2K\) on some pair, impossible.

Only \(O(1+\ln(R/l))\) groups of this width class are possible. Here is an explicit covering argument. Ignore the extreme groups and groups within \(16l\) of a or e, costing \(O(1)\) since the spans are disjoint and at least l. On each half of \([a,e]\) partition according to distance from the nearer endpoint into bands
\[
                       [d,3d/2),\qquad d=16l(3/2)^j,
\]
truncating at the midpoint. A group straddling a band boundary costs at most one per boundary. In one band seven entire groups would suffice to choose the first, fourth and seventh with separations at least \(2l\), contrary to the previous paragraph. This proves the count. Summing over \(l\ge(k-1)/2\) to \(R/8\) and restoring the discarded group proves (3).

## 5. Removing the same-menu budget

The map \((i,x)\mapsto i+x\) on all \(C_i\) certified prices is injective. In fact if \(i<j\) and \(i+x=j+y\), the partner of x at i and y at j violate (1). Thus \(\sum_i C_i\le2R\) by the range bound. Keep at least half the sites with \(C_i\le4R/h\). Apply (3) at \(K=1+E+4R/h\). When \(1+E\ge4R/h\) this directly gives the first term of (2). Otherwise \(h^2\ll R\ln^2(2+h)\), giving the other term. This finishes the finite proof.

## 6. Applications and limits

For a real rail with private arms to one true hub, use the actual price menus and the physical position convention of [the station argument](shared_five_stations.md#2-only-prefixes-are-needed). Likewise on a descent of genuine ordinary plain steps the two intervening tracks give exactly the price difference of the actual cumulative coordinates, by [the cap calculation](../../astra63/interrupted_alignment.md#4-application-to-actual-nested-steps). In both applications each prohibited **pair** in (1) would lift to one physical simple cycle. No pairing between two copies of one station is used.

* On the linear station list of [the large common power](shared_same_power.md#1-statement), on a sublist of positive density the largest price \(p_i\) has a fixed dyadic scale \(R\asymp m\) in the window of (1), and the positions have span at most \(R/8\), by bounded subdivision. The same-menu budget C is already bounded there. Consequently outside \(o(m)\) sites, **no deficit \(o(m)\) from half at their own full maxima is possible**. More precisely for every positive-density sublist there is a fixed positive fraction of m as the deficit on a fixed positive fraction of that sublist. Otherwise a diagonal choice leaves a positive-density list of deficit \(o(m)\), contradicting (3). Translation by the \(o(m)\) prefixes of that theorem costs \(o(m)\) in this assertion. Thus proving just whole-menu half density on those particular one-spare arms would rule out the original fixed-relative gap.
* At plain steps use ordinary opposing menus of scale \(R\) on any coordinate interval of length \(R/8\). If the largest logical circumference and consecutive width are together at most B on each, then [absolute half density](../../astra63/width_absolute_half.md#1-formula) supplies \(E=O(1+B)\) even if the positions lie in unrelated lower derivations. The bound on their number is
\[
      O\big((1+B)\ln^2(2+R/(1+B))+\sqrt R\ln(2R)\big).
\]
  It needs no prefix theorem or rate for the density limit. The true leads, if not already counted, add just two. For an arbitrarily large fixed ratio \(R/(1+B)\) the relative bound tends to zero with that ratio. The estimate does not prevent many opposite branches of much lower maximum on a longer chain.

These implications use the particular graph inputs specified for each application. The finite geometry of (2)–(5) itself uses only the arithmetic exclusions. There is no proof here that an unrestricted one-spare station has the required half density.

[Finite controls](shared_whole_check.py) and [receipt](shared_whole_check.txt) include 16,382 prefix bounds, 3,000 grouped offsets, 125,313 overlap checks and 600 lists with several possible labels. They test the finite steps of this argument separately from the graph inputs.
