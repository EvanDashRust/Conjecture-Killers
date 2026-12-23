# Eliminating mixed passages with a two-sided cut

**Claim.** Use foot_phases.md with the physical (9) of weighted_crossing.md also on connected subregions retaining their actual incidences. Then no mixed pair is possible. No second line law or localization of proper passages is used. Merely assuming (9) on the original W without subregions would not license the application here.

## Coordinates

Choose actual feet x,y approximating a mixed pair and divide all positions and lengths by their physical span \(N_0=\Theta(n)\), subtracting the position of x before division. Thus x,y are now 0,1, and the new limiting set F of feet can extend beyond [0,1]. The limiting dyadics are \((1+v)2^{\mathbb Z}\). The proper price sets for x,y converge to \(\{v,1\}\) by Hausdorff continuity from foot_phases.md. Write \(\Delta=1-v>1/2\). For a pair of span H we use either the mixed endpoint rule \(\{vH,H\}\), requiring H a power of two, or the common band
\[
  \max(vH,D-vH)\le p\le\min(H,2D-H)                   \tag{A}
\]
from (4) there. In particular \(p\ge D/2\) with equality only for \(vH=D/2\), and \(p\le D\). For strict increases in H the nonmixed D is nondecreasing. We also use the isolation of mixed endpoints and the fact F contains no interval. Density of isolated points is needed only for the final contradiction.

Choose a longest **proper** x,y ear P in W. Its price tends to 1. Measure coordinates on P by length from x, so the last coordinate is \(1+o(1)\). A replacement between P positions i<j with interior in W using no other P vertices except possibly strictly between i and j costs either
\[
                       j-i+o(1),\qquad j-i-\Delta+o(1).    \tag{B}
\]
Indeed the result is another proper x,y passage. Errors are uniform by convergence to the two-point set. Call a P ear of the second type a shortcut, taking the nearer of the two alternatives to define its type at finite stages.

An approach from an actual foot \(z\ne x,y\) to P hitting its interior first at coordinate s, of price h, gives two prices to x,y respectively \(s+h,1-s+h+o(1)\). When the limiting z lies in [0,1], the two span bounds force h to tend to zero and s to tend to z. The same observation applies to physically different feet converging to x or y.

## Almost all central positions miss components with shortcuts

Fix a compact interval J contained in \((v,\Delta)\) with \(1/2\) in its interior. For a component C of \(W-P\) supporting a shortcut Q with **nonempty** interior in C write a,b for its two positions on P. Then \(a\le v+o(1)\) and \(b\ge\Delta-o(1)\). The contacts in J of **all** such components together have diameter o(1). An empty set is permitted.

Indeed any ear from such a contact s through its C to a or b has respective price \(s-a+o(1)\) or \(b-s+o(1)\) since both spans are strictly below \(\Delta\). Suppose two distinct components have contacts \(s<s'\) separated in the limit. Use the second component from its left shortcut end a' to s', go backwards on P to s, and use the first component from s to its right shortcut end b. As \(a'<s<s'<b\), with the P flanks this gives a simple x,y passage of price \(1+2(s'-s)+o(1)\), impossible.

If both contacts are in the same C use a single Q. From s through C hit its interior first at distance d on Q from a, by an approach of price l. Joining the two Q segments separately gives
\[
             l+d=s-a+o(1),\qquad l+|Q|-d=b-s+o(1).
\]
Hence \(l=\Delta/2+o(1)\) and \(d=s-a-\Delta/2+o(1)\). For two contacts separated in the limit the hits are distinct and the approaches must be disjoint. Otherwise switching at a meeting and erasing loops gives an approach from one contact to the other's prescribed hit, contrary to the same formula. Joining the approaches by the intervening Q segment gives a P ear of price \(\Delta+|s'-s|+o(1)\), contradicting (B). This proves the assertion. On a subsequence all contacts in J of such components accumulate at at most one point \(s_*\).

## A central band and its actual cut

