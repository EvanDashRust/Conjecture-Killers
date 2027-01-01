# Four separated contacts force rank one outside a light interval

1 January 2027 UTC. A finite consequence of a missing signed interval. The four-contact test does not require the geodesic to be a rail of a separate theta. Both nested and interlaced pairs work. The length qualification applies to actual physical prices.

## 1. A three-cycle identity

Use a simple graph T with positive integer prices and a simple path P. Suppose the price of P is at most \(B/2\). Choose four different sites in order at coordinates \(a<b<c<d\). Suppose two vertex-disjoint P-ears connect the first two sites to the last two, in either matching. Their interiors miss P. Denote their prices by u,v. The two separate cycles using each ear and its P span, **minus** the single cycle using both ears and just the two outside intervals on P, have signed price
\[
                         2(c-b).
\]
Indeed the two separate spans have summed price \((c-a)+(d-b)\) in the interlaced case and \((d-a)+(c-b)\) in the nested case. Subtract \((b-a)+(d-c)\) in either case. Each cycle is simple since the four ends are distinct and the ears are disjoint. In particular the middle gap does not require an additional expression for either ear, regardless of its number of heavy steps.

Suppose signed offers exclude \([A,B]\), \(0<A<B\), for these three-cycle expressions. It suffices that \(u+v+B/2\) fit into the allowed price test. Then the middle gap is less than \(A/2\). When prescribed x,y passages outside P are rooted at the same physical hub, the four short arms must first be made into disjoint ears to use this particular test. For the single-hub alternative see §3.

## 2. A rank statement and its scope

Choose prefix and suffix intervals of P separated by at least \(A/2\). In an external graph with just the chosen contacts on P and otherwise off P, the rank between these sets is at most one whenever all its simple paths have cost at most \((R-B/2)/2\), where R is the allowed cycle test cutoff. The graph may include extra contacts outside the two sets **only as private copies with no right to reenter P**; the direct statement uses no copies. Indeed two disjoint paths could be trimmed to their last prefix and first suffix contacts. Their interiors avoid the whole P and §1 applies. Thus one site separates the two sets, by Menger with terminal losses allowed.

One application is an old graph represented inside a single working link as in [the local ear calculation](expander_local_ears.md#1-setting-and-prices). Every simple path in that representation costs \(O(t)\) in old minimum prices. Here \(R\) can be \(t\log^{22}(2u)\), so the rank conclusion is unconditional under the signed exclusion. For an unrestricted ambient T it is still true for each two paths having the indicated total price. It would not be valid to deduce an unrestricted vertex cut just from a lack of *short* disjoint paths.

## 3. A common tree

Suppose a tree off P reaches the four sites as distinct leaves, meeting P only at these sites. Price its paths by ordinary edge sums and write \(D_{ij}\) for their lengths in this tree, \(C_{ij}\) for their prices after closing on P, indexing the four sites by \(1,2,3,4\). Assume all the chosen cycles fit the tested range. Each of the three sums
\[
        D_{12}+D_{34},\qquad D_{13}+D_{24},\qquad D_{14}+D_{23}
\]
is maximal at least twice in the sense that the two larger entries coincide. To see this, suppress degree-two sites in the minimal tree on the four leaves. It is a star or two trivalent vertices joined by an edge. In the latter case the smaller sum is the matching on the two sides of that edge. Thus unless \(D_{12}+D_{34}\) is strictly smaller than both others, subtracting \(C_{12}+C_{34}\) from one of the other two cycle sums gives exactly \(2(c-b)\). In particular four distinct arms meeting only at one common hub give the test. No actual use of a hub twice in one cycle is involved.

Consequently if all the successive leaf positions are separated by at least \(A/2\), the tree on any such collection in a window of width \(B/2\) has a forced order. For every four of its leaves the unique pairing into two disjoint tree paths is the consecutive pairing. There can be no vertex of degree four in the tree trimmed to these leaves and with degree-two sites suppressed. Nor can three nonleaf branches leave one internal vertex. Two leaves in each such branch would have to be consecutive as a pair in every four including one from each of the other two branches. Taking the branch whose chosen pair occupies the middle positions after sorting the three disjoint pairs contradicts this. More explicitly, each two chosen two-leaf branches induce two disjoint paths and hence have separated position intervals. The three chosen intervals therefore have a well-defined middle one, and its two leaves lie strictly between the two chosen external leaves, impossible. The tree is thus a path of internal sites with leaves attached in their prescribed order, allowing either order within each terminal pair.

This calculation rules out the naive wheel mechanism for the broad earlier obstruction in [the one-visit argument](expander_rich_class.md#3-why-this-does-not-yet-iterate-the-exponent): when four rim sites are available in a sufficiently short arc but with a large middle displacement, their spoke-closure prices alone suffice, independently of their number of charged units. It does not give a second disjoint path when the exterior has the forced linear order just described.

## 4. An ordered tree spends at every pair

Under the same separation between the m ordered contacts and using at least two, take the paths in the tree between leaves \(1,2\), then \(3,4\), and so on. They are mutually vertex-disjoint by the four-site test: for any two of them the reduced tree groups their ends into the unique disjoint pairing. Their closures on the disjoint portions of P are actual simple cycles. If the consecutive spacings are at least A they must each cost above B by the unsigned one-cycle test. Hence each tree portion costs at least \(B/2\) when the total price on P is at most \(B/2\). In particular the tree alone costs at least \(\lfloor m/2\rfloor B/2\). The same disjoint portions can be substituted together on P as one simple path. The statement also holds for two or three contacts using just the first pair.
