# A projection with bounded changes depending on the direction of a turn

30 December 2026 UTC. Written arithmetic and graph lemma using the [physical cycle count](projection_cycles.md), [small-core estimates](unit_bin_core.md), and the bin-turn separation in [adjustable projection](adjustable_projection.md). The modulus below is fixed.

## 1. Data and result

Take two families X,Z of pairwise disjoint physical path bins, each with at most B vertices. A simple bipartite graph joins the two families by records, one per occupied bin pair. A record has one distinct contact in each bin and an actual baseline crossing of length p, a fixed positive integer. A baseline crossing misses every bin internally and different crossings are disjoint including their tips. Orient each X bin just for measuring which side of a contact is used.

Use the following extra hypothesis for any simple circuit of whole baseline crossings and disjoint turns along bins. A bin can be visited on several disjoint intervals. At a crossing there is a finite menu of price changes measured from its baseline, using \(S_-\) if the turn at its X contact runs toward a lower coordinate, \(S_+\) if toward a higher coordinate. This convention is independent of traversal direction. Both sets contain zero and are fixed throughout. Every combination of the changes yields the stated total price of a simple physical cycle. It suffices to implement each by a private replacement on the crossing and the used part of a disjoint interval at its X end. The cost of completing the turn outside that interval is unchanged.

