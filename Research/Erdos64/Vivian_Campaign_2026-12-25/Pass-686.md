# Pass 686 — Exact neutral accesses with unequal heights; cheaper tuple price grouping

31 December 2026 UTC. Mabel has now committed [physical_circumference_power.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ab58c5eb3d894faa6cb38d7ce988e7014bd171e/Research/Erdos64/work/astra63/physical_circumference_power.md), reporting a fixed power saving in physical circumference in the general arbitrary-degree order-comparison regime. In her statement, for n<=2N and O(n^(1-epsilon)) low sites, circumference is O(n^(1-eta)) for some eta>0. It is an asymptotic contradiction proof under the one-defect comparison; no numerical eta, threshold independent of the unknown finite N, or absolute vertex ceiling follows as stated. This pass independently checks the last ladder-mask geometry (§5), and makes a separate useful improvement for access packing and future finite quantitative work. The new access result is not needed as a dependency of Mabel's completed high-circumference argument.

## 1. Why the level-consistency condition matters, even with unit variation

The new [sparse sphere theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b065f0db0a747b8dc3cf187888c11da5bc5fca8a/Research/Erdos64/work/astra63/sparse_sphere_paths.md) applies to arms arranged as a common forest with consistent levels. We cannot simply invoke it on arbitrary private neutral accesses of Pass 685, even when every arm has a unit variant.

Here is an explicit **dyadic-free graph control** showing why. Let the spine be an arbitrarily long finite simple path. At each index i, attach an internally private path of length h_i to one common actual label y off the spine. Take h_i periodically modulo 21, in order of residues 0 through 20:

    3 5 13 3 13 5 3 10 19 6 7 20 12 17 17 12 20 7 6 19 10

The only simple cycles use two arms and the spine interval between them. Their lengths are j-i+h_i+h_j for i<j. Every such value has residue outside {1,2,4,8,16,11}, the powers of two modulo 21. The finite test checks every ordered pair of residues, including equality (distinct positions may have the same residue). Thus no dyadic occurs, although every spine site has an arm of bounded height to the single label.

Even two consecutive choices per arm do not suffice. For modulus 63 take these periodic minimum prices:

    5 20 19 18 17 24 23 14 13 24 23 18 17 20 19 6
    5 17 18 10 9 12 11 11 12 9 10 41 40 5 6 37
    36 51 34 49 48 55 30 29 28 55 26 49 48 51 22 37
    36 49 34 41 40 43 14 13 12 11 10 9 36 37 6

At every spine site give two internally disjoint paths to y of lengths h_i and h_i+1. Removing y leaves a tree. A cycle using both arms at one site is odd. Between two distinct spine sites every possible cost is j-i+h_i+h_j+delta, delta in {0,1,2}. All of these residues avoid {1,2,4,8,16,32} modulo 63, as checked for the 63^2 residue pairs and every combination of the two arm prices. This graph has arbitrary spine length, complete variable-height unit access to one label, and no dyadic. Its open arm vertices have degree two; it is not a minimum-graph candidate. It does not satisfy the exact all-changes hypothesis: two nearby access sites themselves give a proper unit return through y. This is a precise countercontrol to an over-strong extension of the sphere theorem, not a counterexample to Erdős #64.

## 2. Tuple trace without fixing all the chord prices

Use the setup of Mabel's [paid tuples](https://github.com/EvanDashRust/Conjecture-Killers/blob/b065f0db0a747b8dc3cf187888c11da5bc5fca8a/Research/Erdos64/work/astra63/paid_tuple_walks.md) and [trace theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b065f0db0a747b8dc3cf187888c11da5bc5fca8a/Research/Erdos64/work/astra63/tuple_trace.md). There are m records of q>=2 distinct actual labels in specified roles, among a set of K labels. Each proper path is physically private across different records, including edges, with interior off the labels. We use at most one path per record. The cyclic transition prices are fixed and sum to a power D>=4. Every pair of roles has some available complementary chord path of positive price at most P; **these chord prices need not be fixed across records**. The cyclic prices are also at most P. Put L=1+ceil((q+1)log_2 K), B=L^(q+choose(q,2)), Gamma=4qB as in the original.

