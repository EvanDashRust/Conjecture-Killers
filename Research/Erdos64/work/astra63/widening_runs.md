# Exact interpolation of independent passages by widening a short run

Here a passage is any simple path between specified different
terminals of a finite connected graph. Write d_i,b_i for the
shortest and longest lengths in passage graph F_i. Work along
sequences. A choice from each of q graphs will be used just
once. Independence in this note means we are adding lengths.
A physical application must separately give a simple route for
every combination.

**Theorem.** Fix Δ,C,ρ>0 and 0<δ<1/2. Assume

* Each F_i is dyadic-free with degree at most Δ inside a
  3-connected host H_i. At most C b_i^(1/2−δ) of its sites
  lose any H_i incidence.
* The [site inequality](site_deficit.md) holds on every connected
  subgraph of F_i, including F_i itself, for every terminal
  pair. This is licensed below N with computer-assisted inputs.
* B→∞, every b_i≤B, q≥ρ√B, and S=min b_i satisfies S/√B→∞.

Put D=Σ d_i, U=Σ b_i. There is a uniform μ>0 for which

    2D ≤ (1−μ)U.

Every attainable total parity occurs at **all lengths of that
parity** in [D+o(U), U−o(U)]. In particular one may add a fixed
integer cost T with 0≤T≤μU/2, possibly varying with the instance.
If the shifted menu has an even value, it contains a dyadic
for all sufficiently large instances.

Neither the maximum price nor a sum of the orders of the
passage graphs is required to be bounded. The proof uses real
two-edge steps and the gap estimate below an ordinary maximum,
independently of the locations of the first steps.

## Initial reserve at one price scale

For any fixed η>0 and large R, given ⌈η√R⌉ available graphs
with b_i in [R,2R], choices from a subset of them realize a
step-two interval of width ≥4R. Width is the difference between
the last and first terms. Unused graphs are still free.

Indeed let A be a large fixed constant. Start with width
w≥A√R by using ⌈A√R/(2k)⌉ graphs, taking an arbitrary run of
k+1 terms of step two in each. This is possible by the
[one-rail result](two_rail_runs.md) applied to an ordinary
longest terminal path, with k fixed after A. In particular
we need not know how near the maximum these runs lie.

While w<4R let v=min(w,R). In each fresh graph in this scale
there is a saving s_i below its maximum with

    c v²/R < s_i ≤ v/2                                       (1)

for a fixed small c>0. Take h=⌊c v²/R⌋, g=⌊v/2⌋
in the [band gap bound](gap_below_band.md). A failure implies

    ⌊v/2⌋ ≤ O_(Δ,C)(R^(1/2−δ) + √c v + √R),

impossible by choosing c small, then A large. All deficient
sites are among the lost sites. The assumption g≤b_i holds.

Use ⌈wR/(c v²)⌉+1 fresh graphs. Pair odd savings, dropping at
most one, and use even savings singly. Each optional change is
even and at most v≤w. Start with the new maxima added to the
old interval and subtract these savings successively without
leaving a gap on the grid. They sum to at least w, at least
doubling the width. This works with either starting parity.
Each invocation of (1) concerns the original maximum of a
**fresh** graph.

The cost until reaching width ≥4R is at most

    ⌈A√R/(2k)⌉ + 2√R/(cA) + O_c(log R)

graphs. Up to w=R sum the geometric bound R/(cw), and above
R only a bounded number of steps remain. First choose A large
enough in terms of c,η, then k large in terms of A,η. This
proves the assertion.

## Combining different prices and parities

Uniformly in the family, 2d_i≤(1−μ)b_i for large B.
For d_i≤b_i/3 this holds with μ≤1/3. Otherwise use the
[strict margin](geodesic_margin.md) since the mark bound is
polynomially sublinear in d_i. This gives the asserted sum
inequality. In particular each b_i−d_i≥b_i/2.

First set aside one graph allowing both parities, if one
exists. In the lower half of the other graphs ordered by b_i,
classify by dyadic ranges [R,2R). Some range has at least

    2η√R + 10 B/R + 5

members, for any sufficiently small fixed η depending on ρ.
Indeed summing over dyadic S/2<R≤B gives at most
8η√B+O(B/S+log B), smaller than the lower half count.
We used S/√B→∞. Take the initial reserve in this range,
which works for large B since R→∞. Use at most ⌈4B/R⌉+2 more
graphs of the same range to reach width ≥2B by the optional
changes b_i−d_i, pairing odd changes and omitting at most one.
Each single or paired change is ≤4R, and each involved graph
supplies at least R/2. Graphs omitted here can remain free.

The total price of this reserve, including the enlargement, is
o(U). Indeed it uses at most η√B+O(B/S+1) graphs from the lower
half, and each costs at most 3U/q by the ordering for large q.
Let η tend to zero by a slow diagonal choice. We also have
B=o(U) since U≥qS.

On all free graphs start at d_i. Use the optional changes to
b_i singly or in pairs as above, for cost at most 2B per change,
so there are no gaps in the step-two interval. At most one
unpaired odd change is lost. Use the set-aside graph for the
chosen parity if necessary. Without one all totals already
have the only available parity. The losses at either end are
bounded by the reserve price plus 2B, hence o(U), proving the
result. After shifting by T the higher endpoint exceeds twice
the lower one by at least μU/2−o(U). Hence the available even
grid contains a power of two.

The scale condition is for this proof. There is no assertion
that any one path has a small gap after a shortening, and the
argument makes no such iteration.
