# One neighborhood of a power suffices for sparse fans

1 January 2027 UTC. This version of [simultaneous scales](many_scales.md) needs no count through the low end of a price range. Its use is in [the nominal-window theorem](nominal.md). The analytic input is [Lacey, Theorem 1.1](https://arxiv.org/pdf/math/0008019#page=1) at \(\alpha=-1,\ p=q=3/2,\ r=3/4\), in the same forms as [the halo](../astra63/reflection_halos.md) and [discrete](../astra63/discrete_reflections.md) proofs.

## 1. Statement

Take different integer coordinates \(x_i\) in a word of n sites. At i take a set \(A_i\) of positive integer prices and a power of two \(D_i\to\infty\) uniformly, \(D_i\le C n\). Fix \(0<\rho<1/8\). Use just the intervals
\[
   I_i=[D_i-\lfloor\rho D_i\rfloor,D_i+\lfloor\rho D_i\rfloor].
\]
Suppose
\[
 \begin{split}
       |A_i\cap J|&\ge |J|/2-o(D_i)
                            &&(J\subseteq I_i\text{ an interval}),\\
       (A_i+A_j+x_j-x_i)&\cap\{4,8,16,\ldots\}=\varnothing
                            &&(x_j>x_i).
 \end{split}                                                       \tag{1}
\]
Then there are \(o(n)\) coordinates. The proof uses only the prices in \(I_i\). In particular translates by \(o(D_i)\) preserve the assertion after reducing \(\rho\). One may replace \(I_i\) by a larger nominal interval containing it.

## 2. A local count and an averaging rule

In a D-site interval the number of coordinates with \(D_i=D\) is \(o(D)\), uniformly. Split into boundedly many intervals of diameter at most \(\rho D/20\) and use the first and last guards in the [one-scale proof](common_window.md#4-the-two-bin-estimate), at power \(2D\). More explicitly translate the coordinates to start at zero. On \([D-\rho D/2,D+\rho D/2]\) compare \(A_i-x_i\) to \(2D-A_j-x_j\) for \(i<j\). They are disjoint with at most \(o(D)\) positions left. Each interior entry gives an approximate sign reversal about \(D-x_i\) on distances up to \(\rho D/5\). In every triple of distinct interior centers some separation of two is an exceptional distance for the third, by the three-midpoints argument. The number of triples on t centers is at most \(t^2 o(D)\), proving the count. This local proof still works with a fixed additional shift of magnitude at most \(\rho D/20\) on each price list, even if the shifts differ among entries.

The following rule applies to any list satisfying this local count. Let \(f\) be an arbitrary function bounded by one on an interval of \(O(n)\) sites and zero elsewhere. Compare at \(x_i\) the averages of f over any two integer intervals of lengths at least \(aD_i\) within \(bD_i\) of \(x_i\), for fixed \(a,b>0\). Then except for \(o(n)\) records the averages differ by \(o(1)\), uniformly even with the intervals chosen after seeing f.

Indeed for one pair of intervals relative to zero per dyadic D, the difference of the averaging multipliers at \(\theta\in[-\pi,\pi]\) is bounded by
\[
             C_{a,b}\min\{D|\theta|,\ 1/(D|1-e^{i\theta}|)\},
\]
interpreted as zero at the origin. Use cancellation of the means at small frequencies and the geometric sum at large ones. The squares sum to a bounded amount, so the squared differences of averages summed over all shifts and scales cost \(O_{a,b}(n)\) by Parseval. For any fixed error tolerance use a finite grid of endpoints in units of D as in [the square-sum calculation](many_scales.md#4-the-two-halves-cannot-have-a-persistent-density-difference). A failure costs a fixed squared error throughout a neighborhood of \(\Omega(D)\) sites for the nearest grid choice. Each site receives \(o(D)\) such charges at this scale. The number of failures over all scales is \(o(n)\). Decrease the tolerance slowly. The same assertion holds on the progressions of any fixed step d through the centers, taking averages over the sites of that progression in the intervals. Rescale each of the d residue classes separately. The radii there have size \(D_i/d\), still doubling, and the local count is \(o(D_i/d)\) at fixed d.

## 3. Saturating the two image sets despite the gap at the center

Argue on a positive-density contrary list. Maximize the count per site on an interval J, counting a center only if \(2D_i\le |J|\). Allow extension beyond the word. The maximum \(\sigma\) is bounded below by a positive constant, and \(N'=|J|\to\infty\). Use only the counted list in J. By the local count we can retain \(\sigma N'-o(N')\) centers with \(2D_i\le H=o(N')\). Indeed those with \(D_i\) at least any fixed fraction of \(N'\) are sparse. All applications of §2 below use \(N'\) as the size parameter.

Write \(U^+=\bigcup_i(x_i+I_i)\). The union of the **filled** intervals \([x_i,x_i+2D_i]\) has size at least \(N'-o(N')\), by summing the maximality bound over its components just as in [the prefix proof](many_scales.md#3-obtain-saturation-by-choosing-the-interval-before-the-signs). To pass back to \(U^+\), use §2 on its indicator, comparing the filled interval to \(x_i+I_i\), where the indicator has mean one. Except at \(o(N')\) centers the larger interval is covered up to \(o(D_i)\). The filled intervals of the remaining centers still have union of size at least \(N'-o(N')\) by the same maximality bound. Take an inclusion-minimal subcover of this last union. Its multiplicity is at most two since among three intervals containing a site one is covered by the other two. Summing the small losses gives \(|U^+|\ge N'-o(N')\). Reflect for \(U^-\).

Now take a minimal subcover by the actual shifted intervals in \(U^+\), again of multiplicity at most two. Assign to each successive interval in order of left ends its portion not yet covered. This is a single interval. Using (1) on the assigned portions pays a summed error of \(o(N')\), since \(\sum D_i=O_\rho(N')\) on the subcover. Thus
\[
 F=\bigcup_i(x_i+(A_i\cap I_i)),\qquad
 Q=\bigcup_i(x_i-(A_i\cap I_i))
\]
each have size at least \(N'/2-o(N')\). Both lie in J enlarged on both sides by H. Choose a power \(4H<S\le8H+8\). The sets \(Q+S,Q+2S\) are disjoint from F by (1) since an equality requires the right order of centers. The two translates therefore agree up to \(o(N')\) sites. Translate this comparison by \(-S\) to obtain \(Q\triangle(Q+S)=o(N')\) in cardinality. Thus F,Q partition J up to \(o(N')\) exceptions.

Discard centers near the boundary and centers seeing a nonvanishing fraction of exceptions on their double intervals, using the [maximal interval bound](many_scales.md#3-obtain-saturation-by-choosing-the-interval-before-the-signs). The remaining list still has positive density. On the right interval \(x_i+I_i\) the indicator of F has mean at least \(1/2-o(1)\). On \(x_i-I_i\) it has mean at most \(1/2+o(1)\). By §2 these means are both \(1/2+o(1)\) off \(o(N')\) further centers. Thus on these intervals the true prices exhaust the corresponding available sets up to \(o(D_i)\) sites. For \(f=2{\bf1}_F-1\) we have proved
\[
              \#\{a\in I_i:f(x_i+a)=f(x_i-a)\}=o(D_i).         \tag{2}
\]
The error is small on the indicated **annulus**, with no condition on smaller distances.

## 4. Discrete reflections on two separated intervals

In fact (2) alone is impossible on a positive-density list with the local count of §2. We spell out the needed modification since an assertion about full symmetric intervals cannot simply be applied to their outer parts.

First note the following real-line consequence of [the two local density bounds](../astra63/reflection_halos.md#2-two-local-density-estimates). In a finite interval J with a finite step sign g, suppose y has a positive-radius centered interval in J and a subinterval T in the right half of length at least a fixed fraction a of that radius. Assume the positive density on T is between \(1/4\) and \(3/4\), and at most \(\eta^2/256\) of T fails sign reversal across y, with \(0<\eta\le1/16\). The measure of such y is \(O_a(\eta^{1/4}|J|)\).

Indeed take the global sets of negative points with a \(1-\eta\) positive-density witness and positive points with a \(1-2\eta\) negative-density witness, of measures \(O(\eta |J|)\). By the interior lower bound on **T**, at least \(\eta |T|/8\) points have the first witness entirely in T. Discard the error set in T and its \(\eta\)-density halo there, of combined measure at most \(\eta |T|/128\). Each remaining first witness reflects into a second witness. Thus the symmetric bilinear maximal average of the two global indicators exceeds \(a\eta/32\). [Lacey's bound](https://arxiv.org/pdf/math/0008019#page=1) gives the claimed estimate. The reflection of T need not meet T.

For the integer step take fixed \(0<\delta<1/100\), small \(q>0\), an integer \(K\ge1000/(q\delta)\), \(d=K!,\ h'=2d\). In the word mark positions where the centered window of radius \(h'\) has no period from 1 through K. For any particular such window its occurrences are spaced by more than K. We may omit outer centers at distance \(O(H+h')\) from the ends of J. First take those centers having at least a \(\delta\) fraction of marked sites on the **union of the two tested intervals**. Apart from \(o(D_i)\) sites in that union the window at the reflected site is its reversal with all signs negated, by (2), since \(h'\) is fixed and one can omit edge strips of width \(h'\).

Choose each irregular window independently with probability q. Form two sets of sites, one with chosen windows and the other with the reversals and negations of the chosen windows. As in [discrete reflections §2](../astra63/discrete_reflections.md#2-positions-without-a-small-period), the count selected among the eligible sites of a tested pair of intervals has mean \(\mu\gtrsim_\rho q\delta D_i\) and variance at most \((2+2|I_i|/K)\mu\). With probability at least one half it is at least \(\mu/2\) for large D. The discrete bilinear maximal inequality [(2) there](../astra63/discrete_reflections.md#1-statement) on the full centered interval gives at most
\[
                      O_\rho(q^{1/4}\delta^{-3/4}N')
\]
such centers, by expectation. The sparse random words are chosen on the entire word, not afresh for each center.

At every other center restrict to the progression \(x_i+jd\). On the tested positive distances divisible by d there are \(o(|I_i|/d)\) reversal errors. The number of sign changes on either rescaled test interval is at most \(2\delta |I_i|/d+O(1)\). Indeed a change over d steps forces all d intermediate window centers from the first site up to but excluding the second to have no period at most K. Such a period divides d and the window contains both sites. These charged sets of d sites are disjoint. By §2 on this fixed progression the two test averages agree up to \(o(1)\) except at \(o(N')\) centers. By reversal both positive densities are therefore \(1/2+o(1)\). This precaution excludes a constant positive right interval facing a constant negative left interval.

On each residue-class word extend each rescaled site to its unit cell. For every real center in the cell of a good integer center use as T the right test cells trimmed by two sites at each end. They have length comparable to \(\rho D_i/d\). A centered radius at most \(3D_i/d\) suffices and stays inside the word by the earlier boundary omission (enlarge that fixed strip if needed). Moving the center within its cell moves the reflected point by at most one site, so the fraction of errors on T is \(O(\delta)+o(1)\) by the change count. Apply the real-line estimate with \(\eta=C\sqrt{\delta}\) for large fixed C and sufficiently small \(\delta\), and sum over residues. The number of these centers is \(O_\rho(\delta^{1/8}N')+o(N')\). Put \(q=\delta^5\), take the limit with all parameters fixed, then send \(\delta\) down to zero. This contradicts the positive density and proves §1.

## 5. Ordered shared stems

The same change works in [the ordered shared-stem argument](shared_stems.md#2-ordered-arms). Use \(D_i\) in place of the maximum for the density and interval tests, with \(D_i\asymp p_i\) there. Remove the small-relative-price members of each consecutive group by §1 on its unshifted prices. The two guard groups at local scale D cost \(o(D)\) by that same one-label test on an interval of \(O(D)\) positions. The upper translations by S and \(2S\) in §3 require centers separated by more than \(2H\), so cannot have the same label. The sign and averaging arguments are then unchanged.
