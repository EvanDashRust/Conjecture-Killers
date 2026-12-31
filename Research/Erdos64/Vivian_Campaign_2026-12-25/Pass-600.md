# Pass 600 — A second layer of bounded cycles after contracting chorded polygons

31 December 2026 UTC. **Written conditional quotient advance, without an order-minimum assumption in the main result.** The new work manages the degree-two chains arising when chorded polygons are contracted and sparse real exterior labels are omitted. A finite census leaves only one small type for a clean two-exit polygon; its true unit changes and real label arms then pay the number of good cells along those chains. This permits a linear hitting-set bound for short cycles in the resulting literal quotient, not merely one short quotient cycle. It is a step toward repeated compatible assembly, not an unrestricted finite ceiling.

## 1. Updated collaborator inputs

Mabel at [34b027b7](https://github.com/EvanDashRust/Conjecture-Killers/commit/34b027b7d1e6f7e6091611cad1ca61069be8ee60) has supplied several new theorems without needing a minimum-order comparison.

* [Absolute chord quota](https://github.com/EvanDashRust/Conjecture-Killers/blob/34b027b7d1e6f7e6091611cad1ca61069be8ee60/Research/Erdos64/work/astra63/absolute_chord_quota.md): absolute finite A,C such that any hitting set Z of chorded cycles of lengths at most A in a simple dyadic-free graph of order n satisfies \(n\le C(d+|Z|)\), where d counts vertices of degree below three. This is an order-independent linear packing theorem at arbitrary degree. Its proof uses marked limits, stationary turn recurrence, short-cycle splitting and the priority quotient. The [subcubic version](https://github.com/EvanDashRust/Conjecture-Killers/blob/34b027b7d1e6f7e6091611cad1ca61069be8ee60/Research/Erdos64/work/astra63/bounded_chord_quota.md) admits explicit but huge recursions. The [separate review](https://github.com/EvanDashRust/Conjecture-Killers/blob/34b027b7d1e6f7e6091611cad1ca61069be8ee60/Research/Erdos64/work/astra63/chord_quota_audit.md) audits transport, split-copy incidences, true ports and gives an effective bounded-degree argument. I have reviewed the statement and proof outline, not independently replayed the full limiting proof.
* [Chorded exits](https://github.com/EvanDashRust/Conjecture-Killers/blob/34b027b7d1e6f7e6091611cad1ca61069be8ee60/Research/Erdos64/work/astra63/chorded_exits.md): in a shortest chorded polygon whose marked ports have no internal pair at distance \(2,6,14\) (by simple paths), there are two unmarked ports with a two- or six-edge internal route and a signed four-against-four difference two among their real prices. The chosen exterior edges are then fixed across the menu. Its local proof uses the one/two interlaced-chord classification and a finite Boolean test; avoid changing the outer endpoints after choosing the menu. We use only the power route and the gcd-one-or-two conclusion, not the signed-margin refinements.
* [Priority quotient](https://github.com/EvanDashRust/Conjecture-Killers/blob/34b027b7d1e6f7e6091611cad1ca61069be8ee60/Research/Erdos64/work/astra63/priority_quotient.md), in particular §5: for a simple sufficiently high-girth quotient with bounded connected physical cells, few vertices of degree below two, and a positive density of good vertices with specified incident seams offering a bounded menu of difference gcd a power of two, a simple quotient cycle has a genuine dyadic lift. Counting good bivalent vertices is permitted with **at most one counted bivalent per maximal bivalent chain or bivalent cycle component**. No other turns are assumed variable. This version uses the earlier written dyadic-step projection result.

These are named written inputs, not claims of end-to-end formal verification. Write c for the absolute edge-density bound \(e(H)\le c|H|\) for any dyadic-cycle-free graph H, supplied by the [high-average-degree theorem](https://arxiv.org/abs/2010.15802) as used in the quota proof. Enlarge A,C,c to at least one, and A to an integer. Clarence remains at 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front at 55ced8de339b97fe1ba9069918c8357455269cb4.

## 2. Statement: linear short-cycle quota *after* the polygon contraction

There exist absolute positive constants \(\varepsilon,\lambda\) and an integer \(L_0\), depending only on the preceding inputs, with the following property for sufficiently large n.

Let G be an arbitrary finite simple dyadic-free graph of order n. Take any real label set \(Y_0\) including all original degree-below-three sites, with \(|Y_0|\le\varepsilon n\). Pick a maximal physically vertex-disjoint packing of chorded cycles of length at most A in \(G-Y_0\) (shorten each inside its own vertex set to a shortest chorded polygon and keep its actual chords). Replace each such polygon by one cell and each other site of \(G-Y_0\) by its own singleton cell. Retain **all** physical edges between different cells as separately labeled unit seams. Call the resulting loopless multigraph Q. The internal polygon has bounded order at most A; only seams are edges of Q. Parallel seams are permitted and a pair of them is a quotient digon.

Then every set W of cells meeting all simple quotient circuits with at most \(L_0\) seams (including digons) contains at least \(\lambda n\) cells. In particular any maximal disjoint packing of these quotient circuits covers at least \(\lambda n\) cells and contains at least \(\lambda n/L_0\) circuits. The constants are not evaluated. Each selected circuit lifts through true internal passages to a physically simple cycle of length at most \(A L_0\); lifts of different members are physically vertex-disjoint. This is a further bounded-cycle supply on the graph **after** the first contraction, not a claim that the lifted circuits are dyadics or each uses a selected variable turn.

The main issue is that some good polygon cells become bivalent when labels are removed, and the arbitrary-degree priority theorem cannot count arbitrarily many such cells on the same bivalent chain. We give the required global chain payment below.

## 3. A finite local classification of two surviving seams

Let C be a shortest chorded polygon as in the local exit lemma. Suppose all its sites have original degree at least three. Outside a given label set K, exactly two physical edges leave C, at different unmarked ports x,y and to sites outside C. Fold all K incidences from C to a single new site z **only for this polygon**. If the fold is simple and dyadic-free, the following classification holds.

By the shortest-polygon classification, C has r chord endpoints, \(r=2\) (one chord) or \(r=4\) (two interlaced chords), separated by gaps of length at least two. Each port is a non-chord-endpoint and has exactly two edges inside C. All ports except x,y see z, since there are no other surviving exterior edges. Any two such marked ports at internal distance two would make a square through z.

In a gap containing k ports, the pairs of ports two apart form two path graphs (one on each parity). To avoid marking both endpoints of any such edge requires at least
\[
       \left\lfloor{\lceil k/2\rceil\over2}\right\rfloor+
       \left\lfloor{\lfloor k/2\rfloor\over2}\right\rfloor
                      \ge (k-2)/2
\]
unmarked ports. Sum this inequality over the r gaps of the polygon, which has m-r ports in all. Since at most two are unmarked, \((m-3r)/2\le2\). Hence \(m\le10\) for one chord and \(m\le16\) for two. This is a finite reduction, not a heuristic cutoff on the polygon girth.

I independently enumerated every cyclic gap list with these bounds (up to dihedral symmetry), and every two-port choice. Build the actual polygon and its chord(s), reject any internal dyadic, then add the single apex adjacent to all the other ports. Extra incidences to the apex, if present, can only add cycles and need not be tested to obtain a necessary condition. The [checker](Check-600-Local.js) enumerates simple dyadic cycles by DFS on these actual small graphs. Of 108 base lists, 27 have no internal dyadic; they have 986 two-port choices. The apex gives a dyadic in 983 choices. The **only three survivors** are the hexagon with arc gaps \((2,4)\) at its unique chord. With the chord at \(0,2\) and ports \(1,3,4,5\), their data are:

| Two unmarked ports | True internal passage menu |
|---|---|
| \(1,3\) | \(\{2,3,4,5\}\) |
| \(1,5\) | \(\{2,3,4,5\}\) |
| \(3,5\) | \(\{2,3,4\}\) |

These are checked by enumerating simple paths, not walks. In every survivor there is an actual unit change at the fixed two ports. There is also a reference path between those ports visiting a marked port (choose an arc through one of the other two ports); it gives a direct one-edge arm to the **actual** K label chosen at that marked port. See the [finite receipt](Check-600-Local.txt). These properties suffice for the chain argument; they do not require using the reference route at the same time as the alternative unit pair.

A failure of the entire separate K-fold, even in the presence of extra K incidences, yields a real power path between **different** K labels with open interior inside C. Duplicate merged edges give length two. Otherwise a new dyadic must use z; after unfolding its two incidences, equal actual label would already give an old cycle. Every such path has length at most \(A+1\), and the interiors of paths from different polygon cells are disjoint. At any common power price the projection on K is a simple dyadic-free graph (parallel links give a dyadic; simple cycles lift by the common multiplier). Hence a family of bad folds on distinct polygons costs at most
\[
                          c |K|\lfloor\log_2(A+1)\rfloor .      \tag{1}
\]
This charge uses the original graph, not a forced-cycle theorem for the smaller fold.

### Additional order-comparison consequence

If G itself is of order at most the one-defect minimum N, and the full shortest chorded polygon together with any two outside labels is strictly smaller than N, it has in fact at least three different true exterior labels **before** any deletion. Zero or one label contradicts the one-defect comparison, keeping a single boundary site if its degree is at least two and pruning it if a leaf. With two labels, each has at most two incidences into the polygon, since otherwise the retained graph at that label is full and only the other label can be deficient (prune it if a leaf). There are at least four ports, and the only possibility with at most four external incidences is the \((2,4)\) hexagon above. All four ports must have one exterior incidence, with two at each label. Of its ports, 1 cannot share a label with 3 or 5 by the two-edge internal route. Its only partner is 4, leaving 3 and 5 on the other label, also giving a square. Thus two true labels are impossible. This extra claim is not used in the order-independent quota below.

## 4. Pay all clean bivalent chains by private real openings

Use Q after deleting some cells and augment K to include all their physical vertices and \(Y_0\). Write \(h=|K|\). Assume the remaining quotient is simple. Its cells are unchanged surviving polygons and singletons; every seam between them is still a real physical edge. Re-evaluate the good turns of the surviving polygons using actual ports unmarked with respect to K. There may be different fixed exit edges than before the deletion; we make each choice once and no subsequent route uses another pair from that cell.

A surviving polygon with a marked pair linked inside C at distance \(2,6,14\) is called an exit failure. The two K incidences appended to that path give power \(4,8,16\); hence the actual labels differ. Select one witness per failed polygon and project its power class. At most \(3ch\) polygons fail. For every other polygon the local exit lemma supplies an unmarked port pair, each with a true outside-K incident edge because the ports were originally full. The outer endpoints are different, and their neighboring cells are different since the surviving quotient is simple. The two designated seams and the internal menu constitute a good turn of the §5 priority version: all prices are bounded by \(A+1\), and the four-term difference two implies nonconstant difference gcd one or two. These good vertices have degree at least two. No degree bound on any of the original vertices has been used.

Let m be the number of good polygon cells of quotient degree two. Let \(c_0\) count the components of the graph induced by quotient bivalent vertices that contain at least one such good polygon (paths or cycle components). We prove an absolute bound
\[
                         m\le C_1(c_0+h+1)                     \tag{2}
\]
for a finite constant \(C_1\) depending only on A,c and the integer-selection lemma. It is essential that h occurs only linearly.

Break the bivalent chains at every exit-failed polygon and every degree-two good polygon with a failed K-fold. By (1) the total number b of these breaks is at most
\[
                      b\le c h(3+\lfloor\log_2(A+1)\rfloor).
\]
Open each relevant bivalent cycle component at one arbitrary cell too, losing at most \(c_0\) good cells. These openings are only restrictions on the paths we test, not new deletion labels. There are at most \(R\le c_0+b\) remaining runs containing good polygons. Discard singleton-only runs. Write \(m'\ge m-b-c_0\) for the retained number of good polygons. Each retained run is a true sequence of disjoint cells; adjacent cells are joined by the actual seam, and the only interior vertices of its polygon cells are those in the small polygon. Every retained polygon is an exceptional clean hexagon of §3.

There can also be singleton bivalent cells. Each is an originally full physical site with exactly two remaining seam edges and consequently at least one real neighbor in K. On any stretch of consecutive singleton bivalent cells choose disjoint triples and use one unit arm to K at the first and last of each triple. The two seam edges plus two arms give a length-four physical path or a dyadic cycle if its endpoints agree. Across all runs their distinct-label projections number at most \(ch\). There are at most \(m'+R\) singleton stretches, so the number \(v_s\) of singleton cells in the retained runs satisfies
\[
                            v_s\le 2(m'+R)+3ch.               \tag{3}
\]
Again labels are paid globally, not once per run.

### Reference stations and real increments

On the good polygons in their order within each run alternate arm stations and switch polygons, starting with a station. A station uses a fixed true passage visiting one of its marked ports and its one-edge arm to its **actual** K label. A switch polygon uses its shorter unit-pair route as the baseline. Concatenate these passages with the actual seams and singleton visits. Each run is one genuine simple baseline path, and the total of their path lengths plus their number is at most
\[
                       6m'+v_s+R\le8m'+3R+3ch.              \tag{4}
\]
Here a hexagon internal passage costs at most five and a seam one. No weight is assigned to a nonexistent edge. A station arm is private off its base and chosen endpoint. Station-to-station sections have one independent unit-increase option in every intervening switch. They stay on the chain of cells, never visiting K except at the two final arm endpoints. If two retained stations have baseline positions \(F_i<F_j\), then using the two arms gives every actual length
\[
                      F_j-F_i+2+u,\qquad 0\le u\le j-i,       \tag{5}
\]
where indices refer to the ordered stations in that portion of the run. Equal label means a cycle, different label means a path. The actual arm labels may vary arbitrarily.

### Fixed-size station blocks

For a numerical but deliberately huge constant let \(\rho_0=1/200\), \(b_*=\lceil\log_2(1024/\rho_0)\rceil\), \(E_*=(b_*+4)(1+2^{21}b_*)\), \(e_*=b_*+E_*+2\), \(B_*=2^{e_*}+1\). If
\[
                     m'<12B_*(R+(c+1)h+1),
\]
it is already bounded as desired. Otherwise there are at least \(m'/2\) stations. Divide each run's ordered stations into full blocks of \(B_*\), discarding the incomplete final block. Their total count is at least \(m'/(2B_*)-R\ge m'/(3B_*)\). By (4) their total span plus one is at most \(9m'\); indeed each block is a disjoint subinterval of one baseline path. Thus at least half of the full blocks have span plus one at most \(200B_*\), and each such block has density at least \(\rho_0\), span at least \(B_*-1\).

Use the [nested-scale integer selection theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/discrete_scales.md#sharper-dependence-by-counting-at-nested-scales) on (5). Step is one, correction is two. All dyadics past the lower cutoff are eligible. The exceptional count is at most \(E_*\); the span gives more eligible exponents than that. Every good block therefore supplies one true power opening of length at most \(200B_*\). It cannot close at the same K label. The unused whole switch polygon between station blocks makes their chosen paths disjoint outside K, including all seam and arm interiors. Projection pays at most \(ch\lfloor\log_2(200B_*)\rfloor\) good blocks globally. We deduce
\[
                       m'/(6B_*)\le ch\lfloor\log_2(200B_*)\rfloor .
\]
This or the previous small-count case proves \(m'=O_{A,c}(R+h+1)\), and with the explicit break counts proves (2).

This argument uses the batch projection principle of [Pass 599 addendum](Pass-599-Addendum.md) at constant caps and step one. It is not a cycle constructed by concatenating incompatible quotient turns. In particular, no relation between the true labels of different station blocks is required.

## 5. From good cells to a robust short quotient cycle packing

Take \(|Y_0|\le n/(4C)\). The initial maximal packing covers all short chorded cycles outside \(Y_0\), so its number k obeys
\[
        n\le C(d+|Y_0|+Ak)\le C(2|Y_0|+Ak),
           \qquad k\ge a n,\qquad a=1/(2AC).
\]
Only the original polygon cells need be disjoint; do **not** demand disjoint external terminal sites across cells. It is also unnecessary to discard all vertices of large degree. This avoids the loss depending on the degree of an exterior contact.

Let W hit all quotient cycles of length at most \(L_0\) seams, including digons. Write Q' for Q-W and \(K=Y_0\cup\bigcup_{w\in W}\text{cell}(w)\), so \(h\le |Y_0|+A|W|\). All original material outside K is still in its own original cell, with every surviving seam retained. Thus if W is small, we can **reevaluate** the selected turn in every surviving polygon using the actual current outside labels, as in §4. We need not split unselected or failed polygons into smaller cells: that would reintroduce short cycles to the quotient. Since Q' has no digons and no short cycles it is simple, and new exterior contacts at a good polygon really go to different neighboring cells as required by the priority theorem. The two terminal edges are fixed once chosen.

The number of good polygon cells is at least
\[
                       k_g\ge an-|W|-3ch.                      \tag{6}
\]
A singleton of degree below two in Q' was originally full, so it has at least two distinct K neighbors. The two-edge path through it gives a power projection and pays at most ch such singleton cells. A polygon of degree below two must have failed the good exit test, which pays at most \(3ch\). Thus the total z of degree-below-two cells satisfies
\[
                               z\le4ch.                        \tag{7}
\]

Fix
\[
 \alpha=\frac{a}{8\max(1,C_1)},\qquad
 \theta=\min\left\{\frac{1}{4C},\
     \frac{a}{2(1+3c)},\ \frac{a}{16\max(1,C_1)},\
     \frac{\alpha^2 a}{80000c}\right\}.
\]
Take \(|Y_0|\le\theta n/2\), and suppose \(|W|<\theta n/(2A)\), so \(h\le\theta n\). Then (6) gives \(k_g\ge an/2\). Write \(n'=|Q'|\), so \(an/2\le n'\le n\).

If at least \(an/4\) good cells have degree at least three, count them in the priority theorem. Otherwise at least \(an/4\) good cells are bivalent. By (2), for sufficiently large n their distinct bivalent chains/cycle components number at least \(an/(8\max(1,C_1))\). Choose **one good bivalent cell per chain or cycle component**. In either case count at least \(\alpha n'\) good vertices of permitted types; uncounted good cells need not be discarded or given any special priority. Equation (7) ensures
\[
                              z\le\alpha^2 n'/10000 .
\]

Apply the [second version of the priority theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/34b027b7d1e6f7e6091611cad1ca61069be8ee60/Research/Erdos64/work/astra63/priority_quotient.md#5-a-second-version-permitting-unbounded-physical-prices) with bounded physical cells (e.g. size cap \(A+2\)) and the bounded menus of difference gcd one or two including both fixed seams from the chorded-exit theorem. All internal edges/seams here are unit physical paths; each candidate menu avoids other sites of the neighboring cells, and is nonconstant with a power-of-two difference gcd. Its parameters now depend only on A,c,C and the preceding **absolute** chain bound. Choose \(L_0\) at least its promised girth threshold. Our Q' is simple and has girth greater than \(L_0\), so that theorem gives an actual dyadic cycle in G, contradiction.

Thus \(|W|\ge\lambda n\) with \(\lambda=\theta/(2A)>0\). This proves the hitting-set quota in §2 with \(\varepsilon=\theta/2\). In a maximal disjoint packing of short quotient circuits, their union meets every such circuit. A simple circuit lifts by choosing a simple internal connection of its two contact sites in each visited polygon (or the trivial turn if they coincide). A digon lifts similarly; not both turns can be trivial, because then both seams would be the same original edge, contrary to simplicity. So a lift is an actual simple cycle of length at most \(AL_0\), and different quotient circuits in the packing have disjoint physical cell supports.

The statement has no comparison at an order-minimum; unlike the minimum-degree cap in some earlier expander proofs, the constants controlling degree-two loss and bivalent switches do not depend on the degrees of surviving singleton or outer terminal vertices.

## 6. Checks, scope, and further assembly

[Local checker](Check-600-Local.js) and [receipt](Check-600-Local.txt) independently verify the finite at-most-two-seam fold classification, including all 986 port choices in the dyadic-free base lists. [Chain checker](Check-600-Chain.js) and [receipt](Check-600-Chain.txt) build actual singleton/hexagon chains with private two-contact cells and label endpoints. They verify 1,622 real four-edge triple openings, 141,871 station pairs and 425,613 independent physical path/cycle adjustments, including 340,215 distinct-label paths and 85,398 same-label cycles. A further 6,869 block tests confirm privacy off labels. The synthetic inputs are not claimed to be dyadic-free graphs; the tests verify routing and price identities, not the upstream infinite arguments. No arbitrary collaborator script and no user Codex workload were executed.

This is a second-scale quotient packing theorem. It does **not** say that a single short quotient circuit visits many good turns, nor that a cycle meeting a good cell uses its specified pair. In particular, contracting the new circuits into bigger cells does not automatically preserve good roles, and we have not established an iteration with bounded losses. A promising next lane is to preserve a positive fraction of compatible true switches while merging bounded quotient cycles, or force some short quotient cycles through the specified turns by refining the retained priority graph. The global sparse-separator restriction of [Pass 599](Pass-599.md) and this bounded second-scale supply apply to different aspects of the same remaining nonexpanding case. Closing their physical assembly is still needed. **Unrestricted #64 remains open.**


## 7. Late collaborator advance: finite nilpotent-commutator groups and a girth-six obstruction

Mabel advanced to [9814542b](https://github.com/EvanDashRust/Conjecture-Killers/commit/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae) while this pass was being written. [Nilpotent derived Cayley](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/nilpotent_derived_cayley.md) asserts the conjecture for **every finite group with nilpotent commutator subgroup**, including all finite supersolvable groups. It uses removal of a normal Sylow 2-subgroup, a reduction to thirteen base presentations, the nilpotent two-lobe cover transfer, and two independently written finite certificate replays; no comparison with a minimum graph. We have reviewed the statement and dependencies, but have not independently replayed those new certificates here. [Abelian Haar direct](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/abelian_haar_direct.md) simplifies the three-shift abelian step to explicit short words; [nilpotent Haar](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/nilpotent_haar.md) extends the two-lobe transfer, [character lifts](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/character_dumbbell_lifts.md) treat sufficiently large abelianizations through deeper derived series, and [cyclic directions](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/cyclic_normal_directions.md) constrain rotation orders in finite simple group Cayley graphs using [direct exit arithmetic](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/cayley_exit_no_table.md).

The [hexagon girth control](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/hexagon_girth_control.md) is particularly relevant to the local-packing strategy: an explicit family of finite connected 3-connected bipartite cubic Cayley graphs of girth six, with two hexagons per site and nilpotent commutator subgroup, can have arbitrarily long **first** dyadic cycles. These are not counterexamples (the restricted group theorem guarantees a dyadic). The construction approximates hexagons joined along matching edges in a free-product Haar graph using a truncated alternating-word algebra over \(\mathbb F_3\), excluding bounded alternating relations. It shows why abundant short ordinary cycles or fixed girth cannot by themselves be interpreted as a bounded-length dyadic forcing argument. The new restricted group theorem adds no unrestricted finite graph ceiling.
