# Erdős #64 · Research handoff · 23 December 2026

**Paused at the user's request. Unresolved.** No verified full proof,
no counterexample and no pending calculation. The present direction is
worth a focused further attempt. A quantitative abundance of lengths
and an exact hit at a given length are still far apart.

[Canonical entry](../../RESUME.md) · [all proof files and reviews](CATALOG.md) ·
[earlier results, corrections and failed experiments by topic](../../ASTRA_PROGRESS_23.md) ·
[source audit](restart_sources_22.md). This record supersedes earlier
work priorities. The full arguments are preserved in the linked proof
files, with their own hypotheses and references. Read this document
with those files. The digest alone is insufficient to verify the long
proofs.

The session started at c777f06 on research/erdos64-astra63. The last
main mathematical commit before consolidation was 4f4dfbb. Short
hashes below identify revisions, including the applicable inputs at
the time. Use the final branch versions for corrections. A written
result means a manuscript argument, sometimes depending on earlier
computer-assisted lemmas. A review is a separate reading of the
indicated steps, with its cited inputs assumed. No independent
end-to-end certification, referee acceptance or new Lean theorem
is claimed. The two incoming drafts at shutdown are quarantined
from the conclusions.

## 1. The target and the exact reduction

For every finite nonempty simple undirected graph of minimum degree
at least three, is there a simple cycle of physical edge count
\(D=2^k,\ k\ge2\)? Call the avoidance of all such cycles dyadic-free.
A power price on a path may include 1 or 2 where explicitly allowed.

**Elementary equivalence.** Let N be the minimum order of a nonempty
dyadic-free graph with minimum degree at least two and at most one
bivalent, or infinity if absent. The question has a negative answer
iff N is finite. The only nontrivial direction follows by identifying
the bivalents in two disjoint copies if one is present. The joint has
degree four. Every simple cycle lies in a single copy.

At finite N minimize edges next, then prefer one defect. A minimizer H
is connected by restriction to a component. At a cut vertex retain a
component missing the defect with the cut vertex, deleting the cut
vertex again if a leaf. Only one deficit can remain, contradicting N.
Thus H is 2-connected. If there is no defect H is cubic, since deleting
an edge at a higher-degree vertex creates at most one bivalent. If
there is a defect q both neighbors are cubic, since otherwise deleting
q contradicts N. In the cubic case take any q. Hence \(B=H-q\) is
connected with exactly two or three bivalents \(T=N_H(q)\), respectively,
and all other sites have degree at least three. There is no common
neighbor of two members of T in B by square exclusion.

