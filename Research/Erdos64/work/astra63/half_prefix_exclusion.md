# A strict loss from half density at every growing prefix of almost every opposing cap

31 December 2026 UTC. This uses the [untranslated two-image partition](variable_reflections.md), the [arbitrary sign theorem](discrete_reflections.md) and [three reflections on one scale](no_raw_prices.md#4-local-quantitative-three-reflections). The new step is to charge the images crossing a center to the **origin's own power**. The radius at a center can be chosen after seeing every price of every cap.

## 1. Statement

Use the putative [residual plain segment](half_linear_prices.md#5-a-single-nearly-uninterrupted-segment) of n steps. Use coordinates and retained sites as in [plain parity images](plain_parity_images.md). Write \(A_i\) for the opposing cap at \(x_i\). The quantitative conclusion needed below is the following.

For every fixed \(c>0\) there are \(\epsilon>0,\ J<\infty\) such that, eventually, fewer than cn of the retained sites admit **any** integer \(r\ge J\) with
\[
                   |A_i\cap[1,r]|\ge(1/2-\epsilon)r.          \tag{1}
\]
Equivalently, no positive fraction can choose individually unbounded radii with density tending to at least one half. This conclusion includes prefixes that stop well before the cap maximum. It does not force the density of the caps to be zero or assert a universal gap with a vanishing exceptional fraction.

## 2. Preparations and a single scale

Suppose there are \(\Omega(n)\) violations along a sequence with \(J\to\infty,\epsilon\to0\). The two formulations agree by diagonal choice, allowing subsequences. If a chosen r is unoccupied, shrink it to the last price at most r. The new radius b still tends uniformly to infinity and satisfies (1). Write \(C_i=A_i\cap[1,b_i]\) with \(b_i=\max C_i\) the resulting radius. All \(b_i\le H=o(n)\) by the original cap cutoff. Take one such radius per violating site, called a center. Positions differ by at least two. The true pair test is
\[
             a+b+x_k-x_i \ne 2^j
     \qquad(i<k,\ a\in A_i,\ b\in A_k,\ j\ge2).               \tag{2}
\]

Uniformly over powers of two D and intervals of length D, the number of centers therein with \(D\le b_i<2D\) is \(o(D)\). Indeed the [one-scale argument](no_raw_prices.md#4-local-quantitative-three-reflections) uses only (2) on the truncated menus, with their actual occupied maxima. To check the qualitative parameter choice, fix a small \(\lambda>0\) in place of the displayed error in that proof. Its density assumption holds eventually since \(b_i<2D\) and \(2\epsilon<\lambda\). The maximizing-prefix losses are \(O_\lambda(\log^2(2D))\), and the remaining bound is \(O(\lambda^{1/6} D)+o_\lambda(D)\) with the first constant absolute. Send D to infinity before taking \(\lambda\) to zero. Every nonempty class here has D tending to infinity.

## 3. Forward and backward accounting

On the retained plain sites fix one even power \(P_i\) in each menu, and form
\[
                       F_i=x_i+P_i,\qquad G_i=x_i-P_i .
\]
All retained sites may be used as origins in these two maps, whether or not they are centers. Within each map the values are distinct by (2). The sets \(F,G\) of these images partition the axis up to \(o(n)\) errors. More precisely, in an interval containing the axis and both image sets, of length \(2n+o(n)\), all but \(o(n)\) positions lie in exactly one set. For a power S sufficiently above H with \(S=o(n)\), the sets F and \(G+S\) are disjoint by (2), as are F and \(G+2S\). They have total size \(2n-o(n)\) by [plain parity images §2](plain_parity_images.md#2-nearly-full-images). Thus \(G+S\) and \(G+2S\) differ at \(o(n)\) sites, yielding the claim by translation. The same argument shows that all the images \(x_i+A_i\) together miss F in at most \(o(n)\) places, since the whole union still misses \(G+S\). Likewise \(x_i-A_i\) miss G only within \(o(n)\) places.

Mark those errors, the holes and overlaps of F and G, and the skipped positions of the plain list. For this last operation mark every uncovered site on putting a two-point interval \(\{x_i,x_i+1\}\) at each retained position. These intervals are disjoint. By the ordinary one-dimensional maximal interval count, outside \(o(n)\) centers every interval containing the center has \(o(1)\) fraction of marks. This is simultaneous over all scales. Drop also sites within \(2H+2\) of the ends.

Fix a remaining center x, of index i and radius b. Apart from \(o(b)\) choices of \(a\in C_i\), the point \(x+a\) equals \(F_j\) at some **later** station, and \(x-a=G_k\) at some **earlier** one. Indeed the wrong order closes to twice the corresponding power by (2), and coincidence at i costs just one entry. This orders the origins on the correct sides of x. In particular
\[
   x<x_j<x+b,\qquad x-b<x_k<x,
\]
up to harmless endpoint inclusions. Each half contains at most \(b/2+1\) origins. By (1) we have used all but \(o(b)\) of them on either side. Thus **all but \(o(b)\) origins in the entire interval have power at most b**, and their outward images lie in their respective halves. Their inward images still lie inside \([x-b,x+b]\), since the displacement is no larger than b.

## 4. Charging at the power of a crossing origin

The inward images could cross x. We prove that at all but \(o(n)\) of the centers just \(o(b)\) do so. This step is necessary. Knowing only that the outward images fill half of each half-interval would not give a reflected coloring.

For any fixed \(\tau>0\) count incidences between a center i and a retained origin j for which
\[
            |x_j-x_i|\le b_i,\qquad \tau b_i\le P_j\le b_i .
\]
Give the incidence weight \(1/b_i\). For fixed j there are \(O_\tau(1)\) possible doubling classes D of \(b_i\), since \(P_j\le b_i\le P_j/\tau\). At each such D the possible centers lie in an interval of length at most \(4D+1\). Section 2 gives only \(o(D)\) of them. Thus j pays \(o_\tau(1)\), and the total cost is \(o_\tau(n)\). A crossing with lower power arises within \(\tau b_i\) of the center, hence costs at most \(2\tau+O(1/b_i)\) in total at that center. The powers above \(b_i\) were already handled by §3. First let n grow and then decrease \(\tau\). This proves that the sum of the ratios of crossing counts to radii is \(o(n)\), so one may retain all but \(o(n)\) centers with a uniform \(o(b_i)\) bound.

## 5. Saturation

On each half, the \(b/2-o(b)\) used origins supply **both** images in that half up to \(o(b)\) exceptions, by §§3–4. The images of different signs can coincide only at \(o(b)\) positions there. Thus the right half has at most \(b/2+o(b)\) points of F since its G count is at least \(b/2-o(b)\). The left half similarly has at most \(b/2+o(b)\) points of G.

Apply [the two-set statement](discrete_reflections.md#4-a-useful-two-set-formulation) to \(C_i\). In detail, membership in F on the right equals membership in \(C_i\) at all but \(o(b)\) distances. On the left, membership in G equals membership in that same \(C_i\) apart from \(o(b)\) distances. Thus the sign of membership in F reverses at all but \(o(b)\) distances around x. The discrete variable-radius theorem permits only \(o(n)\) such centers, contradicting the assumed violations.

## 6. Scope

For instance, take \(b_i=\max A_i\). Below the original cutoff H, sites where \(b_i/K\to\infty\) uniformly must now be negligible by [half density](half_linear_prices.md#1-results). This argument does not pay once per doubling range of heights. The same is true whenever a near-half **initial** portion is available at any growing scale. This leaves the case of lower-density menus whose actual initial portions remain sparse. Linear cardinality alone can have a much smaller coefficient. There is no implication that a randomly chosen pair of lengths of one cap can close together.

[Finite controls](check_half_prefix_exclusion.py) and [receipt](check_half_prefix_exclusion.txt) exercise the two orders, interval charges and summation across radii. The analytic and graph-theoretic inputs are written results.