Then

    m <= 2^20 P^8 q^(q+3) B Gamma^6 (14qP)^2 L^2 K.       (1)

This polynomial loss in P is independent of the number of chord pairs in the exponent. Only one chord's prices need be grouped, after the combinatorial selection. It avoids the P^choose(q,2) profile loss when all possible chord prices vary.

Proof. Keep the initial role-separation, frequency bins and peeling of paid tuples §2, which use only the cyclic prices, not the chord prices. In the resulting M>=m/(2q^q B) records, role i has n_i actual labels and marginal masses between 1/(Gamma n_i) and Gamma/n_i. A chord pair of roles j,k, where j minimizes n_i, has actual pair multiplicity at most Gamma^2 by the same fiber argument. This choice is made before specifying the chord price. Select the most frequent available chord price p among these records (choose a single chord price per record first). Keep M_1>=M/P. Repeatedly peel any label at role i whose current multiplicity falls below M/(2qP n_i), using the original M and n_i. At most M/(2P) records can be removed since there were only n_i labels at that role; each removed label pays at most the threshold. Thus final M_2>=M/(2P) and new support sizes n_i' satisfy

    n_i >= n_i' >= n_i/(2P Gamma).

Each new marginal mass is at least M/(2qP n_i M_2)>=1/(4qP^2 Gamma n_i') and at most Gamma M/(M_2 n_i)<=2P Gamma/n_i'. Set Gamma'=4qP^2 Gamma. The formerly smallest role j is still approximately smallest in that n_j'<=2P Gamma n_i' for every i. The chord multiplicity bound Gamma^2 remains valid under deletion.

For a step along the chord from a to c its conditional entry is <=Gamma^2 Gamma' n_a'/M_2. Hence after that step the distribution is dominated by Gamma^2 Gamma'^2 n_a'n_c'/M_2 times the marginal at c. All further transitions preserve this domination (each transports the uniform-record marginal exactly). The final conditional entry at any role i is at most Gamma^2 Gamma'^3 n_a'n_c'/(M_2 n_i'). Since {a,c}={j,k}, this is at most

    rho = 2P Gamma^3 Gamma'^3 K/M_2.

This applies also to reverse products. The normalized row and column norms are bounded by sqrt(rho) for any product containing a chord, by the original identity between squared normalized entries and the product of forward and reverse conditionals. At a record endpoint a row of E_i^t has squared norm 1/d_i(u)<=Gamma' K/M_2<=rho; the corresponding column estimate is the same.

Use exactly the original chord-augmented price word with the now fixed p. Its length ell<=14qP, its total price is dyadic, and every nonempty segment returning to a role meets a chord. The word starts and ends at the former smallest role j; the approximate-size inequality suffices in all the preceding norm bounds. Follow the trace argument without any further change. The trace of H^t is at least one, with t the first power of two at least 8log_2(M_2+K), t<16L since m<=K^(q+1) by the original cyclic-price repetition comparison. A positive collision-free summand lifts to a forbidden simple physical dyadic cycle. Every collision mass is at most 2rho times the trace, so 1<=8ell^2 t^2 rho. If rho>=1 the same coarse estimate holds immediately. Hence M_2<=16P Gamma^3 Gamma'^3 ell^2 t^2 K. Use m<=4P q^q B M_2, t<16L and Gamma'^3=64q^3P^6Gamma^3 to obtain (1).

This is a change to the preparation, not a new proof of the spectral trace argument. No multiple path from any record is used in the eventual lift.

## 3. A neutral-access packing theorem without forest heights

Let P be a disjoint union of p simple paths of total M sites in a dyadic-free graph, with K actual labels Y off all these paths. At selected positions choose an actual arm of length between 1 and r to a label in Y; it misses the entire path list and all Y internally. The arm lengths may vary at the same label. Each selected arm belongs to its physical resource. Different resources have private interiors away from the paths and Y; each resource is used at at most two positions and their selected arms end at the same label. Assume that **each label appears at at most two selected positions per path**. (For the exact application these paths are the admissible unprotected windows.) No forest orientation is required.

If at least (1-eta)M positions are selected, where eta=1/200 suffices, then

    M <= (p+K) exp(O(r^3 + r^2 log(r log(2+K)))) .           (2)

Constants in the O are absolute. In particular for fixed r the bound is linear times a fixed power of a logarithm; for r=o((log n)^(1/3)), p+K<=n^(1-alpha) and M=n^(1-o(1)), it is impossible.

### A constant-size record from one nearly full block

Put C=2r+2, S=64rC, and let P0 be the first power of two at least max(64rC,8r^2). Set B0=P0*16^S. Partition each path into B0-site blocks. If M>=2p B0, full blocks cover at least M/2 sites. Their total blank fraction is <=2eta. At least half of those blocks have blank fraction <=4eta. Work in one such block.

For each height h in {1,...,r}, assign each part of the block the truncated count min(C, number of distinct actual labels among its selected sites of height h). Sum the counts. This bounded potential is at most rC, and never increases from a parent to a child. Subdivide into sixteen equal children for S levels. At some level the mean drop of this potential after subdivision is at most rC/S=1/64. A parent with any strict child drop contributes at least 1/16 to that mean, so at most one quarter of parents are bad by this criterion. At most half have blank fraction above 8eta, because their mean blank fraction is <=4eta. Choose a parent of neither kind, of size 16b where b>=P0 is dyadic. Every child has all the same truncated height counts as its parent.

Call h heavy if its count is C. Nonheavy heights together cover at most 2rC sites of the parent, since each actual label occurs at most twice along its path. There is at least one heavy height. Blank and nonheavy sites together cost <=8eta*16b+2rC< b. Assign a quota of two **distinct actual names** to each heavy height, so the total quota is q<=2r and q>=2. Put H equal to twice the sum of heavy heights; H<=2r^2. Set d=4b-H, so 3b<=d<4b. The d disjoint triples of positions i,i+d,i+2d in the first 3d sites cannot all meet bad sites. Choose one triple entirely good. At least one adjacent pair has different actual labels, because there cannot be three occurrences of a label. Use that pair as extremes, separated by d. Both endpoint heights are heavy and fit the quotas, even if equal.

A whole b-site child is strictly between the extremes. Every heavy height has C distinct actual labels within that child. Fill the remaining height quotas greedily from it, always excluding all already chosen actual names. There are at most q-1<=2r-1 forbidden names, fewer than C. This is why there is no need to assume that a label has one fixed height. Order the chosen positions from left to right. The step between successive roles in this order is the actual path between their labels using their two selected arms and the intervening line; the closing step uses the extremes. All these prices are positive and at most B0+2r. The total rail travel is 2d and the arm contribution is 2H, giving 8b, a power of two. Any two selected roles have the analogous real chord path, of price <=B0+2r. The record does not demand that two transitions in its own support be used simultaneously.

Different roles have distinct actual names, so they cannot select two arms of one resource. Their arms within a record are therefore private off the labels, and each individual step is proper. Keep the extreme rail interval and the chosen arm supports as this record's actual support.

### Assembly across blocks and quantitative cost

One candidate record from each good block gives at least M/(4B0) candidates. Each uses q<=2r resources. Because every resource is used at at most two selected sites in the whole path list, its other use can conflict with at most one other candidate. A greedy independent selection keeps at least M/(4B0(2r+1)) pairwise private records away from Y. Their rail intervals were already disjoint. Group by q and the ordered cyclic prices; at most 2r P_price^(2r) groups where P_price=B0+2r. Apply (1) separately to each group with unknown chord prices. A power cycle produced there lifts to the original graph by exactly the private-support hypothesis; if K=1 there could not even be one distinct-role record. Since log B0=O(r^2), q<=2r, log P_price=O(r^2), and the exponent of the logarithm in (1) is O(r^2), the combined cost is at most K exp(O(r^3+r^2 log(r log(2+K)))). The case M<2pB0 is absorbed by the p term in (2). This proves the bound.

### Application of the exact phase test

In the neutral three-edge subcase of [Pass 685](Pass-685.md), each physical resource supplies two individually available paths one apart to the same actual end label. For this application the label is off the entire final cycle; the open paths miss the cycle, and bodies of different resources are private off the label set. Assign at most two fresh sites per resource. Cut the unprotected runs into windows of such size that a window arc and any two of the bounded arm supports are within the exact region size bound V and order limit; for bounded arms a window size, for example, at most half the available limits is ample. If a label has selected positions of two different underlying resources inside the same window, combine their two arms through that label to replace the true intervening arc, choosing one of the two prices in one resource while keeping the other fixed. This is a one-unit change on a genuine one-cycle pairing, contradicting e>=2. Therefore any actual label occurs at most twice per window, and (2) applies even if the arms returning to that label have arbitrary different lengths.

In particular a near-total neutral occupation of the unprotected windows with bounded r, sublinear-power window count and label count is impossible. With the explicit r dependence this remains true for r=o((log n)^(1/3)). When the ratio n/M=o((log n)^(1/3)), one can discard components too large to provide both arm prices below r (at most 2n/(r-O(1)) assigned endpoints) by choosing r in that range with a sufficiently large ratio to n/M, so the required almost-complete coverage is preserved. This is a conditional alternate packing route; it does not assert a near-total neutral resource coverage on every near-linear or short cycle, or control on-cycle labels of unbounded degree. Mabel's new general high-circumference theorem took the different interruptible ladder route.

## 4. Audit of Mabel's final ladder masks

The last step of the new physical-circumference theorem is locally valid with the stated common-modulus inputs. I independently checked the numerical route and intersection logic, not all the earlier asymptotic reserve and image-count lemmas.

The retained laminar rows have different endpoints and all spans >=1000d. In a segment of M sites, at most M/(1000d) leaves and at most that many branching nodes give at most 2M/(1000d) unary chains. A unary step's two open margins contain only unmatched positions: an endpoint there would belong to a second proper child; distinct endpoints and laminarity rule out an ancestor or a crossing. Each unmatched margin can be spent only once. Hence losing triples whose last step is not (1,1) loses only o(M); there remain at least M/8 triples and one chain has at least d+1. Interruptions need not be cut. In either direction, the two alternative crossings of the second or third row spend increments differing by -2 modulo d because the two gap advances are equal and the proper row prices have the physical span residue. With one final real arm and at most one extra crossing, the two approach masks cover the same entire parity class for even d, or all residues for odd d. They use successive disjoint pieces of the one chain and never both a crossing and an arm at the same row. All costs stay between L/4 and 3L/4.

At separation nine (eighteen) cells the desired dyadic 8L (16L) is below the straight connection by an excess respectively in [L/2+1,3L/2+1] ([3L/2+1,5L/2+1]). Because the same d holds in the parent, the available correct multiple is within the sum of eight (seventeen) intermediate cells' whole d-grid budgets, even using only L/3 per cell. The endpoints remain in different cells; if their actual final labels agree the assembled route is a dyadic cycle, otherwise it is a power path. Different parent interiors are private and avoid all labels. At each target price the projected graph on H is simple by doubling and dyadic-free by lifting; its order is below N, so its edge count is at most 2|H|. Thus the last contradiction genuinely uses only a common modulus inside each parent, not global common d or a false simultaneous-use claim.

This is a local audit, not an independent replay of the entire new theorem. Moreover its asymptotic reserve selection and slowly growing modulus are not an effective absolute vertex cap.

## 5. Finite controls

[Self-authored code](check_pass_686.js), [receipt](check_pass_686.txt). Checked 16,317 modular conditions for the two explicit periodic countercontrols. Constructed 280 stable parent fixtures with varied heights and actual duplicate labels (including 140 initial equal-endpoint cases), filled all distinct-role quotas and verified 280 lifted single cycles using fresh copy supports. Verified 260 chord-price regroup/peel fixtures, 12,054 marginal checks and 32,350 chord-bound checks. Independently replayed 240 ladder mask fixtures with 9,524 cap choices, odd/even moduli and irregular spacings between triples, and 480 exact whole-intermediate-cell budget closures. These finite checks concern local algebra and path bookkeeping, not the existence of the full asymptotic configurations. No end-to-end Lean proof, no absolute ceiling or counterexample.
