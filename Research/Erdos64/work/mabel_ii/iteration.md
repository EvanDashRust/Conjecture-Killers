# Iterated growth at a common usable price

1 January 2027 UTC. This is a stronger order result in the common-scale case. Its two special devices are **unpaired** minimization at many prescribed starts, and keeping one private long alternative when the only short access to an occupied label has lost its final marked edge.

## 1. Scope and claim

Work in the qualified macroscopic rigid opening of [two passes](two_pass.md#1-statement), with the same fixed \(c,J,\gamma\), genuine unit substitutions and sparse exceptional edges. Here n is the logical order. Let F be the nonexceptional edges failing the fixed test. We describe a common-scale hypothesis at \(H\to\infty\).

* Each F menu has a subset in \([1,H]\) with at least \(|I|/2-o(H)\) prices on every integer interval \(I\subseteq[1,H]\), uniformly. Require also a unit pair at cost \(o(H)\) on the subset.
* Its true maximum p is allowed to exceed H. In this version assume
  \[
                         \log(2+p)\le (\log(2+H))^d              \tag{1}
  \]
  at a fixed \(d\ge2\) on F only. The fixed-test edges can have unrestricted maxima.

In particular it suffices to use the [full-range condition](flex.md#1-statement) with all unpaid true prices between H and \(C_* H\) for any fixed \(C_*\). Restrict to \([1,H]\) and use [cheap consecutive prices](../astra63/cheap_consecutive_prices.md#1-statements) on the slots, whose minima are \(o(H)\) by the count.

Under these hypotheses, for some \(\delta>0\),
\[
              n\ \ge\ M\exp\left(
                   \delta\,\frac{\log^2(2+H)}{\log\log(4+H)}\right).       \tag{2}
\]
This beats **each fixed power of H** as a lower bound for \(n/M\). As usual the moving count and the location of the unit pair can instead be tested with sufficiently small fixed losses in units of H, at sufficiently large H and M. Exceptional sites can likewise be limited by a sufficiently small fraction of M. This follows by denial with tolerances decreasing to zero. No assumption of a bound on the degrees or multiplicities at the marked edges is made.

### Two price inputs

We use (2) of [unit toll](unit_toll.md#2-keeping-the-entire-exterior) with price H, on any real simple circuit with any chosen \(r\ge3\) F edges. Thus
\[
                      \text{logical length}\ge\beta Hr          \tag{3}
\]
for fixed \(\beta>0\). The proof with the common subsets is literal. For the two main terms use the H-range windows and for the third take a short bottom window containing its cheap unit pair. The [deficit estimate](deficit.md) gives a full interval starting below \(\eta H\) and reaching at least \(3H/2\) for arbitrarily small fixed \(\eta>0\) eventually. Every further chosen term extends by \(H-o(H)\) at cost \(o(H)\) at the lower end. Take \(\eta\) small in terms of the fixed donor. The **unchosen** slots remain genuine, also when they belong to F.

We also use [the short-ear exclusion on the initial rim](arms.md) for ears with F and \(o(H)\) steps. To check it, the [first bank](two_pass.md#3-a-first-bank-returning-to-c) and [the large-price test](arms.md#2-two-reductions-on-the-price-of-one-path) first imply \(H=O(M)\), using the true maximum on each F slot. In (3) of the arm proof one may now restrict F to its common subset. The signed lower estimate holds directly on this subset since the singleton minimum costs \(o(H)\). Linear cardinality and the unit pair hold too. For exceptional terms above the common M scale after restriction only fixed-test terms can remain, so the original high-price exclusion still works on them. Thus the path proof and [the shortcut test](shortcuts.md) apply. No minimum assumption is imposed on a slot already passing the positive signed test.

## 2. The graphs maintained at a step

In denying (2) we can assume \(n/M\le\exp(\log^2(2+H))\). Take
\[
    L=\log(2+H),\qquad \Lambda=L^{10+2d}.
\]
We construct stages with a parameter R, decreasing from \(H^{1/2}\) but always at least \(H^{1/3}\) at the stages where we apply the construction. All constants in the stage inequalities are uniform. We spell out the support bookkeeping because a graph created by identifying the repeated labels is unsuitable.

At a stage there are m logical edges in the current family of paths and a parameter b with \(m\ge R b,\ b\ge M\). The following data are maintained.

1. In the original opening there is a connected support graph K of at most \(3m\) edges containing the current paths. Each current path lies in the union of simple circuits of K. We only need every edge of the path to be cyclic. Earlier parts used just for connectivity are allowed. The current domain U is a subgraph of the original logical opening, with at most \(O(b)\) sites missing any star incidence of the original completed host. Include the original exceptional sites and marker ends among the marks if present. We can always suppress disregarded edges and mark both ends. All unmarked sites of U have their full stars in U. In particular checks using [marked slot loss](../astra63/marked_slot_loss.md) at a set away from these marks have the original three-neighbor condition.
2. The current paths have disjoint open rail sections in U with only degree-two sites of K, numbering \(O(b)\) sections, covering all but \(O(b)\) of their edges. We use B for the union of the vertex sets of these rails. We keep B away from all marks and previous terminal positions. Then \(|B|=m+O(b)\), and the rest of K has \(O(b)\) sites. Rail intervals can be additionally split at specified vertices at cost one new piece per such vertex. Intervals and distances in these sections are **logical**, throughout.
3. One of two minimality rules holds.

   **Routing case.** The current paths minimize as in [routing forest §1](routing_forest.md#1-minimum-routing) with all flags permitted, in U with some edges of the earlier support excluded. The exclusions are all in K. The old terminal set D is in K, of size \(O(b)\), and all its visits were cut away from B. We permit either the rule there or that every end be required, without free ends. The circuit-removal proof works for the latter rule, since every terminal trail then retains two required ends. W, the union of the current paths, has all its junctions removed from the rails. A new path with open interior off K, using no edge of K, can be used in the exchange test of that lemma within U.

   **Separate case.** U consists of disjoint private interiors. Each holds the interior of a single shortest path through F between two prescribed **exterior** contacts in the augmented piece, with just that piece and the two contacts permitted. Different pieces may use the same last contact, which is absent from U. The designated lengths count the full paths, including both contact edges. In the interior of one piece K uses only that one path. Use a single rail of all its internal sites for distance comparisons, possibly splitting for counting at the \(O(b)\) marks. An F-bearing internal detour can replace a section even if the original F edge is lost.

In either case take \(b=M\) initially, K the rim C with the minimizing routing of [quadratic §2](quadratic.md#2-reduction-to-many-short-adjustments-in-a-single-segment) added, U the opening and D the rim sites. The initial bank and short-ear test of §1 give \(m\gtrsim MH\) by [the short-path extraction](flex.md#4-why-too-many-short-paths-are-still-impossible). Splitting end uses gives a forest. Branch sites and visits to D cost \(O(M)\), so the data hold. The bound \(m\le 2n\) always holds by edge disjointness in the original 2-degenerate opening.

Each current rail with three or more F edges on it obeys an aggregate estimate. Indeed use a uniform even subset of K. Every such rail occurs with probability one half and occurs as a whole in one simple circuit in any decomposition, since its internal sites have degree two. Apply (3) to all such F edges on each circuit, and average. Consequently
\[
                            |F\cap E(K)|=O(b+m/H),               \tag{4}
\]
counting the rails with at most two F edges trivially. Here the number of K edges not on the rails is \(O(b)\). This is true initially and below by construction, or follows from the stated site bound off the rails, 2-degeneracy and at most two outgoing incidences per rail.

## 3. Local cost of a new short return

For \(1\le u=o(H)\) use new paths in U of at most u steps, with no K edges and with open interiors off K. A matching between B sites through F has size
\[
                                  O(u(b+m/H)).                  \tag{5}
\]
For returns between different rails use [the matching exchange](routing_forest.md#2-an-exchange-bound-for-short-new-paths) in the routing case. In the separate case they could only connect different pieces of the same uncut path. Use that whole path as one rail here. Within one rail each span is at most u by minimality. Take disjoint closed spans greedily, paying \(O(u)\) starts per choice. Use [the simultaneous substitution proof](quadratic.md#3-paying-the-changes-in-a-genuine-graph), with K in place of the initial support. A chosen change has one selected F edge and at most u steps. Discard at most two selections per rail to ensure at least three there when used. The modified segments are still cyclic by the actual replacement, and have degree-two interiors. If j selections remain then (3) and even-set averaging give \(Hj\lesssim m+u j\), proving (5).

We need two corresponding estimates for private paths from distinct B sites to h receiving labels, allowing coincident receiving sites. Starts and labels are disjoint. Require **the last edge** to be in F. The open portions miss K, all other labels and one another. The estimates are
\[
  \begin{array}{ll}
    O(u(b+m/H)) &\text{for labels in K},\\
    h+O(u(b+m/H)) &\text{for labels off K}.
  \end{array}                                                     \tag{6}
\]
We verify the loss linear in u.

In the routing case, sites of K outside the rails are only \(O(b)\). The arm exchange bounds the count to these sites by \(O(ub)\). The test permits a flag at an old terminal or a junction. In the separate case only the path of the current piece is available within U. A target on this path can be counted on its uncut rail. The few lost end positions can be treated directly as below. In both cases arrivals at the **same** rail as the start have span at most u. Greedy disjoint selection and the preceding payment work even with common last sites because the selected closed spans are disjoint.

For different rails in the routing case subdivide into \(O(b+m/H)\) disjoint bins of diameter at most \(\sigma H\), with \(\sigma<\beta/10\). There are only \(O(b+m/H)\) different ordered bin pairs in use. Indeed the simple undirected projection has no circuit by (3), using one F per path and one turn of at most \(\sigma H\) per visited bin. At a bin pair with two or more distinct target positions, any two starts having different target positions are at distance at most \(2u\). Otherwise cut between both pairs of tips on the two rails and re-pair through the two new paths as in the matching exchange. The gain is strict from the source interval alone. Therefore even two starts with the **same** target are within \(4u\), comparing both with a different group. Such pairs cost \(O(u)\) starts apiece. All pairs with only one target use at most \(O(b+m/H)\) target sites in total. Cut the rails at these sites and use the arm exchange with flags. This proves the first bound.

For labels off K, a label receiving from different rails can be represented by an arm pair between two bins on different rails, of cost at most \(2u\), carrying two F edges. Use one such pairing per label. A multigraph circuit including a parallel pair is now impossible by (3) with at least four F edges. There are \(O(b+m/H)\) such labels and the arm exchange pays \(O(u(b+m/H))\) arrivals. They do not occur across separate pieces in the separate case. At each remaining label leave out one fixed mate and pair the others separately with it. The resulting same-rail spans are at most \(2u\) by minimality. A disjoint selection cannot use one mate twice. Apply the same payment to these changes, proving the second bound.

The distinct-site matching in (5) does not require that F be on the last edge. An arrival to a **repeated occupied** vertex in (6) really does need this test. An estimate with u squared on the right would lose the growth needed below.

## 4. The matching step

Take
\[
                     a=\lfloor R/\Lambda^2\rfloor.
\]
It tends to infinity, is \(o(H)\) and is much larger than \(L^2\). In U look for a vertex-disjoint matching of B-paths through F, avoiding K edges and with no other K sites. Do not bound their lengths. If there are at least \(m/\Lambda\), keep \(\lceil m/\Lambda\rceil\). Make their ends the required terminals, with **no** other path ends permitted. Use the minimum routing in U omitting the edges of K, allowing all flags and requiring any through visit to a K site to be flagged. In the forest language take D to include every K site present in U, with no free ends authorized. The initial matching is feasible.

There are \(o(m/\Lambda)\) paths of length at most a in this new minimum. Here is a verification with the old rails still in force. If there are \(\Omega(m/\Lambda)\) such paths, start each at a distinct required end and truncate at its first further K visit. Every path still has F. At an intermediate hit it has F at the **last** edge. Form a maximal selection of disjoint open passages, using each index once, either taking a truncated path or joining two prefixes at one open meeting with no earlier intersection. At such a meeting one through visit is flagged. Thus the two-prefix paths have F and meet old K only at their different required ends.

Those ending at the opposite original required end and the two-prefix paths are matchings on B. Intermediate arrivals at K have F last, so use (6) there. For this use starts coinciding with other final sites can be separated by a random two-coloring, with probability \(1/4\) on each record. The estimate on occupied sites of K does not depend on the number of labels. By (5)–(6) the entire selection has size
\[
                     O(a(b+m/H))=o(m/\Lambda).
\]
Now every unused truncated path hits an open selected portion, and their prefixes to first hits are disjoint except for these hits by maximality. If there are \(\Omega(m/\Lambda)\) different hits, pair consecutive distinct ones along each selected portion, taking one arrival per site. At a nonflagged arrival both edges of the selected portion are in F. These are matching B-returns of length at most \(4a\) through F, contradicting (5). Otherwise drop at most one unflagged arrival at each hit. All remaining arrivals have F last and \(o(m/\Lambda)\) labels off K, contradicting the second bound of (6). This is the same prefix extraction as at the initial rim. The new paths may meet many old marked slots, but the only geometric test used here was on the old degree-two rails.

Thus the new length \(m'\) is at least \(ma/(2\Lambda)\). Keep the same domain, adjoining the new paths to K. Every added edge is cyclic by cutting the paths at consecutive visits to the old connected K. New internal junctions and all visits to old K cost \(O(m)\) by the routing forest and the bound on old K order. This includes all old mark sites used, paying a further \(O(b)\) individual unshared visits. Cut at these positions, leaving the rails for the routing case at the next stage. The edges omitted in its minimization are still all on the enlarged K.

## 5. When matching is sparse

Otherwise take a transversal S of \(O(m/\Lambda)\) sites by the marked A-path theorem as in [two passes §2](two_pass.md#2-a-supply-of-paths-through-f-from-any-large-set). Add \(K-B\) within U, all the current marks, and the endpoints of every F edge of K in U. The cost stays \(O(m/\Lambda)\) by (4). Pad to at least three sites. Take the return core on \(B-S\) in \(U-S\), with K edges restored. It has no F edge. Indeed an F-bearing path between consecutive B visits would have no K edge, other than a possible single edge of F on K already excluded. Each component off this core touches it at most at one joint.

At each joint x with a direct F edge to S or a hanging component having an F edge internally or on either type of incidence, designate this site as active. There are \(\Omega(m)\) **disjoint stems of length \(O(L^2)\)** from \(B-S\) to active sites in the core. Apply [the finite flow estimate](growth.md#2-a-finite-flow-estimate). For any subset of the core missing the active sites, retain its incidences and all hanging pieces at such sites, with incidences to S. Mark the core boundary and S. These are fixed slots, full stars and intact three-neighbor tests off the marks, since the previous lost stars were already included in S. The expansion constant is the same fixed marked-loss constant at every stage. We have \(|S|=o(m)\) and \(\log(2n/m)=O(L^2)\). Trim each stem at its last surviving B site. All its later vertices miss K since other sites of K were removed. Each active joint gets just one chosen arm, including the component if nondirect.

When the selected arm is direct, the stem ends by that F edge at a label in S. For a nondirect arm W, consider all paths from x to an S label with open part in W, through F, of length at most a. We call these exits short. They are choices within one W, not independent paths in it. Except for \(o(m)\) arms, the following three properties hold.

1. There is no short exit with an F last edge, and direct arms are absent. Indeed choose one such exit and prepend the stem. This gives the paths of (6) at length at most \(2a\) with \(|S|=o(m)\). No K edge occurs. In the direct case a K edge would already have had both ends in S. The two other tests below concern nondirect arms only.
2. At most one **different label** has a short exit. If two are available on many records, subdivide the old rails, cutting at the S sites and at diameter \(\sigma H\). There are \(O(b+m/H+|S|)=o(m)\) resulting bins. In each pair consecutive such records in start order, leaving at most one unpaired. For each pair choose **different** S labels, possible by the two offers, and concatenate through the two stems and the bin interval. This is an edge between labels, of at most \(4a+\sigma H\) logical steps with at least two F edges. The open paths are mutually disjoint, miss S and use only one selected option per W. A simple circuit, including two parallel edges, lifts to a real cycle with at least four F edges and violates (3). The label multigraph is a forest. Hence at most \(|S|\) pairs were possible.
3. W has precisely two logical incidences to S and at most two to x. Here the full-star comparisons and the large-price test in §6 are needed.

Use a remaining W and pick any of its F edges **not** incident with S, if one exists. It has a passage through this edge from x to a label different from any one excluded S site, by [the two-exit test](transversal.md#2-connecting-a-set-of-sites-to-itself). The host for that proof is the original completion. W has all its host incidences in the displayed subgraph to x and S, with no marked vertex inside W. In particular there are at least two S neighbors by 3-connectivity. If all F edges offered by W are incidences to S, take one and reach its inner end through W from x. This gives a passage to its own label through F.

In the first case exclude the unique short label if any. In the second case no short path to **any** label through F exists by property 1, since every such path would end in F. We have therefore found an exit z so that there is an x-to-z passage through F in W but **every such passage has more than a steps**. This argument does not ask the shortest path to keep a prescribed internal edge. It is the exclusion of the entire short label that permits the next minimization.

## 6. Paying failed folds without a factor depending on M

The pieces W are disjoint and their x sites are distinct. Delete pieces with more than
\[
                             B_*=\lceil\exp(3 L^2)\rceil
\]
logical sites. There are \(o(m)\) of them by the assumed order bound. In each remaining piece separately restore W with all its slots inside and to x and S. Merge only its S ends to one vertex. A duplicate or a dyadic gives an actual path of power length at least two between **different** S sites, possibly using x, otherwise within this piece. A return to the same original site would already be forbidden. Distinct pieces give private paths off S. At every one power their projection is simple by doubling, and dyadic-free by actual lifting. It has at most \(2|S|\) edges since its order is strictly below N.

For clarity the number of powers through the ambient cap could be much larger than a power of L. Use instead
\[
                         P_*=\exp(10 L^2+3 L^d).
\]
Count the paths of price at most \(P_*\) by the preceding projection, costing \(O(|S|(L^2+L^d))=o(m)\). On a path of greater price enlarge its menu to the entire sum of the slots on that **particular** projection. It uses at most \(B_*+2\) slots. All F maxima together are at most \((B_*+2)\exp(L^d)\) by (1), and all cheap terms cost at most \(J(B_*+2)\). Therefore its positive-test terms have summed maximum at least \(P_*/2\). Their true intervals, fixing all other choices at minima, give positive excess on the whole path. Such paths between S labels form a forest, since the sum of their intervals on a lifted circuit even of two parallel edges forces a dyadic. This pays another \(O(|S|)\) failures. The calculation uses the actual unrestricted prices on the high positive-test terms. Effective units were kept at one throughout.

In every successful fold only the merged terminal and x could have degree below three. Each terminal has degree at most two, or the other could be pruned if a leaf and a smaller one-defect graph would remain. The merged terminal has at least two incidences by the host connectivity. This proves property 3 in §5, since every logical incidence contributes at least one separate physical incidence. No comparison was made by folding all pieces at once.

## 7. Starting the separate case and iterating

Retain one shortest x-to-z passage through F inside each chosen piece, with the two selected contacts, cost counted in logical steps. It has length above a. Keep at least a fixed multiple of m such paths. The next domain is the **disjoint union of the W interiors only**, deleting their x and S contacts. Property 3 shows that at most four sites in each piece have now lost star incidences. In contrast, deleting a high-degree site from the whole domain without this check would not control the damage.

The next support graph keeps K and the stems to x, with the selected paths to z. Drop pieces whose z is outside K and receives only one such path, at most \(|S|=o(m)\) losses. Every retained added path is cyclic. If z is already on K, use the corresponding start, its stem and the old connected K. The start is not z since it avoids S. For z off K, use two different starts coming to z and a simple connection inside K. The two paths have no other common site, and the stems and W interiors miss K except at the prescribed contacts. The internal sites of the selected paths have degree two in this support. There are \(O(m)\) steps at their ends or touching the new mark sites to be left off the next rails. The extra stems cost \(O(m L^2)=o(m')\) in length, where \(m'\gtrsim ma\) is the next path total.

For the separate case we clarify the bookkeeping of those stems. Put \(b'=m L^2 C_0\) for a sufficiently large fixed \(C_0\), both here and in the matching case. This covers *all* preceding support edges and sites, the new marks, the cuts, and the new stem bill. All older history costs at most three times the old m before the new construction. In both cases the new support has at most \(3m'\) edges for large H and each current path edge is cyclic. New marks in the matching case were only inherited. Thus the constants in the data of §2 can be used afresh, without multiplication through stages.

The weaker of the two growth bounds gives
\[
           m'\ge \frac{mR}{5\Lambda^3},\qquad
           m'/b'\ge R/\Lambda^4
\]
eventually, since \(\Lambda/L^2\to\infty\). Use \(R'=R/\Lambda^4\). Carry out \(\lfloor\log H/(30\log\Lambda)\rfloor\) stages. Each uses \(R\ge H^{1/3}\), and at each \(m'\ge m H^{1/4}\) eventually. Hence \(2n\ge m_{\rm last}\) forces (2). The errors in the construction use only fixed comparisons, the stage inequalities and the same H tending to infinity, so this many stages do not require a diagonal choice of new pricing tolerances.

The argument gives no unconditional upper estimate on the logical order. In particular the common window in this version is genuinely stronger than having a different lower threshold proportional to each individual p across arbitrarily many price classes. The next question is how much of (3) is needed when two different short exits are available at different prices.
