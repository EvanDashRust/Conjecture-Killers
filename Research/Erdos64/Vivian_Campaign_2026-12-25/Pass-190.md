# Pass 190 — finite sparse-exposure consequence of the stable expander theorem, and heterogeneous residue correction

December 26, 2026 UTC. Erdős #64 remains open. The principal branch's new [stable modulus theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5/Research/Erdos64/work/astra63/stable_expander.md) and [prescribed anchor routing](https://github.com/EvanDashRust/Conjecture-Killers/blob/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5/Research/Erdos64/work/astra63/prescribed_anchors.md) are treated as written inputs, not independently certified here. This pass obtains a finite obstruction applying even to the actual least **2-connected** one-defect graph, without the 3-connected-host assumption used for the private-decoration accounting. It also sharpens the period and residue-generation conditions. No unrestricted proof or graph Lean result.

## 1. A finite two-terminal deficit lemma at the one-defect minimum

Suppose the conjecture is false and H is the least-order dyadic-free simple graph with minimum degree at least two and at most one bivalent, as in [the one-defect reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5/Research/Erdos64/work/astra63/terminal_comparison.md). Let its order be N. A smaller nonempty graph in that class cannot be dyadic-free. A genuine defect, if present, is included in all relevant deficit counts.

Let K be any physical subgraph of H of order strictly less than N, with distinct connected roots x,y. Delete components not containing the roots if necessary. Let \(d\) be the number of nonroot vertices of K of degree below three in K (root degrees arbitrary). More generally it suffices to designate d bad nonroot sites including every such low-degree site. No host 3-connectivity is required.

Let B be the actual terminal core, union of all simple x,y paths in K. A component of K outside B with an incidence to B attaches at exactly one B site, by the block-cut tree (the blocks on the x,y chain are exactly the blocks of this terminal core). Each such component must contain a designated bad site. Otherwise keep the component and its sole attachment, so every vertex except the attachment has degree at least three. If the attachment has degree at least two, this is already a smaller forbidden graph; if it has degree one, prune that vertex and at most its neighbor becomes bivalent. Degree three at that neighbor before the pruning follows from its full K incidence set. The resulting graph is nonempty and remains dyadic-free, contradicting minimum order. This finite comparison has no added vertices.

Consequently at most d nonroot sites of B have degree below three in B: charge each such site either to itself if bad in K, or to one of its attached outside components with a bad site. Outside components are disjoint, and different B sites cannot charge the same one. Every nonroot B site has degree at least two. This count is valid even if a single bad site in K has degree one and is in a long hanging part. No assumption that all nonroot K sites are already bivalent or higher is needed.

The blocks of B are arranged in the terminal chain. For each nonbridge block root it at its entrance and exit, using x or y if appropriate. Every nonroot of that block has its full B incidence set except for the designated low-degree B sites, since chain joints are now roots. The block is 2-connected and square-free (a physical square is a dyadic). Any two simple paths between its ports extend by fixed passages in the other blocks to two actual x,y paths of K.

* If \(d\le1\), a nonbridge block has poles of degree at least two and at most one extra bivalent. Apply the finite rooted [gcd-one comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths), which needs order <N and exactly these degree conditions. It gives a difference gcd of one, transported to K. If there is no nonbridge block, B is a path and has at most d interior sites, so its price is at most two.
* If \(d\le2\), the written [fixed-pair two-spare theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5/Research/Erdos64/work/astra63/fixed_two_spare_step.md) gives two prices differing by one or two in any nonbridge block. This uses no order bound for that step, only the 2-connected square-free block and at most two nonroot bivalents. Again the difference transports to K. If B is a path its length is at most three.

Thus a slot whose passages have a fixed residue modulo \(h>2\) and all have price at least three contains at least **two distinct bad nonroot sites**, even when K has arbitrarily complicated hanging branches with only one exterior label. If every passage has price at least four it contains at least three bad sites (or else the unique bare terminal path has length at most three). More precisely, when there are exactly two, its bare terminal core must be a three-edge path and both its internal bivalents are charged.

This replaces the temptation to assume a 3-connected actual minimum host when just a deficit count is needed. It does not bound the number of bad sites adjacent to one high-degree exterior vertex. It also does not assume the congruence of paths that go out through the exterior labels. All comparisons are on one physical slot of size <N.

