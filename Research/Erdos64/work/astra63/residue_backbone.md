# Two successive deletions with the same price divisor

31 December 2026 UTC. This is the extraction half of [the modular joining argument](residue_joining.md). It works with one-defect comparisons, including when a smaller induced region has many already exposed sites. All graphs are finite and simple. All edges have physical length one. The thresholds are asymptotic and unevaluated.

## 1. Two consequences of the construction

Let G be dyadic-free of order at most the [one-defect minimum](terminal_comparison.md) N, allowing infinity. Take one of the following as H, writing n for its order and \(s=\lceil4/\alpha\rceil\), where H has vertex expansion at least \(\alpha\le1\) for subsets of size at most half. Put \(L=\log_2 n,\ T=n^{1/1000}\), using sufficiently large n.

1. H is G, with at most \(n^{.98}\) vertices of degree below three. Assume \(\alpha\ge 1/T\), with no maximum degree bound.
2. H is induced on a least exposed set from [minimum star piece](minimum_star_piece.md) within G, with fixed \(a,\delta\). Use the lower bound \(\alpha\gtrsim_{a,\delta} L^{-2-\delta}\) from Section 2 there. No maximum degree is assumed.

**Conclusion.** In either case n is bounded, in the second case in terms of \(a,\delta\). This excludes the [small joint exception](joint_expander.md) in the first setting by allowing arbitrarily large *individual* price divisors but controlling the divisor common to all abundant prices. The second is under the order comparison and makes no claim of boundedness of all of G just because the least piece has bounded size.

We argue along a contrary growing sequence. In the first case mark the original low sites and in the second mark the vertices E exposed in the test defining H, including low sites. Use E for either set. Eventually in both cases we have \(\alpha^{-1}\le T\) and \(s\le 5T\). In the second case \(|E|=O(n/L^{1+\delta})\). In both cases an unmarked site retains its entire G star in H.

## 2. The robust vertices of one stage

