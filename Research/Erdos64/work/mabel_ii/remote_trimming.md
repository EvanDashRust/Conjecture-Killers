# Trimming a price row with one distant witness

1 January 2027 UTC. This improves [two reflection scales](../astra63/two_reflection_scales.md) by one logarithmic factor, including its application to physical prices. The upper part of a price band has one residual case. The lower part has **no position logarithm at all**.

## 1. The local bound

Let P be a power of two, \(D\ge1\), and take distinct integer positions \(x_i\) of diameter at most \(n\le P\). At i let \(A_i\subset[1,b_i]\) be integer prices with \(P\le b_i\le2P\), permitting an unoccupied nominal height \(b_i\). Suppose

* every suffix of t sites at \(b_i\) contains at least \(t/2-D\) prices,
* \(A_i+A_j+|x_i-x_j|\) omits every power of two from four on, for \(i\ne j\).

Then the number of positions is
\[
          \boxed{\quad O\big(D\log(2+n/D)\big).\quad}                 \tag{1}
\]
In the range \(b_i\le3P/2\) it is \(O(D)\). In fact the only unresolved source of the logarithm in this proof consists of positions of height \(b_i\ge3P/2\) congregating at successively smaller scales around an extremum of \(2P-b_i\). We have no matching lower example for (1).

By spacing we may assume \(P\ge 128\). Cut into a bounded number of ranges of diameter at most \(P/16\). We argue on any one range and can replace n by its own diameter. We use just the three powers \(P,2P,4P\).

## 2. Two elementary rules