Independent finite controls: all 2,131,016 labeled simple graphs on three through seven sites and 20,000 random graphs of order 8–12, filtering literal dyadic-free graphs and the appropriate low-degree counts. For the \(d\le1\) check there were 10,686 eligible connected root pairs, 10,662 nontrivial cases all with full terminal difference gcd one, and 24 one-price cases at most two. In the \(d\le2\) check there were 221,904 eligible pairs, 212,614 nontrivial cases all admitting a difference one/two, and 9,290 one-price cases at most three. Literal cycle and path scans, not tests of the unknown minimal graph. Controls `FiniteSlotOneDeficit.js` and `FiniteSlotTwoDeficit.js`.

## 2. Sparse exposure in any large expanding induced region is excluded

Here use the new stable-expander theorem as a conditional written input. Let J be an **induced** subgraph of H of order \(n\), with vertex expansion \(\nu\) where \(R^{-2}\le\nu\le1\), \(R\ge\lceil\log_2(2n)\rceil\), \(n\ge R^{1000}\), R sufficiently large. Let \(\Delta_J\) be the maximum degree inside J and \(b_J\) the number of actual H edges between J and H-J (count incidences, not labels). The theorem gives an induced E missing at most \(R^{325}\) sites of J, with its simple 3-connected central skeleton T, and stable anchor modulus h. Denote its anchor and link counts by \(t,e\).

### Keep the original expansion parameter in the slot bounds

One can keep the original \(\nu\) rather than only its lower bound \(R^{-2}\) in the elementary centroid and stability accounting. In the initial pruning/stabilization proof, every trial starts from the current working expansion, consumes a factor \(1-1/R\), and each move strictly increases the positive modulus by an integer divisibility factor of at least two. The a priori number of moves remains at most \(1+\log_2(40R^2)\); the product of these factors is at least \(1/2\) for sufficiently large R. Thus E has expansion at least \(\nu/2\), and every intermediate graph used for the central skeleton bounds has expansion at least \(\nu/3\). In the centroid proof, a branch with one exit and order at most half has order at most \(3/\nu\); a slot with two exits and order at most half has interior order at most \(6/\nu\). The identical bounded-union argument at a centroid therefore gives the same loose bound \(20/\nu\) for a slot including its poles and private hanging material, and for an anchor with its own hanging material. A representative passage has length at most \(20/\nu\), so the stable integer
\[
                         h\le 40/\nu.                            \tag{1}
\]
Nothing else in the prescribed-length routing construction needs sharper expansion: it can still use the old weaker parameters \(R^{-2}\), \(20R^2\) and \(40R^2\). This refinement only retains the stronger initial value throughout its multiplicative pruning estimates; it does not lower the required n, R, routing budgets or verify that routing proof independently.

As the theorem implies, the long cycle spectrum of E contains all multiples of h in \([2R^{40},n/R^{14}]\). In a dyadic-free H, h therefore has a nontrivial odd factor: a pure power of two divides every sufficiently large dyadic, and the indicated interval spans an enormous factor. By the order-two anchor labels, all link passage prices are divisible by \(g=h/\gcd(h,2)\ge3\). Their differences are multiples of h. There is no edge-only slot; every slot has a nonempty interior and every passage has length at least three.

Apply Section 1 in each slot including all its own hanging branches. Every internal slot vertex has in that slot its complete E incidence set (the only exits within E are the two poles). A vertex of degree below three there either is H's genuine defect or lost an incidence to H-E. These are the designated bad sites, with no assumptions about distinct exterior labels or their degree. Every slot has at least two such sites, and the internal slot vertex sets are disjoint. If \(g>3\), every slot has at least three.