**What would finish the proof.** Force a simple path of length \(D-2\)
between some two distinct members of T. Its edges and the two edges
at q form one simple cycle. Conversely, for dyadic-free B with exactly
these degrees and no such path, adding q gives a counterexample to the
one-defect assertion. See [terminal comparison](terminal_comparison.md)
for the forced \(D-1,D'\) prices at nonadjacent pairs, the adjacency
exceptions and the cubic tie-break. Powers in different tests may differ.
There is no general reduction to a cubic or triangle-free graph here.

M denotes the analogous minimum allowing **two** bivalents. Then
\(M\le N\). At M a minimum-edge minimizer has two nonadjacent bivalents
and adjoining their edge gives a 3-connected graph
([proof](../shore_push/UnrestrictedPoleCuts.md)). Excluding finite M would
suffice. Finding such a graph would leave #64 open. A result at order
at most M cannot simply be applied to B. All asymptotic arguments with
order tests are uniform implications. One cannot vary a fixed global
minimum or conclude that the unknown finite range has been covered.

## 2. What changed in this session

### Large hosts and degree growth

* **253fb3f and 62c1dd6, written without a minimum-order test.**
  Fix Δ. If G is a dyadic-free subgraph of a finite simple 3-connected
  host H, \(\Delta(G)\le\Delta\), and z sites in G have lost at least
  one H incidence, then \(|G|\le C_\Delta(1+z)\). In particular all
  sufficiently large 3-connected graphs of bounded maximum degree
  have a dyadic cycle, and hitting all of them requires linearly many
  vertices or edges. Constants are unevaluated. This strengthens the
  earlier fixed-minor and tight-exterior cases. The physical proof
  packs distant excursions into disjoint adjustable three-fans and
  uses the unequal-price scale count to exclude that packing.
  [Main theorem](bounded_degree_three_connected.md) ·
  [loss theorem](linear_loss.md) · [fan packing](patch_fans.md) ·
  [count](fan_scales.md) · [projection review](adjustable_review.md).
* **f982d1c.** Drop the degree cap. For fixed \(D_0\ge3\) let Y be
  the vertices of G of degree above \(D_0\) and \(B_0=Y\cup N_G(Y)\).
  Deleting Y gives
  \[
    |G|\le |Y|+C_{D_0}(1+z+|B_0\setminus Y|).
  \]
  The closed neighborhood must have positive lower density at every
  fixed threshold when \(z=o(|G|)\). With uniformly integrable
  degrees at a uniform vertex and m vertices in disjoint paths or
  cycles whose minimum order tends to infinity, \(z=o(m)\) forces
  \(|B_0|/m\to\infty\). This does not give an explicit rate of
  growth of maximum degree. [Proof](degree_tails.md).
* **ac9e699 and f5e9a4e.** For a dyadic-free J let \(F=J-Y\)
  have degree at most Δ and mark F sites adjacent to Y. Suppose every
  nonempty U in F avoiding damage Z has at least two outside neighbors
  in F, and at least three if U contains no mark. Then
  \(|F|\le C_\Delta(1+|Y|+|Z|)\).
  [Many hubs](many_hubs.md) · [review](many_hub_review.md).
  Without the first neighbor condition the [donor proof](hub_donors.md)
  gives bounded comparisons at sparse hubs in 3-connected hosts.
  In particular at a large two-defect minimum a positive fraction
  \(c_\Delta\) must exceed each fixed Δ. This last conclusion uses
  the two-defect comparison.
* **26c88af and a52e473.** [Bounded witnesses](bounded_witness.md)
  give a linear order bound in low sites plus disjoint bounded
  supports even with no connectivity hypothesis. Under the
  [restricted version](missing_terminal.md) the remaining alternative
  to a one-defect witness is a bounded physical 2-connected graph
  with three bivalents, 3-connected after adjoining their common new
  neighbor, excluding \(D-2\) at one designated pair. It may be
  required nonbipartite. This yields the
  [bipartite volume bound](physical_three.md) used below. The other
  pairs need not share the exclusion. The size constants have no
  usable numerical bound.

### Parity, opposite-parity detours and how the count works

Here z counts sites of degree below three unless specified otherwise.
Use m edges for the longest s,t path P of an attainable parity, and K
for the number of distinct lengths in that same parity. A proper ear
has distinct ends on P and its interior outside P. A chord is allowed.
Its saving is span minus length. Its color is this saving modulo two.

1. **Earlier shortening results.** Below N the first same-parity
   gap below m is \(O(z+\sqrt{\Delta_P(m+1)})\) for the maximum
   degree on P, floored at one. A hole in even savings \((a,g]\)
   gives \(g=O_{\Delta_P}(z+\sqrt{(a+1)(m+1)})\). With \(z=o(m)\)
   and the sum of degrees on any \(o(m)\) P sites also \(o(m)\),
   one can exceed any sublinear initial band by a sublinear even
   saving. [Square-root proof](square_root_gap.md) ·
   [band proof](parity_band.md). The [degree-free ordinary gap](two_defect_hubs.md)
   and [even saving](two_defect_even_gap.md) use order at most M
   and an ordinary maximum. In the older [four-detour argument](../../ASTRA_PROGRESS_23.md#the-four-detour-argument-and-its-limits)
   two colors each occur twice, and the actual socket matching gives
   a single path. The sublinear gap there is scaled by ambient order.
   Even a gap of two can skip the requested integer.
2. **Opposite parity.** An even-saving ear cannot exceed its span.
   An odd-saving ear can. In a dyadic-free G of order at most N, every
   ear through a component off P with all its sites of degree at least
   three nevertheless has length \(O(m)\), independently of degree
   or ambient order. For an ear Q longer than \(2m+2\), a site more
   than m edges from each end cannot reach a third P site away from
   P and Q. One of the two resulting long ears would preserve parity.
   Every shortcut at this central site has the parity of its Q span,
   since flipping Q would retain more than m edges and give a longer
   path of P's parity. First-hit paths propagate this to other contacts
   of a component there. An odd cycle inside would give both parities
   by two disjoint links. The central part with Q therefore has a
   bipartite coloring and only \(O(m)\) possible low sites. Apply the
   bipartite volume theorem. [Full proof](large_odd_ear.md).
   No comparable statement for an arbitrary damaged component follows.
3. **fc45d84, written with targeted reviews and inherited computational
   inputs.** Put \(F(t)=\exp(C\sqrt{\log(2t)\log\log(4t)})\) with
   sufficiently large absolute C. Without degree or volume caps, at
   order at most N,
   \[
                  K+z\ \ge\ m/F(m).
   \]
   For \(z\le m^{1-\delta}\), fixed \(\delta>0\), this gives
   \(m^{1-o(1)}\) distinct lengths in the chosen parity. The earlier
   ordinary estimate at 088dafa used a larger loss and imposed no
   parity. Read [ordinary growth](length_growth.md) and
   [rank refinement](length_rank.md), then
   [one color](parity_growth.md), [two sides](parity_hulls.md),
   [singleton correction](parity_singleton.md),
   [odd anchors](parity_middle.md), [free labels](parity_reduce.md),
   [exact pairs](parity_exact.md), [virtual choices](parity_virtual.md),
   [assembly](parity_global.md) and [assembly audit](parity_global_review.md).
   In outline, two same-color ears can change length evenly on the
   prescribed reversal. Extreme odd substitutions separate the two
   sides from the middle. The matching and rank bounds control the
   remaining assignments if few lengths exist. The resulting retained
   graph has order \(O(m)\) with \(o(m)\) low sites and carries the
   long path, contradicting the no-linear-packing input. The singleton
   case is essential when several branches use the same contact.
4. **Every edge at N.** Let H attain N and have circumference c.
   Delete \(e=uv\). Total degree deficit to three is at most three.
   Bipartite parts of sizes a,b and deficits \(z_a,z_b\) would satisfy
   \(3a-z_a\le a+2b-2\) and the reverse inequality with parts exchanged,
   by the [capacity proof](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees).
   Summing requires at least four. Link u,v disjointly to an odd
   cycle at distinct sites in H. The links cannot traverse e, and
   the arcs give both parities in \(H-e\). A longest cycle gives
   ordinary maximum at least \(c/2-1\). Apply the central argument
   above to an ordinary longest path against the other parity's maximum.
   Both maxima are \(\Omega(c)\) for large c. Restoring e swaps parity,
   so **every edge belongs to cycles of at least \(c/F(c)\) different
   lengths of each parity**, enlarging C. See the last section of
   [the proof](parity_global.md). A set this large can omit every power.

### Where actual intervals are known

* For a **shortest** path of one attainable parity of length a,
  [parity_superlinear.md](parity_superlinear.md) allows arbitrary
  ordinary distance. Assume a connected dyadic-free subgraph of a
  3-connected host, bounded maximum degree in the subgraph, at most
  \(Ca^{1-\delta}\) sites losing host incidences, the stated hereditary
  site estimate and ordinary maximum at most \(Ca^{1+\beta}\).
  For \(0\le\beta<3/17\), large a and positive \(r=o(a)\) with
  \(r+a\) even there is a \(D-r\) path. For \(\beta<3/20\)
  there is an interval in that parity as specified there. The
  [common cut](shortest_parity_cut.md) requires a simultaneous pair
  on two rails. Separate paths of suitable lengths do not suffice.
* Without degree bounds the [ordinary margin](ordinary_margin.md)
  strengthens doubling. [With damage](damaged_margin.md) for connected
  dyadic-free graphs below N one has \(b\ge(2+\delta)d-K_0 k\)
  for maximum and minimum lengths b,d, where k is total deficit to
  degree two at the terminals and three elsewhere. See also the
  [sharper 2-connected coefficient](damaged_review.md),
  [weighted version](weighted_damage.md) and [second band](second_band.md).
  A limiting normalized [interval](hub_interior.md) for longest lengths
  tending to infinity with \(z=o(m)\) gives no integer coverage.
* **70d05ea.** [Localized exact shortening](local_exact_chain.md)
  does give integer coverage. For order at most N, disjoint locally
  longest paths of total length m tending to infinity, \(o(m)\) paths
  and low sites, require for each fixed \(\alpha>0\) a vertex set U
  with \(|U|\le B_\alpha m\) and
  \[
     |V(\text{paths})\setminus U|+|N_X(U)\setminus U|\le\alpha m. \tag{L}
  \]
  Then every integer from \((1/2-\gamma)m\) to \((1-\eta)m\)
  occurs as total length with the original pairs, for some absolute
  \(\gamma>0\) and any fixed small \(\eta>0\). Sparse prescriptions
  survive. For one path, take \(\eta<2\gamma\), shift by two, and
  the interval contains a dyadic. [Line review](line_chain_review.md).
  Establishing (L) for an appropriate path in B would settle this
  large-scale branch. There is no proof of (L) in general.

## 3. Shared vertices and the newest results

**Why the packing work matters.** In B above, for each fixed L at
least two and large m, a longest terminal path in its own parity
has \(\Omega_L(m)\) returns of length at least L with disjoint
interiors and distinct starts unused as arrivals. Arrivals may repeat
([dfaa368](oriented_returns.md), [audit](long_ab.md)). The private
arm estimate works for hubs **off** a packed path. The
[on-path example](ui_review.md) has a 24D cycle, a common vertex
and \(D/8\) arms offering lengths \(5D/4-2,5D/4\), for powers
\(D\ge128\). A globally longest path includes the hub, leaving
linearly many further arms. It has bivalents. It rules out the
unqualified extension of the count, with no implication against #64.
Cutting out a hub can disconnect the path. A projected circuit visiting
it twice cannot be counted as a physical simple cycle.

**491c5b1 to 4f4dfbb.** For the density alternative use a dyadic-free
X of order at most N and mark Z including every low site. Fix a path
bound w and multiplicity parameter D. The [pair theorem](parallel_labels.md)
gives \(n=O_{w,D}(1+|Z|+P+S)\), with n the order. For any h disjoint
paths on m sites it also gives \(m=O_{w,D}(h+|Z|+P+S)\).
P packs disjoint connected interiors off Z with exactly two outside
neighbors and an internal path longer than w. S counts the specified
disjoint three-contact records. In a record U the only outside
neighbors are x,y,z. There are one or two edges to x, one each to y,z
at distinct inward sites. The supports \(U\cup\{x\}\) miss Z, one
another and all labels y,z. Merging the two labels with just the
incidences at U retained gives a dyadic-free graph. Require also
the two-contact exclusion and path threshold in that theorem.
At dyadic scale T of the internal maximum the **same unordered pair**
must recur at least \(\lceil DT^{10^{-6}}\rceil\) times. Earlier
[low density](low_density.md) only repeated individual labels.
The improvement projects distinct pairs with comparable prices.
A long simple cycle would lift by independent passage addition.
Bounded degeneracy at this scale then charges the thin pairs.

* In the [simultaneous passage proof](parallel_passage.md), disjoint
  first-hit links give two or three records in one path under the
  stated two- or three-flag hypotheses. Their interiors can be varied
  independently. The [review and strengthened construction](parallel_review.md)
  gives a common ear for all marked pairs with three independent
  passages. With no long two-contact interiors and sublinear marks,
  iterating gives a 2-connected subgraph with linearly many private
  adjustable pieces. A later ear has two contacts, spoiling at most
  two of three new reservations per step in aggregate. **There is
  no lower bound here on how many a single cycle uses.** Parallel
  passages at y,z alone allow at most two per simple cycle.
* [Consecutive lengths](consecutive.md) uses that branching and
  the ordinary link decomposition. The [review](consecutive_review.md)
  covers the main argument. The [linear extension](consecutive_linear.md)
  is an additional written deduction. For each fixed r, in any
  dyadic-free G of order at most N with z sites below degree three,
  if the **union of simple s,t paths** has more than \(C_r(1+z)\)
  vertices, r consecutive integer lengths occur with common chosen
  first and last edges. On a 2-connected graph, take a large ordinary
  two-contact interior if present, otherwise use the repeated
  passages. On a general graph use the block chain, charging each
  internal loss or consecutive-bridge joint to a distinct original
  low site. Many uncharged blocks give independent unit increments.
  The edge version deletes e and any a additional edges, paying
  \(2a+2\) possible new low sites, and restores e. The resulting run
  can lie entirely between consecutive powers.
* [Addition lemma](menu_amplification.md) supplies an exact target
  when a serial traversal has independent ordinary pieces of maximum
  individual price B and total maximum m, with \(BF(B)\log(2B)=o(m)\).
  The interval loses \(O(BF(B)\log(2B))\) in total at its ends.
  Apply the ordinary margin under the stated connector and shift
  budgets. A dominant piece or costly routes between activations
  can invalidate this argument.
* **Shutdown drafts, no independent review.** [Disjoint windows](rank_linear.md)
  claims at least \(n/9\) distinct terminal lengths from n positive
  two-ear reversals on disjoint window pairs in arbitrary permutation
  order, keeping parity for one color. It uses binary routing and
  contraction of equal-row classes. Overlapping windows and existence
  of such a packing remain open. The contributor reported permutation
  checks through seven. There is no separate certified replay for that
  report. [Coupled transfers](spare_consecutive.md) claims all but
  \(O((1+\log K)^2)\) powers from 4 through n in a private chain
  of n designated two-path transfers with disjoint interfaces, steps
  one or two and baseline crossings as defined there, K the total
  baseline and crossing cost divided by n. See its ladder obstruction
  to using crossing widths alone. Neither draft is a premise above.

## 4. Reproducibility and evidence

The [catalog](CATALOG.md) locates the full written arguments, separate
audits and script inputs. The [timeline](../../ASTRA_PROGRESS_23.md)
gives the remaining subresults, earlier four-detour review, exact
shortening constructions, numerical checks, dead ends and Lean scope.
Use the archived baseline counts for P15. The named old package was
reconstructed in an earlier run. Its reported path and private index
in the timeline were absent from this workspace at shutdown. The
[receipts](replay_receipt.txt) and [source notes](sources.md) survive.
P15's 10,561 exterior residuals were reported complete in both passes.
The newer [triangle-free result](marked.md) through \(3d+8\)
supersedes that branch. The December 18 mail's \(3d+9\) P23 extension
remains a reported claim. See [recovery and literature](restart_sources_22.md)
for scope, unsuccessful direct sources and the December 23 follow-up.
No new search or replay was commissioned at shutdown.

From Research/Erdos64/work/astra63 with Python 3, assertions enabled
and a C++20 g++ for the first script, the two new recorded replays are

~~~sh
python3 -B blue_replay.py > /tmp/blue64.log && diff -u blue_replay.txt /tmp/blue64.log
python3 -B cap_controls.py 11 13 > /tmp/cap64.log && diff -u cap_controls.txt /tmp/cap64.log
~~~

* **8723131, computer-assisted.** [Two-copy proof](blue_pairs.md) ·
  [code](blue_replay.py) · [output](blue_replay.txt). Let B' be
  connected, simple, dyadic-free, \(|B'|+1<N\), poles p,q of degree
  at least two, all others at least three except possibly one bivalent.
  If S is the set of p,q lengths and \(S+S+4\) misses all dyadics,
  then \(\max S\ge20\). Two private identical menus sharing y,z
  really do realize these sums. The ordinary nonempty-interior link
  bound is 19. Both paired rows through 19 closed, direct insertion
  checked pruning through ten, and exhausted storage would abort.
  The high-girth examples in the note show why a bounded local cycle
  test can be misleading. They have longer dyadics.
* [Projection controls](cap_dynamic.md) · [code](cap_controls.py) ·
  [output](cap_controls.txt). Prescribed layering reduces to matching.
  In a 44-site example scale two fails while scale four works.
  Triangle expansions can obstruct both private projections yet allow
  cycle-dependent turns. No universal existence claim.
* Smaller routing checks in this session are
  [all scales](all_scale_exchange_check.py), [mandatory edges](mandatory_edges_check.py),
  [mixed columns](mixed_aligned_check.py), [permutations](permutation_rungs_check.py)
  and [geodesic order](geodesic_chain_replay.py). They test the
  indicated local routings, without certifying the analytic reductions.
* Private local snapshots under /workspace/erdos64_checkpoint_23
  include the 23 recovered message directories and their provenance,
  raw working drafts and scratch code, cached literature, and SHA256SUMS.
  Those archives are local to this workspace. Raw correspondence is
  excluded from Git. The linked proof texts and replay sources in Git
  are authoritative over scratch versions. No outstanding process
  needs to be resumed.

## 5. Priorities for the next session, all open

1. **Test the shared-pair obstruction using actual exterior paths.**
   For repeated supports at y,z, let \(A_{i,h}\) be the x-to-h prices
   inside record i, \(h\in\{y,z\}\). Can a positive density of distinct
   tips on a longest terminal path jointly access such records with
   unbounded internal lengths, both labels on the path, under the
   one-defect tests and full incidence away from the damaged sites?
   Seek a bound of \(o(m)\) for the large-joint linkage in
   [localization](t3_localization.md), or an actual dyadic. For each
   exterior path of length l between \(x_i,x_j\) internally avoiding
   both supports and labels, all \(l+A_{i,h}+A_{j,h}\) are physical
   cycle lengths. With a third unused private record one can instead
   use both labels, paying its y,z price and avoiding it on the
   exterior. Check disjointness at every use. The
   [third-port constraints](blue_pairs.md#the-third-port-constrains-the-exterior)
   force prices \(D-1\), a power, and \(D'-2\) or \(D'-3\)
   in the union at the two labels under the stated order tests.
   For identical oriented records this forbids exterior length two
   and at least one of four or six. Synchronizing the powers and
   labels or forcing the right spacings is open. Repetition of the
   pair alone supplies neither. The simpler conjecture that
   \(S+S+4\) must always hit a dyadic is open beyond the finite rows.
2. **Pay for the connectors.** Can the common-ear construction force
   one physical cycle whose independently usable passages have total
   extrema d,b and fixed cost c with \(b+c\ge2(d+c)+3J B\), where B
   bounds individual maxima and J is the loss parameter of the
   [addition lemma](menu_amplification.md)? That sufficient inequality
   leaves a factor of two after trimming. If the route has one
   dominant passage, seek a near-maximum adjustable interval inside
   it that survives the exterior choice. Counting adjustable edges
   in the whole carrier does not answer either question.
3. **Keep the finite target in view.** Even successful localization
   must be justified for the actual B, with any two-contact sides
   handled and without assuming T3. In the T3 case the
   [first-line contradiction](line_first.md) is available. Otherwise
   the [exact chain theorem](local_exact_chain.md) is the relevant
   bridge. Neither clears unevaluated finite exceptions. Seek a
   finite comparison forcing a path in \(D-2\) at some pair of T,
   or effective thresholds and certified coverage. Do not fund
   another threshold descent solely to increase a number.
4. Before citing the shutdown drafts, audit binary routing with
   touching windows, contraction of equal rows, the chain cost
   normalization and the passage from disjoint transfers to a
   connected physical cycle. The unrestricted linear cardinality
   estimate remains open. Even that estimate by itself would leave
   the arithmetic location unresolved.

**Decision.** The most useful next investment is a proof or a
countermodel to the shared-pair linkage claim under its full degree
hypotheses. Further generic counting, endpoint-blind switches, or
a larger unstructured finite search has lower priority. There is no
basis for saying the full conjecture is one lemma away.
