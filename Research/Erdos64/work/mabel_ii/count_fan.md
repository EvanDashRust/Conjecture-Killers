# Simultaneous fans from just one cardinality per arm

1 January 2027 UTC. This note supplies two different estimates for [the single-count ceiling](one_count.md). The first is qualitative at all relative scales below the rail length. The second handles many prices *above* short rail lengths. Its important feature is the absence of a price-scale logarithm in the loss paid at a single bin.

## 1. A finite local estimate

Let the distinct integer positions have diameter at most n, with \(n=O(P)\), \(P\) dyadic. Let \(B_i\subseteq[1,b_i]\), \(P\le b_i<2P\), and \(|B_i|\ge b_i/2-D\), \(D\ge1\). Suppose all forward pair sums with position difference avoid powers of two from four onward. If every suffix already meets the same bound (half its size minus D), then
\[
           \#\text{positions}
              =O\left(D\log^2(2+n/D)\right).          \tag{1}
\]
For \(D\ge n/100\) use spacing. To work with just the total count, as in [short fan §2](short_fan.md#2-the-surplus-and-its-exact-accounting), if any prefix has surplus at least D truncate at the first maximum. The strict suffix count on each height class of dyadic floor \(H\gtrsim D\) costs \(O((1+n/H)\log(2H))\). The new truncated height might be small, so for the total-count hypothesis the resulting bound is
\[
 \boxed{\quad
    \#\text{positions}=O\left(
       D\log^2(2+n/D)+(1+n/D)\log^2(2P)\right).
       \quad}                                                     \tag{2}
\]
For (2) one can and will enlarge D to at least 8 when needed. This pays the stated truncation term.