All of E is covered by its slot and anchor groups, each of order at most \(20/\nu\); because \(T\) is 3-connected, \(3t\le2e\). Counting order with possible overcount at poles gives
\[
 |E|\le(20/\nu)(t+e)\le(100/(3\nu))e,\qquad
 e\ge (3\nu/100)|E|.
\]
This uses link count, not just the weaker square-root anchor count. Count lost incidences at nonroots over all slots:
\[
 \boxed{\quad b_J+\Delta_J R^{325}+1
             \ \ge\  (3\nu/50)(n-R^{325})\quad}.                 \tag{2}
\]
The +1 pays for H's sole genuine defect when present. Indeed the number of distinct bad sites is at most actual edges from E to H-E plus one; those going outside J cost at most \(b_J\) and those going to J-E cost at most \(\Delta_J|J-E|\). For \(g>3\) replace \(3\nu/50\) by \(9\nu/100\), using three deficient sites per slot. All auxiliary comparisons in Section 1 are genuinely smaller than N because the entire slot has at most \(20R^2\) vertices and \(N\ge n\ge R^{1000}\).

### Finite consequences

* A least one-defect counterexample cannot itself be a cubic (or any bounded-degree) expander satisfying these size and expansion hypotheses. Taking J=H gives \(b_J=0\). In that regime the left side of (2) is \(O(R^{325})\), while the right is \(\Omega(n/R^2)\). If H has expansion at least \(R^{-2}\) and sufficiently large N this forces \(\Delta(H)=\Omega(N/R^{327})\). Thus for a true least cubic counterexample either the expansion is below the indicated threshold or the order is below the enormous asymptotic size cut. This is conditional on the new stable routing theorem, not an unconditional solution of the cubic case.
* Any induced expanding region in a least H with \(b_J\) small compared with \(\nu n\) must analogously have a high-degree site. In particular if \(b_J< (3/100)\nu(n-R^{325})\), then \(\Delta_J R^{325}+1\ge(3/100)\nu(n-R^{325})\). This is a finite sparse-*incidence* statement, stronger than one expressed only in terms of a small number of exterior labels. It cannot be applied just because the label set is small when their degrees are unbounded.
* If the modulus is large (\(g>3\)), at least three bad sites per slot are needed. At most two bad sites is possible only for \(g=3\) and a three-edge bare core. Then h is 3 or 6, so the power-of-two residue period at the odd factor is at most two; there is no scale-period issue in that subcase.

The main remaining structural regime is high-degree or many exterior incidences. The present argument purposely does not silently replace actual 2-connectivity by 3-connectivity; a small component attached at a bare bivalent and one exterior label can exist and does not fit the old W-decoration without further work.

## 3. Exponent synchronization at stronger expansion, and orbit-relative coverage

The principal [outside return argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5/Research/Erdos64/work/astra63/outside_residues.md) needs an exponent in the available length interval, not merely a residue that is eventually a power of two. Refinement (1) isolates a useful strong-expansion case.

Suppose an exterior return of length s has a corrected residue equal to an eventual dyadic residue modulo h, and the endpoint/deletion tests in that theorem hold. For a short return \(s=O(R^2)\) (in particular the identical-slot spoke construction there), every exponent e with \(2^e\in[2R^{40},n/R^{14}]\) is in the permitted return-length range for sufficiently large R: the needed internal path price is \(2^e-s\in[R^{40},n/R^{14}]\). Such exponents are consecutive, past \(v_2(h)\), and their count is at least
\[
                       \log_2 n-54\log_2 R-3.                    \tag{3}
\]
If \(\nu\ge80/\log_2 n\), (1) gives \(h\le(\log_2 n)/2\). Since \(n\ge R^{1000}\), (3) exceeds h. Every eventual dyadic residue modulo h then occurs in the available exponent interval (its period is \(\operatorname{ord}_{q}(2)\le q\le h\), \(q\) the odd part). So the stronger-expansion regime does not require separately assuming a bounded stable modulus or hoping for a full period. This preserves the original theorem's exponents and is a sufficient condition, not an assertion that every least H expands this strongly.

For general h let \(\mathcal O\) be the eventual power orbit, \(r=|\mathcal O|\). A consecutive exponent interval of length L beyond \(v_2(h)\) visits exactly \(\min(L,r)\) distinct elements of \(\mathcal O\). If a family of exterior returns valid throughout a common such interval has corrected residue set \(C\) with
\[
                   |C\cap\mathcal O|>r-\min(L,r),                \tag{4}
\]
at least one compatible exact closure follows even when the period is longer than L. This is an orbit-relative coverage test, not a claim that \(C\) is dense merely from many copies of one path. In particular many copies of the same power arm do not suffice to bridge a large period. The important open case is \(h\) of order \(R^2\), where L may be of order R and the power orbit may be longer than the available interval.

