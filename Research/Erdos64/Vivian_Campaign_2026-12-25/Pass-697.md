# Pass 697 — fixed radial growth outside paid hubs and cubic shores

1 January 2027 UTC. **Unrestricted Erdős #64 remains OPEN.** At Evan's request we pursue a guaranteed multiplicative growth rate with explicit structural exceptions. This pass independently verifies and localizes the rounded-quota argument (building on Pass 663), gives exact radial and annular growth inequalities, exponential bounds in the number of obstruction-bearing layers, and a new combinatorial **bare-edge payment** for all bounded minimal cubic shores together. This is a fixed-factor theorem under an explicit hypothesis, not an unconditional solution. No numerical constants from the rounded quota have been evaluated.

## 1. Scope and geometric obstructions

Use a 2-connected actual order-then-edge minimum H, either the full minimum or the enlarged minimum with at most one bivalent defect. The latter has order N, the former n≤2N−1 by the [one-defect comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md). The 2-connected assumption covers the enlarged minimum; the full cutvertex case is the two genuine one-defect limbs of Pass 694 and one can work in either before its eccentricity. Write n=|H|. Choose one anchor o, the original bivalent if it exists; otherwise any site. All high sites have degree≥4. No high-high edge exists by edge minimization.

Use Mabel's written [bounded rounded-core quota](https://github.com/EvanDashRust/Conjecture-Killers/blob/99f5c7a53096a269736b964044f852199daf24b2/Research/Erdos64/work/astra63/rounded_quota.md#1-the-theorem-and-the-starting-reduction). Absolute finite K,C exist such that for any simple dyadic-free graph X, if an **edge set** T meets every 2-connected subgraph B of order 3..K with
$$
                  c(B)=\sum_{x\in B}(2-\lceil d_B(x)/2\rceil)\le2,
$$
then |X|≤C(d_X+|T|), where d_X counts sites below degree three. The compactness proof and its stationary/expander inputs are written results, not effective constants or Lean-certified proof. We choose C≥2. This is exactly the quota used locally below, not its invalid interpretation with a vertex hitting set.

Let L be the family of inclusion-minimal nonempty connected induced shores U⊂V(H)−{o}, with edge cut size two and every vertex of U cubic in the **ambient H**. The family is disjoint. Indeed for overlapping U,V, their intersection and union miss o. Since H is bridgeless, every nonempty proper cut has size at least two; cut submodularity and cut sizes two force intersection and union both to have cut two. The intersection is connected, since otherwise its components each have cut≥2. Its ambient vertices are cubic. By minimality U=V. Any such shore contains some inclusion-minimal one.

Each member of L has order at most
$$
                         K_0=\max(K,\lceil2C\rceil).
$$
Its induced graph has at most two low sites (the cut edge incidences). If its size exceeds K_0, the quota applied with T empty guarantees a bounded rounded core B inside it. All ambient sites of B are cubic, so c(B) is exactly the internal cubic-degree deficit, the number of bivalent vertices (B is 2-connected). This deficit is the original cut size of V(B) plus twice the number of omitted internal edges. Since B avoids o and H is bridgeless, its deficit is at least two; the quota bound ≤2 forces equality. B is therefore induced with a two-edge cut, connected, cubic in ambient H, and strictly smaller than the chosen shore. Contradiction. No assertion that arbitrary-degree rounded cores have only two bivalents is made.

Choose one actual internal edge of each U∈L. Such an edge exists, since a singleton ambient cubic vertex cannot have cut two.

## 2. Exact local quota, with incurred rather than hypothetical degree charges

For any U⊆V(H), write X=H[U], z_U for its number of low sites, E_U=Σ_{u∈U}(deg_H(u)−3)_+, and ℓ_U for the number of members of L wholly contained in U. Then
$$
              |U|\le C\{z_U+3E_U+\ell_U+2\mathbf1_{o\in U}\}.
                                                              \tag{1}
$$
More sharply, replace 3E_U by the actual edge-incidence cap Σ_{u ambient high in U}(deg_X(u)−1)_+.

Proof. Hit every internal high vertex's subgraph incidence by selecting all but one of its incident X edges, if present. A 2-connected subgraph meeting that vertex has internal degree≥2, so at least one chosen edge. The cost is at most deg_H(u)−1≤3(deg_H(u)−3). Also choose enough root incidences to leave one if o is not already a high vertex; this costs at most two. Any still-unhit rounded core consists entirely of ambient cubic sites, avoids o, and has deficit at most two in its own subgraph. As in §1 it is an induced cubic two-edge-cut shore. It contains a whole L member, and hence is hit by its selected actual edge. Add these ℓ_U edges and invoke the edge quota. The union count only overestimates duplicate selected edges. □