Take a closed interval \(I=[a_0,b_0]\) of positive fixed width with
\[
             I\subset J\cap(1/2,1/2+\eta),\qquad
             I\cap (F\cup\{s_*\})=\varnothing.                 \tag{C}
\]
Here \(\eta>0\) is sufficiently small as established below. This is possible by empty interior and closedness. Require \(b_0-a_0<\Delta\). In W delete the vertices of P outside I. Let V be the connected component containing the P stretch inside I. Its actual outside labels, including all the original line incidences, are of three types.

* Left P labels at coordinate \(i<a_0\), including x if present.
* Right P labels at coordinate \(j>b_0\), including y if present.
* Further labels z which are original feet physically different from x,y.

The ends of the stretch ensure at least one left and one right label. A further label admits a first-hit approach to P in I through V. Thus any limit of such labels is strictly outside [0,1] by the approach observation and (C). No component of \(W-P\) meeting the stretch can support a shortcut, by choice of \(s_*\).

Every proper crossing through V between left i and right j has price
\[
                          j-i+o(1).                          \tag{D}
\]
If it misses the P stretch, use absence of shortcuts in its component of \(W-P\), which has a contact in I since it is inside V. If it visits the stretch first at s and last at u, the respective initial and final pieces cost \(s-i+o(1)\) and \(j-u+o(1)\) by (B), since \(s<\Delta,\ u>v\). Their sum is at least \(j-i-|I|+o(1)\), ruling out the short alternative in (B) for the entire replacement.

For any left i to further z crossing through V of price p put \(\ell=i+p\). This is an actual x,z price by adjoining the P prefix. For each such crossing there are an \(s\in I\), two prices A,B from x,y respectively to z, and a number l satisfying
\[
             A-B=2s-1+o(1),\qquad \ell=A-2l+o(1),
             \qquad 0\le l\le s-i+o(1).                     \tag{E}
\]
If the crossing meets P in V, take its **rightmost position s** on P. The portion from i to s is a valid replacement in (B) since all its internal P contacts lie strictly between its ends. Since \(s-i<\Delta\) its price is \(s-i+o(1)\). The remaining portion s to z meets no P site to the right of s and can be joined to the P suffix from y. Take that price for B, and \(A=\ell,\ l=0\). This handles arbitrary order of the P visits.

Otherwise connect the P stretch to the interior of the crossing by a path in V internally avoiding both, of length l, starting at s. If the initial segment of the crossing up to its hit costs d, then \(d+l=s-i+o(1)\) by (B). Using the connector and the remainder to z together with either side of P gives A and B, establishing (E).

## Strict separation for each further label

There is an \(\eta>0\) such that for every fixed band as in (C), eventually every actual further label z and every two left-to-z crossings p,p' with left endpoints i,i' satisfy, with a uniform positive margin,
\[
                 \ell/2<\ell'-i'/2,\qquad
                 \ell=i+p,\quad \ell'=i'+p'.               \tag{F}
\]
The comparison is separately for each z.