Let \(J=H-K\) be any current induced graph of expansion at least \(\alpha/2\), with \(|K|\le n^{.97}\) and maximum degree at most \(n^{.42}\). Use a giant to mean a component with more than half the vertices before the deletion in question. By [the elementary expansion estimates](expander_entrances.md#2-two-elementary-expansion-facts), a deletion of f sites with \(f=o(\alpha n)\) leaves a giant and all other components together have at most \(2f/\alpha\) vertices.

Call a site robust if it belongs to the giant after deleting any at most two other vertices. The complement of the robust sites is exactly the union of the inclusion-maximal nonempty connected sets U of size at most half of J with at most two exterior neighbors. Each U has at most s sites by expansion. These maximal sets are disjoint and nonadjacent. For two incomparable meeting sets the intersection has at least two distinct neighbors, one in each difference, by connectivity, so submodularity of the exterior boundary gives at most two neighbors for their connected union. For adjacent disjoint sets each spends at least one boundary site in the other. In both cases the union is small enough and contradicts maximality. The exterior neighbors of every such U are therefore robust.

Write R for the robust sites. Link two distinct members of R by a direct edge when present, and also by each maximal U with those two contacts (its poles). A price of this latter link is the length of a simple passage between the poles with open interior in U, using no direct edge. We can have several links with the same ends. Each price is at most \(s+1\). Every simple path between robust sites breaks at successive robust visits into such passages or direct edges. A robust site has at least three different neighbors in this description. Otherwise remove those at most two neighbors. Its component then lies in that site and at most \(n^{.42}\) incident maximal sets, of total size at most \(1+s n^{.42}=o(n)\).

We will repeatedly use a common-price fact. Proper paths of one power length \(D\ge2\) between distinct labels, with disjoint open interiors missing the labels, number at most twice the size of the label set. Two at one pair give a dyadic of length \(2D\). Any dyadic in the simple projection lifts, and the projection when nonempty omits a site of G. Thus it is 2-degenerate by strict comparison. Another fact used with this one is the single merger on a connected open part of full vertices. Keep the part with all boundary incidences and identify all its exterior sites, keeping no edges among the latter. A duplicate or dyadic supplies a power path between distinct actual labels. Otherwise the full interior with this merger, pruning a possible leaf first, is a one-defect contradiction when the comparison order is strict. We use this only on small pieces.

In case 1 we have \(|R|\gtrsim n/(s\log(2s))\). Indeed maximal sets with a mark have total size at most \(s |E|\). The others give one power path each between members of \(R\cup K\), of length at most \(s+1\), by the merger just described. Hence
\[
       n-|K|\le |R|+s|E|+O(s\log(2s)(|R|+|K|)).
\]
In case 2, [shared boundary with two other contacts](folded_boundary_loss.md) shows that apart from \(O(|K|\log^3(2s))\) maximal sets, the order of each is \(O_{a,\delta}(1+|U\cap E|)\). Those with a mark together cost \(O_{a,\delta}(|E|)\) outside this exception. The exceptional total size is \(o(n)\). All remaining sets have bounded size, so the same power projection uses only boundedly many prices and gives \(|R|\gtrsim_{a,\delta} n\). In both cases,
\[
          |R|\ge n^{.997},\qquad |E|=o(|R|).                 \tag{1}
\]

### Many clean independent links

Call a link clean if direct or its open set contains no mark. In case 2 additionally omit all links from the exceptional sets of the preceding bound, and in either case one may omit \(O(n^{.9})\) further links. All these omissions concern only \(o(|R|)\) endpoints, even counting the dirty links, by (1). After these omissions, a matching of at least \(n^{.98}\) links remains for large n. Otherwise the endpoints of a maximal matching are a cover of size at most \(2n^{.98}\). Remove this cover from J. Each surviving robust site not incident with an omitted link is isolated from every other surviving robust site, so its component has size at most \(1+s n^{.42}\). But all nongiant components together have order \(O(n^{.98}/\alpha)=o(|R|)\), impossible. Matching means disjoint true ends. The open sets are automatically disjoint and avoid all robust sites.

## 3. The price divisor

Call an integer p abundant in J if the links admitting that exact price have a matching of size at least \(n^{.55}\), using **all** links here, clean or otherwise. For each other realized price cover its links by the ends of a maximal matching. The union F of the covers has size at most \(2(s+1)n^{.55}\). There are abundant prices by the preceding matching. Write d for their gcd. Then
\[
 \text{every simple path of J avoiding F between robust sites has price divisible by d.}    \tag{2}
\]
This follows by breaking the path at robust visits. In particular all prices of a link whose ends both survive are divisible by d.

**The common divisor is less than 400 in case 1.**

First suppose we are in case 1 and \(d\ge400\). In J take a maximal family of paths between different K labels, open interior in J, disjoint off K, separately at each fixed power of two from two through \(64T\). Here and below such paths include their actual two edges to K in H. Mark the interiors of all the selected paths, at cost \(O(T|K|)\) by projection. Also mark F and E inside J. For every maximal open part of Section 2 containing any mark, mark both its poles if it has two, or its one joint otherwise. The total count of marks is \(O(T|K|+n^{.98}+(s+1)n^{.55})=O(n^{.98})\). The result is that any link with unmarked ends and at least two edges has an entirely unmarked open part. There is no power path of the stated sizes with different K ends and unmarked open interior in J.

In the remaining graph take a simple path of at least \(T^4\) edges. Indeed a depth-first search with smaller maximum stack, stopped with a quarter of J finished, would leave all external neighbors of these finished vertices in the marks and the stack. This contradicts expansion \(\alpha/2\). Trim to \(\lceil T^4\rceil\) edges and drop the initial and final portions before the first and after the last robust hit. At most \(2s\) edges are lost since the maximal open parts are disconnected from one another. Between robust sites the path travels through different whole links, with consecutive links sharing their common terminal. No direct edge occurs by (2). In each link replace its passage by one of maximum length \(\ell\), using the same open part. The result is a simple path of length m at least \(T^4-2s\). Every \(\ell\) is divisible by d, so there are at most \(m/d\) links.

In one such link fold all its K incidences to a single vertex, keeping the two poles separately. Use only edges meeting the open part. A duplicate or a dyadic would open to a power path with different K ends through this part and possibly the poles, of length at most \(s+3<64T\), impossible. Take the bare through core of the link without the folded vertex. Every internal bivalent has a private restoration to that vertex, directly or in a whole hanging part at its joint, since the interior sites have their full stars. A hanging part missing the vertex is impossible by the smaller one-defect comparison with its joint. With no restoration required an unused isolated apex suffices. The through graph with restorations is simple, dyadic-free and of order at most \(s+3<N\). All the through lengths are congruent modulo d. Hence [large-gcd service](large_gcd_service.md#data-and-conclusion) on the chosen maximum passage supplies power routes at all but at most \(100\ell/d\) interior positions. Their lengths are at most \(s+2\). They meet the passage only at their own stations, hence avoid the two poles, and are private off the common end except for possible conflicts within disjoint pairs.

Restore the final edge of each power route at its actual K label. The same privacy off K holds between links, since the internal sites of the different links are disjoint and the passage visits every shared pole. We therefore have at least \(m-101m/d\) served sites on one path. Give each such position i with power price \(Q_i\) two integer images
\[
                     i+Q_i,\qquad i-Q_i+C,
\]
where C is the first power at least \(16T\). They differ and lie in \([0,m+C]\). A collision of like signs at different positions gives, by using the two corresponding arms and their intervening segment, a price twice the larger power. A mixed collision gives C because \(C>Q_i+Q_j\). These are dyadics of size at most \(64T\). Except for a designated conflict pair the path is simple at distinct K ends and the cycle is simple at coincident ends. The former contradicts the markings and the latter dyadic avoidance. Within a conflict pair at most one image is lost since the two images at one site sum to \(2i+C\). Thus
\[
              \tfrac32(m-101m/d)\le m+C+1,
\]
impossible for \(d\ge400\) since \(C=O(T)=o(m)\). The assembled length m need not be a through maximum in J. Only the separate links were maximized.

In case 2 the clean matching of Section 2 already gives \(d=O_{a,\delta}(1)\), since we may omit links hitting F and the remaining clean links all have bounded price. No depth-first assertion involving the larger E is needed. In that case only, decrease T from the outset to \(n^\tau\), with any sufficiently small fixed \(\tau>0\) as specified in Section 4. Then \(1/\alpha=o(T)\) still holds.

## 4. Consecutive stages

The number of edges of H is at most \(3n\): remove an arbitrary site, then the strict one-defect comparison excludes a nonempty subgraph of minimum degree three in what remains. Start by omitting all sites of H of degree above \(n^{.42}\), at most \(6n^{.58}\), and prune from H to expansion \(\alpha/2\) by [the pruning proof](expander_entrances.md#2-two-elementary-expansion-facts). Here and below prune afresh from H with the full list of current omissions. In that proof the size condition used for an initial deletion f is \(2(f+2f/\alpha)/\alpha=o(n)\), which holds throughout. The additional loss is at most \(2f/\alpha\).

At a current J take the following further omissions. For each power from two to \(T^{40}\), greedily take a maximal family of paths of that exact length between distinct sites of K with disjoint open interiors in J. Add their open interiors to the omissions. Their total order is \(O(|K|T^{40})\) by the fixed-price projection. Also add F, retaining all previous omissions. Prune again from H, obtaining \(J'=H-K'\). Thus
\[
             |K'|\le(1+2/\alpha)\big(C |K|T^{40}
                                             +2(s+1)n^{.55}\big).   \tag{3}
\]
Now **no** power path of the tested lengths has distinct K ends and open interior in J'. A closing at the same K site giving a simple dyadic is prohibited by G itself.

Each robust site in J' was robust in J. A small side separated in J by at most two vertices could only shrink after further deletion, with surviving separators still sufficient. Therefore (2) shows that the next divisor \(d'\) is a multiple of d, since every link price in J' uses an old robust-to-robust path avoiding F. Stop at \(d'=d\). Every nonfinal increase is at least a doubling, so at most nine transitions are needed in case 1 by \(d<400\). The bound \(|K|\le n^{.97}\) never fails. The initial deletion and pruning cost at most \(n^{.583}\), and (3) gives \(|K'|\le T^{42}\max\{|K|,n^{.552}\}\) for large n. Thus the size after nine transitions is at most \(n^{.583+.378}\). In case 2 take a fixed bound \(d\le D_0(a,\delta)\) from Section 3 and choose \(0<\tau\le1/1000\) with \(42\tau(1+\lceil\log_2(2D_0)\rceil)\le .378\). The same calculation now holds through all the required transitions. This is not circular: the case 2 link bound uses only fixed \(a,\delta\), the order guard \(n^{.97}\) and the polylogarithmic bound on s there. In both cases \(2^{2d}\le T\) eventually. We now have two stages J,J' and a common d satisfying (2), the power path exclusion and all size and expansion bounds. We use these fixed graphs for the rest of the proof.

## 5. Old links with access after the second pruning

Only \(d>1\) needs this section. The new abundant prices will implement changes by multiples of \(2d\). We find real arms to K, inside old links, to determine the residue. Full stars are used on these old links, **not** on a prematurely trimmed part of one.

In J' take inclusion-maximal nonempty connected sets V of size at most half with just one exterior neighbor z. They are disjoint and nonadjacent as in Section 2 and have size at most s. Call such a V bad if it contains an E site or has at least three edges to K'. The total size of the bad sets is \(o(|R|)\).

For the sets containing E, use \(s|E|\) in case 1 and [the two-contact estimate](folded_boundary_loss.md) at K' in case 2, giving a bound
\[
                   O_{a,\delta}(|E|+s|K'|\log^3(2s))
\]
in that case. For a remaining bad set V retain V with all its original incidences to z and K', merging K' only. A duplicate gives a two-edge opening. Otherwise the new vertex is full since it sees at least three edges. Only z can be low. After pruning it if a leaf, the strict one-defect comparison supplies a dyadic, which must open between different K' labels. Its open portion can involve z. Choosing one set per z gives disjoint interiors since the joints are outside all the maximal sets. Hence there are \(O(|K'|\log(2s))\) such z. Now merge **both** K' and all these joints for the individual test on each V, keeping only incidences to V. By the single merger argument obtain paths with open interiors in the separate V's. The number of these sets is \(O(|K'|\log^2(2s))\), which proves the claim. All folds here are strictly below N by their small size.

Call an old robust site good if it survives in J', is outside all bad sets and is not their exterior neighbor. Also exclude any site incident in J with a maximal open two-neighbor set containing a member of E or meeting \(K'-K\) internally. In case 2 exclude those incident with exceptional sets from Section 2. These exclusions cost \(o(|R|)\) sites in total, since each marked or hit open set costs just two poles. In particular any old link starting at a good site has intact interior if it has an interior at all. Its far pole can still have been deleted.

Take an old link between a good site a and a surviving site b. There are at least \(n^{.98}\) such links forming a matching. To see this, if the matching were smaller delete its ends and \(K'-K\) in J. Every remaining good site would be isolated from the rest of R there. This contradicts (1) and the giant argument of Section 2. Direct edges between surviving robust sites are impossible by \(d>1\) and (2). The selected links have clean open sets U and all prices divisible by d. Each has a successful fold of K with the poles kept distinct, as in Section 3, now by the path exclusion between K labels with interior in J'. There is at least one edge from U to K. Indeed without one all interior degrees are full in the link. After trimming terminal leaves the [ordinary unit change](spare_unit.md) rules out the congruence, and the two terminals cannot coalesce under trimming. More explicitly, if both leaves had the same inward neighbor, that site would be the only possible low one in U and could be pruned as necessary. The singleton case would itself lack degree. If there is no trimming the same unit theorem applies directly.

### When there are at least two edges from U to K

Both endpoints a,b retain the following property. After deleting any at most one other vertex of J', each surviving endpoint is in the giant or the deleted vertex is **inside U**. We require the assertion only with deletions outside U, including the opposite pole. Indeed otherwise the small component containing the surviving pole also contains the whole of U. Enlarge it to a maximal V behind one neighbor. That V cannot be bad: if it contains a it is excluded, and if it contains b and U but misses a then a is its exterior neighbor. Yet V must have an incidence to \(K'-K\). Without one, its single exterior neighbor in J' would already separate the old robust site in J. Together with the two K edges from U this makes V bad, a contradiction.

### When there is just one edge from U to K

In the bare a,b through core there is at most one interior bivalent. Indeed any part hanging off this core must use the single K edge or give a smaller one-defect graph with its joint, and such a hanging part accounts for the only possible degree loss instead of the interior end of the K edge. A nonbridge block would give a unit change by [one spare](spare_unit.md) applied at its two transit sites. Hence the core is a path of two edges \(a,w,b\), with \(d=2\). There is a whole arm from w to a K site, direct or a genuine decoration through the one hanging part. From a there is an **even** arm cost c, using the edge aw. For a direct final edge take two. A nonbare decoration has both parities by its ordinary block chain with true leads. In particular \(2c\) is zero modulo \(2d=4\).

Here we need only one escape at a after deleting b in J'. If this fails, a and U lie in a maximal V behind one neighbor, necessarily b as U sees b. All old connecting links from a have intact open parts and clean interior by goodness. Use two further old links from a with different opposite poles other than b, possible by the three-neighbor assertion of Section 2. Each contributes an additional K' incidence from V. Indeed an open part on either of these links is in V because it is connected to a without b. If the other pole was deleted there is an edge to that deleted site. If it survives the link is nonbare and has a K incidence by exactly the argument above. A direct edge can only go to a deleted site. These are distinct incidences from those of U. Thus V is bad, impossible.

## 6. Residues for the endpoints

For a two-access link of Section 5 take its old passage menu M, \(p\in M\), and
\[
                 g=\gcd(2d,\{m-p:m\in M\})\in\{d,2d\}.
\]
Apply [the finite folded lemma](folded_residues.md#1-a-finite-folded-lemma) to U with poles a,b and the folded K ends. Its interior is connected, sees all three sites, has full stars and is simple dyadic-free after this particular fold. Its comparison graphs have the small-piece order license. The lemma's modulus is divisible by g since \(d\mid p\). It gives two available arms, which may use different terminals, with real costs \(c_1,c_2\) and roles \(\sigma_1,\sigma_2\) equal to 0 at a and 1 at b. Each uses only the indicated poles and U before its actual last edge to K. Internal visits to the opposite pole are allowed. Their signed sum
\[
                     c_1+c_2+(\sigma_1+\sigma_2)p                 \tag{4}
\]
agrees modulo g with arbitrarily high powers of two. For \(g=d\) also keep \(p'\in M\) with \(p'-p\equiv d\bmod 2d\). It exists by the definition of g. For a single-access link take \(g=2d=4,p=2\), the even c for both costs and both roles 0.

Keep a common type (one or two accesses), p, g, possible \(p'\), both costs and both roles. This thinning costs \(O((s+2)^4)\), since every displayed actual path has length at most \(s+2\). Thus we still have at least \(n^{.96}\) links with disjoint supports. **Do not include the actual K labels in the thinning.** We will use each arm at its actual exit. They are used in separate links, on an otherwise K-free path.

## 7. Resistance to the small final deletions

In the [joining step](residue_joining.md), at each support selection use a working graph \(J''\) induced in J', omitting at most \(T^{90}\) sites of J', with expansion at least \(\alpha/4\). For an abundant price in J' keep a fixed matching of at least \(n^{.55}\) links there. All but \(o(n^{.55})\) of that matching are still intact with both ends robust in \(J''\). A hit costs at most one member per deleted site. A formerly robust vertex that survives but loses robustness lies in a maximal small side in \(J''\) with at most two exterior neighbors. That side has order at most \(8/\alpha\), and it has an edge in J' to some newly omitted vertex, or it would already have been separated by the same at most two sites. The sides are disjoint. Hence the losses cost
\[
                 O(T^{90} n^{.42}/\alpha)=o(n^{.55}).
\]

The same conclusion holds for the required accesses on the old links of Section 6, with their weaker one-deletion tests. In detail, discard any link meeting a new omission. If a prescribed deletion (outside U in the two-access case, just b in the single-access case) makes a required endpoint miss the giant in \(J''\), it lies in a small component after that deletion. Since it was in the corresponding giant of J', this component sees a newly omitted vertex. The maximal small one-neighbor side containing it has the same property. Disjointness and the same count apply. We may therefore choose any fixed number of old links and up to \(T^{34}\) new supports in sequence as required there, always excluding the earlier choices. The matching is used for counting losses; spatial separation in the construction is enforced by the new omissions, not presumed from equality of prices.


## 8. Finite checks and scope

The [extraction controls](check_residue_backbone.py) and [receipt](check_residue_backbone.txt) check nested robust sets, path divisibility and the two-image calculation on synthetic data. The [joining controls](check_residue_joining.py) and [receipt](check_residue_joining.txt) exercise the subsequent arithmetic. These do not constitute a formal verification of the asymptotic estimates, the cited graph results or the full construction. The argument assumes the one-defect order qualification throughout.
