# A relative-saving matching with a genuine apex

31 December 2026 UTC. A strengthening of [positive ladders](apex_positive_ladders.md). The changing pair in the matching must now save a substantial part of its **span**, with a logarithmic allowance. We separate the actual deleted vertex from extra contacts that are also used as exterior labels. For these arguments we always start at a longest path.

## 1. Setting

Take a simple dyadic-free graph of physical order \(V<N\), with N the one-defect minimum, infinity allowed. Remove a vertex y. Between two fixed distinct sites use a longest path P in this deletion, with b edges. Write K for its actual terminal savings including zero, \(k=|K|-1,\ q=|3K-K|-1\). Let z count vertices outside y of degree below three before deletion. Use
\[
              L=\lceil\log_2(4+V)\rceil,\qquad
              b\to\infty,\quad V=o(b^2),\quad z=o(b),
              \qquad q\le b^{1-\eta}                            \tag{1}
\]
with any fixed \(0<\eta<1/4\). All small-o estimates are uniform on sequences as stated. A proper passage in a component W off P and y has two distinct feet on P and nonempty open part in W.

As in [positive ladders §2](apex_positive_ladders.md#2-first-exclude-powered-contacts-without-a-fold-involving-y), ignore all chords, components with a low site and those having a power-priced proper passage. This costs \(O(kL+z)=o(b)\) possible assigned positions. The last charge uses one powered pair and a private third arm at a bisection cut. Each remaining W having a P contact has a y incidence. Greedily form S of size \(O(k)\) by adding five unmarked feet at a time in one W until no W has five feet outside S. Here unmarked in that selection means not yet in S. This uses just the [tree charge](linear_terminal_unbounded.md#1-statement). Call the feet outside S fresh.

**Claim.** There are at least \(b/L^{30}\) different remaining W with a pair of fresh feet each, pairwise disjoint as pairs of sites, and a proper passage of price at most
\[
                              (1-L^{-100})s                      \tag{2}
\]
at each such pair of span s. Their other contacts need not be disjoint.

## 2. Extra labels and a tripod test

At any stage J contains y and a set of P labels. Here fresh means outside J. A label fold at W keeps W with all incidences there, retains the fresh feet individually and identifies only the J ends at one new vertex. Among tests in distinct W with pairwise disjoint fresh sets only \(O(|J|L)\) folds fail: each duplicate or new dyadic gives a power between distinct J sites, possibly through fresh feet. At one price the graph of openings is simple and dyadic-free by doubling and lifting, and therefore has at most \(2|J|\) edges by the order comparison.

Here is a second charge. In each of some distinct W take two fresh feet x and u, with these pairs mutually vertex-disjoint. Suppose a proper x,u passage has an arm from an internal site to a **third P foot** \(h\in J\), of power length p. The arm meets the passage only at its start and otherwise stays in W up to its final edge. The number of such W is
\[
                              O(|J|L+qL^2).                     \tag{3}
\]
Require no bound on the degree of any repeated h. In particular an arm opening to such a label after a successful fold can be tested here. It is a different matter from an arm opening to y.

For the proof bisect the ordered P sites recursively into consecutive balanced halves. Write \(x<u\) in P coordinates and let I be the least cell containing x,u. All witnesses used at a particular node are actual tripods, including the two portions of their proper path. A local test on I uses just the P interval and the designated witnesses with all tips in I. Its savings \(K_I\) include zero. At a common bisection depth the numbers \(q_I=|3K_I-K_I|-1\) sum to at most q, by independent substitution. We can charge the following cases separately.

* If h lies in I, suppose it is in the half containing x. Scan sources u in order in the other half, reflected so that the targets in \(\{x,h\}\) are later along the axis. Whenever the current largest target exceeds a prior minimum target, their two single savings minus the reversal saving give twice the gap from the current source to that minimum. These strictly decreasing positive signatures cost \(q_I\) cases, since the distinct sources belong to different W. After those cases are dropped the target intervals are weakly ordered in reverse. Each actual h occurs at most twice since the target intervals have positive length. Thus we pay also \(O(|J|)\) per depth. Reflect for h in the other half.
* Otherwise use the least cell containing all three feet. Now h lies by itself across its middle cut. For \(h<x<u\) use just the nearer x as source, with the scan oriented from right to left. Violating sources cost \(q_I\) again. In the remaining list the separations \(x-h\) are strictly decreasing. The savings on the three paths to the tips satisfy
\[
                  s_{xh}+s_{uh}-s_{xu}=2(x-h)-2p.
\]
This is positive since the x,h passage includes a positive leg in addition to p and costs at most its span. For each power p these signatures are distinct, in \(3K_I-K_I\). There are \(O(L)\) powers. Reflect when h is beyond u.

This proves (3) on summing the depths. No simultaneous use of the three passages in one W was made.

## 3. Consequences of denying (2)

Take a maximum matching as in the claim and suppose it has size below \(b/L^{30}\). Start J with S, y and **all feet** of its members, so \(|J|=O(k+1+b/L^{30})\). Ignore these selected members. Every other component has at most four fresh feet. All its proper passages at fresh pairs cost at least \((1-L^{-100})\) times their respective P spans by maximality.

At a component with fresh feet, call the test bad if its label fold fails or a tripod of (3) exists using two of its fresh feet. In the list of bad tests take a maximal subfamily with disjoint fresh sets. This costs \(O(|J|L+qL^2)\) members by §2. Set aside the **good** components as permanently accepted, with their present fresh sets and their individual comparisons. Enlarge J by all fresh feet of the selected bad tests and continue on just the bad components from this round. Each of these loses at least one fresh foot, by maximality. Thus after four rounds each unaccepted component has no fresh feet. The final J has size \(o(b)\) by (1). Components that lost all their fresh feet need no further test.

Every accepted component uses only its **own** successful fold and unfolds the actual routes separately. In particular no new label is added to a previously accepted fold. The vertices put into J at later stages are not deleted from P.

Assign each interior P position outside the final J, the original low sites and the ignored contact positions to either a direct y edge or one remaining W incident to it. Every assigned W was accepted at some stage and the assignment site is fresh for that test. There are \(b-o(b)\) assignments and at most four per W. Denote the closed P hull of a W's fresh sites in its accepted test by I and its length by s, including s zero at a singleton.

**Short hulls.** If \(s<L^{90}\) every proper passage at a fresh pair has its exact span as price, by integrality. There are at most two fresh feet by the three-leaf argument. Use [positive ladders §3](apex_positive_ladders.md#3-if-the-matching-is-small) on these successful folds. With one fresh foot there is a proper power to y. With two there are offers at both feet or two different powers at one of them, each avoiding the other foot. That argument uses only constant positive through price at least three, full internal stars before dropping the folded label, and the strict order. The single-power pair had already been excluded at the original P contacts. In particular every power just obtained reaches y, since an opening to any other J site would have been a powered proper P return.

**Long hulls.** Fix an accepted W of growing s with extreme fresh sites x,u. In the graph with only x,u retained as ordinary contacts, take a longest proper passage R. It costs \(s'\in[(1-L^{-100})s,s]\). Discard every component outside R in W seeing one of the other fresh contacts. Also remove their direct incidences to R. Charge the losses on R by \(O(1+L^{-100}s)\) marks. Indeed from such an affected internal index i there is a path of length w to an extra fresh contact j, meeting R only at i. Measure j from x. By longestness of P,
\[
                   i+w\le j,\qquad s'-i+w\le s-j.
\]
Thus i lies in an interval of length at most \(s-s'\) for each j, of which there are at most two. Count both terminals as marks as well. Retain the folded incidences to the single temporary vertex, but do not use this vertex for the ordinary x,u measurement.

The remaining x,u core has maximum \(s'\) and variation at most \(L^{-100}s\). Off its marked sites and joints charged to discarded marked parts its internal bivalents have private full decorations to the folded label as in [apex tiles §3](apex_tiles.md#3-width-modulus-and-a-compatible-station-in-a-good-bin). These give the [near-total service construction](narrow_decorations.md#2-a-path-with-near-total-service). Hence there is a route of length in \([(1-L^{-100})s,s]\) with powers to the folded label at all but \(o(s)\) positions, uniformly for these growing s. There are at most matched-pair conflicts among offers, missing the route after their start. We can omit both terminal positions. Every such arm unfolds to y. Indeed an arm to a P label, together with the route and its internal start, would give the forbidden test (3) for this accepted W. All open supports stay in W.

## 4. Installing long alternatives simultaneously

Choose j in \(\{1,\ldots,40\}\) so the number of assignments with spans in \([L^{2j},L^{2j+1})\) is at most \((b+1)/40\). Ignore those assignments. Use the short treatment below the range and the long treatment above it. Select a subcover of the union of the long closed hulls, minimal by inclusion. In increasing left-end order the right ends strictly increase. No three selected hulls have a common point, or a middle hull could be omitted. Their length sum is therefore at most \(2b\).

Use the long routes just obtained for every selected member. If two consecutive hulls have positive overlap, the sum of their savings pays at least twice that overlap by the physical two-return reversal and longestness of P. Their endpoints interlace strictly and the interiors are in different W. The sum of all overlap lengths is \(O(L^{-100}b)\). The number of selected hulls is \(O(b/L^{2j+1})\).

Make a new path by going along the selected alternatives in order, traversing the P gaps between their ends forwards when disjoint and backwards on each overlap. Keep the initial and final P portions. A shared endpoint uses a trivial connection. The P connecting segments are disjoint since no point is triply covered and both endpoint lists strictly increase. Every new open alternative is private and misses P, giving a genuine simple path. Its length is \(b-o(b)\), bounded also by b. All but \(o(b)\) positions on its long alternatives have the actual y arms of §3. The unserved overlap positions cost \(o(b)\).

Outside the covered ranges use the assigned direct y edges and the short powers. Omit sites within \(L^{2j}+1\) of the selected hull endpoints to ensure that any new short-power start remains on the path. This costs \(O(b/L)\) sites. If just one assignment of a short W survives, take one offered power. If two survive take both. There is no joint demand on the two offers within one W. They and all the direct edges are private off y and the new path, and their starts are counted at their actual coordinates, including possible repetitions.

We have at least \(39b/40-o(b)\) offers, with possible conflicts within disjoint pairs and total open cost \(O(V+b)\). Distinct groups with the same start cannot have equal powers by doubling or simplicity. Keep powers at most \(b/100\) and use the two-image contradiction in [positive ladders §3](apex_positive_ladders.md#3-if-the-matching-is-small). We lose only \(o(b)\) offers by (1) and would place at least \(3(39b/40-o(b))/2\) distinct integers in an interval of length at most \(1.08b\). This is impossible and proves (2).