If false, take bands with \(\eta\downarrow0\), and for each fixed band take subsequential limit witnesses of failure up to errors tending to zero. In this first limit \(s,s'>1/2\) strictly, hence \(A>B,\ A'>B'\) by (E). Pass to a second convergent subsequence of the limiting data as the bands approach \(1/2\). The limiting z is external and remains bounded away from 0 and 1, since approaches to I at the first limit have \(s\in J\) and z is already exterior. At this second limit, \(i,i'\le1/2\) and
\[
 \begin{split}
    &A=B,\quad A'=B',\quad A,A'\in{\cal P}(0,z)\cap{\cal P}(1,z),\\
    &A'-1+2i'\le\ell'\le A',\qquad \ell\le A,\qquad
                       2\ell'-i'\le\ell.                  \tag{G}
 \end{split}
\]
Both \(\ell,\ell'\) are in the x,z menu. Menus converge by Hausdorff continuity. If a limiting pair is mixed, its z is isolated, so that pair was the same in the first limit eventually. For nonmixed pairs the dyadics locally stabilize. The two spans to the final z differ by exactly one.

**Both pairs nonmixed.** Denote the dyadics in (A) by \(D_x,D_y\). If \(D_x<D_y\), the first limit already contradicts \(A\le D_x\le D_y/2\le B\). If \(D_x>D_y\), the x span is larger and strictly greater than 1, so \(D_x\ge1+v\). This gives
\[
                2\ell'-i'\ge D_x-1/2>D_y\ge A,
\]
against (G). If both dyadics are D, every common price is at most \(D-1/2\). Indeed with smaller span H the two upper bounds are H and \(2D-H-1\). Then \(\ell'\ge D/2\) forces \(i'=1/2\) and \(\ell'=D/2\) for (G) to hold. Now \(\ell'=A'=B'\) by (G), so both spans would have to equal \(D/(2v)\), impossible.

**Some pair mixed.** Write H for its span, necessarily a power of two. Spans 1 and 2 together are impossible because the two resonant endpoint sets \(\{v,1\},\{2v,2\}\) are disjoint. In particular the pairs cannot both be mixed.

If the nearer pair is mixed then the common price must be H since \(v(H+1)>vH\). For \(H<1\) the farther span \(H+1\) has band \(1+v\), giving \(H\ge1-vH\), impossible as \(H\le1/2\). Thus \(H\ge2\). If x is nearer then \(\ell'\) cannot fall from \(A'=H\) to \(vH\) as the gap \((1-v)H>1\) exceeds the maximum drop in (G). If x is farther its band is \((1+v)H\), hence \(\ell'\ge H-v\). In either case \(2\ell'-i'>H\), a contradiction.

If the farther pair is mixed then \(H\ge4\), and the common price is \(vH\). The nearer band is \((1+v)H/2\), hence
\[
          vH\ge (1+v)H/2-v(H-1),\qquad v\ge H/(3H-2)>1/3 .
\]
Always \(\ell'\ge v(H-1)\), so \(2\ell'-i'>vH\) since \(v(H-2)>1/2\). This proves (F).

## Applying the weighted crossing theorem

Use all left labels as one class, all other labels as the other. Give a left i weight \(\tau i\) and a right j weight \(-\tau j\), with \(\tau\) sufficiently near \(1/2\) from above and \(\tau<1\). For left-to-right crossings of price p, (D) gives uniformly
\[
               p/2+\tau(i-j)<0<p+\tau(i-j)
\]
by the positive fixed width of I. For any further label z, at \(\tau=1/2\) equation (F) is precisely
\[
           \max_{i,p}(p/2+\tau i)<\min_{i,p}(p+\tau i).
\]
The uniform gap persists by boundedness of i. Give z the negative midpoint of these extrema. All weights are bounded, and every crossing in this cut now has half-price plus weights uniformly negative and full price plus weights uniformly positive.

The graph of V with all its actual exterior incidences is physical, dyadic-free and has no deficient sites in V. Its order plus two is within the needed comparison range as \(V\subseteq W\). The label count is \(O(N_0)\). For a length cap on **all** proper passages between different labels, including those of the same class, split at consecutive P visits. Every P-to-P portion is bounded by the length of P by replacement. Each foot-to-first-P portion at an interior P site costs \(O(N_0)\) by adjoining one P flank and using the span bound. If the hit is an end, use the span bound directly. With no visit to P use the direct foot bound. This gives a cap \(O(N_0^2)\) in physical units without any order or degree bound on W.

Finally add constants on the two sides to make costs nonnegative, multiply by \(N_0\), and round. Constants cancel in (9) of weighted_crossing.md on division by \(2N_0\), while the error is \(O(\log(2N_0)/N_0)=o(1)\). This contradicts the strict weighted separation. No mixed pair can exist. As F is nonempty the isolated-point results of foot_phases.md give the desired contradiction.
