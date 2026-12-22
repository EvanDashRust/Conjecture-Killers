# Many different lengths of one prescribed parity

**Written theorem.** In a finite simple dyadic-free graph of order
below the [one-defect minimum](terminal_comparison.md), let s,t be
distinct. Choose either attainable parity, let m be the longest
simple s–t path length of that parity and K the number of different
lengths of that parity. Take one such longest path P. Suppose only
that degrees **on P** are bounded by Δ. Let z count all sites
of the graph of degree below three. Then

    m ≤ C_Δ (1 + z(K+1) + (K+1)^10).                             (1)

For bounded z this gives Ω_Δ(m^(1/10)) different lengths in the
chosen parity. There is no requirement on the order relative to
m or the degrees away from P. The proof uses the computer-assisted
site deficit estimate and the written limiting arguments in
[tight interpolation](tight_interpolation.md). The constant is
ineffective. The exponent is left loose.

At the least one-defect obstruction delete the specified root as
in the [terminal reduction](terminal_comparison.md). For each
terminal pair one can take **even** paths in this statement, since
a dyadic path is forced. In particular Δ=3 suffices in the branch
without a defect. The result does not put D−2 among those lengths.
Compare [the elementary count](terminal_length_count.md), which
bounds the total over both parities at arbitrary degrees.

## Sectors

Number P in order. A connection is a chord or a component W off
P with its incident edges to P. Count only distinct feet of W
when giving a foot bound. Each ear, through W or a single chord,
has a signed saving, its span minus its length. A zero saving
will be called neutral. Every even saving is nonnegative and is
one of K possible values by maximality in that parity. Odd savings
may be negative.

Each connection has at most 2(K+1) feet. For W use a tree with
those feet as leaves as in the elementary count. Color each foot
by its index plus depth in the tree modulo two. Among leaves of
one color all tree passages give even savings, so the argument
there gives a strictly increasing list from the first to the
others. This proves the bound. A single foot is harmless for
this count.

Stab all closed spans of nonneutral ears by O(K²) path positions.
Indeed from a disjoint family of spans choose one per connection,
losing at most a factor K+1. Switch each of these independently.
There can be at most K−1 positive even savings and no negative
even ones. For each sign of odd savings, successive pairs give
strict changes at fixed parity, so there are at most 2K−1 of
that sign. Apply the greedy interval stabbing rule. Split P into
the marked singletons and remaining contiguous sectors, O(K²)
sectors altogether. Every passage whose two feet are in a common
sector is neutral. Consequently at most two feet of a connection
lie in any sector by the three-leaf tree calculation, which would
give a strict inequality among three neutral savings.

## Connections meeting at least three sectors

All connections meeting three or more sectors together have
O_Δ((K+1)^10) feet counted with multiplicity. Fix two cuts at
boundaries between consecutive sectors. These give three successive
ranges. Consider connections meeting all three ranges. Choose one
tip in each per connection. Keep a subfamily with distinct tips in
each sector, losing a factor at most 3Δ. Choose one ear per pair of
ranges within each selected connection. Only one of these three
ears per connection will be used at a time. Make all three parities
of savings fixed across connections by losing a further factor eight.

For any one range pair write x_i,y_i for its two tips, p_i for
the chosen ear length. On a chain with both coordinates strictly
increasing, put t_i=x_i+y_i. For i<j the two-ear reversal gives
the saving

    H_ij = t_j − t_i − p_i − p_j.

Indeed visit x_i, go to y_i, reverse to x_j, take the second ear
to y_j and continue. The two components are different. This
saving is even by the common parity choice. On a chain of r terms
the r−2 internal indices therefore give distinct values

    H_1i − H_ir = 2t_i − t_1 − t_r − p_1 + p_r

in a set of at most K² integers. Thus r≤K²+2.

Record at each selected connection the three maximum lengths of
increasing chains ending there, one for each pair of coordinates.
These triples of ranks are distinct. Between two triples of tips,
at least two of the three coordinate comparisons go the same
way, giving a strict increase in the corresponding rank. Hence
at most (K²+2)³ connections survive for the fixed pair of cuts.
There are O((K+1)^4) pairs of cuts. A connection occupying r≥3
sectors is included for at least r−2 pairs, by cutting just after
the first two in any three successively occupied sectors. It has
at most 2r≤6(r−2) feet. This proves the aggregate bound.

## An exact part at two feet

Discard for now components with an original deficiency. Every
other W meets at least two different feet, since there is no
finite side off just one vertex by the order comparison. Suppose
it meets just one or two sectors. If two feet a,a' are in a
single sector, let B be all remaining feet, at most two.
All a–a' passages with interior in W have the same length d,
their span. This length is at least three since span two would
give a square and an ear has length at least two.

Work first with W and the two feet a,a' only, and only their
contact edges to W. Let Y be the union of all a–a' paths here.
Equivalently Y is the chain of blocks from a to a', including
bridges, since all edges in a nonbridge chain block belong to
some passage. No component outside the chain can attach to two
chain sites. Each must contain at least one incidence to B or
give a forbidden one-vertex side. In particular all neighbors
of a,a' in W belong to Y, since W itself is connected. In particular Y∩W is connected.
Otherwise W would give a path between different components of
Y∩W internally outside Y, impossible by the chain description.

