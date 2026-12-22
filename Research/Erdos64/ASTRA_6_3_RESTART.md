# Erdős 64 • ASTRA 6.3 • 13 December 2026

[Canonical restart and review record](RESUME.md) · [ASTRA catalog](work/astra63/CATALOG.md). This is the supporting result map. The [December 22 update](work/astra63/restart_sources_22.md) and [all-ratio packing estimate](work/astra63/all_scale_perimeter_links.md) postdate this map. The priorities in RESUME.md supersede the older next-step paragraphs below.

At `34c0686` and the suspension checkpoint, see [uniform spans](work/astra63/perimeter_span.md), [edge-disjoint even cycles](work/astra63/cycle_turns.md), [odd traps](work/astra63/odd_trap.md), [exterior theta graphs](work/astra63/forest_exterior.md) and [disjoint exits](work/astra63/perimeter_exits.md).

**Open.** The target is one physical simple cycle of length \(2^k\),
\(k\ge2\), in every finite nonempty simple undirected graph of minimum
degree at least three. Neither a full proof nor a counterexample is
known here. The [base revision](https://github.com/EvanDashRust/Conjecture-Killers/commit/becce34c9485c3251fa008afb5a635cc0b16041d)
is on main. See [source reconciliation](work/astra63/sources.md).
The private evidence index and original reports are outside Git.
No new result below is Lean-certified.

**Even perimeters.** At arbitrary degrees, every sufficiently
long simple **even** cycle with chords at all but a sufficiently
small constant fraction of its sites [forces a dyadic](work/astra63/even_perimeter.md).
This includes all sufficiently large Hamiltonian graphs of even
order and minimum degree three. In a dyadic-free path with chords
at all but sublinearly many sites, spans are tight and all
same-parity terminal lengths from \((1/2-1/320)m\) through
\((1-\epsilon)m\) occur for fixed \(\epsilon>0\), eventually.
Here \(m\) counts path edges. Uses [one surviving line](work/astra63/single_line.md)
and [distance surplus](work/astra63/diameter_surplus.md).
The latter needs only exclusion of squares and octagons.

**Unconditional large-order case.** At `c09be5c`, in a finite simple
3-connected graph, a packing of sufficiently long paths and
cycles covering all but a sufficiently small fraction of sites
forces [a linear lower bound](work/astra63/one_hub.md#almost-spanning-paths-remove-every-degree-restriction)
on the size of **every** edge set meeting all dyadic cycles.
In particular this covers all sufficiently large 3-connected
graphs with a Hamilton path at arbitrary degrees. Any fixed
positive covered fraction suffices if degrees are bounded
except at one site. The constants are ineffective. With
2-connectivity the [transfer](work/astra63/packing_transfer.md)
instead uses explicit local tests or the small-counterexample
alternative. There is no reduction of general #64 to this
packing hypothesis.

**Current result.** Write \(N\) for the least order of a dyadic-free
graph with at most one bivalent vertex, all others of degree at least
three. At `e5b90fb` the [three-edge margin](work/astra63/full_third.md)
gives another equivalent of #64. Among connected dyadic-free
graphs with distinct terminals of degree at least two, all others
at least three, the first failure of \(b\ge2d+3\) has order
exactly \(N+2\), allowing infinity. Here \(d,b\) are the shortest
and longest simple terminal lengths. This extends the
[bivalent result](work/astra63/third_margin.md) at `18c20fb`
and [two-edge result](work/astra63/detour_margin.md) at `9395a37`.
The two further physical insertion checks passed through lengths
10 and 16. At a least one-defect graph the longest cycle through
the defect has length at least \(2g+1\), where \(g\) is the shortest
there. For any graph of order \(N\) with minimum degree three the
corresponding lower bound at every edge is \(2g+2\), by deleting
that edge. It cannot be a bridge by minimal order. The bounds do
not establish any particular intermediate length.

**Additional bivalents.** In a connected dyadic-free graph
of order below \(N\) with two specified terminals, minimum degree
at least two and at most one further bivalent, we now have
[\(b\ge2d\) and gcd one](work/astra63/spare_detour.md).
[The cubic equality cases](work/astra63/cubic_three_margin.md)
for 2-connected three-poles are a triangle and the distance-three
pair of mask 439472. In a 2-connected graph with \(k\ge2\)
additional bivalents, [the general bound](work/astra63/two_spare_detour.md)
is \(b\ge2d-1-\lfloor3k/4\rfloor\), sharp already at four
bivalents. These results use the earlier computer-assisted comparisons.
[Charging deficits](work/astra63/site_deficit.md) now allows leaves.
In any square-free 2-connected graph with at most two bivalents off
a prescribed pair, [a hand proof](work/astra63/fixed_two_spare_step.md)
gives a difference of one or two. For the least cubic branch after
deleting both ends of a nontriangle edge, [all six socket pairs](work/astra63/clean_cubic_turns.md)
have \(b\ge2d-1\) and gcd of differences one.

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

**Large girth.** At `442dacf`, [Explicit expansion](work/astra63/explicit_girth.md)
and [switching](work/astra63/large_switches.md) give a hand
argument. In a dyadic-free graph of order at most \(N\), any
induced region of girth at least \(2^{48}\) has at most \(2^{2^{39}}\)
sites per outside neighbor or internal site of ambient degree
below three. Hence every graph attaining finite \(N\) has a
linear packing of shorter cycles, possibly all nondyadic.
At `e155a5d` the [windmill argument](work/astra63/windmill_girth.md) now forces
a packing covering at least \(N/(44C+1)\) vertices by disjoint
cycles of length **five** through \(3\cdot2^{160}-1\), with
\(C=2^{2^{147}}\). It handles arbitrary degrees and triangles
sharing vertices. [Physical switching](work/astra63/menu_switches.md)
also treats sites with bounded path choices of gcd-one differences
and longest at least twice shortest, at sufficiently high quotient
girth with the stated degree and deficit bounds.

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
For \(e=r-1-f\le1\), [calibrated rings](work/astra63/calibrated_jump.md)
show that any prefix of \(m\ge6M'\) blocks of maximum spread \(M'\)
forces a later gap exceeding \((1-M'/m)\) times the preceding
total spread. For \(e=0,1\) we now have \(k<9M/2\) and
[scale restrictions](work/astra63/partition_phases.md).
The corrected upper rounding may remove one rounded-up block
and fix its minimum. Block widths and a single 3-connected
block are uncontrolled.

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

**Beyond girth.** At `4d67fc7` [variable turns](work/astra63/hub_links.md)
and [disjoint pentagons](work/astra63/pentagon_unbounded.md)
allow unbounded quotient degree. Now for every fixed \(b<N\),
any partition into connected sites of size at most \(b\)
with at most one link per pair forces a dyadic at sufficiently
high quotient girth and physical minimum degree three.
[Degree reduction](work/astra63/bounded_sites.md) is written,
[the two-link extension](work/astra63/two_link_sites.md)
uses the computer-assisted detour bound. Both use the
archived physical expander argument. There is no known such
partition in an arbitrary minimum graph. The new elementary
[small-step theorem](work/astra63/movable_marks.md) connects
any set of at least two marks including all bivalents in a
2-connected graph by turns differing by one or two. On a cycle
of length two modulo four it connects only within parity classes.

**Physical cycle packings.** The [edge proof](work/astra63/rank_packing.md)
at `3093e2e` and [vertex proof](work/astra63/vertex_rank.md) at
`1cd5d0b` now extend to [many scales](work/astra63/edge_scales.md).
For any fixed \(m,L\ge3\), a sufficiently large graph attaining
\(N\) has linearly many vertex-disjoint bounded regions each
containing \(m\) cycles sharing one edge, successive lengths
increasing by factors at least \(L\). Constants depend on both
parameters. These written arguments use the archived physical
expander proof and the computer-assisted comparison for a failed
two-contact test. No prescribed length follows.

**Infinite blocks.** Under the [local comparison hypotheses](work/astra63/unique_block.md),
a component carrying marks off the high vertices has exactly
one infinite block. It is one-ended by the [two-ended](work/astra63/two_ended_marks.md)
and [many-ended](work/astra63/many_ends.md) exclusions. The proof uses [stationary turns](work/astra63/infinite_recurrence.md),
[finite expansions](work/astra63/infinite_turn.md) and a
[hyperfinite decomposition](work/astra63/integrable_ends.md).
In the 3-connected one-ended unimodular case, [remote switches](work/astra63/remote_switch.md)
give arbitrarily long progressions in steps of two through any two
edges. An infinite class of edge-overlapping short cycles would
give every sufficiently large even length. Thus the classes must
all be finite at every fixed cutoff. The progression can miss the
dyadics. An [unmarked example](work/astra63/infinite_block_gaps.md)
with multiple infinite blocks shows why the limit hypotheses matter.
[One region](work/astra63/universal_turns.md) now supplies long path
intervals for every boundary pair, separately through any chosen edge,
in one-ended 2-connected unimodular graphs of minimum degree three
with three disjoint rays. [Density controls](work/astra63/path_density.md)
prevent inferring density on paths from root density alone.

**Separators.** [A single escape](work/astra63/one_end_marks.md)
gives an invariant exhaustion by sets with finite components
even in the remaining marked case. Thus [fragmentation](work/astra63/hyperfinite.md)
now has only a **one-defect** alternative. For any \(\eta>0\)
a sufficiently large graph of least one-defect order can be split
into bounded components by deleting at most \(\eta N\) vertices.
This permits arbitrary degrees. The bound on component order
depends on \(\eta\).

**Terminal intervals.** At `56ae40e` [Both parities at arbitrary degree](work/astra63/terminal_runs.md)
supersedes the [bounded-degree argument](work/astra63/terminal_progressions.md)
at `dd40451`. For every fixed \(m\), in sufficiently large connected
dyadic-free graphs of order below \(N\) with two specified terminals
of degree at least two, all others at least three, the terminal
lengths have \(m+1\) terms in steps of two of **each** parity.
Each run can keep the same first and last edges. The two starts
and the threshold are uncontrolled. There is also a local
two-site formulation independent of \(N\).

**Two rails.** [Endpoint counting](work/astra63/power_columns.md)
forces quadratic total cost for private even power crossings at
all columns. In particular two unit copies of a rooted branching
tree joined at corresponding leaves by full two-terminal pieces
of maximum passage length \(B\) have height at most \(9(1+B/2)\)
at order at most \(N\) under dyadic exclusion.
[Two even comparisons](work/astra63/power_extras.md) now allow
arbitrary unary levels with bare rungs at the cost of a
logarithmic factor of exponent 3/2. For two disjoint marked edges in a finite simple
3-connected graph, deleting them leaves a physical square
or octagon or [two cycles using both differ by one or two](work/astra63/two_mark_step.md).
This written argument supersedes the search through order 23.
[A unit alone fails](work/astra63/two_mark_parity.md), even
at high girth in cubic graphs.

**Unit changes.** At `0ce774f` [the peripheral argument](work/astra63/unit_passage.md)
gives consecutive terminal lengths in the comparison class,
and arbitrarily long consecutive intervals for growing rigid
skeletons with uniformly integrable degrees and at least one
expanded link. An [arithmetic obstruction](work/astra63/absolute_intervals.md)
satisfies every smaller ring test yet omits exactly the powers
from the full sum. It has no asserted physical realization.

[One spare bivalent](work/astra63/spare_unit.md) is now allowed
for the unit difference below \(N\). In particular every angle
in the least cubic branch has consecutive cycle lengths.

**Key proof.** At `21bd123` the [sparse](work/astra63/hub_progressions.md)
and [bounded substitution](work/astra63/dense_hub_progressions.md)
reductions and [one escape](work/astra63/compact_spine.md)
handle gcd one or two. Now a larger modulus in the bounded-group
limit forces [large pieces](work/astra63/large_congruent.md),
[unbounded independent changes](work/astra63/zigzag_choices.md)
and [positive density](work/astra63/ratio_route.md) on a single
path. The [residue and spacing tests](work/astra63/nonbare_path.md)
force a dyadic with two private arms, excluding that limit.
The [rigid result](work/astra63/spare_rigid.md) allows sublinearly
many exceptional links. Marked limits require the indicated
finite comparisons even after restoring the common apex.

**Physical runs.** [One spare](work/astra63/spare_progressions.md)
now gives both parity runs on growing path unions. In the
cubic minimum this covers each angle, and crossing any
nontrivial three-edge cut on two given edges even gives
long intervals of consecutive integers. At arbitrary degrees
[unbounded costs](work/astra63/spacing_mean.md) exclude
two-ended unmarked infinite blocks under the two-site test.
[Multiple separated runs](work/astra63/run_packing.md) of
consecutive even cycle lengths through the same edge now
occur in linearly many bounded edge-disjoint supports at
sufficiently large minimum order. Two sites per support can
be shared. The proof uses fixed incidences at actual hubs.

**Path packing, 13 December.** At `fd9973d`, for sufficiently large one-defect
minimum order, [every disjoint packing of long paths](work/astra63/no_lines.md)
covers less than any prescribed fraction of the vertices.
The length threshold and the required minimum order depend on
the fraction. This includes cycles and permits arbitrary degrees.
The precise asymptotic statement assumes 2-connectivity, dyadic
exclusion, sublinear bivalents and two bounded local tests.
No effective size bound follows. The earlier sublinear gaps
in [linear paths](work/astra63/path_mesh.md) at `b6a4217` are
therefore superseded. The [connecting forest](work/astra63/short_forests.md)
excludes [double chains](work/astra63/no_chains.md).
[Marked components](work/astra63/local_reservoir.md#the-line-event-cannot-have-marks)
cannot carry a stationary system of disjoint double rays.
On the remaining one-ended event [metric speed](work/astra63/line_speed.md)
is positive and [private switches](work/astra63/diffuse_unbounded.md)
force a physical dyadic via a balanced clique subdivision.
This uses [fragmentation](work/astra63/hyperfinite.md).
The [separate recurrence proof](work/astra63/recurrent_speed.md)
does not require fragmentation. In an unmarked infinite block
[one edge](work/astra63/edge_anchor.md) can be fixed arbitrarily
for the separated cycle runs.

**Consequences.** [Large separations](work/astra63/large_three_cuts.md)
of bounded size use only a sublinear set of sites and edges
in total. [Normal spanning trees](work/astra63/normal_trees.md)
give a common ordered ancestor path for all exits of each
residual component and simultaneous restrictions on power ears.

**Next.** Handle path lengths sublinear in the ambient order.
A simple path packed near a uniform root cannot be assumed.
For a single large block study [geodesic contractions](work/astra63/geodesic_signatures.md).
With a genuine defect, \(r\) chosen nontriangle edges on a
terminal geodesic and \(d-r\ge3\), one obtains at least \(r+3\)
labelled signatures, with more under the shift hypotheses.
Internal cycles can still supply the extra witnesses. Force a
terminal witness at the needed offset or bound these internal hits.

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

**Residues.** The earlier [fixed-residue argument](work/astra63/modulus_gap.md)
works at any linear path at minimum order. For fixed modulus
and fixed count, either that many nearby shorter lengths in the
same class occur, or a bounded-step progression from the path
extends linearly upwards. No exact saving follows. In a unit-spoke
three-rail configuration of mean span \(K\ge1\), [finite counting](work/astra63/discrete_scales.md)
forces all but \(O((1+\log K)^2)\) powers up to the column count.
The existence of the configuration in a general graph is open. A separate [modulo-four test](work/astra63/rigid_routes.md)
forces two bivalent vertices with a common neighbor.

**Width.** The [pathwidth calculation](work/astra63/width_dp.md)
gives sharp lengths 8 and 16 at widths 3 and 4 with two defects.
The [opposite-end criterion](work/astra63/opposite_criterion.md)
is decidable at each fixed width. At width five [exact transfer](work/astra63/end_search.md)
closes through 32 with 10,697,077 states and gives [linear
packing](work/astra63/strip_power.md). [Distinct-neighbor
expansion](work/astra63/external_vertices.md) holds at treewidth
three, and at [treewidth four without triangles](work/astra63/triangle_expansion.md).
See [packing with deletions](work/astra63/region_packing.md)
and [the apex test](work/astra63/apex_triangle_treewidth.md).
No width-independent bound follows.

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

**Replay** from `Research/Erdos64/work/astra63` with assertions
enabled, Python 3 and g++ with C++17 support. Follow the linked
[dependency list](work/astra63/third_margin.md#replays) for the
earlier calculations. Check the newest comparison with

~~~sh
set -eo pipefail
bash high_spine_replay.sh 10 | diff -u high_spine.txt -
bash alternate_gap_replay.sh 16 | diff -u alternate_gap_replay.txt -
python3 -B check_shared_interval.py
python3 -B check_one_move_chart.py --audit | diff -u one_move_chart.txt -
python3 -B check_two_moves_ordinary.py --audit | diff -u two_moves_ordinary.txt -
~~~
