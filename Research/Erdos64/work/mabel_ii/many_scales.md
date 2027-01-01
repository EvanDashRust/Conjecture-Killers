# Sparse fans at arbitrary simultaneous radii

1 January 2027 UTC. This is a numerical theorem with applications to actual stars and to ordered rungs. It requires no prior saturation of the whole rail by stations or by power images. It uses [the discrete variable-radius reflection theorem](../astra63/discrete_reflections.md#1-statement) with its cited analytic dependency. The square-sum argument below is elementary.

## 1. Statement

Take distinct integer positions \(x_i\) in an interval of n integers and menus \(A_i\subseteq[1,b_i]\) of positive integers. Suppose
\[
 \begin{gathered}
       b_*=\min_i b_i\longrightarrow\infty,\qquad b_i\le Cn,\\
       |A_i\cap I|\ge |I|/2-o(b_i)
                 \quad\text{for all integer subintervals }I\subseteq[1,b_i],\\
       (A_i+A_j+x_j-x_i)\cap\{4,8,16,\ldots\}=\varnothing
                                  \quad(x_i<x_j).
 \end{gathered}                                                    \tag{1}
\]
The error is uniform when divided by the individual \(b_i\). It is enough to have the lower estimate on each fixed positive fraction of \(b_i\), by bounding the loss on shorter intervals trivially. Then the number of positions is \(o(n)\). In particular the bound loses **no factor for the number of occupied dyadic scales**. Each \(b_i\) can be a separately chosen prefix cap. The conclusion also allows a menu translated by a nonnegative \(o(b_i)\) price on its own arm, by increasing its cap accordingly.

The uniform finite interpretation is that for fixed C and every \(\alpha>0\) there exist \(J,\epsilon>0\) such that \(b_*\ge J\) and errors at most \(\epsilon b_i\) force fewer than \(\alpha n\) positions. Otherwise take \(J\to\infty,\epsilon\to0\). The theorem does not require that a single slot appear on a third edge of any cycle.

## 2. Local count at one scale

Uniformly for dyadic D, an interval of D positions contains \(o(D)\) centers with \(D\le b_i<2D\). Divide the position interval into a fixed number of subintervals of length at most \(D/32\). Work in one such subinterval, with at least three positions, translating them to \([0,D/32]\). Define two sets before restriction to common coordinates,
\[
                    B_i=A_i-x_i,\qquad C_i=D-A_i-x_i.
\]
For \(i<j\) in position order \(B_i\cap C_j=\varnothing\). On \(J=[D/4,3D/4]\) both have size at least \(|J|/2-o(D)\) by (1). Use the first \(B_i\) as a binary word Y on J. Every interior \(B_i\) agrees with Y up to \(o(D)\) positions since both avoid the last \(C_j\). Every interior \(C_i\) agrees with its complement up to \(o(D)\) positions. Reflection about \(z_i=D/2-x_i\) takes \(B_i\) to \(C_i\) before restriction. Consequently the signs of Y at \(z_i-a,z_i+a\) differ except for \(o(D)\) values \(1\le a\le D/8\).

For three distinct interior centers the three positions \(z_i+z_j-z_k,z_i+z_k-z_j,z_j+z_k-z_i\) have these centers as their pairwise midpoints and use only the indicated distance range. Two of their signs agree. For any one center and exceptional distance there are at most twice the number of centers choices of the other two, since their separation is specified. Thus with m interior centers, \(\binom m3=O(m^2)o(D)\), proving the claim. All named powers are at least four eventually.

## 3. Obtain saturation by choosing the interval before the signs

Suppose there are at least \(\alpha n\) centers. Maximize
\[
          \sigma=\frac{\#\{i:x_i\in I,\ b_i\le |I|\}}{|I|}
\]
over **all** nonempty finite integer intervals, including those extending beyond the original positions. The maximum exists, is at most one and at least \(\alpha/(\lceil C\rceil+1)\) by enlargement. Call its interval J, \(N'=|J|\ge b_*\), and restrict to the counted centers.

At each fixed \(\eta>0\) the number with \(b_i>\eta N'\) is \(o(N')\) by §2, since only boundedly many bands and boundedly many intervals per band are needed. Thus one may retain \(\sigma N'-o(N')\) centers with \(b_i\le H=o(N')\), taking the fraction to zero sufficiently slowly. Define
\[
                F=\bigcup_i (x_i+A_i),\qquad
                G=\bigcup_i (x_i-A_i)
\]
over this retained list.

The union of the right intervals \([x_i,x_i+b_i]\) has size at least \(N'-o(N')\). In every component of that union the number of retained centers is at most \(\sigma\) times its size, by maximality since the whole right interval of each such center lies there. Sum over components and use the positive lower bound on \(\sigma\). This argument is the reason to maximize using **the center and cap**, without insisting on containment of both half-intervals. The same holds on the left.

Choose an inclusion-minimal subcover of the right union by those right intervals. Its multiplicity is at most two, since among three intervals meeting a point the two reaching the extreme ends cover the third, or one contains another. Assign each interval its still uncovered part in increasing order of left ends. This is a single interval, possibly empty. By (1), F contains at least half this size minus \(o(b_i)+1\) on that part. The extra unit pays for the center. Since the summed lengths are \(O(N')\) and \(b_*\to\infty\), we obtain
\[
                          |F|,\ |G|\ge N'/2-o(N').               \tag{2}
\]
Both sets lie inside J enlarged by H at either end.

Take a dyadic S strictly above \(2H\) and at most \(4H+4\). Then F misses \(G+S\) and \(G+2S\). Indeed \(x_j+a_j=x_i-a_i+S\) forces \(x_j>x_i\) and the forbidden sum S, and similarly at \(2S\). By (2) the two translated G sets agree up to \(o(N')\) points. Translating back once shows \(G\triangle(G+S)\) has the same bound. Hence F and G partition J up to \(o(N')\) exceptions. Drop the centers within H of the boundary. By the elementary maximal-interval bound, all but \(o(N')\) centers see \(o(b_i)\) exceptions on their own double interval. For example keep disjoint high-error intervals greedily by decreasing size, and use their triple enlargements to cover the failed centers. Choose the error threshold tending to zero slowly relative to the global error fraction.

## 4. The two halves cannot have a persistent density difference

For **any** binary word f on J extended by zero off J define
\[
       T_b f(x)=b^{-1}\sum_{j=1}^b\big(f(x+j)-f(x-j)\big).
\]
For any sublist of the centers in (1) with \(b_i\le N'\) and any fixed \(\delta>0\),
\[
                 \#\{i: |T_{b_i}f(x_i)|>\delta\}=o(N') .       \tag{3}
\]
We only use the one-scale sparsity of §2 here.

To verify (3), the multiplier on the unit circle at \(z=\exp(i\theta)\) has absolute value
\[
 \left|b^{-1}\sum_{j=1}^b(z^j-z^{-j})\right|
              \le \min\{2b|\theta|,\,4/(b|1-z|)\},\quad |\theta|\le\pi ,
\]
with value zero at 0, by the triangle inequality and geometric series. For one integer \(b_D\in[D,2D]\) per dyadic D, the squared bound sums to an absolute constant uniformly in \(\theta\), splitting at \(D|\theta|=1\). Parseval gives
\[
                 \sum_D\sum_x |T_{b_D}f(x)|^2\le C_0 N'.       \tag{4}
\]
In each band use a grid of \(O_\delta(1)\) radii with spacing at most \(\delta D/100\) for large D, including its ends. Sum (4) over the grid indices (repeating endpoints as needed).

A value above \(\delta\) at a center gives a value above \(\delta/2\) in absolute value at the nearest grid radius at every site within \(\delta D/100\) of that center. Changing the length by a changes the two averages together by at most \(4|a|/D\). Shifting x by a costs at most \(4|a|/D\) as well. A site at the grid radius can be counted at most \(o(D)\) times by §2. Thus the number of such centers per grid entry is at most \(o_\delta(1)\) times the squared sum at that entry. This estimate is uniform because all occupied D tend to infinity. Sum over the grid and scales to get (3). This is where the separate one-scale losses cease to accumulate.

## 5. Contradiction

Use \(f=\mathbf1_F\) on J. At each retained center x with radius b, the right half has F density at least \(1/2-o(1)\) and the left half has F density at most \(1/2+o(1)\), by \(x+A_i\subset F,\ x-A_i\subset G\) and the exception bound in §3. By (3) the two densities are both \(1/2+o(1)\) outside \(o(N')\) centers, by diagonal choice. The actual menu now occupies nearly every available F position on the right and nearly every G position on the left. For \(1\le a\le b\) this gives
\[
                           f(x+a)=1-f(x-a)
\]
apart from \(o(b)\) errors. The [discrete reflection theorem](../astra63/discrete_reflections.md#1-statement) applied to \(2f-1\) permits only \(o(N')\) such centers, contradicting \(\sigma\) bounded below. This proves the theorem.

## 6. Physical uses and limits

On a physical rail of length \(O(K)\) with one actual common hub off the rail, take private arms at distinct sites, each with a genuine whole slot and optionally extra fixed cost \(u_i\). For a numerical arm test at the resulting whole-arm lengths each pair in (1) is one simple physical cycle. On two disjoint ordered rails the sum of the two cumulative physical coordinates has the same property for private rungs. There is **no** simultaneous use of three arms at the hub.

For a positive proportion on a rail of \(\Theta(K)\) sites, one can drop **all upper caps** in (1) if the menus before the extra cost are genuine proper raws or whole nonbare slots in one common derivation and \(u_i=O(K)\). Indeed no positive fraction can have maxima divided by K tending uniformly to infinity by [translation §3](translation.md#3-a-star-much-more-expensive-than-its-rail). Consequently a positive fraction would have maxima \(O(K)\), where (1) applies under its indicated lower test on the offered arm menus. This also works for actual chosen prefix caps of size \(O(K)\) without any condition on the original maxima. In particular, at \(u_i=0\) a fixed positive density of high arms must have a positive-density subfamily failing the near-half test on their own moving windows. The statement on large upper caps uses the same common K for every arm.

This conclusion is uniform over disjoint rail lists when each passes its own relative height bound and the errors tend uniformly to zero. Short partial lists with heights much larger than their lengths are a different case. One cannot sum the common-K conclusion for sublinear rails merely by counting their number.