The d bound and the order bound for Y depend only on Δ.
One can apply the [site inequality](site_deficit.md) already
before taking Y. The two terminals cost at most two and W has
lost at most 2Δ incidences in total. Thus d=b≤3Δ+2. In Y the
number of sites of degree below three is also O(Δ), since a
deficient attachment can be charged to a different component
with an incidence to B, unless already deficient. To justify the
order bound without controlling internal degrees, complete Y by
the edge aa'. This is 2-connected. Every circuit using that edge
has length d+1. Any other circuit has two disjoint links from
a,a' to it with distinct hits, allowing trivial links, by
2-connectivity. These cannot use the added edge. Its longer arc
therefore has length at most d. The circumference is at most 2d.
The [2-connected circumference bound](https://arxiv.org/abs/1604.00366v2)
bounds the longest path by d². Now use the [bounded-path component
estimate](terminal_budget_and_escape.md#few-external-neighbors-and-bounded-internal-path-length-imply-small-order)
in Y itself with empty boundary. Thus |Y|=O_Δ(1).

If B is empty, Y contains all W. If B={b,b'}, let Z be the
corresponding chain for b,b'. It too has bounded order. We claim
that Y and Z meet. Otherwise the connected part of Z inside W
lies in just one component off Y. Every edge of W to B starts
in Z, so there can be no other component off Y and no direct
exit of Y to B. In Y every internal site therefore has degree
at least three except possibly the single attachment of that
component. Any nonbridge block of Y then admits two passage
lengths differing by one or two by the [fixed-pair theorem](fixed_two_spare_step.md),
contrary to exactness. A chain of bridges has at most one internal
site, also impossible.

If the chains meet, they cover W. Indeed suppose a component
outside their union attaches at two distinct sites. At most one
can belong to each chain, so they must be in Y−Z and Z−Y. But
the latter connects through Z to a site of Y∩Z, giving a second
attachment to Y from the component outside Y containing the former
component. This is impossible. A component with only one attachment
has no contact to the four feet and gives a forbidden side.
Thus W again has bounded order.

## Charging a nonbare branch in the remaining cases

A finite connected two-terminal piece below the minimum, with
both ends incident, all interior degrees at least three, nonempty
interior and no edge directly joining the ends, offers both
parities of passages. In **each parity** it offers a cost either
bounded by five or within five of some dyadic. Indeed strip any
leaf ends, replacing them by their neighbors. The new ends are
distinct, since two leaf ends sharing their neighbor would leave
the rest attached there alone, impossible by the one-defect test
(the neighbor has degree at least three). If replacing a leaf
would give the opposite end, the original direct edge was present.
With the other terminal of degree at least two, a simultaneous
strip therefore gives two ends of degree at least two. Use the
[two comparisons](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths)
for these ends. An odd cost is one or D−1. An even cost is two,
four, D or D+2. Restore at most two leaf edges. This proves the
assertion, with a spare unit of room.

Apply this first if W has exactly two feet in different sectors.
Use the whole piece with those terminals. In the remaining case
above B={b}. If W is not contained in Y, some component U off Y
attaches at a single site w of Y in W and reaches b. With these
two contacts and no direct wb edge, it is such a nonbare piece.
All interior degrees are retained. Use a fixed prefix from a to w
of a passage in Y, of length at most d, then use the two-terminal
comparison in U with its ends. Both parities are available for an
ear from a to b, with the same prefix added to both costs. The
case W contained in Y already has bounded order.

Thus, apart from pieces of bounded order, every remaining W
has a particular pair of feet in different sectors and an ear
between them of the parity of their separation, of length p in
a fixed list of size O_Δ(log(2m)). Indeed such a price satisfies
p≤span≤m by parity maximality, and the list contains the bounded
prices and all prices within a bounded distance of a power.
There is a nonneutral alternative at the same pair, since both
parities are available. Hence each of these intervals contains
one of the O(K²) stabbing positions.

Fix p, the even saving σ (possibly zero), and a stabbing point.
The intervals have the same span S=p+σ. Repeated left ends cost
a factor at most Δ. For distinct left ends the two-ear reversal
with the leftmost interval gives distinct even savings 2j−2p
as the displacement j runs through the others, including a possible
point contact at j=S. Thus there are at most K+1 distinct left
ends. Summing gives O_Δ((K+1)^4 log(2m)) charged components.

## Concluding the count

Remove all components with deficiencies, those meeting at least
three sectors, and the charged components. Retain P, its chords
and all remaining neighboring components. The new count below
degree three is at most

    O_Δ(z(K+1) + (K+1)^10 + (K+1)^4 log(2m)),

by the aggregate bound for three or more sectors, the general
foot bound at deficient components and at most four feet per
charged component. Every remaining exterior
component has bounded order, so the maximum degree of the retained
graph is bounded in terms of Δ as well. If (1) failed with
unbounded ratio, the displayed count would be o(m), and m would
tend to infinity. The retained graphs are physical subgraphs
below the one-defect minimum. They satisfy the hypotheses of
[tight interpolation](tight_interpolation.md), with bounded
exterior order per component. In particular an interval of width
at least m/2−o(m) in the chosen parity is realized there. This
contradicts K=o(m^(1/10)) and proves (1).

The combinatorial count preceding this last step is explicit
apart from inherited bounds on small pieces. The interpolation
threshold is not effective. The proof concerns paths of one parity
between the original terminals. It does not provide a polynomial
length of a consecutive run for that parity.
