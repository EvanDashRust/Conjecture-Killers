# Erdős 64 • ASTRA 6.3 • 12 December 2026

**Open.** The target is one physical simple cycle of length \(2^k\),
\(k\ge2\), in every finite nonempty simple undirected graph of minimum
degree at least three. Neither a full proof nor a counterexample is
known here. The [base revision](https://github.com/EvanDashRust/Conjecture-Killers/commit/becce34c9485c3251fa008afb5a635cc0b16041d)
is on main. See [source reconciliation](work/astra63/sources.md).
The private evidence index and original reports are outside Git.
No new result below is Lean-certified.

**What changed.** The December 12 P14 and P15 reports supersede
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

**Scale alignment.** In the genuine defect case, if \(M\) is one
plus the largest port-path length in any nonbridge block of \(B\),
the [smaller-ring proof](work/astra63/serial_alignment.md) bounds
their number by \(k<256\,2^{\lfloor M/2\rfloor}M^3\). It shifts
the shortest and longest total lengths by exactly \(D-D'\) and
\(2(D-D')\) and lifts either forced dyadic. It gives \(k<512M^3\)
when the frequent critical charges have power-of-two gcd.

**Inside a single block.** [Chain and return theorem](work/astra63/chain_returns.md)
allows an arbitrary exterior meeting the chain at two ports, with
shortest return \(r\). For \(k\ge256(M^3+Mr)\) no exterior return
length lies in \([2r+2M^2,k/(32M)]\). Two choices of charges in
deleted blocks match both scales, using a different return in each
lift. The proof also gives constraints on gaps and residues.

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

**New cut reduction.** In the 2-connected branch of a least
narrow graph by order and then size, [prune private terminal
arms](work/astra63/core_detour.md). There must be a two-site
separator different from both terminal neighborhoods. The core
either is 2-connected with disjoint mark sets, no alternating
four marks on any cycle, and an interior separating pair, or
is one edge with four expanded arms. In the latter each arm
has both end edges compulsory and the older diamond phase
theorem applies. [Fixed chart selection](work/astra63/fixed_chart.md),
[weighted comparison](work/astra63/weighted_chart.md) and
[shared mark exclusion](work/astra63/core_common.md) are the key
steps. [Disjoint chains](work/astra63/disjoint_core.md)
have at most six intervals, four with two marks at both ends.
Every interval between two pairs then has 3-connected completion
and two-mark end arms have zero surplus. Run
`bash spread_replay.sh`. For general chains see
[weighted first intervals](work/astra63/weighted_first.md),
[shared ends](work/astra63/weighted_shared_end.md), [arbitrary
overlaps](work/astra63/overlap_run.md) via the [three-port
sums](work/astra63/three_port_sums.md) and [through-route
gain](work/astra63/active_overlap.md), the [four-port
matching comparison](work/astra63/unprotected_matching.md)
and [two-unit estimate](work/astra63/unprotected_plus_two.md).
The [new chain budget](work/astra63/core_budget.md) works across
**all** steps. In a least narrow graph the maximum is either
\(2d-1\) or \(2d\). The former requires two marks at each
end carrying a unit rung and zero arm surpluses in the disjoint
core. [Active overlaps](work/astra63/strict_active.md) give
three units over the sum of clean maxima. The [critical subgraph
theorem](work/astra63/critical_general.md) now forces a smaller
2-connected subgraph of maximum exactly twice its minimum plus
one, minimum degree three except at its two ports of degree at
least two, in **every 2-connected least narrow graph**. This
extends the earlier cubic reduction. Key steps include
[strict weighted ends](work/astra63/weighted_strict.md),
[one bare move](work/astra63/unprotected_triangle.md) and
[two](work/astra63/two_bare_moves.md). The proof includes
the case of a larger end sharing both marks with its nearest
pair. [Minimizing inside this graph](work/astra63/smallest_critical.md)
forces distance at least eight, connected terminal deletion,
[no single common mark](work/astra63/critical_common.md) and an
[interior separator](work/astra63/critical_chart.md). The four-arm
diamond has scales differing by at least fourfold. Otherwise
[the two-sided estimate](work/astra63/critical_interior.md)
and [the complementary case](work/astra63/critical_no_omission.md)
forbid an interval between disjoint pairs when both incoming
\(I\) values are positive. [Classifying equality](work/astra63/input_equality.md)
in the prescribed-input bound leaves two six-site graphs.
In the original least narrow graph the [strict interval
estimate](work/astra63/narrow_interior.md) gains one unit
on every disjoint step without any assumption of positive
arm surplus. [The terminal restriction](work/astra63/narrow_first.md)
there now holds even with zero-surplus nonbare pieces. In the smaller critical graph [disjoint steps
are terminal](work/astra63/critical_chain.md).
Combining the [active equality reduction](work/astra63/critical_active.md),
[first-exit inequalities](work/astra63/critical_first_bias.md)
and [stationary-site proof](work/astra63/critical_center.md)
leaves at most two regions per maximal chain there. The
[rung argument](work/astra63/critical_rungs.md) excludes zero.
The single-region proofs cover [active overlaps](work/astra63/critical_one_active.md),
[disjoint intervals](work/astra63/critical_one_disjoint.md) and
[ends with at least three marks](work/astra63/critical_large_end.md).
Hence **exactly two regions** are required in the disjoint-mark
case. The new [four-port classification](work/astra63/small_matching.md)
uses a finite replay with a direct insertion audit and a separate
labeled edge-subset check through order seven. Next exclude two
regions meeting with equality in the joining bound, including
an exceptional triangle prefix with zero gain. The diamond is
a separate possibility even for the smallest critical graph.
The cutvertex case still needs a separate argument.
In a **different** minimum with at most two bivalents and
no narrowness condition the [fusion argument](work/astra63/terminal_fusion.md)
imposes terminal path and geodesic restrictions. It still gives
no forced exponent for the longer detour.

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
