# Pass 957 — Leviathan: exact edge-age rank filtration and a first-window dispersion bound

Euclid's new [PathVariation](https://github.com/EvanDashRust/Conjecture-Killers/blob/5905e0fe3ca24fe18ec47bcf0332b287e4e9fcc6/Research/Erdos64/work/euclid/PathVariation.md) removes the relative-width guard for a single exterior excursion. We independently audit that transfer here and prove a complementary exact cycle-space theorem: **the low actual paths generate the entire cycle space of their own edge union**, even when that union supports additional high paths. This gives an output-sensitive dispersion bound in the narrow outside-visiting window. It uses only the rank newly activated by that window, rather than the full unknown order or all the ambient high-cycle dimensions.

## 1. Low edge hull, not the induced hull

Let G be any finite undirected simple graph with nonnegative edge costs and distinct connected terminals s,t. For a>=d (d the actual shortest s,t path cost), let E_a be the graph consisting of all edges and sites on any simple s,t path of price <=a. This is the **edge union** of low witnesses, not the induced F_a on their vertices. It is connected. Fix a shortest path P0. Work over GF(2), identify an edge set with its binary indicator and write symmetric difference as addition.

The exact claim is

    cycle_space(E_a) = span { P+P0 : P actual simple s,t, price(P)<=a }.       (1)

The inclusion from right to left is immediate. For the converse let phi be ANY binary edge functional of E_a annihilating every displayed vector. Thus phi has the same total value on every low s,t path.

For two low paths P,Q and a common vertex v define f(v) to be the difference modulo two of their prefix values from s to v, evaluated along their own actual orientations. In particular f(s)=f(t)=0. Suppose two common sites have different f values. Among every pair of differently valued common sites and either of the two actual path segments joining that pair, choose a segment of minimum cost; tie-break by the fewest edges. Its open part misses the other path: otherwise a common site in its interior has f distinct from at least one end, and the corresponding subsegment contradicts the minimum or its tie-break (costs nonnegative). Replace the segment of the OTHER path between those same ends by this chosen path, reversing its order if necessary. This is a simple actual s,t path, costs no more than that other low path, and changes its phi value by the nonzero binary difference of the two f values. Contradiction.

Hence all common sites have f=0. Each site of E_a now has a well-defined binary potential, the prefix value on any of its defining low paths. At every edge of E_a the difference of its endpoint potentials is exactly phi of that edge (use a defining low path containing the edge). Therefore phi vanishes on every cycle of E_a. The annihilator argument in this finite binary vector space proves (1). The segment exchange works for intersecting paths in arbitrary orders, including tied zero costs. We do not assume a simultaneous pair of simple paths splitting two marked edges, which failed in the Pass953 control.

In particular the exact dimension is

    beta_a = |E(E_a)| - |V(E_a)| + 1.

Each new distinct finite edge activation price strictly increases beta after d: a low path attaining a newly activated edge has its difference with P0 not supported in the previous edge hull. At each activation price h, decompose the vectors P+P0 into actual simple cycles (every such even edge set has a simple-cycle decomposition) and greedily add basis cycles extending a basis at the previous level. All added cycles have maximum edge height h, and length at most h+d, since their disjoint edge sets are subsets of P+P0. Consequently there is a genuine simple-cycle basis adapted exactly to the edge-age filtration, with beta_h-beta_(h-) cycles of maximum height h and each such cycle length <=h+d. Every other cycle basis has at least the same number of cycles above any fixed height threshold, by dimension. Here height of an edge is least cost of a simple s,t path containing it. There is no claimed bound on the induced hull's additional high edges.

## 2. The heights and exact ranks can be computed by ordinary two-unit min-cost flows

For an actual edge xy, its height is

    w(xy) + min cost of two vertex-disjoint approaches from x,y to opposite s,t.

If no such approaches exist its height is infinite. A start which is a pole uses a trivial path, approaches stop at the first pole, and disjointness includes their starting and final sites. Two approaches cannot use xy internally (that would visit the other start), so their union with xy is a simple s,t path. Conversely its two flanks supply the approaches. Compute the minimum with vertex splitting, unit vertex capacities, common super-source with one unit arc to each actual x,y, and common sink with one unit arc from each pole. Use both directions of each ordinary edge at its real cost and forbid leaving a pole. Two units of integral min-cost flow give the exact answer; discard any directed cycles, whose original edge costs are nonnegative. Vertex ages are the minimum height of an incident edge (and the poles have age d). Thus O(|E(G)|) ordinary two-unit finite min-cost flows determine all exact activation heights. Sorting and counting distinct edges/sites gives beta_a at every event, without enumerating all simple paths. This is a polynomial-time finite procedure in the actual graph, not an assertion that the unknown minimum graph is small.

## 3. Audit and import of the new single-excursion theorem

Euclid proves the stronger inequality for any ordered list x_1,...,x_k on a simple s,t path of price p,

    p >= sum mu(x_i) - sum b_j,

where mu is least actual path price through the given site and b_j is the least site age on the intervening path segment. Its proof uses a low witness at the smallest intervening minimum q, partitioning the measured path into blocks between consecutive common sites. Each nonempty block's full target contribution minus q is paid by replacement into that low witness and induction. For the complementary step, choose the shortest low-witness segment between common sites in the middle versus outside list, tie-break minimizing edges; its open part misses the measured path, and the replaced segment contains a nonempty proper prefix or suffix of the designated groups. The two induction inequalities add. The cancellation of an endpoint whose intervening minimum equals its age cannot decrease the target (it replaces two adjacent minima by their minimum). The proof is independent of the common-site order and applies with tied costs; no incompatible paths are installed simultaneously. We use that exact finite theorem, not an independent inference from (1).