**A distant witness.** With \(v=|x_i-x_j|\) and R any tested power, put \(T=R-v\). If
\[
                     \max(b_i,b_j)<T\le b_i+b_j
\]
then at i one can replace the height by \(b'_i=T-1-b_j\) with suffix loss at most \(2D\). Indeed the deleted \(l=b_i+b_j-T+1\) sites correspond by reflection about \(T/2\) to the last l sites at j. They therefore contain at most \(l/2+D\) entries at i. Subtract that upper bound from the old lower bound on a suffix extended by l. Only the tested price ranges have been shortened. Each new pair test still uses original prices. If \(T>b_i+b_j\) the old bound of course still holds at \(b_i=\min(b_i,T-1-b_j)\).

**Interior reflection.** In a group of position diameter at most w and heights satisfying
\[
                 Q+2w\le b_i\le 2Q-1-w                            \tag{2}
\]
for a tested power \(2Q\), with suffix loss at most \(D'\ge1\), there are \(O(D')\) sites. Here and below a singleton needs no test. To see this, for ordered positions \(x_i<x_j\) compare \(A_i-x_i\) with \(2Q-A_j-x_j\). They are disjoint. In their common nominal range the original intervals are suffixes by the upper bound in (2), so at most \(2D'\) integers there belong to neither. Color w' by the indicator of \(Q-w'\) in the first site's translated menu. For an interior center \(x_j\) and \(1\le d\le w\) the colors at \(x_j-d,x_j+d\) must differ up to at most \(6D'\) exceptions per center. Indeed compare the first and j at the left argument and j and the last, and the first and the last, at the right. The j price tested in both roles is \(Q-d\). In the coordinate \(w'\) of this coloring the overlap for \(i<j\) is
\[
                   [x_i+Q-b_i,\ x_j+b_j-Q],
\]
containing every needed argument by (2). For three distinct interior centers \(x,y,z\), the arguments \(x+y-z,x+z-y,y+z-x\) have these pairwise midpoints. Some pair agrees in color, charging the midpoint and the separation of the other two centers. Each such charge can account for at most twice the number of centers in triples. Thus \(\binom{k}{3}\le12 D' k^2\) for k interior centers. This is the [usual three-midpoint calculation](../astra63/two_reflection_scales.md#2-one-interval-of-heights). In particular it works on a collection of prices already shortened **at a different power**.

## 3. The lower part

Sites of height in \([5P/4,3P/2]\) satisfy (2) with \(Q=P\) on the whole short range. Use only the other sites of heights in \([P,5P/4]\) for the following argument. Let r be their position diameter, positive unless already done. On each half use a site j at the **opposite extreme** as witness, assigning a midpoint arbitrarily. Each tested distance v satisfies \(r/2\le v\le r\). Apply §2 with \(R=2P\). The height at every tested position becomes
\[
                   b'_i=2P-v-1-b_j\in[3P/4-r-1,\ P-r/2-1].
\]
The drop is legal since \(b_i+b_j\ge2P\) and each height is at most \(5P/4\). Each half has diameter at most \(r/2\), so (2) holds there at \(Q=P/2\) and \(w=r/2\), since \(r\le P/16\). Reflection **at P** now pays only \(O(D)\) sites. This proves the assertion for the entire lower part.

## 4. The upper part

Use positions of height at least \(3P/2\) and write \(h_i=2P-b_i\ge0\). Pick a witness j of *minimum* h, writing \(h=h_j\). Except at that one position let \(v=|x_i-x_j|\).

First take \(v\le2\max(h,D)\). When \(h\le D\) use spacing. Otherwise \(h\) is an integer at least two. Split into a bounded number of ranges of diameter at most \(\min(h/2,P/16)\). Since \(h_i\ge h\) on them, use (2) at \(Q=P\) to obtain \(O(D)\) sites in total.

At \(v>2\max(h,D)\) use the witness for \(R=4P\), retaining the smaller of the old height and
\[
                            2P+h-v-1 .                            \tag{3}
\]
Both original heights are below \(4P-v\). Thus §2 applies, including its no-drop case. The new height is at least \(3P/2\) and at most \(2P-v/2-1\). It has loss at most \(2D\). In every distance range \(s\le v<2s\), split each side into two intervals of diameter at most \(s/2\), or take the smaller true diameters there. Then (2) holds with \(Q=P\), so the entire range costs \(O(D)\). Summing these ranges proves (1). If the diameter of the retained group was much less than n this argument automatically uses the shorter scale.

More generally, whenever two upper positions have \(r=|x_i-x_j|\) and \(r-h_i-h_j=\lambda>0\), one can dispose of all positions in the same short range with \(O(D(1+\log(2+n/\lambda)))\) tests in count. Indeed at any other z at least one of \(|z-x_i|-h_i,\ |z-x_j|-h_j\) is at least \(\lambda/2\) by the triangle inequality. In (3) use the witness maximizing this difference. Partition the entire axis by the larger of the two differences, starting at \(\lambda/2\). At a scale s the relevant z lie on at most four intervals of length s, where the new height lies between \(3P/2\) and \(2P-s-1\). Apply (2) after subdivision if needed. Thus strictly separated missing-tail intervals at distance comparable to the diameter give \(O(D)\) immediately. No covering by many successive price scales was used in that case.

## 5. From a single row to prices

In [the two interior slices](../astra63/interior_holes.md#3-two-interior-counts) keep the identical genuine movements, omissions and images. Use \(D=C(L+w+1)\) there with w the actual width. Each boundary is now crossed by
\[
                   E=O(D\log^2(2+n/D))
\]
origins by (1) summed over the doubling scales from D through \(O(n)\). Below D use spacing. The omitted upper bands pay this too, since they have sizes between fixed multiples of n. The two slice counts therefore give
\[
                       n\le C D\log^2(2+n/D)\log(2n).
\]
Put \(\ell(u)=\log_2(2u),\ \ell_2(u)=\log_2(2+\ell(u))\). Inverting the last inequality, as in [the earlier bound §5](../astra63/two_reflection_scales.md#5-an-almost-single-logarithm-bound-for-the-whole-physical-price), gives \(n=O(D\ell(D)\ell_2(D)^2)\). Indeed the ratio \(x/\log^2(2+x)\) is eventually increasing. Evaluating it at a sufficiently large constant times \(\ell(n)\ell_2(n)^2\) bounds \(n/D\), and in particular \(n\le D^2\) eventually in the growing-ratio case. This allows D inside the logarithms.

The reduction there has \(p\asymp n\) on the unresolved branch. Thus every raw or genuine slot satisfies \(p=O((L+w+1)\ell(L+w+1)\ell_2(L+w+1)^2)\). Applying [the proper half branch](../astra63/half_branch.md#1-statement) to a contrary sequence gives
\[
             \boxed{\quad R=O\big(K\ell(K)\ell_2(K)^2\big).\quad}
\]
Here R is the greatest sum of maxima on one actual logical circuit and K the corresponding greatest sum of minima. The clipping passage in [signed half §5](signed_half.md#5-the-unenclosed-raw-and-a-serial-list) gives \(p=O(B\ell(B)\ell_2(B)^2)\) also with \(B=L+E^+\) in place of \(L+w+1\). Indeed the bounded list of exceptional terms consists of proper children after at most the extra step through a serial root, and each then uses its own family's R bound.

All reflections pair two actual menus at a time. A single witness j is used in many **separate** comparisons. Neither its repeated use inside a simple cycle nor simultaneous attainment of nominal heights is required.