Each remaining suffix is half full up to \(2D\) by subtracting the prefix upper bound. The sharper dependence on n in the first term follows using [two reflection scales §§2–4](../astra63/two_reflection_scales.md#2-one-interval-of-heights). In its lower half partition into a bounded number of windows of width \(P/8\) and use the actual position diameter n when summing end layers, giving \(O(D\log(2+n/D))\). In the upper half the near-tail class of missing length at most \(16D\) has the same estimate. For missing lengths in \([H,2H)\) with \(H\gtrsim D\), the lower-power test gives \(O(D)\) positions in every \(H/4\) consecutive sites. Thus every center has \(O(D)\) other centers within \(2H\). The upper-power test now gives \(O(D)\) sites per end layer on scales above \(2H\), and the lower test pays the two end strips and all smaller layers. This is \(O(D\log(2+n/H))\). All missing lengths exceeding \(8n\) can be handled together by the lower-power test, since the position diameter then fits the lower-power upper-end requirement. This proves (2). These comparisons of suffixes also work at unoccupied heights b, since only the cardinality and nominal upper endpoints were used.

## 2. Ordered lists with tied labels

For the shared-segment version, assume labels occur in consecutive groups. At position i the menu in (2) is \(B_i=A_i+v_y\) with \(v_y\ge0\) fixed in its label group. Use \(B_i,B_j\) at different labels. At equal labels the unshifted \(A_i,A_j\) avoid dyadics with the same position gap, as when actually turning at y. Suppose \(v_y\le C D\), that the unshifted heights remain comparable to P, and their own counts are half up to \(O(D)\). For our uses it suffices to have \(D=o(P)\). Put
\[
   L_0=\log(2+n/D),\qquad Z_0=(1+n/D)\log^2(2P).
\]
The following upper bound suffices:
\[
                         O_C((D+Z_0^2)L_0^5).                   \tag{3}
\]

To verify it, for positions violating the prefix upper bound use one representative per label in the strict suffix count. There are \(O(Z_0)\) such labels. For each of them every violating position has an unshifted prefix with at least the same surplus, so \(O(Z_0)\) positions per label by the same argument. Thereafter the usable suffix loss is \(O(D)\). A single whole label group costs \(O(D L_0^2+Z_0)\) by (2) on its unshifted menus, subdividing the heights by a bounded number of dyadic classes. In the two guards argument, omit the two entire guard groups **from the list of centers**. All pair comparisons contributing to the colors are now at different labels. Triples of centers may be in one group, since their color contradiction uses only intersections with the two guards. If all entries have one label use its direct bound.

For details of the loss in the upper half of the band, the test on a position window of diameter \(H/4\) now costs \(O(DL_0^2+Z_0)\), allowing two omitted groups. Thus in the upper-power test one center has at most that many neighbors at distance below \(2H\), and the two end strips have the same bound. In any end layer, with t centers, the number of triples excluded for a short separation is \(O(t^2(DL_0^2+Z_0))\). The remaining triples cost \(O(t^2D)\) by the guard colors. Sum over \(O(L_0)\) end layers and \(O(L_0)\) height groups, treating all missing lengths above \(8n\) together. The lower half and the shortest missing tails use just the end-layer bound and the guard loss. This proves (3). All implied constants can include the original fixed height and diameter ratios.

There is also a tied-label version of [the much shorter rail theorem](short_fan.md#1-statement) when \(P/n\to\infty,\ \log^4(2P)=o(n)\), the shifts are \(O(n)\), and the unshifted and shifted menus satisfy its cardinality and fixed-run hypotheses. Indeed (2) there costs \(O(\log^4(2P))\) exceptional sites by taking representatives per label then using the unshifted prefixes. Each single label has \(o(n)\) sites by the untied theorem, splitting the unshifted heights into a bounded number of bands. In the common truncation using a minimum-height entry, omit that entry's whole label group from the remaining centers. For the two guards on the remaining list omit their respective groups as well. The same comparisons now hold since the paired labels in each guard test differ. In the descent only the pairs between guards and interior entries and between the two guards need (3) of that note. Thus the conclusion is still \(o(n)\).

## 3. One count at each independent radius

Take an ordered word of N integer positions and different centers \(x_i\). Allow positive menus \(B_i\subseteq[1,b_i]\), \(b_*\to\infty,\ b_i\le C N\), with just
\[
 |B_i|\ge b_i/2-o(b_i),\qquad
               B_i+B_j+x_j-x_i\text{ misses dyadics for }i<j .              \tag{4}
\]
The number of sites is \(o(N)\).

In each band \(P\le b_i<2P\) the number per P consecutive sites is \(o(P)\) by (2), taking \(D=o(P)\) at least \(P^{3/4}\). Hence the [averaging rule](annulus.md#2-a-local-count-and-an-averaging-rule) applies. Use the interval J of maximum center density subject to the cap \(b_i\le |J|\), exactly as in [many scales §3](many_scales.md#3-obtain-saturation-by-choosing-the-interval-before-the-signs). Write \(N'=|J|\), drop \(o(N')\) positions to keep \(b_i\le H=o(N')\), and form the same right and left unions F and Q of the images \(x_i+B_i,x_i-B_i\). The key change is to apply the averaging rule to the **indicators of these image unions**. On the full right interval at i, F has density at least half up to little-oh by (4). Therefore on *every* subinterval of any fixed positive fractional size the same holds at all but \(o(N')\) centers. Apply the same proof on the left to Q. Decrease the fraction slowly, using trivial loss on smaller subintervals. Thus the two density estimates on the **unions** hold with error \(o(b_i)\) simultaneously on all subintervals of the respective halves at the retained centers.

The retained full right intervals still cover \(N'-o(N')\) sites by the maximum-density property. Use a minimal subcover and assign the new part of each interval in order, as in [the annular proof](annulus.md#3-saturating-the-two-image-sets-despite-the-gap-at-the-center). The estimate just proved is enough on the assigned parts. Thus \(|F|,|Q|\ge N'/2-o(N')\). The translations, partition up to sparse errors, comparison of the two averages and sign contradiction of [many scales §§3–5](many_scales.md#5-contradiction) now apply as written. They need only the two unions, the total counts in (4), and the one-scale sparsity. This proves the result.

It also holds with tied labels, as in [shared stems §2](shared_stems.md#2-ordered-arms), when the unshifted heights are comparable to the shifted ones with shifts negligibly small relative to each, and both have the indicated total counts. Use the ordinary result on each group to remove the members whose heights are bounded relative to its span, leaving spans negligible relative to each retained height. In each band the local bound is now (3), taking D at least \(P^{9/10}\) and at least all shifts and count errors in that band, still \(o(P)\). Finally choose the translating power greater than \(4H\) so no within-group pair is tested. This proves the tied result.
