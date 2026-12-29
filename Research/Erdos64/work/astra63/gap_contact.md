# A factor three halves at gaps relative to the overall price

29 December 2026 UTC. This is an elementary continuation of [gap isolation](gap_isolation.md). It uses actual single-ear and two-ear substitutions only. No other path packing is implicit in the limit relation.

Use the same genuine physical graph assumptions and consecutive prices \(a<b\), with p the maximum for the specified terminal pair tending to infinity and \(o(p)\) deficient sites. Then
\[
                                b\le \tfrac32 a+o(p).             \tag{1}
\]
Equivalently, for any fixed \(\epsilon>0\), all sufficiently large instances with \(b\ge\epsilon p\) have \(b/a\le 3/2+\epsilon\). This does not bound gaps below every such scale. The comparison still has all the hypotheses of gap isolation.

## The limiting contact relation

Write \(g=b-a\). If (1) fails by a fixed fraction of p, choose a subsequence with \(g=\Omega(p)\) and \(b/g\to B<3\). Fix any path P of price b and divide its positions by g. Use **all** the shortcuts of price at most the common \(h=o(p)\) in gap isolation. For each put
\[
               x=\text{earlier position}/g,\qquad
               w=(b-\text{later position})/g.
\]
Take a further subsequence on which these nonempty compact sets converge in Hausdorff distance inside a fixed compact rectangle. Equivalently one can diagonalize the occupied closed cells at each of a nested sequence of finite grids, retaining all limiting contact pairs. Denote the compact limit by F. Membership allows a choice approaching the specified pair at **every** sufficiently late index of this subsequence.

Set \(S=B-1\). Every \((x,w)\in F\) has nonnegative coordinates with \(x+w\le S\), by the saving of at least g. Think of its chord tips as \(x,B-w\). Every point of \([0,B]\) is a tip, by the vanishing relative gap between consecutive tips. In particular \(B\ge 2\), since for \(B<2\) the interval \((B-1,1)\) would have no tip.

The key implication is the following. Whenever \((x,w),(x',w')\in F\) have
\[
                    x<x'<B-w<B-w',
\]
then
\[
                        (x'-x)+(w-w')\ge 1.                     \tag{2}
\]
Indeed suppose the sum were smaller. At late indices both physical ears can be chosen at once, with distinct strictly interlacing tips. If their interiors meet, go from one left tip to the other through the two interiors and erase loops. The result is a proper ear of price at most \(2h\), with normalized span tending to \(x'-x\in(0,1)\), impossible. Thus their interiors are disjoint. Go along P to the first tip, use that ear, reverse the intervening P segment to the other left tip, use the other ear, and finish on P. Its saving divided by g tends to the left side of (2), strictly between zero and one. This proves (2).

## The two unit intervals

Define
\[
      \alpha=\max\{x:(x,w)\in F,\ w\ge1\},
      \qquad
      \beta=\max\{w:(x,w)\in F,\ x\ge1\}.
\]
Every position strictly below one is a left tip, and the analogous statement holds from the right. Compactness gives contacts with first coordinate one and contacts with second coordinate one. Thus the maxima exist and \(\alpha,\beta\le S-1<1\).

For \(x\in(\alpha,1)\) there is at least one partner w, and all partners satisfy \(w<1\). They are nondecreasing with x, in the sense that **every** partner at a smaller x is at most every partner at a larger x. To prove this take any closed subinterval contained in \((\alpha,1)\). Throughout it all partners are bounded by \(1-\eta\) for some \(\eta>0\), by compactness. A decrease at two points less than \(\eta\) apart would violate (2), since the two chords strictly cross and the sum of coordinate differences is less than one. Partitioning more distant pairs into such steps proves the assertion. The same argument applies to the x partners of \(w\in(\beta,1)\).

Choose \(x_0\in(\alpha,1), w_0\in(\beta,1)\) so close to one that \(x_0+w_0>S\). With partners in F written \(w_x,x_w\), we have \(w_{x_0}<w_0\) and \(x_{w_0}<x_0\). If \(x_{w_0}>\alpha\), monotonicity in the first interval would give \(w_0\le w_{x_0}\), impossible. Hence \(x_{w_0}\le\alpha\) and symmetrically \(w_{x_0}\le\beta\). Now for \(x\downarrow\alpha,\ w\downarrow\beta\) in the two intervals all partners satisfy
\[
                    x_w\le\alpha<x,\qquad w_x\le\beta<w.
\]
The contacts \((x_w,w),(x,w_x)\) strictly cross. By (2), \(x+w\ge(x-x_w)+(w-w_x)\ge1\). Taking limits gives
\[
                              \alpha+\beta\ge1.                 \tag{3}
\]

## The remaining interval

Take the extreme partners in F
\[
                \xi=\max\{x:(x,\beta)\in F\},\qquad
                \omega=\max\{w:(\alpha,w)\in F\}.
\]
Both are at least one. By (3),
\[
                    \xi+\omega\le 2S-\alpha-\beta
                         \le 2B-3<B.
\]
Thus \((\alpha,\omega)\) and \((\xi,\beta)\) strictly cross in the order
\(\alpha<\xi<B-\omega<B-\beta\). Applying (2) gives
\[
                   \xi+\omega\ge1+\alpha+\beta.                  \tag{4}
\]

Every \(t\in(\xi,B-\omega)\) must be a tip. If it is a left tip with partner w, then \(w<\beta\) by the choices of \(\beta,\xi\). Its chord crosses \((\xi,\beta)\), so \(t\ge\xi+1-\beta\) by (2). If t is a right tip, the reflected argument gives \(t\le B-\omega-1+\alpha\). The left threshold is strictly greater than \(\xi\) and the right threshold strictly less than \(B-\omega\). For the entire nonempty open interval to be covered, we must have
\[
                  B\ge \xi+\omega+2-\alpha-\beta\ge3
\]
by (4). This is the contradiction.

The relation argument by itself is sharp. At \(B=3\) take the chords with tips \(0,t\) for \(1\le t\le2\), together with those having tips \(x,3-x\) for \(0\le x\le1\). They cover all tips, have spans at least one, and (2) holds since the only possible strict crossings have sum \(3-t\ge1\). This is a limiting contact relation, not a physical example.

[Finite controls](check_gap_contact.py) test crossing surgery and a grid obstruction separately. [Receipt](check_gap_contact.txt). The proof of the continuum threshold and the use of sparse comparisons are written mathematics.
