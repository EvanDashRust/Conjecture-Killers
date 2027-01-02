# Pass 948 — Leviathan: the cheap two-path branch still gives a genuine decreasing cut test and a common physical price gap

The two-class linear fan theorem does not constrain a receiver merely because its largest path is huge: two cheap disjoint transverse paths could exist. Here use the true minimum total two-path packing as a pair of actual rails. Their exterior to an off-rail component gives a short fixed physical placement for each licensed pair of new contacts. This yields a common price gap in the wide-bank case and a genuine smaller connected test with no new degree damage, or an explicit quadratic bound on the original largest path in the absence of high owners. We also record the corresponding zero-packing ordinary-separator descent.

## 1. Two actual rails and placement of their contacts

Use a true two-class open test U with labels A,B, maximum proper cross price P, minimum t, and translated full exterior intervals [l+e_ab,u+e_ab] as in Pass946 (|e_ab|<=sigma, W=u-l, E=u-2l). Suppose there are two vertex-disjoint proper A-B paths Q1,Q2 including distinct actual end labels, of total price F. For definiteness choose the true minimum total price, so neither rail can be shortened by a proper return avoiding the other rail while keeping its actual end labels. The placement argument below needs only their genuine disjointness, not minimality.

Delete the ordinary sites of both rails from U, promoting them to actual exterior labels; keep all old labels. Let Z be any actual component of the remaining ordinary graph with its true incidences. It sees a rail site (possibly an original terminal is also among its labels), since the old U was connected and both rails had ordinary interiors. Distinguish original labels by their old colors; use only **ordinary** rail positions as new labels, not a second copied name at an old endpoint.

Call a pair of actual labels of Z licensed if either at least one is a new rail label, or they are two original labels of opposite colors. Every proper path through Z at a licensed pair can be inserted into one genuine parent A-B path with fixed real flanks of total length f<=F:
* for two points on one rail, take the prefix to the earlier and suffix from the later on that rail;
* for points on different rails, take one rail prefix and the other rail suffix, using either good orientation;
* for an old A label and a rail point use the proper suffix there; for an old B label use the prefix;
* for old opposite colors use no flanks.

The selected flanks are physically disjoint from Z and from each other, with distinct actual parent endpoints. Append the true parent exterior family for those endpoints to close every such path. Thus its actual exterior interval is shifted by e_ab+f, a value between -sigma and F+sigma. Flanks and original exterior paths may include other removed labels of Z, but a proper Z path uses only its two endpoint labels, so the closure is simple. No use of mutually compatible passages inside different owners is presumed.

For ANY specified licensed pair we can choose a real bipartition of all the contacts of Z into two colors that separates the pair and makes every transverse pair licensed with fixed flanks as above. Keep the old colors on old labels. For a specified same-rail pair split that rail in the order between the two points, assigning the earlier prefix to the near side and later suffix to far; assign the other rail wholly to one side. For two different rail labels place their rails on opposite sides. For one old label and one rail label put its rail on the required opposite color. For an old A-B pair put each rail wholly on either one side. In every case any crossing within a single divided rail uses the correct order; two rails can be combined with their respective prefix/suffix. The actual Z vertices retain every old incidence since all removed ordinary rail sites are now labels, and other ordinary components do not touch Z. Thus z'<=z and the ordinary rank decreases strictly, with no new damage or artificial identification. Every new transverse bank is a true translation of the same original interval, shifting it by e_ab+f as above. This is a new valid two-class state of Pass947 if its other hypotheses are met.

## 2. A common forbidden interval for all licensed prices

Let T be the first dyadic at or above t+l, so original avoidance gives T>t+u and g=T-(t+u)<t-E (the signed E need not be positive). A licensed proper path of price x would give the old forbidden power if
```
                      x+f+e_ab+l <= T <= x+f+e_ab+u.
```
Taking the **intersection** of these forbidden intervals over the entire permitted range of physical translation shifts [-sigma,F+sigma], every licensed pair in every component avoids the same integer interval
```
          [ L0 , H0 ] =
          [ T-u+sigma, T-l-F-sigma ]
        = [ t+g+sigma, t+g+W-F-sigma ].
```
When W>=F+2sigma this is a nonempty forbidden interval of width W-F-2sigma. Its endpoints account for both shift signs. This common gap is not a statement that all actual parent endpoint shifts equal either extreme. The shift range comes from actual flanks of size <=F, independent of the remote receiver's order.