## 4. A heterogeneous residue generation test for independent menus

The principal [residue-window argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/865142f0b87e1d3f7ca48fdca3d7c0d35be818b5/Research/Erdos64/work/astra63/residue_windows.md) reserves \(h-1\) further independently traversable sets, each individually generating all difference residues modulo h, to correct the starting residue. Replace that sufficient condition by the following broader finite arithmetic condition, allowing different menus to correct different prime factors.

Let \(G\) be any finite abelian group, and \(A_1,\ldots,A_k\) nonempty residue sets (normalize translations if desired). For **every proper subgroup** \(K<G\), assume at least \([G:K]-1\) of these sets contain two members whose difference is outside K. Then
\[
                         A_1+\cdots+A_k=G.                      \tag{5}
\]
No equal gcd across the sets is needed. Here subgroup index counts cosets. In the cyclic case \(G=\mathbb Z/h\), a subgroup of index d corresponds to agreement modulo d: for every divisor \(d>1\) of h, at least \(d-1\) sets must not be constant modulo d.

Elementary proof. Suppose final sumset S is not G and let K be its actual stabilizer \(\{g:S+g=S\}\), proper. In \(G/K\) the final sumset has trivial stabilizer. Start at {0} and add the residue sets in any order in the quotient. Sizes cannot decrease. Whenever a set \(A_i\) has two distinct residues there, addition must strictly increase size: otherwise all translates of the current partial sumset by those residues would coincide (each translate has its old cardinality, and the union has the same cardinality). Their nonzero difference would then stabilize the current sumset, and adding the remaining sets would preserve that invariance, contradicting the final trivial stabilizer. The assumed \([G:K]-1\) such increases take size at least \([G:K]\), contradiction. This proof uses no additive-combinatorics theorem beyond translation invariance.

For instance modulo six, three copies of \(\{0,2\}\) and two of \(\{0,3\}\) satisfy the test, though no individual set generates full difference residues. The binary repeated full-generator example \(h-2\) copies of \(\{0,1\}\) misses one residue, so the trivial-subgroup threshold cannot be lowered in this form. The test is sufficient, not necessary; it may fail even when sums cover the whole group.

For an actual stable-expander return with fixed anchors, construct an exterior path system with independent choices \(A_i\) and fixed rest, all physical supports satisfying the deletion and endpoint test. Their corrected sum residues are translated by the fixed price and anchor labels. If (5) holds in \(\mathbb Z/h\), choose a dyadic in the common price interval and its residue; select the exterior choices accordingly and then prescribe the internal length by the theorem. If all changes lie in a subgroup instead, apply (5) in that subgroup whenever a target residue is in its required coset. For instance the dyadic orbit eventually lies in the subgroup of multiples of \(2^{v_2(h)}\); a base residue in that subgroup and sets generating it suffice. The same test in the even subgroup can replace the corresponding residue-reserve step of the principal integer window lemma. No assertion of actual simultaneous routes or that these menu sets are supplied in a minimal H follows from this arithmetic statement. It directly addresses scale compatibility only after suitable independent external choices are available.

The finite `HeterogeneousResidueControl.js` tests 10,000 mixed cyclic menu systems (3,072 satisfy the condition, all full; 9,120 full overall), 2,132 quotient-growth checks under the actual final stabilizer in nonfull cases, the heterogeneous mod-six example and 127 sharp repeated-binary cases. All pass. Also checks full-period orbit coverage for every modulus 1–10,000. Those finite controls do not validate principal expander path routing itself.

## 5. Cubic carving-width-six frontier

With 5,058 verified retirements from Pass 189, continue the exact batch-count closure for targets 4,8,16,32. Stage one: 25,733 → 25,801 states, cursor 4,285→4,441, 68 new, 77,250 literal count audits. Stage two: 25,801 → 25,834 states, cursor 4,441→4,563, 33 new, 79,955 audits. All pass. No empty state, both stopped at time cap, not closure. Retain exact physical reconstruction ancestors even when retired. Sequential delta files extend the previous checkpoint chain through25,733; general width-six bank remains 53,221. Unrestricted conjecture open.