This independently verifies the local mixed-hub/cubic-shore conversion, complementing the cubic localization in [Pass 663](Pass-663.md). U may be disconnected; there is no maximum-degree restriction on H or induced U.

## 3. Fixed radial expansion, a fresh-payment recurrence, and locality

Fix **any** radial root v, distinct from the anchor if desired. Write a_i=|S_i(v)|, n_i=|B_i(v)|. Let d_U count original low vertices in U (0 or 1), and define the increasing prefix charge
$$
     P_i=3E_{B_i}+\ell_{B_i}+2\mathbf1_{o\in B_i}+d_{B_i}.
$$
A site's only new deficit in the induced ball is on its outermost layer. Thus (1) gives
$$
                    a_i\ge n_i/C-P_i.                         \tag{2}
$$
In particular on every complete step with (P_i\le n_i/(2C)),
$$
                   n_i\ge(1-1/(2C))^{-1}n_{i-1}.
                                                              \tag{3}
$$
This is a genuine **fixed multiplicative factor** (absolute but unevaluated). It is exponential over consecutive steps satisfying the explicitly stated condition. Conversely, if (n_i<(1+1/(4C))n_{i-1}), then (P_i>3n_i/(4C)). That failed-growth ball pays linearly through actual high-degree excess or the count of whole bounded cubic shores (plus at most three anchor/defect units). No assumption that P_i stays small in an unrestricted minimum.

### 3a. Fresh budget, not the same old central charge every time

Define (\rho=1-1/C\in(0,1)) and discounted volume
$$
                          F_i=n_i-C P_i .
$$
This is a signed numerical quantity; it need not be positive. Rearrange (2):
$$
           F_{i-1}\le\rho F_i+C(P_i-P_{i-1}).                 \tag{4}
$$
Therefore once F is positive, any complete steps with *no fresh high excess, no newly completed shore and no new anchor/defect* force growth by 1/ρ on F itself, regardless of the magnitude of already inherited paid charges. For a whole interval i<j,
$$
           F_i\le\rho^{j-i}F_j+
                     C\sum_{t=i+1}^j \rho^{t-i-1}(P_t-P_{t-1}).
                                                              \tag{5}
$$
The obstruction must be paid by actual fresh charges with the displayed discount; this does not turn a negative F into a ball-growth guarantee. The timing is exact: a shore enters P precisely when its last member enters the ball.

### 3b. A local shell payment law immune to inherited hub excess

Choose one representative site in each member of L. At layer i put the nonnegative charge p_i equal to three times the ambient high surplus there, plus number of representative sites there, plus the two anchor units and original-low count there. (The representative version is used only for annuli; a whole contained shore necessarily has its representative there.) For arbitrary layer interval [a,b], every new low site of its induced annulus is on an end layer. Therefore
$$
  \sum_{i=a}^b a_i\le C(a_a+a_b+\sum_{i=a}^b p_i).             \tag{6}
$$
This counts distinct actual high sites and entire disjoint shores in disjoint intervals; no inherited center is paid twice. In particular a region of volume m whose two boundary layers and original-low/anchor costs are o(m) must contain Ω(m) **fresh** high surplus or representative shores. The latter charge can alternatively use the stronger actual count of entire shores.

For a layer j and a symmetric span j−l,...,j+l of available layers let V_k be its subannulus volume of half-width k. For k≥1 equation (6) gives
(V_{k-1}\le\rho V_k+\sum_{|i-j|\le k}p_i).
Iterate and exchange the sums to obtain the exponential-distance payment law
$$
        a_j\le\rho^l V_l+
                   C\sum_{|i-j|\le l}\rho^{\max(0,|i-j|-1)}p_i.\tag{7}
$$
This is a **locality bound** on how far even a very high hub or a padded central leaf bank can pay for a wide layer. The contribution of charges far away is exponentially discounted. In particular a completely unpaid symmetric interval gives (V_l\ge \rho^{-l}a_j). Thus every long clean annular run has exponential two-sided volume growth from its middle, even if outward growth alone could run in the decreasing direction.

