# Almost perfect sign reversal at a radius chosen separately at each site

31 December 2026 UTC. Written reduction of the remaining logarithm in [adjacent prices](adjacent_prices.md) to a single binary sequence problem. There is a genuine new condition even when every dyadic class of cap maxima occupies vanishing density. In this note we ask for **many different unit changes** in one actual price menu. We do not assume that two such changes can be made together.

## 1. What failure would force

Suppose ordinary bodies below the one-defect minimum N have maximum terminal price p tending to infinity and \(j(A)=o(p)\), where \(j\) counts the integer pairs \(a,a+1\) in the menu A. The same denial for nonbare slots reduces to this one by [the two-term argument](adjacent_prices.md#1-a-half-density-estimate-paid-by-adjacent-prices). A serial list of at least two raws already has linearly many such pairs.

There would be colorings \(f:[1,p]_{\mathbb Z}\to\{-1,1\}\) with the following properties. In the conclusion one may use either \(f=2\mathbf1_A-1\) or the alternate coloring \(g(t)=(-1)^t f(t)\). In the latter coloring only \(o(p)\) adjacent sites change color.

* At all but \(o(p)\) integer centers x there is a radius \(b=b_x\) with \(b\to\infty,\ b=o(p)\) uniformly, and \([x-b,x+b]\subset[1,p]\), such that
\[
          \#\{1\le a\le b:f(x+a)=f(x-a)\}=o(b).                 \tag{1}
\]
  The same radius works on both sides and for g. For g **both colors have positive density on each half separately**, bounded away from zero by an absolute constant.
* There are also the following simultaneous tests at that radius. For every dyadic \(4\le D\le b\), at all but \(o(b)\) distances \(1\le a<D\),
\[
              f(x+a)=-f(x+D-a),\qquad
              f(x-a)=-f(x-D+a).                              \tag{2}
\]
  The error is uniform over D, measured against b. In particular there is an \(o(b)\) error set of distances that can be fixed before D in the **one-sided exclusion** in §4. For smaller radii than this error, (2) can be empty of content.
* In every interval of \(B/64\) sites there are \(o(B)\) good centers whose chosen radii are in \([B,2B)\), uniformly as \(B\to\infty\). Thus the radii must use many scales.

The problem left here is to bound the **union** of these sets of centers over radii. A uniform upper density strictly less than one in the joint test would suffice. No such upper bound is presumed.

## 2. A single frame for both signs

Take the maximizing descent and notation of [adjacent prices §§1–2](adjacent_prices.md). The plain positions \(x_i\) increase by at least two and lie in \([0,p]\). Their number is \(p/2+O(j(A))\), and except at \(O(j(A))\) positions their gaps are two. Write \(B_i\) for the opposing cap with its real leads, \(b_i=\max B_i\). We have
\[
      x_i+B_i\subset A,\qquad
          (B_i+B_k+x_k-x_i)\cap\{4,8,\ldots,2^r,\ldots\}
                                 =\varnothing\quad(i<k),
\]
where only powers of two are meant. The cap is a direct unit or contains an even power \(P_i\ge4\) and also an odd price one above a power. All of this uses actual paths, each comparison on just one pair of distinct levels. For each fixed \(c>0\) only \(O_c(j(A))\) nonunit caps have \(b_i>cp\), by the one-class result there. Take \(H=o(p)\) tending to infinity, decreasing the ratio to p sufficiently slowly that omitting all caps above H costs \(o(p)\) sites.

First make the preceding cutoff selection in the original maximum frame. Now choose an even movement at each intervening nonplain step if available, and otherwise the larger of two witnessing options differing by two, available by [the nonplain step test](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). The total change to the axis is \(O(j(A))\) since all nonplain maxima together cost this much. Use the new positions throughout. The terminal lifts and pair tests still hold since the choices were made along one continuing descent. The gaps between consecutive plain sites are still at least two, and a total of \(O(j(A))\) sites of the axis are skipped in excess of the two per step.

The argument of [plain parity images §2](plain_parity_images.md#2-nearly-full-images) now discards \(o(p)\) direct units. To recall the needed conditions, the total skipped cost and unserved count are \(o(p)\), every odd displacement permits a two-unit reduction by varying a single intervening advance, and the constant parity blocks have maximum span \(o(p)\) by [aligned service](mixed_aligned.md). Choose a power S exceeding ten times H plus ten times the maximum block span plus ten, with \(S=o(p)\). Use the sets
\[
          F=\{x_i+P_i\},\qquad B=\{x_i-P_i\}
\]
on the retained nonunit sites. Each has \(p/2-o(p)\) distinct entries and both \(F\cap (B+S)\) and \(F\cap(B+2S)\) are empty. Indeed the mixed equalities give a cycle of the displayed power, and the like-sign collisions give twice the larger power. The sets are contained in \([1,p]\) up to \(O(S)\) sites.

Consequently each shifted B differs by \(o(p)\) sites from the complement of F within \([1,p]\). Translating their symmetric difference by \(-S\) proves the **unshifted** statement as well. Moreover \(F\subset A\) and \(|A|\le p/2+j(A)+1\) by grouping adjacent integers. Thus
\[
           |F\triangle A|+
           |B\triangle([1,p]\setminus A)|=o(p).               \tag{3}
\]
The number of adjacent empty pairs is \(o(p)\) by counting the runs of A. This proves the claim about the color changes of g.

## 3. Seeing the same cap from the left and right

The unshifted disjointness used here is **approximate**. In fact adjoining every point \(x_i-a\) for \(a\in B_i\) at the retained sites changes B by \(o(p)\) sites. Shift by S as before. The enlarged B shifted by S is still disjoint from F since \(S>2H\), so every new position costs one of the \(o(p)\) holes in an interval of length \(p+O(S)\). Write \(\widehat B\) for the enlargement.

Mark the following positions on the axis.

1. Exceptions in (3) including the new positions of \(\widehat B\).
2. Both ends of any consecutive pair on which f takes the same value.

The set Z of marked positions has order \(o(p)\). For all but \(o(p)\) centers x, **every** interval I containing x has \(|Z\cap I|\le\eta |I|\) with a common \(\eta=o(1)\). Indeed choose one contrary interval per failed center, greedily disjointify by decreasing size and triple the selected intervals to cover the centers. The number of failures is \(O(|Z|/\eta)\), so choose \(\eta\) tending to zero sufficiently slowly. Drop centers within \(H+4\) of either end as well.

Use the retained plain sites \(x=x_i\) passing these tests. We have \(j(B_i)\le\eta(b_i+1)\) since \(x+B_i\subset A\). The radii tend uniformly to infinity by the unit change. The [half-density inequality for adjacent prices](adjacent_prices.md#1-a-half-density-estimate-paid-by-adjacent-prices), including its chain assertion, gives
\[
                   |B_i|\ge b_i/2-O(\eta b_i).
\]
On each half of radius \(b=b_i\), A and its complement each have size \(b/2+O(1+\eta b)\) by pairing consecutive sites. The shifted cap \(x+B_i\) lies in A. Its reflection \(x-B_i\) lies in \(\widehat B\), hence in the complement of A apart from \(O(\eta b)\) sites. Thus both halves are filled to within \(o(b)\) errors, in the precise form
\[
       f(x+a)=-f(x-a)=2\mathbf1_{B_i}(a)-1
                           \quad (1\le a\le b)                 \tag{4}
\]
off a single exceptional set of distances of size \(o(b)\). Moreover [linear parity counts](linear_raw_parity.md) give \(\Omega(b)\) cap prices of each parity, so both signs of g occur on the right at positive density, then also on the left by (4).

## 4. Interior reflection at all powers

Enlarge the exception list by \(o(b)\) positions so that for every remaining \(a\in B_i\) there is some **later** primary at \(x+a=x_k+P_k\). Indeed that equality holds for some k except on Z, the position with \(k=i\) can be discarded, and \(k<i\) would give the dyadic \(2P_k\) by using the two caps at i and k and the actual forward gap. This proves
\[
       a\in B_i\ \text{off the list},\quad b'\in B_i
                       \quad\Longrightarrow\quad
                        a+b'\ \text{is not dyadic}.            \tag{5}
\]
Use \(P_k\) at k and \(b'\) at i. The equality \(x_k+P_k=x_i+a\) is the reason one can make this test even though the two entries of one cap are not independent there.

For any \(D\le b\) as in §1, the involution \(a\mapsto D-a\) on \([1,D-1]\) consequently gives only \(o(b)\) doubly occupied positions of \(B_i\), with all offending positions in the fixed list. On \([1,D-1]\) the cap has size \((D-1)/2+o(b)\) by (4) and the pairing argument on A. Thus only \(o(b)\) positions are doubly empty either. This proves (2) on both sides, with a uniform error. The doubly empty exceptions may depend on D. One also obtains approximate periodicity by composing (1) and (2). In particular
\[
        f(x+a)=f(x+a-D)\quad (1\le a<D)
\]
apart from \(o(b)\) positions for each D.

The same assertions (1) and (2) hold on moving the center one unit to the right. On a neighborhood of length at most \(2b+4\) the signs of f flip with this translation apart from \(o(b)\) points, by the local bound on Z. The two signs of g agree across such a translation apart from the same exceptions. Since the surviving plain positions and their successors cover all but \(o(p)\) sites, this gives the asserted density of centers. The one-sided physical assertion (5) refers to the original plain centers.

## 5. Why the difficulty involves many radii

For radii in \([B,2B)\) with a common bound \(\delta b\) in (1), take h such centers in an interval of at most \(B/64\) integers. For any three distinct centers r,s,t the three numbers
\[
                     r+s-t,\quad s+t-r,\quad t+r-s
\]
have pairwise midpoints r,s,t. Two have equal color. Their distances to the corresponding midpoint are the absolute difference of the other two centers. Thus, counting ordered triples, \(h(h-1)(h-2)\le 12h^2\delta B\). This gives the last assertion of §1. It gives no bound independent of the number of available scales on the union of these center sets.

The [finite controls](check_variable_reflections.py) and [receipt](check_variable_reflections.txt) check sign tests on binary words, the two-power set argument and the arithmetic of primary transfer. They do not give a uniform maximal inequality. In particular no absolute price or order bound is claimed.