Suppose the common difference divisor
\[
                     d=\gcd(S_-\cup S_+)
\]
is positive, \(d\mid 2g\), and \(\gcd(p,g)=1\) for a fixed positive integer g. Then in the absence of a physical dyadic cycle the number of records is
\[
                             o(B)\cdot (\#X+\#Z)                 \tag{1}
\]
as B tends to infinity. The little-oh is uniform in the number of bins.

Write \(G=2g\). With q crossings in such a cycle, q is even and every X turn supplies one member of each of the two types. Thus available totals are the baseline plus \(q/2\) copies of \(S_-+S_+\). There are constants \(\omega\) real and \(\kappa>0\) such that for sufficiently large q the resulting set includes **every** integer in the baseline residue modulo G within \(\kappa q\) of
\[
                           \text{baseline}+\omega q .           \tag{2}
\]
Indeed the sum menu has difference gcd d. Translate it to minimum zero, divide by d and write a for its maximum thereafter. Its nonnegative sums represent every residue modulo a since its gcd is one. Use fixed representatives, fill upward with a and pad with zeros to the specified number of summands. This covers the whole interval except bounded losses at its two ends. Undo normalization, taking \(\omega\) a quarter of the sum of the two original extrema of \(S_-+S_+\). Its diameter is positive. Restrict to the baseline residue modulo G.

Suppose instead there are at least \(\delta B(\#X+\#Z)\) records on a sequence, \(\delta>0\). Pick a fixed multiple m of G larger than \(10(1+p+|\omega|)\). Independently choose one residue modulo m per bin and keep contacts of that residue at both ends. Some choice keeps at least a fraction \(1/m^2\) of the edges. All turns now have length a positive multiple of m. The baseline in (2) is \(pq\bmod G\). Each crossing plus its outgoing turn contributes between 1 and \(2B\) to the center, counting \(p+\omega\) for the crossing. Thus if a cycle of large q has center within \(o(q)\) of a dyadic D, it suffices to arrange
\[
                                 pq\equiv D\bmod G.             \tag{3}
\]
Changing q by any prescribed even residue is enough since \(\gcd(p,g)=1\).

## 2. A dense simple core

Use the least-order induced subgraph F of order \(n\ge400\) having at least
\[
                k\big(2(n-100)-n/\log_2(2n)\big)
\]
edges, with \(k=\delta B/(4m^2)\). It exists for large B by the density, and has maximum degree at most B by the distinct contacts. Write \(K=\lceil\log_2(2n)\rceil\). As in [the vertex expansion proof](unit_bin_core.md#choosing-f), the minimum degree exceeds k, F is 101-connected and every side up to half its order has at least \(c/K^2\) times its size in exterior neighbors. Recall briefly that deletion of one vertex gives the degree claim. If a side of x sites had \(y\le x/2\) exterior neighbors, cover the edges by the two induced graphs on that side plus neighbors and on the complement of the side. Both have more than 400 vertices by the degree test. With \(f(x)=x/\log_2(2x)\) this gives \(2(y-100)>f(x+y)+f(n-x)-f(n)\ge x/K^2\), proving both other claims.

## 3. Small core, \(n<B^{3000}\)

Here \(K=O(\log(2B))\), and after deletion of any fixed power of K many vertices the diameter is \(O(K^3)\) for sufficiently large B. For sets larger than twice the deletion size divided by the expansion constant \(c/K^2\), at least half this expansion remains. Smaller sets grow past that threshold in one step by the minimum degree. Grow balls to more than half the order.

### A reserved path with flexible logical length

Build \(2gG\) vertex-disjoint simple logical cycles of length \(O(K)\), always avoiding those already used. This follows from the usual breadth-first bound for minimum degree at least three: a ball without a repeated vertex through depth \(K+1\) has too many vertices. Keep \(2g\) cycles of one length residue modulo G. They are even. Group them in g pairs. On the first cycle of each pair take terminals at distance one along the cycle. On the second take terminals two apart. The choices of the two complementary arcs at these pairs permit a change in total logical length congruent to two modulo G. Indeed use long minus short on the first and short minus long on the second. Join the indicated cycle segments in series by shortest connectors avoiding the other cycle vertices and all previous connectors. Deleting the other vertices of all designated cycles before each link suffices; previously used private sites are also deleted. The diameter assertion gives \(O_g(K^3)\) vertices in this entire module, with distinct free ends u,v. Its simple u,v paths attain all even changes modulo G from a fixed reference.

### Connections to the reserve

Choose seeds outside that module independently with probability \(K^{-12}\). Use \(t=\lceil K^{15}\rceil\). In the contact order at every F bin, every string of t consecutive F contacts has at least two distinct seed neighbors with high probability. Indeed at most \(O_g(K^3)\) neighbors are in the module, all remaining trials are independent by simplicity, and the failure probability per string is \(\exp(-\Omega(K^3))\). The union bound over at most \(nB\) strings and Markov's inequality give such a choice with at most \(2n/K^{12}\) seeds.

For each seed build \(K^4\) internally vertex-disjoint paths to u, avoiding the module except at u. Build another such list to v. Within each list avoid earlier interiors by deletion. All have length \(O(K^3)\) by the same diameter estimate. Lists for different requests may intersect. For any **two distinct** seeds there are disjoint paths from the first to u and the second to v: choose the first avoiding the second seed, then the second avoiding all vertices of the first, since its list is internally disjoint and \(K^4\gg K^3\). The module, seeds and all paths together occupy \(O_g(n/K^5)+O_g(K^3)=o(n)\) bins. Call them the reserve and delete them for the main cycle, losing \(o(nB)\) records.

### A long cycle, then a prefix

Thin the remaining edges greedily so selected tips differ in rank by more than \(2t+2\) among **original F contacts in their bin**. Each selection removes \(O(t)\) edges by distinctness, so the new average degree is \(\Omega(B/t)\). By [physical projection](projection_cycles.md#the-projection-lemma) on the baseline crossings, there is a simple physical cycle using
\[
                      q\gtrsim (B/t)^{9/7}\gg B K^3
\]
whole crossings. It can visit bins several times. Every turn has distinct reserved contacts in its open interval within the first t ranks from either endpoint, in disjoint end portions.

Let T be this cycle's center. Read its crossing-plus-turn steps from a cyclic origin where each j-step partial center is at most \(jT/q\), by starting after a maximum partial sum of the deviations from the mean. Use the largest power D at most \(T/2\), so \(D>T/4\). Stop at the first partial sum reaching D. This gives at least \(q/4\) crossings, overshoot at most \(2B\), and fewer than q crossings for large B. Drop the last outgoing turn. The turns immediately outside the two ends are different. Follow their stubs to reserved contacts and use the two corresponding transitions to different seeds. Join those seeds through the reserved module using the disjoint paths just proved.

The resulting baseline cycle is physically simple. Its two stubs lie in omitted portions of disjoint old turns. All inner reserve bins are used at most once and miss the working cycle. The two new crossings are distinct and unchanged except for the independent choices covered by Section 1. Its center is within \(O_g(BK^3)=o(q)\) of D, including all end turns, for every choice of path in the module. Its crossing count can change by all even residues modulo G, and each count is even by bipartiteness. Choose (3) and use (2), a contradiction.


## 4. Large core, \(n\ge B^{3000}\)

Here all lengths until the center calculation count **logical edges of F**. Write \(R=\max(B,K)\), so \(n\ge R^{2000}\) eventually. Use the [reserves](unit_bin_core.md#reserves-in-a-putative-large-f) in F. There are \(R^{110}\) disjoint reserves of order \(R^{200}\), with spanning trees of diameter \(O(R^3)\). After prohibiting the other reserves and any additional \(R^{130}\) vertices outside them, any specified reserve reaches all but \(O(R^{312})\) vertices in \(O(R^3)\) steps. Thus two reserves can be joined by a simple path of that length with no internal reserve visit. All reserve turns below use the tree inside a reserve, possibly a trivial turn. To avoid reuse of a direct edge, a requested connector always goes via a fresh intermediate reserve.

We use the logical version of [the protected theta and three stems](unit_bin_core.md#protected-bins-and-a-physical-theta); the physical-bin flanks of that proof are not needed. After deleting all reserves and all earlier used vertices outside them and pruning, the remaining expander E has \(O(R^{312})\) missing vertices and expansion \(\Omega(R^{-2})\). Under any three further deletions every component except the giant has at most \(s=O(R^2)\) sites. All but \(O(R^{321})\) E vertices are protected, meaning they belong to the giant whenever retained under those deletions. Indeed such a small component touches the original missing vertices by 101-connectivity of F. The number of possible first sites is \(O(BR^{312})\). At each such site there are \(O((s+3)^3)\) connected sets of size at most s with at most three boundary vertices in E, by the ordered neighbor search recording the at most three exclusion indices. Count all vertices of each set. This is the stated estimate.

Choose an edge uv with both ends protected and two further distinct protected neighbors available at each end. This is possible by minimum degree in F, the bound B on degrees, and the negligible number of vertices lost or unprotected. The four neighbors can be chosen different. In \(E-\{u,v\}\) link the two pairs of neighbors by disjoint paths in some order. After deleting one more vertex a surviving neighbor on either side belongs to the giant. Menger therefore supplies the linkage. By the [short-flow proof](unit_bin_core.md#protected-bins-and-a-physical-theta) it has total length \(O(R^5)\). This gives a theta with direct edge uv, every cycle having at least three protected vertices.

For each of the three cycles separately take three disjoint stems from distinct cycle sites to three distinct fresh reserves, missing that cycle and the reserves internally. Take short disjoint tails from these reserves to protected sites in E off the theta by reserve reachability. In E augmented by the three tails, deletion of two vertices leaves a protected cycle site and the protected end of one intact tail in the same giant. Apply Menger and truncate at first hits. The total logical length can be taken \(O(R^{15})\) by the same short-flow argument. In detail, once the prior flow and fixed terminals use \(O(R^j)\) exceptional sites, prune around them, costing \(O(R^{j+2})\) missing sites from E. Between first and last visits to the untouched expander an augmenting path can take a free ordinary connector of \(O(R^3)\) steps. The rest costs \(O(R^{j+2})\) in the vertex-split network. This gives exponents at most \(5,7,9,11\) starting with the cycle and tails, and the claimed looser bound suffices. Different cycle tests within a theta may overlap. Only one will be used.


On each cycle of length c let the three arcs between successive stem contacts have lengths \(a_1,a_2,a_3\). The three changes \(c-2a_i\) are realized by taking the two relevant stems with either arc. Their sum is c. The two theta cycles through uv have lengths summing to the other cycle length plus two. Thus the nine changes, reversing the last three signs, sum to two. Form \(9gG^9\) separate such systems by repetition with fresh reserves and disjoint supports off the reserves. Use \(9g\) with the same ordered signed vector modulo G. In each group of nine use one different entry per system, reversing options where prescribed. The total logical change is two modulo G. Within each selected system both routes have the same two reserve contacts.

Join the selected systems in series with private connectors through fresh reserves. Their total logical length is \(O_g(R^{15})\). Begin at one reserve and extend the resulting open path through successive unused reserves, charging physical baseline centers \(p+\omega\) per crossing plus the physical turns in internal bins. The first and last turns are not yet charged. Each extension adds at least one once a new turn is completed, and at most \(O(R^4)\), since each reserve turn and connector has \(O(R^3)\) logical steps and each physical turn costs at most B. Stop on first reaching a fixed dyadic \(D\in[R^{40},2R^{40}]\) and close to the first reserve by one further connector. This needs \(O(R^{40})\) reserves and \(O(R^{43})\) other logical vertices, inside the indicated budgets. Distinct reserves used in their order and private connectors give a simple logical cycle, and thus a simple baseline cycle. The closing adjustment to the center is \(O(R^4)\).

Changing the g groups now realizes all even changes of the crossing count modulo G while altering the center by at most \(O_g(R^{16})\). This includes the possibly different physical turns on all affected logical vertices. Every such cycle still has \(\Omega(R^{39})\) crossings by its center and the \(2B\) per-step bound. Thus (3) can be arranged with error \(o(q)\) in (2). This is the last contradiction.

The use of actual link turns in this proof is limited to the baseline cycle and the stated independent turn choices on it. The theta construction and the congruence condition in Section 4 concern logical edge counts only. No virtual transition is asserted to be a physical adjustment.