Mark a layer whenever p_i>0. Between marked layers the absence of any paid site forces the length of an unpaid interval to be at most (2\lceil\log_{1/\rho}n\rceil+2): take its middle, use the preceding inequality and a_j≥1. If b is the total number of marked layers about v and R_v=ecc(v), then
$$
 R_v+1\le b+(b+1)(2\lceil\log_{1/\rho}n\rceil+2).              \tag{8}
$$
Here b≤#high sites+#minimal shores+1 since the possible low site is the anchor. Thus if high sites and bounded minimal shores occur in only a bounded number of radial layers, the order grows exponentially in the eccentricity with absolute rate depending on that bound, **even if the degrees of those hubs are arbitrarily high**. This is an actual conditional radius-to-order floor. For a cubic 3-edge-connected true minimum both paid families are empty; (2) gives fixed expansion apart from the anchor constants. The earlier quota already gives a noneffective order ceiling in that restricted class; we claim the radial version, not a new absolute ceiling. Indeed the defect-free enlarged minimum after its additional preference tie-break is [3-connected cubic](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/serial_reassembly.md#the-branch-without-a-bivalent-vertex). The genuine-defect and noncubic/cut-rich possibilities are not eliminated.

## 4. The bounded shores are genuine ordinary bodies and form strings

We next charge their physical route options rather than treating a shore as a free contracted edge. If n is in the bounded range N≤K_0, the intended order bounds have a constant exceptional case. Otherwise every L member has order ≤K_0<N.

Each L is 2-connected. Its two inward ports are distinct, since a common inward incidence vertex would disconnect its other sites from the rest of the 2-connected ambient H on removal (a cubic singleton cannot be a two-edge shore). A cutvertex of L cannot be one of its ports, since at least one side would have no other exterior contact. Otherwise its deletion must split exactly two parts, one containing each port (a side without a port would again contradict ambient 2-connectivity). That cutvertex is cubic internally and splits its incidences one and two; the single edge toward one part is a bridge of L. This part, with its one original exterior edge and the bridge as its two cut edges, is a smaller eligible cubic shore, contradicting inclusion-minimality.