For the original two-pole receiver of Pass953 let F_a be the induced low vertex hull, m the least actual outside-visiting price and D0=m-a>0. If an old path of price p has k outside excursions, choose a site of maximum age on each; the intervening minima are <=a. Euclid's inequality gives p>=m+(k-1)D0. Consequently **all** outside-visiting prices in [m,m+D0-1] have a unique outside excursion, with no m/a guard and no localization assumption of Pass955. The true original bank threshold a=T-u-1 gives D0>=W+2. We still distinguish outside-visiting prices from high prices wholly in F_a.

## 4. Window rank instead of ambient codimension

Return to the actual original two-pole bank state. Pick integer 0<=Delta<D0. Let M be the number of different actual outside-visiting s,t prices in [m,m+Delta], and put

    b=m+Delta,
    R=beta_b-beta_a,

computed in the **edge hull** filtration. There is a true physical one-excursion path for each such offer by §3. Consider its path difference with fixed shortest P0 as an element of cycle_space(E_b), modulo cycle_space(E_a). This quotient has dimension R by §1. Now further project to the edge coordinates incident to a vertex OUTSIDE the induced vertex hull F_a. All of cycle_space(E_a) vanishes under this projection. Since the actual path has exactly one outside excursion, its projected indicator is the entire nonempty ordinary excursion with its two boundary edges. No flank edge appears (even if some flank edge inside F_a itself has high edge age). Equality of such nonzero vectors means the same actual physical simple excursion between the same two contacts, up to reversal. It is therefore not possible to conflate different outside paths merely because their prices agree.

It follows that the number of different real outside excursions appearing anywhere in this window is at most

    2^R - 1.                                                   (2)

All physical owners together obey this bound. One can also separately charge their spans: projected vectors supported in different outside components are in disjoint coordinate blocks, so the sum of the ranks of the projected excursion families over those owners is at most R. This supplements Euclid WindowProduct's ambient-codimension dispersion bound at the original poles; it retains all actual high flank possibilities rather than silently making the induced hull equal the edge hull.

Choose one realizing excursion for each of the M distinct prices. At least one actual **fixed** excursion realizes at least ceil(M/(2^R-1)) distinct such prices, all with actual different flank costs. Write q for its fixed interior price. For each chosen exterior flank cost c the old bank gives a real full outside interval [l+c,u+c] at this very pair. Every flank pair is disjoint, stopped at the true poles, uses only the old hull and avoids the entire owner. The chosen costs differ by at most Delta. If additionally Delta<=W+1, these intervals overlap or touch (one integer step), producing one physical exterior interval with width at least

    W + ceil(M/(2^R-1)) - 1.                                    (3)

No change to the inside proper excursion or any lost ordinary incidences is needed. All such intervals are independently actual, not simultaneously installed. Its signed excess need not remain positive. In particular if R=1 then the whole outside-price window has one real excursion (not merely one owner), and all M prices come from distinct actual exterior costs at exactly that pair, growing the inherited width by at least M-1. This is an alternative between new independent cycle directions at the actual activation window and increased bank width. It does not bound R independently of the graph. If overlapping exterior shifts extend beyond the specified narrow window, we make no claim about their other adjusted prices except that their actual real lifts still avoid all dyadics.

## 5. Consequence for the original receiver versus its bank

Suppose the original H is the union of its genuine two-pole receiver C and its connected complement B with the two common poles and no other shared sites. In the notation of Euclid [CycleVariation](https://github.com/EvanDashRust/Conjecture-Killers/blob/5905e0fe3ca24fe18ec47bcf0332b287e4e9fcc6/Research/Erdos64/work/euclid/CycleVariation.md), put height d on every exterior edge. Choose actual internal cycle bases of C and B and append one actual crossing cycle using the shortest s,t path of C and an exterior path. This is a cycle basis of H by dimension and the new crossing direction. Both the exterior basis and this crossing cycle have exactly zero edge-height variation, since the shortest C path has all heights d. Thus every positive **incident age gap**, including every genuine private locking site's jump in Pass954, must be paid solely by C's actual internal basis cycles. The long original bank cycle cannot pay it. Euclid's local incident-transition proof applies unchanged with zero-variation cycles removed from the right side:

    sum_v sum_{g in distinct incident height gaps} g^q
       <= 2 sum_{Q in internal basis of C} (|Q|-2)^q, q>=1.

The stronger threshold and maximum-gap versions likewise use only that internal basis. In particular if the cycle space of C is generated by actual cycles of length at most S, no incident height gap exceeds S-2. At an original dyadic bank window with a low price and excluded [T-u,T-l], every edge of C either has height <=a or >=a+W+2 (finite when C has the through-completion property). If at least one high edge exists, some C site has both a low and a high incident edge by connectivity of the edge graph. Its ordered incident gap is >=W+2, so S>=W+4. This includes high edges with both ends already in the low vertex hull. In particular under the high-hull closure guard when the old maximum exceeds a, the receiver cannot have an internal cycle basis through W+3. A BFS basis in C gives S<=2 rad(C)+1, so in this case rad(C)>=(W+3)/2. We do not use that BFS metric on an owner with edges deleted.

## 6. Status and controls

[Controls](check_pass957.js), [receipt](check_pass957.txt) check exact low-edge-hull rank, polynomial flow edge heights against all actual path prices, Euclid's variation identity on actual paths, and the new physical excursion count, including rank-one cases. These are finite graph controls of the new arguments, not a verification of a global conjecture. The cycle-gap consequence legitimately imports Euclid's finite result, not Mabel's uncertain ambient-order asymptotics. There is no absolute bound on internal cycle rank or radius here. BC-WEAK, BC-STRONG and Erdős #64 remain open.
