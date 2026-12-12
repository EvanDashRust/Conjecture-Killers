# Erdős 64 • ASTRA 6.3 • 12 December 2026

**Open.** The target is one physical simple cycle of length \(2^k\),
\(k\ge2\), in every finite nonempty simple undirected graph of minimum
degree at least three. Neither a full proof nor a counterexample is
known here. The [base revision](https://github.com/EvanDashRust/Conjecture-Killers/commit/becce34c9485c3251fa008afb5a635cc0b16041d)
is on main. See [source reconciliation](work/astra63/sources.md).
The private evidence index and original reports are outside Git.
No new result below is Lean-certified.

**Current reduction.** At `9395a37` see [two-edge detour margin](work/astra63/detour_margin.md).
Let \(N\) be the first order with no dyadic cycle, at most one
bivalent vertex, all others of degree at least three. For connected
dyadic-free graphs with distinct terminals of degree at least two,
all others at least three, the first order at which the maximum
simple terminal length \(b\) can be at most \(2d+1\) for distance
\(d\) is **exactly \(N+2\)**, allowing infinity. Thus #64 is
equivalent to \(b\ge2d+2\) universally. In a least violation by
order and size the terminals form a triangle on a cutvertex.
[Replacing one large arm](work/astra63/diamond_closure.md) eliminates
the last 2-connected case, with no upper degree bound. This
computer-assisted argument leaves the **existence of \(N\)** open.
At finite \(N\) the longest cycle through the sole defect has
length at least twice the shortest. In the absence of a defect
the corresponding inequality at every edge is strict. The missing
step is hitting a power inside these ranges.

**Mail and marked shores.** The December 12 P14 and P15 reports supersede
P16 and P17. The P14–P16 probes were reproduced. Their universal marked bound is \(3d+7\). P15, P17 and P22 were replayed at the residual level.
All four reported P15 hashes matched and both exterior passes closed
exactly 10,561 residuals. The 31 initial forced-label conflicts and
157 distance conflicts were independently separated.
[Receipts](work/astra63/replay_receipt.txt) include the extra trace walk. The [new computer-assisted proof](work/astra63/marked.md)
closes **all** triangle-free marked cases \(n-1\le3d+8\) with a
square or octagon avoiding the specified incident edge. No assumption
on the exterior path or components remains. [Incidence trees](work/astra63/incidence.md)
leave \(3\le d\le6\). Two physical searches exclude those orders,
including a run with symmetry disabled and a separate [multiplicity
enumeration](work/astra63/independent/README.md) through \(d=7\).
The proof is independent of the private induction, which was not
fully replayed. [Quick run log](work/astra63/quick_receipt.txt).

**Written local bounds.** If there is no square or octagon, the
radius-four ball at a degree-\(d\) root contains at least \(4d\) other
vertices [even with triangles](work/astra63/four_d.md), and at least
\(5d\) when [triangle-free](work/astra63/five_m.md). For avoidance
of a marked incident edge the corresponding bounds after deletion
are \(4d-7\) and \(5d-6\). The arbitrary-triangle bounds are sharp
for these two lengths. The sharp examples have 16-cycles. Excluding
those too gives [an additional radius-five bound](work/astra63/sixteen.md)
of \(4d+\max(0,(4t-7s)/10)\), where \(t\) incident edges are in
triangles and \(s=d-t\). Large graphs of low maximum degree escape
these counts. [The width-eight results](work/shore_push/vivian_replay/TerminalFifteenSiteAncestors.md)
still need the rooted inward-side and triangle hypotheses.

**Exact missing step.** Minimize order and then size among dyadic-free
graphs with minimum degree two or more and at most one bivalent vertex,
preferring a defect on ties. Gluing two copies at a sole defect recovers
the original class. [Delete the defect or any vertex in the full cubic
case](work/astra63/terminal_comparison.md). Force **some** terminal pair
in the remaining two- or three-terminal graph \(B\) to have a simple path of
length \(D-2\), \(D\in\{4,8,16,\ldots\}\). The forced \(D-1\) and
\(D'\) for nonadjacent pairs can use different exponents.
The [fixed-edge theorem](work/astra63/general_steps.md) now forces
two paths differing by **exactly two** in a square-free graph with
arbitrary terminal degrees, other degrees at least three, and a
2-connected completion by the terminal edge. The
[vertex theorem](work/astra63/vertex_steps.md) gives a fixed pair
at a cubic vertex, except in \(K_4\). Together these cover **both**
minimal cases, including triangles and high degrees. A dyadic
upper length in such a pair would suffice. The argument gives
no control of that upper length.
The [public Lean equivalence](work/shore_push/detour_replay/README.md)
to a strict detour does not prove the detour.

**Minimum graphs.** [Reassembly](work/astra63/serial_reassembly.md)
shows that the case with no bivalent vertex is 3-connected cubic
with the given tie-break. At a genuine defect, deleting it leaves
a chain with \(k\) nonbridge blocks and at most one identified
interface. For two or more blocks every shift \(1,\ldots,k+1-f\)
above some dyadic occurs through the defect, where \(f\) counts
identifications. The dyadic can change. At a defect on a triangle,
deleting that triangle leaves only bridge interfaces and a gap at
least three in some port menu.

**Scale alignment.** At `863399a` the [linear bound](work/astra63/linear_chain.md)
supersedes [serial alignment](work/astra63/serial_alignment.md).
In any order-\(N\) obstruction a chain as there with an internally
disjoint return of length \(r\) has \(k<\max(100M,10r)\), where
\(M\) is the largest spread of port lengths in a single block.
The [stronger condition](work/astra63/chain_jump.md) forces a sudden
jump in width even if the maximum is unbounded after a long prefix
of bounded widths. The comparison forces just one dyadic scale on
a selected ring and lifts with all shortest or all longest remaining
routes. Block widths and a single 3-connected block are uncontrolled.

**Inside a single block.** The earlier [chain and return theorem](work/astra63/chain_returns.md)
considered the same chain with arbitrary exterior. The new linear
bound now excludes its whole large-\(k\) regime.
The [sharp separation lemma](work/astra63/short_return_core.md)
turns the first large gap into an induced union of short returns.
Each exterior component yields an isometric cycle through each
foot and a midpoint far from every other component's midpoint.
[Pair comparisons](work/astra63/first_scale_pairs.md) force consecutive
ear lengths or large disjoint paths. [Explicit controls](work/astra63/isometric_gaps.md)
rule out bounding arbitrary path gaps by the largest isometric
cycle length, even up to a constant, if bivalent sites are allowed.

**Relative gaps, December 12.** The [longest terminal path comparison](work/astra63/unrestricted_gap.md)
now covers **arbitrary degrees and triangles** in the least graph and
its terminal deletion. A longest path between specified ends of
linear size has a shorter alternative within any fixed relative
error for sufficiently large order. [Two moving groups](work/astra63/moving_feet.md)
and [shared-endpoint counts](work/astra63/hub_gap.md) remove the
degree bound. [Reversed rungs](work/astra63/reversed_rungs.md)
would require diverging mean length. The [parity refinement](work/astra63/parity_gap.md) applies
even to the longest path of a specified parity and preserves it.
The [fixed-residue argument](work/astra63/modulus_gap.md) now works at
**any** linear path. For fixed modulus and any fixed number of desired
distinct lengths, either that many nearby shorter lengths in the same
class occur, or a bounded-step progression from the path extends
linearly **upwards**. No exact saving follows. In a unit-spoke
three-rail configuration of mean span \(K\ge1\), [finite counting](work/astra63/discrete_scales.md)
forces all but \(O((1+\log K)^2)\) powers up to the column count.
The existence of the configuration in a general graph is open. A separate [modulo-four test](work/astra63/rigid_routes.md)
forces two bivalent vertices with a common neighbor.

**Bounded pathwidth.** The [exceptional vertex proof](work/astra63/pathwidth_hubs.md)
gives linearly many bounded dyadic cycles disjoint outside one
unrestricted vertex, in sufficiently large **3-connected** graphs of
fixed pathwidth and bounded other degrees. More generally remove
\(o(n)\) hubs leaving a 2-connected graph with uniformly vanishing
degree tails. The proof uses a [hand strand bound](work/astra63/clean_strands.md)
or its earlier computational version and the existing two-ended argument.
For pieces hanging at one ordinary site, the [private arm proof](work/astra63/armed_slots.md)
now handles complete terminal networks. It needs the bounded
comparisons and the stated power-arm condition. The [bounded-loss count](work/astra63/armed_runs.md) and
[assembly](work/astra63/active_corridor.md) now give a local
alternative for **arbitrary degrees** at fixed pathwidth in
3-connected graphs. Either there is a bounded dyadic or a bounded
subgraph yields a one-defect counterexample by the indicated
identifications. The bound is ineffective, and the comparisons
are not excluded. The [interior-weight lemma](work/astra63/interior_weights.md)
and the explicit \(3000(d+1)\) strand estimate have hand proofs.

**Width and decision.** [Exact search](work/astra63/width_dp.md)
gives sharp length bounds 8 and 16 at pathwidth 3 and 4 respectively,
including any two bivalents at minimum degree two. It confirms the
older pathwidth-five result at minimum degree three. A list of
vertices of degree at least three with at most five external neighbors
of each prefix has at most 30 sites if its incident edges avoid
4, 8 and 16. Run `bash width_check.sh`. The [hand induction](work/astra63/tree_attack.md)
handles treewidth three when the added terminal edge preserves the width.
[A proposed terminating algorithm](work/astra63/width_decision.md)
for each fixed pathwidth either finds a counterexample with at
most two bivalents or proves a uniform length bound in that class.
A graph with exactly two bivalents need not refute #64. A second
algorithm gives a true counterexample or bounds the orders of all
dyadic-free pieces that become 3-connected with one extra edge.
Neither assertion supplies a width-independent bound.

**Uniform criterion.** At each fixed pathwidth, [the opposite-end
test](work/astra63/opposite_criterion.md) is equivalent to bounded-length
forcing whenever the fraction of vertices below degree three is
small. This criterion is decidable. At width five [the exact transfer](work/astra63/end_search.md)
excludes all such opposite-end obstructions through length **32**
(10,697,077 uncompressed states). The earlier length-16 trial ran
out of states. The [strip proof](work/astra63/strip_power.md) therefore
gives linear bounded-length packing with a small linear number of
edge deletions to pathwidth five. [At pathwidth three](work/astra63/run_bound.md),
every 34 consecutive full-degree forgets force a 4-, 8- or 16-cycle.
A failure at some higher width with two deficient ends would still
require a bridge to #64.

**Expansion beyond bounded width.** [The measured treewidth-four
replay and packing argument](work/astra63/width_structure.md) force
a linear number of edge-disjoint bounded dyadics in sufficiently
large 3-connected graphs within a small linear number of edge
deletions of treewidth four. This yields a terminating two-defect
test there, still unexecuted. [External vertices](work/astra63/external_vertices.md)
shows every set inducing treewidth at most three in a hypothetical
counterexample has linearly many distinct outside neighbors, even
at unrestricted degrees and connectivity. The [triangle-free extension](work/astra63/triangle_expansion.md)
raises the induced width to four for triangle-free regions, allowing
triangles elsewhere. The [packing proof](work/astra63/region_packing.md)
gives edge-disjoint dyadics covering linearly many edges, each of
length at most \(C\log^8(h+2)\), when a small enough fraction of
the vertices, \(h\) in number, can be deleted to reach either class or pathwidth four with triangles.
The [width-five calculation](work/astra63/triangle_treewidth.md) gives
a length-two or length-four separator path in all 679 tests. The
[apex calculation](work/astra63/apex_triangle_treewidth.md) fixes one
exceptional vertex in all 120 permutations. Higher-width regions
remain uncontrolled. The packing constants are not evaluated.

**Short cycles in general graphs.** For dyadic-free graphs at the
original minimum degree, the [weighted trace calculation](work/astra63/algebra.md)
forces edge-disjoint pairs of cycles of total length at most \(2k\)
in short configurations covering at least a ninth of the edges,
for any power \(k\ge2\log_2(2n-2)\). The individual cycle lengths
need not be powers.

**Other advances.** [Exact claw lifts](work/astra63/star_lifts.md)
force a physical dyadic if disjoint claws have at least two
leaf links per edge of a cubic graph. [One specified link](work/astra63/star_single.md)
may be single. A [cycle condition](work/astra63/star_mixed.md)
allows sparse singles and bivalent sites and uniform dyadic subdivisions.
Existence of a suitable family remains open.
[Unequal binary forks](work/astra63/unequal_forks.md) with cubic
3-connected capped leaves have maximum transit at least twice
the minimum plus one at every depth. Two new replay programs
replace missing catalog files. The [isometric detour count](work/astra63/isometric_detours.md)
bounds volume when few short extensions are possible.

**Terminal separators.** [New strict detour theorem](work/astra63/cap_detour.md).
In any finite simple square- and octagon-free graph with distinct
nonadjacent terminals and **3-connected completion by their edge**,
the longest simple terminal path has length strictly greater than
twice their distance. Arbitrary degrees and triangles are allowed.
The [short replays](work/astra63/short_paths.md) give the only finite
calculation. Run `python3 short_paths.py` and the commands in
[the C++ receipt](work/astra63/short_independent.txt).
New written [transport proof](work/astra63/full_transport.md)
uses [port selection](work/astra63/overlap_inner.md),
[arbitrary-degree ends](work/astra63/many_exits.md),
[matching alternative](work/astra63/transition.md),
[prescribed input](work/astra63/input_transition.md), [clean gain](work/astra63/clean_gain.md)
and [rungs](work/astra63/mixed_overlap.md). A path through the
other input must be excluded before applying rigidity.
The [last zero case](work/astra63/weak_zero.md) and second cell
exclude two terminal triangles. [Two-unit improvement](work/astra63/input_plus_two.md)
is optional. [Binary-tree controls](work/astra63/one_sided_control.md)
refute replacing this by a bound on one orientation alone.
The [nested substitution](work/astra63/nested_spread.md) now gives
two paths differing by at least nine by [five further rows](work/astra63/disjoint_core.md#a-strict-spread-threshold)
with a merely 2-connected
completion and minimum degree three off the terminals. The
[protected ends](work/astra63/protected_ends.md) and
[pair extension](work/astra63/pair_pockets.md) give strict detour
for a 2-connected completion of minimum degree three provided
both terminals are in no two-site cut of the completion and
every such cut touching a chosen maximal separating chain in the
physical graph belongs to that chain. Cuts into regions from one
site of a pair, and cuts through a terminal, can escape this result.
The [full detour equivalence](work/shore_push/detour_replay/README.md)
does not guarantee 3-connected completion and allows a triangle
at a cutvertex.

**Arbitrary cuts.** [Pruning](work/astra63/core_detour.md) retains
private arms and physical shared sites. The [chain budget](work/astra63/core_budget.md)
uses [arbitrary overlaps](work/astra63/overlap_run.md), [active gain](work/astra63/strict_active.md)
and [disjoint gain](work/astra63/narrow_interior.md). Run
`bash spread_replay.sh`. [Critical extraction](work/astra63/critical_general.md)
at `6c00f51` treats a least graph with \(b\le2d\). For
\(b=2d+1\) the [smallest critical proof](work/astra63/smallest_critical.md)
forces distance at least eight and connected terminal deletion.
[The diamond theorem](work/astra63/critical_diamond.md) at `d743c49`
links the reductions and replays, including the
[width-three classification](work/astra63/apex_width_three.md),
[matching equality](work/astra63/small_matching.md) and
[last join](work/astra63/critical_join.md). [Physical insertion](work/astra63/audit_positive.py)
at `5cf1080` matched all 803,276 ear queries. Each side of
the diamond supplies twice its scale on each arm. The scales differ
by a factor of at least four. Deleting one large arm gives a smaller
graph in which any newly forced dyadic lifts to a simple cycle
of twice its length.
In a **different** minimum with at most two bivalents and
no narrowness condition the [fusion argument](work/astra63/terminal_fusion.md)
imposes terminal path and geodesic restrictions. It still gives
no forced exponent for the longer detour.

**Short turns and equality.** [Three-terminal classification](work/astra63/spare.md)
with one extra bivalent and 2-connected completion gives five graphs
when the maximum is at most 13. This includes two irregular order-eight
graphs. Run `bash spare_replay.sh`. The optimized replay closed, with
independent labeled enumeration to order eight and direct insertion
checks on all ordinary rows and through ten with a spare. In the
cubic minimum every turn therefore lies on a cycle of length at least
17. [Three-cut comparisons](work/astra63/three_cut_switches.md)
force a \(D+2\) cycle using each prescribed pair of cut edges.
[Matched arrivals](work/astra63/fusion_rows.md) force large powers
with a girth exception. Its replay gives an unbounded control with
extra bivalents despite simultaneous endpoint saturation.

For a genuine defect, if the longest cycle there is exactly twice
the shortest, [the fork is excluded](work/astra63/fork_closure.md).
This uses the [transport of missing lengths](work/astra63/gap_transport.md)
at `39c4781`. The full physical insertion audits matched through
13 edges for [three possible bivalents](work/astra63/spare.md)
and through 16 for the [two-spare tests](work/astra63/repeat_gap.md).
The [parallel branch](work/astra63/parallel_closure.md#at-the-defect)
is now excluded as well. This leaves disjoint marks with
[an interior separating pair](work/astra63/arm_distance.md).
The [immediate predecessor](work/astra63/predecessor.md)
strengthens the two earlier deficit theorems at `ee9f11b` and
`25fd67a`. For a connected dyadic-free graph with two bivalent
ports, all other degrees at least three and order at most \(N\),
maximum \(2d+2\) forces the length \(2d+1\). Thus equality
forces a cycle of length \(2g-1\) at a defect of shortest cycle
length \(g\), or \(2g\) at an edge of a cubic minimum with
longest through length \(2g+1\). In the [new calculation](work/astra63/tight_chart.md)
both runs agree on 791,157 ear tests. Run
`python3 -B check_tight_chart.py --audit` and compare with
`tight_chart.txt`.

**Ordinary first intervals.** Without a missing-length assumption,
the [bare case](work/astra63/bare_ordinary_chart.md) gives \(O\ge2\)
with two small equality masks. After a terminal triangle, one
or two bare moves and a disjoint interval, the
[one-move](work/astra63/one_move_chart.md) and
[two-move](work/astra63/two_moves_ordinary.md) calculations give
\(O\ge3\) except for the one-move hexagon at \(O=0\).

~~~sh
python3 -B check_one_move_chart.py --audit
python3 -B check_two_moves_ordinary.py --audit
~~~

Next study mixed arms, active overlaps and possible joins of
these prefixes in the budget of four at \(b=2d+2\).
The [smallest surplus-two analysis](work/astra63/surplus_two_core.md)
has an additional hypothesis on every proper terminal subgraph.
All these restrictions leave the longer-than-double case open.

**Other routes.** The [step-two criterion](work/astra63/modulus_step.md)
gives all \(m+2j\) from a bounded offset through linear \(j\)
if bounded pieces in one bin recur. Treat large exterior components
or bounded pieces with three or more feet across bins next. For exact lengths use the [forced terminal rows](work/astra63/interior_saturation.md)
to align two routes of the same scale meeting only at their last
site in the genuine defect case, or find two
compatible length choices in a piece with three boundary vertices.
In a 3-connected completion, track the
same two tails of total length \(b\) into an even cycle of length
\(2h\). Separation \(h-1\) gives lengths \(b+h-1,b+h+1\). Control
of \(b+h+1\) is missing. The unbounded switching
control in the [terminal argument](work/astra63/terminal_comparison.md)
has short spectra \(7,16,17,31,64,65\) up to an arbitrarily large cutoff.
The [12-site control](work/astra63/four-socket-controls.md) defeats
shortening by a pairwise matching alone. The [bipartite reduction](work/astra63/bipartite_exterior.md)
for excess one per side instead forces a smaller four-terminal graph
with no \(D-1\) socket path. Its two disjoint pairing types have no
proved compatible exponent.

**Quick replay** from `Research/Erdos64/work/astra63` follows.
The linked proof files give the longer independent replays.

~~~sh
set -e
scratch=$(mktemp -d)
g++ -std=c++20 -O3 marked.cpp -o "$scratch/marked"
python3 check_small.py "$scratch/marked"
for d in 3 4 5 6; do "$scratch/marked" "$d" 11; done
python3 -B check_fusion_rows.py
python3 -B check_small_matching.py
python3 check_witnesses.py
python3 check_global_flips.py
python3 check_parity_bins.py
python3 -B triangle_treewidth.py
python3 -B apex_triangle_treewidth.py
for test in fork_ears unequal_forks; do
    g++ -std=c++17 -O3 "$test.cpp" -o "$scratch/$test"
    "$scratch/$test"
done
# Optional checks. Set the paths to the extracted private replay folders.
if [ -n "${P15_REPLAY:-}" ]; then python3 check_residuals.py 15 "$P15_REPLAY"; fi
if [ -n "${P17_REPLAY:-}" ]; then python3 check_residuals.py 17 "$P17_REPLAY"; fi
~~~