Thus if a licensed price exceeds H0, the child cut of §1 either has no low transverse route (D'>H0), or has an actual low price below L0 and a real intermediate forbidden window of precisely this width. In the first case the minimum is large compared with low-rail prices when W dominates F; in the second case the earlier gap and high-owner methods apply to the *same* physical component and its prescribed cut. The actual maximum may be arbitrarily high; we do not replace it by H0 or assume it lies in a bounded ratio.

Same-color pairs of old labels need not themselves have the forbidden interval. They are nevertheless controlled by the largest licensed price M_Z of their component: take a true approach from one new rail label to the open interior of any old same-color proper path, stopping on its first hit. Such an approach exists since Z is connected and meets a rail. The two disjoint tails of the proper path plus this same initial approach give two individual licensed proper paths between that rail label and the two old labels. Their lengths sum to at least the length of the old path, so every old same-color proper price is <=2M_Z. In particular
```
               max of ALL proper prices in Z <= 2 M_Z.
```
No two of these extended tail choices are asserted to be simultaneous.

## 3. Consequence for a genuinely large parent maximum

Any actual parent proper A-B path Q splits at its visits to ordinary rail sites and at its two terminal labels. Each intervening nonempty ordinary excursion off the rails is in one component Z and has a licensed pair of endpoints: at least one endpoint is a rail site unless Q misses the rails entirely, when its two old endpoints have opposite colors. Consecutive rail visits joined directly by an edge may be treated as price-one segments. Because Q is simple, the number of segments is at most one plus the number of ordinary rail sites, which is at most F+1. Consequently if every component's licensed prices are below L0, and L0>=2, then
```
                     P < (F+1) L0 .
```
Using g<t-E gives L0<2t-E+sigma. In the wide-bank cheap-packing regime of Pass946 with F<5t-2E+2sigma, this is an explicit quadratic bound in the actual shortest price and signed shift data. In particular whenever P is above (F+1)L0 and the common gap exists, a genuine smaller child of §1 has a transverse licensed price >H0. It is not enough merely that P/t diverges with t: the quadratic threshold is stated, not hidden.

This is a physical no-additional-damage reduction for the very high maximum branch with cheap disjoint packing. It may yield a child of smaller minimum rather than larger, but it localizes a real high price outside the protected pair of cheap rails and saves the exterior bank. A claim of persistent high ratio on a succession of children needs a further scale argument; otherwise the strict rank decrease is only a finite descent, not a contradiction.

## 4. Zero-packing ordinary separator

If no two vertex-disjoint proper A-B paths exist and both old color classes have at least two used labels, Pass946 gives an ordinary separating vertex j. Every component of U-j has old labels of at most one color. For components with labels, consider their actual proper paths joining a label to j with ordinary interior in that component. Include any direct j-to-label edge as a price-one offer with no ordinary interior. Let d_A,P_A be the least and greatest among all such A-side offers, and d_B,P_B the corresponding B-side offers. All transverse paths pass through j and use different actual components on the two sides; their choices are independent. Hence exactly
```
                     t=d_A+d_B,       P=P_A+P_B.
```
For a nontrivial component on the A side achieving P_A (if the maximum is price one, the side is already bounded), keep j as the sole far label and its original A labels as near. Fix the actual shortest B-side route j-to-b of price d_B, disjoint from the chosen A component. With the original exterior interval from b to each a, it supplies the genuine exterior interval for each proper a-j path of the child, shifted by e_ab+d_B. The child's maximum is P_A, and similarly on the other side. The child chosen on the larger-maximum side carries at least P/2; the added shift is at most t, and no ordinary degree damage occurs (j retained as an exterior label). Its ordinary rank decreases strictly, and its old all-pair bank width survives. Its minimum need not equal the global d_A or d_B if the maximizing component is not the minimizing one; they are not identified here. This supplies the genuine single-separator alternative, not a claim that the ratio P/t is preserved indefinitely.

If one color consists of a single label, failure of label-disjoint two-packing does not imply such an ordinary separator; the single-source fan test is the appropriate replacement. No absolute series-class ceiling follows from these reductions yet. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass948.js) and [receipt](check_pass948.txt) verify actual two-rail placements, new color cuts, exterior interval intersections, maximum half-tail bounds, and separator price arithmetic on physical and integer fixtures.
