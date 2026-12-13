# Suspended Hamilton-path route

**Unfinished, unaudited.** Proposed strengthening for 2-connected
dyadic-free graphs with a spanning path and vanishing fraction
of bivalents. Try to force a bounded Hamiltonian one-defect
comparison by addition of one edge or fusion on a finite path
interval. This would bound the order of a least traceable
one-defect witness by an ineffective absolute constant.

The [perimeter limit](even_perimeter.md) carries one spanning
line, no marks. Every finite trap behind a pair has its interior
spanned by one interval of that line. In the absence of a
bounded witness every such trap must have a power transit
(including one and two). Else the poles have no edge or
common neighbor. Fusing them gives a Hamiltonian cycle with
at worst a bivalent from merging two leaves. Every new dyadic
would open to a prohibited power transit. Likewise a bipartite
trap after pruning leaf ends gives a Hamiltonian one-defect
comparison by adding the pole edge when the colors coincide,
or removing that edge if present and fusing otherwise.

Double chain idea. A joint has no crossing chord in the limit,
but there must be an arbitrarily long one bypassing it in the
finite 2-connected host. Some nearby even-span chord exists
unless the component is bipartite, which gives a bipartite trap.
By local finiteness and span tightness bypass endpoints can be
taken beyond this bounded window. The bypass alone or skipping
the smaller even-span chord gives a long even cycle omitting
only boundedly many sites of its interval. As in
[span charging](perimeter_span.md), a positive fraction of the
interval would be exceptional for short-chord coverage. Covering
such intervals costs only o(n) sites. The transfer of joint tests
and cutoffs needs to be written and checked.

In the 2-connected two-ended case use [single_line](single_line.md)
for three tracks. With two tracks adapt [two_tracks_unit](two_tracks_unit.md)
using step one or two from [fixed_two_spare_step](fixed_two_spare_step.md)
in every nonbare passage and every marked three-edge shore.
All powers above come from spanning-line trap fusion. At a rigid
node with incident marks and shared site w, the physical graph
J off w is 2-connected. Each internal bivalent has a link to w.
At most two such links lack a physical bare edge, since every
nonbare expansion has to be traversed by the spanning line via w.
Call those bivalents dirty, and the others clean.

Candidate classification when all terminal paths in J agree
modulo eight. Suppress internal bivalents. A strand has length
at most seven by at most two dirty and no clean pair at distance
two. Length at least five needs both dirty. Parallel strands
therefore have equal length, and only length three survives
simplicity, squares, octagons and dirty counts. A parallel
pair uses both dirty, since each end sees at most one clean.
Collapse the pair to one length-three link, suppressing newly
bivalent nonterminals. At most one extra bare edge can join
at each end as a clean neighbor there is already present.
The resulting special weight is three through five. Check
carefully no new parallel survives, and that suppression
has not invalidated the interior-band incidence argument.
At a deepest nonseries R node [clean_strands](clean_strands.md)
requires each internal band edge divisible by four. Thus there
are at most two such edges, of weight four. A first band with
two vertices requires terminal arm lengths differing by four
modulo eight, impossible as all remaining arms have length
at most four. A three-vertex path band uses both dirty, so
is the only band. Its middle meets some terminal and comparison
at that terminal should give the same contradiction. Thus
expect only a six-cycle with equal three-edge alternatives.
This classification still requires a full proof.

For varying J take a difference of minimum 2-adic valuation.
Valuation below two permits any power rung. At valuation two
a dirty rung works since its power is at least two, and all
clean is excluded by clean_strands. Higher valuation and exact
J use the proposed classification. A six-cycle gives two
interior power rungs and an additional cost-two right rung
through the unused alternative with clean neighbor there.

Unbounded trap sizes. Select stationary pairs and take every
j-th boundary in two_tracks_unit for each fixed j. Any
finite super-band with the changing options would recur,
giving dyadic closure as there. Otherwise take one band over
j successive pairs, order O(j) by finite mean, reference
advance at least proportional to j. Use a single SPQR
decomposition over the whole band. Total costs of selected
rungs are O(j) by private interiors. Truncate costs at K,
losing O(j/K) rungs. Two-image counting then gives o(j)
rigid nodes and o(j) gaps of one after K tends to infinity.
The remaining series-parallel strings should give a stationary
limit of power costs a_i with finite mean at spacing two,
where 2(j-i)+a_i+a_j is never a power. Positions of ones
cannot be adjacent. On the even costs halve the costs
and apply two-image counting after truncation to see their
density is at most half. Thus the sequence alternates ones
and even costs. Condition on a_0 even and use a_{2i}/2.
It satisfies the same rule and its finite mean drops by
one half, impossible on iteration. The super-band recurrence,
counting with unbounded costs and stationary transfer remain
to be audited. No conclusion should rely on this sketch yet.
