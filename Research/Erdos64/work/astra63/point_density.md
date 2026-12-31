# A stronger bound for one- and two-step reaches to actual points

31 December 2026 UTC. This is the version needed after selecting a simple path containing many of the rungs in an arbitrary permutation. It uses [the repeated-profile calculation](sparse_reachers.md), a weighted variant of [the protected-bin proof](point_core_cut.md) and [the same large-order contradiction](point_label_projection.md#4-passing-to-small-order). No relation between ambient order and bin size is assumed.

## 1. Statement

Take t disjoint ordinary path bins of at most B sites, and K point labels off all bins. Each link has price one or two between an ordinary site and an actual point. All ordinary contacts are distinct. Links miss every bin and point internally, with private open parts. Use each bin,point pair at most once. The union is simple and dyadic-free. We claim
\[
                                 m\ll tB^{.70}+K B^{51}           \tag{1}
\]
for the number m of links. The larger exponent on the point term permits an exponent strictly less than \(.95\cdot.75/1.01\) on the ordinary term. All constants are absolute and B may be taken sufficiently large.

Give each ordinary bin weight one and each point weight \(b=B^{50}\). Let F be an induced subsystem of least order with total weight \(W\ge400b\) and
\[
         |E(F)|\ge d\big(2(W-100b)-f(W)\big),\quad
         d=B^{.70},\quad f(x)=x/\log_2(2x),                     \tag{2}
\]
where edges refer to the simple bipartite graph on bins and points. Such a system exists in a denial of (1), since fewer than 400 points already give at most 400 edges per bin. In particular \(W>401b\), since otherwise each bin still has degree at most 401. Every vertex has degree exceeding d times its weight by single deletion. Put \(u=|V(F)|\), so \(u\le W\le bu\).

If \(\log_2 u\le B^2\), apply [the short arm estimate (1)](sparse_reachers.md#1-statement) at \(P=2\), one interval per bin. The resulting count on F is
\[
               O(B^{2/3}\#\mathrm{ordinary}+B^{37}\#\mathrm{points})
                                =o(dW),
\]
impossible. Thus \(\log_2 u>B^2\). Put \(R=B^{60}\lceil\log_2(2u)\rceil\). In particular \(u\ge R^{4000}\) for large B.

## 2. Few incidences to a small set of names

For every fixed C and every set D of points of size at most \(\exp((\log(2R))^C)\), the number of links into D is \(o(ud)\). Indeed a contrary subsequence with \(\Omega(ud)\) links gives \(\Omega(ud/B)\) ordinary bins each with \(\Omega(d)\) such links, by the ordinary contact cap. At each keep a list with common power price p and coordinates of one residue modulo p, losing a constant factor. There are at most \((4B(1+|D|))^{O(B)}=u^{o(1)}\) different lists including their actual names and coordinates. Here \(B\le\sqrt{\log_2 u}\).

Thus at least B different bins repeat one list of more than \(256B^{2/3}\) names. In any cyclic order on a subset of this list, each transition can use a different bin to realize its price \(2p+\text{coordinate gap}\). The [alternating quartets](sparse_reachers.md#4-rearranging-the-visits-of-thick-pairs) give a simple dyadic, as in the link case of [the profile proof](point_label_projection.md#3-correcting-a-repeated-price-on-one-i-interval). This proves the count.

## 3. Shrinking the unprotected sets

For any subset X of F write \(x=|X|,\ w=w(X)\), \(y=|\partial_F X|\), \(l=w(\partial_F X)\). For \(w\le W/2\) and \(l\le w/2\) we have
\[
     2(l-100b)>f(w+l)+f(W-w)-f(W)
                         \gtrsim w/\log_2^2(2W).
\]
Use the two proper induced systems on X with its neighbors and the complement of X. Every vertex has neighbors of weight at least db by the bipartite degrees, so both systems are above the cutoff. This also forbids separation by at most 100 deleted vertices. On the lighter side the closed neighborhood weighs at least db, hence \(l\le100b\) would imply \(l\le w/2\), contrary to the display.

We obtain unweighted expansion at least \(c/(b\log^2(2W))\). For \(x\le u/2\) use the preceding bound directly if \(w\le W/2\). Otherwise, assuming \(y<x/2\), use it on the set outside X and its boundary, of order at least \(x/2\), weight at most \(W/2\), and with no larger boundary. When \(x\le\sqrt u\), \(w\le b\sqrt u\) and \(\log b=o(\log u)\), the sharper comparison as in [the previous (7)](point_core_cut.md#3-reducing-the-number-of-sites-in-the-small-sides) gives
\[
                           y\ge x/(10 b\log_2(2bx)).              \tag{3}
\]

Subdivide every link by its own auxiliary record vertex to form I. The same partition of the two sides by bins and boundary as [before](point_core_cut.md#2-expansion) gives expansion at least \(c'/R^4\) in I. The size bound on records uses the degree cap B at ordinary bins only. Removing up to twelve incidence vertices cannot separate surviving bins. As in the earlier protection proof, consider an induced E in I with comparable expansion and \(O(R^{504})\) vertices missing.

Use exactly the unprotected sets \(W_v\) and exterior D of [that proof](point_core_cut.md#3-reducing-the-number-of-sites-in-the-small-sides). Each \(W_v\) has at most \(C_0R^4\) sites, and all its neighbors in F lie in D or in a set \(L_v\) of size at most 36, apart from internal neighbors. Close every D under inclusion of all point neighbors of ordinary bins in D. Its initial order is \(O(R^{505})\). For the first reduction take
\[
                              s=\lceil10^8 B^{60}\log_2(2R)\rceil .
\]
Greedily choose sets contributing at least s sites outside D and the previous union. As before \(\lceil R^{600}\rceil\) selections would violate (3) on the union outside D, of order between \(s\lceil R^{600}\rceil\) and \(C_0R^4\lceil R^{600}\rceil\) with boundary at most \(O(R^{505})+36\lceil R^{600}\rceil\). Enlarge D by that union and close it. All residual sets have fewer than s vertices each.

While \(s>B^{140}\), repeat the smaller reductions of the cited proof, with \(s'=\lceil\sqrt{s}\rceil,\ l'=\lceil(Bs)^3\rceil\). Their needed comparison now follows from \(s'\gg b\log_2(2Bsl')\) with ratio tending to infinity. In detail each residual set has at most \(3B(s+36)\) neighbors within D by closure. Group by these actual neighbor lists. In each class we can choose fewer than \(l'\) sets adding at least \(s'\) new sites within the class, since their union would violate (3), having order at least \(l's'\), at most \(sl'\le\sqrt u\), and boundary at most \(3B(s+36)+36l'\). After processing all classes, enlarge D by the chosen unions, close it and replace s by \(s'\).

The same size estimate
\[
           \log(2+|D_{\rm new}|)\le (Bs)^5\log(2+|D|)
\]
applies. If even the first s exceeds \(B^{140}\), its definition implies \(B^{80}\le 2\cdot10^8\log_2(2R)\), so this first s is at most \((\log(2R))^3\) for large B. Thus the same geometric estimate on the successive logarithms applies. When the initial s is smaller only the first polynomial enlargement is needed. In both cases we end with \(|D|\le\exp((\log(2R))^{500})\) and all residual sets of size at most \(B^{140}\).

## 4. Payment even for intersecting small sets

Let X be the union of all \(W_v-D\) at the end. Order these sets arbitrarily. Give each vertex in X to the first set containing it, forming disjoint groups of order at most \(B^{140}\). Their within-group edges number \(o(d)\,w(X)\) in all by the private arm estimate with \(P=2\) used separately on the groups. Each coefficient is \(O(B^{2/3})\) on ordinary bins and \(O(B^9\log^{14}(2B))\) on points, uniformly \(o(d)\) and \(o(db)\).

For edges between groups charge the earlier endpoint. The later endpoint lay outside that earlier set and outside D, so it was among the at most 36 sites of its \(L_v\). The same argument applies to every edge from X to the outside of \(X\cup D\). Both counts combined cost at most \(36|X|\) by simplicity of F. All edges at D cost \(o(ud)\) by §2 and the ordinary degree cap. Since the degree sum on X exceeds \(dw(X)\), we get \(w(X)=o(u)\) and the number of edges at X is \(o(du)\). These are the required charges on all unprotected and missing bins.

Apply the large-order contradiction of [point projection §4](point_label_projection.md#4-passing-to-small-order) for a power link. The number of central candidates before the flank trimmings is at least \(dW-o(du)\); the number lost to flanks is \(O(u)\) by pair multiplicity one. Use the present R in the routing estimates. Every bin or record has the same size and price allowances as in that argument. We have checked expansion, integrity under twelve deletions, protection and size for exactly those inputs. A point is still a single site on any lifted simple circuit. The contradiction proves (1).
