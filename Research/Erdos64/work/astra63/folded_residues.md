# Every short completely restored crossing has a compatible pair of terminal prices

30 December 2026 UTC. This supplies the missing arithmetic for [station projection with a whole menu](station_price_gcd.md) when the two-ended region has full internal degrees after its own successful fold. The conclusion is independent of the values of the two station powers provided in advance. In particular a link price divisible by eight no longer needs an extra divisibility hypothesis. The **period** restriction in the application is still present.

## 1. A finite folded lemma

Take distinct x,t,z. A connected nonempty open part U sees all three of these contacts. Keep the interior and its incidences to them, using no edges among them. Assume this is a simple dyadic-free physical graph with all sites of U of degree at least three. Require the comparisons of [the clean lemma](direct_window_powers.md#1-a-clean-piece) and the [exact one-sign construction](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign). These are licensed at every finite order along the growing denial below the one-defect minimum.

Let M be the nonempty menu of lengths between x and t through U, excluding z. Let X and Y be the menus from x and t respectively to z, allowing a visit to the other tip. A choice in either menu is a simple path. Write
\[
             p\in M,\qquad g=\gcd(2p,\{a-p:a\in M\}),\quad
                   g=q u,\quad q=2^{\nu_2(g)},\quad u\text{ odd}.
\]
Here M means a menu only. We claim that
\[
                E=X\ \cup\ (Y+p)\pmod g
\]
has two elements, allowing repetition, whose sum is congruent to an arbitrarily high power of two modulo g. Equivalently the sum is zero modulo q and belongs to the doubling subgroup modulo u. This is an assertion about **two available prices** on one record. Station projection will use different records for their physical appearances.

### Small two-part

For \(g=1,2\), twice any element works. Suppose \(g>2\). The through core F between x,t after removing z contains all incidences at x,t by connectivity of U. Every internal bivalent of F must see z directly or have a whole private component hanging there and seeing z. Otherwise the only joint of such a component would give a one-defect contradiction after possible leaf pruning. In particular the number of bivalents other than x,t is at most the degree of z. The hanging portions taken with the joint and z have full open degrees. They satisfy the physical decoration conditions of [the clean lemma](direct_window_powers.md#1-a-clean-piece). The names of the true labels are unnecessary in this finite step.

If the degree of z is one, F cannot have a nonbridge block, by the [two-spare test](fixed_two_spare_step.md), which would give a change by one or two contrary to g. Thus F is just a path with a single internal site, since there is no direct x,t edge. Now \(M=\{2\}\), \(g=4\). Both X and Y contain the same price c by taking either tip edge and any passage from their common neighbor to z. One of \(2c,2c+2\) is zero modulo four.

If the degree of z is at least two, identify x and z. A common neighbor already supplies price two. Otherwise, if t is a leaf, prune it. Its neighbor is inside U and was full. The merger has degree at least three and at most one other vertex can be deficient. Thus a forced dyadic opens to a power from x to z in the original graph, possibly via t. If \(q\le4\) its double gives the required class. For \(q\ge8\), F has length at least four on every through route because \(q/2\mid p\).

### Projecting a power from within a passage

For a passage of length \(p'\in M\), suppose its position i, counted from x, has an arm of power price c to z, otherwise disjoint from the passage. We allow an arm at a pole if it avoids the other pole. The two approaches on this very passage give
\[
                i+c\in X,\quad p'-i+c\in Y,\qquad
                              c\pm i\in E\pmod g .             \tag{1}
\]
Here \(p'+p\equiv0\bmod g\). If \(q\mid2c\), the two images sum to \(2c\), which repeats as a dyadic modulo g at arbitrarily high exponents. We are done. The same test at x with an arm visiting t may use twice its x price instead.

Suppose no compatible pair exists, thus \(q\ge8\). Every power c in (1) must be at most \(q/4\). In particular there is no eligible D or T offer in [the clean lemma](direct_window_powers.md#1-a-clean-piece), since each would be just such an arm. The through lengths of F are congruent modulo g. That lemma now makes F exact, and when \(q=8\) makes its length at most three, impossible. Hence
\[
            q\ge16,\qquad M=\{p\},\quad g=2p,\quad
                                    p=qu/2 .
\]

### The positive images

Use [exact service](large_gcd_service.md#assigning-the-arms) and choose a route with all **positive** images \(i+c_i\) distinct at the \(p-1\) internal positions. Here are the details of the sign choice. Powers are supplied at all internal sites of the selected route, using either a restoring arm or an unused parallel alternative followed by such an arm. Except for pairs using one unused branch they are private outside z. A collision for private arms would give a real dyadic in the fold, by closing with the intervening rail section. In a parallel decision a collision between the two poles would require that the earlier power minus the later equal the common through length of that decision. An ordered difference of distinct powers has a unique such representation, by its two-adic valuation. Both branches cannot provide that colliding pair of offers. They would give equal powers at the same pole, closing a forbidden dyadic through their disjoint open parts. The two paths from that pole both avoid the opposite one. Their common price is at least two. Thus choose the unused branch avoiding the collision, then make the same choices recursively inside the traversed one. This is [the one-sign rule](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign) with orientation chosen for the positive sign.

We have \(p-1\) different integers in E, all in
\[
                           [2,p-1+q/4].                       \tag{2}
\]
If \(u=1\), then \(q=2p\) and we must avoid opposite pairs modulo \(2p\), including the two self-opposite residues 0 and p. The pair \(1,-1\) is also unavailable since (2) misses both. Thus at most \(p-2\) residues can be used, impossible.

If \(u\ge3\), take R the largest power of two at most p. We have \(p\ge3q/2\), hence \(R\ge q\). At most \(q/4-1\) sites of (2) are unused. Among the \(R-3\) ordered representations \(R=i+(R-i)\) with \(2\le i\le R-2\), both entries are in (2). At most \(2(q/4-1)<R-3\) representations meet a hole. Thus two actual positive images sum to R. This gives the required dyadic class, a contradiction proving the finite lemma.

## 2. Consequence on a rail

Use [the bin scales and privacy conditions](station_projection.md#1-statement). Consider a matching of tip pairs x,t, each with a connected private open physical graph U avoiding the rail and H. Its contacts are x,t and a nonempty subset of H. Retain all the indicated incident edges. They make every open site full. Assume the tests are made below the one-defect minimum in the growing comparison regime. Use no contact-to-contact edge. Assume every proper passage between distinct contacts in this support costs at most \(F/2\). For each crossing menu M between x,t avoiding H, take g as above and require
\[
                       \operatorname{ord}_{\mathrm{odd}(g)}(2)
                                      \le(\log_2 B)^{.1}.       \tag{3}
\]
Then the count is less than
\[
                              m/F+O(|H|\log(2m)).              \tag{4}
\]
No power station assumption is required at either tip. Labels in H may lie on the rail.

Identify the H ends to z separately inside each record. A duplicate gives a two-step opening and any new dyadic opens to a power at distinct actual labels. The possible lengths are at most \(O(F)\), by splitting at the visits to x,t. Interior tests use genuine private regions and at most their own two tips. Thus failed tests cost \(O(|H|\log(2m))\) by fixed-power projection. For each successful fold the finite lemma gives a qualifying pair from X,Y, because the internal restorations of F are genuine hanging portions to the single z. A path to z can visit the opposite tip, yet costs at most F by splitting there. Its terminal label is that of its actual final edge. In X and Y choices, possible different labels are allowed because the horizontal comparison uses **different records** for its two arms. A pair of elements of E sums to a same-side or opposite-side residue in [the menu projection with stations](station_price_gcd.md#1-statement), using \(2p\equiv0\bmod g\). Thus the remaining records cost less than \(m/F\), as claimed.

For instance fix the scales of [the cheap exterior alternative](two_power_prefixes.md#completing-the-two-rounds) and apply (4) at d there replaced by \(V_{64}\). Consider just those records with a whole private region as above whose contacts other than x,t are all exterior labels from the common cut. Require that the region includes the two tested prefix offers. The [exterior cost test](cheap_or_occupied.md#1-scope-and-result) and the last paragraph of the two-round calculation bound all proper contact passages by \(2V_{68}\), apart from \(o(m/V_{73})\) losses. This is less than \(F/2=V_{67}/2\). Thus a qualifying bank meeting (3) is negligible at the \(m/V_{74}\) matching scale. **Every fixed maximum crossing price** meets the period condition eventually. So does any bound making the odd part of g no larger than \((\log_2 B)^{.1}\).

This applies in particular to private whole off-rail components with just the two surviving contacts, provided the stated other contacts, price or exterior hypotheses and order comparisons hold. It does not turn the union of two initial prefixes and an arbitrary intervening path into a full region. Unretained branches at the intervening sites can leave precisely the deficits that break the finite lemma. Nor can one infer (3) from the subpower magnitude of a price alone.

The [arithmetic checks](check_folded_residues.py) and [receipt](check_folded_residues.txt) exercise the high-power residue rule, reflected positions and last density count. The principal argument is written.
