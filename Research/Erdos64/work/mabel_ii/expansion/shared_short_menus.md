# Short donor menus of bounded difference gcd

2 January 2027 UTC. Use the [one-price middle-position argument](shared_plain_donors.md), [bounded correction](shared_edit_reserve.md) and [cycle-tip calculation](expander_cycle_tips.md). The initial approach can have variable subpower prices and no consecutive pair. Only a fixed upper bound on its **positive difference gcd** is needed.

## 1. Statements

Use the physical graph, activation, bisection, asymmetric edit and arithmetic inputs of [the single-price comparison](shared_plain_donors.md#1-statement). At each start x use an arm to one actual site, with a price menu \(A_x\) of simple paths such that
\[
                   \max A_x\le n^{o(1)},\qquad
                      1\le \gcd(A_x-A_x)\le g_0
\]
for fixed \(g_0\). This includes any signed combination of differences with positive value at most \(g_0\). Here \(\gcd\{0\}=0\). Different options at one start can intersect one another freely. Choose one representative per price, so the union of their supports has subpower order per start.

Assume arms at different starts have disjoint open supports avoiding all terminals, the tested path or cycle and the disjoint donor paths if any. Every choice joins its specified two different tips. Use no old edges of the starting path or cycle and no edge used by another arm. Individual options of length one are allowed. With landings on the cycle itself a site can be both a start and a landing. One can then select a fraction at least one fourth with disjoint sets of starts and landings by a random two-coloring, even if the only possible duplicate edge was a cost-one option at opposite orientations of the same pair.

For \(m\ge n^a\), fixed \(a,c>0\), use at least cm different starts. We have the following conclusions.

1. On a simple m-cycle, for fixed \(0<\sigma\le a/10\) and some fixed \(\delta>0\), it is impossible to have at most \(m n^{-\sigma}\) disjoint simple donor paths off the cycle, of total order at most \(m n^\delta\), with each donor site receiving at most \(m n^{-\sigma}\) starts. A singleton is allowed.
2. On a simple path of m edges with ends at ambient distance d, if the external donors number at most \(n^{o(1)}\) and have total order at most \(m n^{o(1)}\), then the maximum multiplicity b satisfies
\[
                                  m\le b d\,n^{o(1)} .
\]
3. On a simple m-cycle one may instead have landings directly on the cycle. The same bound holds with d the ambient diameter of the cycle. In fact for any fixed \(0<\gamma<a/2\) fewer than cm such starts have shorter circular span to their landing through \(m n^{-\gamma}\), without any multiplicity or diameter condition for this last assertion.

Each impossibility holds at sufficiently large order. In particular for a compact cycle where \(d=n^{o(1)}\), positive density of these offers forces a receiving vertex of multiplicity at least \(m n^{-o(1)}\). Two choices at subpower price differing by an integer from 1 through \(g_0\) suffice.

## 2. Retaining the first-stop argument

Use the cycle proof of [the single-price comparison §§2–5](shared_plain_donors.md#2-a-bounded-divisor-in-the-labeled-integer-argument) with \(c_0=c\), and \(g\ge g_0\) as large as needed there. Keep its parameters \(J,\xi_j,\delta,p,\rho,\zeta\), donor pieces and allowance for the first reserve. Each time the cycle changes clear the entire donor block on a hit, and charge a hit to an arm support by omitting that start. None of those costs depends on the number of options at a surviving start. The retained donor segments and loads have the same margins after any of the boundedly many reassignments to cycles of symmetric differences.

In the middle test choose one price per used start. Each genuine turn still costs at most \(p^{510001}\), since even two of the arm prices together are subpower in p, and the donor piece has at most \(\lceil p^{510000}\rceil\) sites. For two interleaving turns of prices u,v at positions \(i<j<k<l\), the two single savings less the reversal saving are
\[
                  (k-i-u)+(l-j-v)-(j-i+l-k-u-v)=2(k-j).
\]
The very same turns occur in the reversal using different donor blocks. Thus the triple differences, bounded divisor and labeled deletion argument are unchanged. At the fine stops take the same one-panel assignment per surviving block and retain all options on its remaining arms. At least \(M/p^{1002}\) starts survive in the notation of that proof.

## 3. Bounded divisor on one panel

Work with the larger of the two classes in [the final panel calculation](shared_plain_donors.md#4-two-final-stops-and-five-contacts).

* For landing sites of more than p arrivals choose a minimum price at each start and thin within each such star to one common chosen price. Since all menus cost at most \(p^{o(1)}\), keep a \(p^{-o(1)}\) fraction even in each star. Both maps \(i\mapsto i\pm d_i\) are now injective there. With \(d_i\) this chosen price, use [the signed-star count](../../astra63/signed_star_count.md#1-statement) in each panel. The number of stars is negligible relative to the surviving count since each retains at least \(p^{1-o(1)}\) different starts. This gives total excess cardinality \(\gtrsim M/p^{1003}\) over panels. For the gcd use the larger menu of **all** paths on the panel with these stars and all their retained price options. Two starts at one star give an available detour using one fixed arm and varying the other. Therefore the difference gcd of the whole panel is positive and divides \(\gcd(A_x-A_x)\) for that varying start.
* At landing sites of at most p arrivals use one arm per site, and pair consecutive occupied sites within each donor block. The sum of the intervening donor spans is at most Mp. There are \(\gtrsim M/p^{1004}\) complete pairs even after dropping spans through which the detour could cost more than \(p^{1200}\), since this drops \(O(M/p^{1199})\) pairs, and at most one site was left unpaired per block. Each detour uses two different starts on one panel with disjoint open sites, and the selected donor portions are disjoint. Every variable arm has two different prices, so choose a detour price different from the span of its tips **on the panel**. The [short-change test](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) at at most \(\lfloor p^{1200}\rfloor\) different prices gives total excess cardinality \(\gtrsim M/p^{2204}\). In each panel menu keep also all alternatives of the selected arms. Varying just one arm on a detour again gives positive difference gcd at most \(g_0\).

Ignore empty panels. The maximum individual width is \(O(W_{100000} p^{1201})\), for \(W_{100000}\) the final panel length. Across all panels the sum is \(O(Mp)\) since the donors have this volume and each arm support has subpower order. The old panel is included. Keep one **common** difference divisor through \(g_0\) with total excess \(K\gtrsim_{g_0} M/p^{2300}\). Thus the endpoint loss in the two-sided comparison is
\[
           O_{g_0}(W_{100000}p^{1201+2301})=o(G_{3000})
\]
at \(G_{3000}=\lceil M/p^{3000}\rceil\). The total width dominates that scale. The sign choice and correction of [the same final calculation](shared_plain_donors.md#4-two-final-stops-and-five-contacts) produce a true dyadic cycle. Finally apply [its density transfer](shared_plain_donors.md#5-returning-to-the-initial-density). This proves item 1.

## 4. Paths and both spans

For item 2 use [the path projection](shared_plain_cycle.md#1-path-with-external-donors), taking the volume margin from item 1 above. The two-arm closure through a donor piece now uses any one actual price at each arm, at most \(n^{o(1)}\). The donor piece and shortest-return projections are unchanged, keeping one selected arm at each occupied terminal for those projections. For the [projection](expander_rail_density.md#4-closing-on-a-surviving-set-of-starts) use the union of **all** selected options of all arms. A hit in an open arm support belongs to a true path to its start of subpower cost avoiding the landing, and an occupied landing maps to one fixed incident start. Successive legs therefore miss all arm supports openly. The true access prefixes to different starts are disjoint even when their full arms have the same landing. The final losses at occupied landings cost at most \(2b\) as in that proof. One can initially afford donor volume \(m n^\nu\) at some fixed sufficiently small \(\nu>0\) for a denial with fixed \(\eta>0\).

At long spans in item 3 argue by contradiction with \(m\ge bd n^\epsilon\) for fixed \(\epsilon>0\). Choose a sufficiently small fixed \(\gamma<\min(\nu,\epsilon,a)/100\) as in [the large-window calculation](shared_plain_cycle.md#3-a-single-price-at-either-span-on-a-cycle). On a positive fraction of long spans a cyclic interval of length between \(m n^{-\gamma}/4\) and \(m n^{-\gamma}\) retains a positive fraction of its length in starts with all their landings on its complementary open arc. Item 2 with this single donor gives the contradiction.

For short spans use any fixed \(0<\gamma<a/2\). Divide into full panels of \(\lfloor m n^{-\gamma/2}\rfloor\) edges and one short remainder. Dropping this remainder and starts within \(m n^{-\gamma}+1\) of any division costs \(o(m)\). On each panel with a fixed positive density of surviving starts use a common orientation retaining at least half, so the left tips are different. Choose a differing price from the old span for each, possible since the menu varies. The short-change test at \(n^{o(1)}\) different prices gives panel excess cardinality at least its length times \(n^{-o(1)}\). Its full menu including all options has positive difference gcd through \(g_0\) by one single substitution, and width at most its length times \(n^{o(1)}\). At a positive proportion initially these panels cover a positive fraction of the cycle. They give a contradiction by [the positive-coverage proof](shared_plain_cycle.md#2-positive-coverage-by-large-windows-with-many-prices), with price exponent loss for instance \(\gamma/3\). The cardinality there can lose \(n^{o(1)}\) because its endpoint and available-width estimates both have fixed power slack and the difference gcd is already bounded, as in [the local-tip transfer](shared_plain_alignment.md#4-three-local-contacts). This proves item 3. A common endpoint of several ears is not counted several times on one simple path.

[Controls](shared_short_menus_check.py) and [receipt](shared_short_menus_check.txt) test variable costs in the reversal, injective thinning and panel divisors.