Thus L itself is an ordinary two-terminal body with its two ports bivalent internally, all other vertices cubic. By [three-edge margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md) at order below N, its terminal extrema satisfy p_i−2d_i≥3; by [unit passage](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/unit_passage.md#two-terminal-consequence) its menu has gcd of differences one. These are written/computer-assisted inputs with their stated order licenses. They do not assert a full interval in a single body.

The adjacency graph of distinct L members (actual edges between their vertex sets) has max degree two. Two edges joining the same pair consume both cut edges of both, disconnecting their union from o, impossible. A cyclic component would similarly have no contact outside. Hence its components are strings (possibly a singleton). A string with k members has k−1 physical joining edges and two exterior leads.

Let Q have as vertices the actual core sites outside all L. Retain bare edges between them, and replace each string by one labeled slot between its actual two exterior core endpoints. Different slots may be parallel; use the physical multigraph and preserve the edge identities. No loops if at least two core sites: a common exterior endpoint would disconnect that string on removal. The special one-core-site case is a single entire string around the anchor (otherwise the anchor is a cutvertex); this is handled by its ring cycle below. In the ordinary case Q is connected and bridgeless: deleting any core vertex leaves other core sites connected through actual H minus that vertex, hence through the slots; and each edge is on a logical cycle because each original cut edge or bare edge is on a physical cycle in H. A simple physical cycle using core edges traverses any visited whole string only from port to port. Conversely any simple Q cycle (including a two-edge parallel cycle) lifts to actual simple cycles by independently choosing one terminal path inside each involved L. The paths have private interiors, and actual core vertices occur once. We use no assumption that unweighted Q is dyadic-free.

## 5. Every circuit or long decorated return has to pay in bare edges

Let a simple Q circuit have b bare edges, t strings, and total k minimal L members on those strings, so t≤k. The fixed unit-edge count of its full physical lifting is b+k+t (all joins and exterior leads). The margin of its physical length set is thus at least
$$
       \max L_C-2\min L_C\ge 3k-(b+k+t)=2k-t-b .
$$
The variation choices are independent actual integer menus of all k bodies, each with difference gcd one and width≤K_0. Apply [uneven sumsets](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/uneven_sumsets.md#an-uneven-sumset-test). Translating minima to zero, total width≤kK_0 and total excess cardinality≥k. Hence trimming at most (H_0=12K_0²) from each extreme leaves an actual consecutive interval whenever the indicated interval is nonempty. If 2k−t−b≥3H_0 it is nonempty, upper endpoint at least twice the lower, and contains an integer power of two of length≥4. This contradicts H. Set (J_0=3H_0). We conclude the exact necessary **bare-edge payment**
$$
                2k-t-b<J_0,\qquad k-b<J_0.                    \tag{9}
$$
It also covers the one-core-site case by the physical ring (t=1,b=0), bounding its k and hence total n. Any all-decorated quotient cycle therefore has total L count <J_0, and in particular length <J_0. A large string k_e can only be bypassed by a logical route with more than k_e−J_0 bare edges, not by other decorated strings alone.

An immediate global charge applies to heavy strings (k_e\ge2J_0). Take a uniform binary even edge set of Q (actual parallel identities), decompose each into simple cycles. Every nonbridge edge has marginal probability one half (toggle an even circuit through it). A cycle containing any heavy string has b_C≥half the sum of its heavy k_e, by (9). Summing over the edge-disjoint cycles and averaging gives
$$
              \sum_{e:\,k_e\ge2J_0} k_e\le2 b_{\rm all}.       \tag{10}
$$
Here b_all is the actual number of bare core edges; even if different chosen cycles share high sites, each separate simple circuit tests a real physical cycle, and no simultaneous physical use is required. This is stronger than only bounding large-string tails by total ambient order.

## 6. All cubic shores require a linear bare-edge or high-hub payment

The following converts (9) into a global count rather than only a condition on circuits. It also describes a **local paid-or-delayed variant** below.

For core size≥2 remove all bare edges, and remove high core vertices and their incident strings, keeping the decorated graph D on ordinary core sites. Mark every remaining site that lost an incidence, and the anchor if still ordinary. Let H_*=Σ degrees of high core vertices in Q (ambient physical degrees, counting slot multiplicity). Number of marks≤2b_all+H_*+1. Removed high-incident strings either are heavy (paid by (10)), or contribute <2J_0 each, hence total O_K(b_all+H_*).

Every nonbridge block of D has bounded size and bounded total L count. Indeed each edge in it lies on a decorated-only simple cycle (parallel two-cycle allowed), so (k_e<J_0); every such cycle has length <J_0 by (9). A block on ≥3 vertices is 2-connected and any pair lies on a simple cycle, giving diameter≤J_0/2, and max degree≤3 even counting parallel edges. Thus its order is at most (1+3(2^{J_0}-1)); the two-vertex case also fits. So its total L count is at most an absolute bounded constant B_0, e.g. 3J_0 times that order bound. We increase B_0≥1 as needed. This bound is gigantic and unevaluated, but independent of n, high degrees and radius.

If b_all=H_*=0, Q is all decorated and subcubic, hence is one bounded block by original 2-connectivity, and total L count is already bounded. Otherwise every component with edges in D has a mark: no missing incident edge would make it a whole isolated component of Q. Represent its blocks, including bridges, by centers in the incidence tree. Retain the minimal subtree spanning the marks. Every block center remains: a pruned block would give a nonempty open branch attached at one actual vertex and with no missing edge or mark, making that vertex a cutvertex of Q. A component with just one mark and more vertices gives the same contradiction (there is a real outside site unless the already-handled whole all-decorated case). Singletons require no count. The only removed real sites have one incident block. Therefore the number of branching block centers and chains of degree-two block centers is O(b_all+H_*+1), by the tree degree calculation as in [thin balls §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/thin_balls.md#3-each-ball-gives-a-tree-whose-every-exit-costs-a-lot). All interior sites of each such chain are unmarked and have every Q incidence inside its blocks. Each branching block and each single nonbridge block costs at most B_0 leaves.

For any remaining chain region write K_i for the total L count of its edges and λ_i for the least sum of k_e on a simple through path between its actual ends. Each bridge contributes exactly its k_e to both; each nonbridge block costs at most B_0 in total and contributes ≥1 to every through path. Thus (K_i\le B_0\lambda_i). Chains with λ_i<2J_0 are summably bounded by the count of chains. A multi-block chain of ordinary degree≤3 contains a bridge, because two neighboring nonbridge blocks would need four incidences at their common vertex. A single bridge is also allowed. For each remaining long chain λ_i≥2J_0 designate such an actual bridge of D (nonbridge in Q). Whenever it occurs in an even subset of Q, its simple cycle in an edge-disjoint decomposition must traverse the whole chain from end to end: there are no other exits, and the edge separates its two ends *inside the chain*. A cycle containing any such designated edge has b_C≥half the sum of λ_i for all the long chains it traverses by (9). The chain interiors and edge sets are disjoint. Averaging over the uniform even subset gives Σ_long λ_i≤2 b_all, exactly as for heavy edges. In particular the bound is valid even when several paid chains share an exterior connector in Q.

Putting the counts together yields the promised global structural tax:
$$
              |\mathcal L|\le C_{K_0}(1+b_{\rm all}+H_*).
                                                              \tag{11}
$$
Since (H_*\le4 E_H) for ambient high degrees, and Σ core degrees≥3|Q|−1 with total core edges b_all+t_all and t_all≤|L|, it also gives
$$
                       n\le C'_{K_0}(1+b_{\rm all}+E_H).
                                                              \tag{12}
$$
This uses genuine bounded cube-shore menus and actual bare physical edges only. In particular, a large **cubic** minimum cannot pay for its slow growth by leaf shores alone: it has linearly many real bare edges outside all the bounded minimal shores. More generally heavy clusters, serial chains of short clusters, and high-incidence clusters are explicitly charged. Constants are not numerically evaluated. We are not claiming that bare edges already enforce a fixed radial expansion or that Q itself avoids unweighted dyadic cycles.

**Local variant / next use.** The same decomposition on a subgraph Q' of Q (mark all ordinary sites with an omitted Q incidence as well as those losing local bare/high incidences and the anchor) bounds the count of represented leaves by (C_{K_0}(1+b'+H'_*+\#\mathrm{boundary\ marks})), **except** heavy removed slots or long clean decorated chains whose designated edge is a bridge even in Q'. Indeed the block-tree count still uses ambient Q 2-connectivity to exclude pruned unmarked branches. Apply the averaging tax on the uniform even subset of Q' only to designated edges on actual Q' cycles; their marginal is one half. The remaining heavy/long objects are explicitly unresolved because their bypasses lie outside this chosen core subgraph. For radial applications one may take all core sites in a ball and allow any decorated slot with an actual transit contained in that ball. Its complete original menu can still be used for testing (9) in H; bare edges counted in Q' are actual in the ball. If a complete clean region is already in the smaller ball, any original physical exterior path inside the larger ball projects into Q' (trim its traversal of each string at its core endpoints). Thus the unresolved alternative is a real delayed-bypass obstruction for those complete regions, not a claim that every partial slot or every abstract core path is physically compatible. The projected weight of a slot may include bodies outside the ball, so do not equate represented leaf count with enclosed physical volume unless containment has separately been checked.

## 7. Next radial attack and scope

Equations (2)–(8) prove the requested fixed-factor expansion under a precise paid-budget hypothesis, and the annular form eliminates double-counting old central obstructions. Equations (9)–(12) add a geometric price to the remaining cubic-shore escape: the body count must be paid by real bare edges of the contracted core or high surplus, with long strings/chains paid linearly by actual circuit returns. The highest-value next step is to localize this payment to successive annuli, using the delayed-bypass activation machinery of Pass 696 for the regions without a local return, and to control the high-surplus escape. A fixed absolute growth rate for *every* true minimum has not been shown.

For a full minimum with a cutvertex, use its two genuine one-defect minimum limbs as in Pass 694. The above proofs are stated in the 2-connected host and do not impose ordinary minimum properties on arbitrary induced pieces. No absolute numerical order, radius or circumference ceiling follows.

[Finite controls](check_pass_697.js), [receipt](check_pass_697.txt): 500 synthetic cut graphs and two cyclic chains of diamonds (control examples, not dyadic-free candidates), seven minimal cut shores and four pairwise disjointness checks; 1,000 locality-ledger and 1,000 cycle-tax arithmetic tests. The general identities and structural implications are written, not inferred from those finite examples.

Collaborator update: Mabel [ViseRestart80](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/ViseRestart80.md) has narrowed the radius-six joint fan to five arrangements (1,4,15,18,35), with new opposite-wing restrictions and nested first-meeting controls; all five remain open, not certified realizations. Thus no use of row five as completed. Clarence and Eastern Front heads unchanged at the check. No user Codex task used.
