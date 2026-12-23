# Three different feet with long pairwise passages

See also the [diagonal improvement](vine_diagonals.md) to every fixed exponent below one.

**Written theorem.** Take a finite simple graph with vertex set
the disjoint union of a nonempty connected part W and a set Z of
labels. Ignore edges inside Z. Degrees are at most Δ. Assume

    |N(U) ∖ U| ≥ 3    for every nonempty U ⊆ W, including W.       (1)

Neighbors in (1) are actual vertices of W or Z, counted once.
For different labels x,y incident to W let b(x,y) be the greatest
length in edges of a simple x–y path whose interior is nonempty and contained in W.
Write

    B = max b(x,y),
    τ = max over distinct x,y,z of min(b(x,y),b(x,z),b(y,z)).

Then, with α = (√5−1)/2,

    τ ≥ c_Δ B^α,                                                  (2)

for a positive constant depending only on Δ. First we give a
direct proof with exponent 3/5, including a shorter version for
few label contacts. The final induction gives (2).

For the application, W may be a component outside a path P with
all incidences intact in a subgraph of a simple 3-connected host
of maximum degree Δ. Take as labels the individual feet on P.
If P has at least three sites, (1) follows since deleting at most
two neighbors of U still leaves a P site outside U. In general
one can assume (1) directly. The theorem does not need longestness
of P. If P is a longest simple path between its ends, the three
feet are pairwise separated along P by at least the bound in (2),
by replacing a single interval at a time. The three passages
need not have compatible interiors.

## Two elementary facts

Every cycle in W has length at most 2τ. Indeed there are three
vertex-disjoint paths from the cycle to distinct labels. After
deleting any two vertices, at least one cycle site survives. Its
component among surviving W sites must have a neighbor among
surviving labels by (1). Apply vertex Menger allowing deletion
of terminals, and trim to the last cycle sites and first labels.
For each pair of the three paths use the longer arc of the cycle.

We also need a block-chain observation. Let T be **any** simple path
of length l in W. For r = 2Δ+1 and l ≥ 8r put t = floor(l/(4r)).
Either some block carries at least t edges of T, or there are
three labels whose three pairwise prices are at least t.
Here and below a bridge counts as a block. The relevant blocks
are in path order. A simple path cannot leave a block and later
return, by the block-cut tree. The joints between successive blocks
on T are cut vertices separating the preceding and following
sections of T.

Suppose every block section has fewer than t edges. Choose 2r
joints, the j-th with path index in [(2j−1)t, 2jt) for j=1,…,2r.
They exist since consecutive joints, counting the two ends as well,
have gaps less than t. Pair the first two, the next two, and so on.
For each pair delete its two sites in W and take the component
containing their open T interval. Its only possible W neighbors
outside are the two deleted sites. These r components are disjoint
and meet T just in their respective open intervals, by the cut
property of the joints. By (1) each component has a label neighbor.
Choose one incidence per component. At least three distinct labels
occur by the degree bound. Take three of them in separate components,
and approach T from each within that component to its first hit.
Pairing these approaches by the intervening T sections proves the
claim. All the connecting sections have length at least t.

## A vine and the path intervals it omits

Here is the elementary vine construction used in the proof. It
also yields a square-root estimate without any external
circumference theorem.

In a nonbridge block D take a simple path R with indices 0,…,d,
where d≥2. A bypass between two indices uses no interior sites
of R and no edges of R. A single chord is allowed. For each
0<j<d there is a bypass strictly straddling j, by taking a path
between the ends in D−j and considering its successive hits on R.
Choose a bypass E₁ from x₁=0 to the largest possible y₁. It has
y₁≥2. While yᵢ<d choose a bypass E_{i+1} with x_{i+1}<yᵢ
maximizing its right end y_{i+1}. Thus y_{i+1}>yᵢ. Stop at yₘ=d.
If m>1 we have x₂>0 and

    y_{i−1} ≤ x_{i+1} < yᵢ    for 2 ≤ i < m.

This follows from maximality in the preceding step. All bypass
interiors are pairwise disjoint. An intersection would give a
bypass from the earlier left end to the later right end by
joining at the intersection and erasing loops, contradicting
the earlier maximum.

If m=1 the whole path closes with E₁. Otherwise use all the
bypasses together with the following portions of R:

    [0,x₂],   [yᵢ,x_{i+2}] for 1 ≤ i ≤ m−2,   [y_{m−1},d].

They form a simple cycle C. One 0–d arc uses the odd bypasses
in order, the other the even ones, with the displayed joining
portions, some of which may be singletons. The indices of R
encountered on either arc strictly increase. The omitted edges
of R form the intervals

    Jᵢ = [x_{i+1}, yᵢ]    for 1 ≤ i < m.

Each Jᵢ has one tip on each arc, misses C internally, and
these tips are in the same weak order along the two arcs from
0 to d. Only consecutive intervals can share a tip. Within
either parity class of i the intervals are vertex-disjoint and
the two orders are strict. Each Jᵢ has length at most the
circumference of D by closing with a C arc. The number of
intervals is at most |C|−1 since each bypass contributes an
edge. In particular, writing c for the greatest cycle length
in W, the construction gives d≤c² including the case m=1.

The block-chain observation and this bound show that in any
instance of (1), a path of length l in W gives

    τ ≥ η_Δ √l                                                    (3)

for some η_Δ>0. In the long block case the block is nonbridge
since t≥2, and c≤2τ. For bounded l use the three labels given
by (1) for W and connectivity. This observation applies also
inside a smaller connected part with new boundary labels, if
(1) holds there.

## Counting long rungs in one block

Fix one of the two parity classes of Jᵢ and any subcollection
of n intervals in that class of length at least L≥4. The lower
bound refers to the actual intervals. No lower bound on shorter
paths between the same tips is needed. Assume n≥2. Take as rails
A and A' the portions of the two C arcs between the first and
last selected tips on each. They are disjoint, since all selected
tips are interior to the 0–d arcs. The selected intervals, now
called rungs, have ranks 1,…,n in the same order on both rails.
The ladder consists only of these rails and rungs. Work in W
throughout this count, permitting every other edge and path of W.

Give the two tips and the interior of rung j coordinate j,
interpolating strictly along each rail gap. Put

    K = ⌈c/L⌉ + 3.

Every additional simple path with distinct ends on the ladder,
interior off it and no ladder edges, has coordinate span at most
K. This includes any unused edge between ladder vertices. Indeed
start at the lower end, using a partial rung to reach a rail if
necessary. Proceed forward using all rungs of strictly intermediate
rank as switches, omitting the last if necessary to reach a required
rail at the upper end. Use a partial rung there if necessary.
For span greater than K this uses more than c/L full rungs.
The rail portions advance in order and the terminal partial rungs
are distinct from all intermediate rungs. Joining to the additional
path gives a simple cycle longer than c, impossible. This is the
[ordered ladder argument](distant_rails.md#ordered-rungs) applied
with circumference as the budget.

For each rung j consider first an additional path between its
interior and that of a different rung k, if there is one. Join the
two partial rungs to this path on the A side, or on the A' side.
The two simple returns have combined length at least 2L, so one
costs at least L. Its internal sites miss both rails and its ladder
sites all have coordinates in [j−K,j+K].

Otherwise the component Sⱼ of W−(A∪A') containing the interior
of rung j contains no other rung interior. Indeed a path to
another would give an additional path by taking the first hit
on another rung and the last preceding hit on j. Call this
an isolated rung. Different isolated rungs have different
components. Every contact of Sⱼ on the rails has coordinate
within K of j. For a contact other than its own tips approach
the interior of j within Sⱼ up to the first hit and apply the
additional-path bound. Count as exceptional any isolated rung
for which Sⱼ has a neighbor in the original label set Z. Write
E for the number of exceptions.

For a nonexceptional isolated rung use Sⱼ as the connected
part and the rail sites as labels. Every neighbor of a subset
of Sⱼ outside Sⱼ is on the rails, so (1) and the degree bound
hold. Its rung interior contains a path of length at least L−2.
By (3) there are three different contacts with pairwise prices
at least η_Δ √(L−2) inside Sⱼ. Two are on the same rail, giving
a return of at least that length there. The only ladder sites
it can use are its tips and sites on rung j, again within K of j.

More generally suppose all nonexceptional rungs have such returns
of length at least g(L) with 0<g(L)≤L, including the first case
of a connection to another rung. Then

    n ≤ E + 2(K+1) + (8K+1)c/g(L).                               (4)

Omit indices within K of either extreme and the exceptional
indices. Select greedily, discarding indices within 4K of each
chosen one. The selected returns have disjoint ladder ranges.
They cannot share a component of W minus the ladder. Each such
component used by a return has a ladder contact on that return,
and contacts of a common component are within K by the additional
path bound. The first and last rungs and the two rails form a
simple cycle. Substitute the selected returns for their own
disjoint intervals on their respective rails. They avoid the
two extreme rungs and their interiors miss both rails. This is
still a simple cycle in W, so at most c/g(L) selections were made.
This proves (4), trivially valid also for n≤1.

## Direct exponent 3/5 for few incidences

Write e for the number of incidences from W to Z. We first assume
e≤B^(1/10). Let Q be a B-edge x–y ear attaining the maximum.
Use the block-chain observation on its interior path of B−2 edges.
We may assume B sufficiently large and that a nonbridge block
contains a section of length Ω_Δ(B), since otherwise a linear
bound on τ is already proved. Use that whole block section as R.
For any choice of rungs above, E≤e by disjointness of the isolated
components.

Use (4) with g(L)=η'_Δ √L, decreasing the positive constant if
necessary. At each dyadic L≥4 count rungs of length in [L,2L),
separately for the two parity classes. All rung lengths are ≤c.
For each class the count is at most c and at most

    e + O_Δ(c²/L^(3/2)).

Below c^(2/3) total rung length is O(c^(5/3)), by the count c.
Above that cutoff sum 2L times the displayed bound over dyadic L,
obtaining O_Δ(ec+c^(5/3)) by geometric summation. The bypass
cycle accounts for all other edges of R, at most c. Hence

    B ≤ O_Δ(c^(5/3) + ec).

This implies τ=Ω_Δ(B^(3/5)) using c≤2τ and e≤B^(1/10). The
same inference works with e=O_Δ(B^(2/5)), in particular for
that many feet at bounded degree.

## Arbitrary numbers of contacts

Return to the full hypotheses. Number Q from x to y and use
its middle third T, from ⌈B/3⌉ to ⌊2B/3⌋. If a label other
than x,y reaches T by a path internally in W missing Q until
the hit, this label with x,y gives a triple of prices at least
B/3 by using Q in each direction separately. Assume there is
no such approach.

Apply the block-chain observation to T. Again we need only
treat a block D carrying Ω_Δ(B) of its edges. Use for R the
**entire** section of Q in D, including any portions outside T.
Every bypass now misses Q internally, since a simple path meets
the block in just one section. Count only the Jᵢ wholly contained
in T. At most two further Jᵢ meeting T in edges extend beyond
it, costing at most 2c. Thus |E(T∩D)| is bounded by the total
counted rung length plus 3c.

For each selected ladder, its rail vertices on Q all lie in T,
by the increasing order on each bypass arc between selected tips.
Consequently each of the two portions of the interior of Q strictly
outside T is connected and disjoint from the rails, and so meets
at most one isolated component Sⱼ. Exclude those at most two.
Each other Sⱼ contains interior vertices of Q in T and none
outside T. Any incidence to an original label z other than x,y
would give the excluded approach to T by walking inside Sⱼ to
the first Q site. Therefore

    E ≤ 2 + deg(x) + deg(y) ≤ 2 + 2Δ.

Repeating the count in (4) with this bound in place of e proves
the 3/5 exponent without a bound on e.

## Improvement by induction

Let α=(√5−1)/2 and p=1/α, so p=1+1/(1+α).
Prove B≤C τ^p by strong induction on the order of W, choosing
C≥1 depending only on Δ. For every nonexceptional isolated
component above the smaller instance Sⱼ has a rung of price
at least L between its two boundary labels. Here price means
the maximum available length, not the shortest. The order is
strictly smaller since the rails have been removed. By induction
its best triple has minimum price at least (L/C)^α. Thus use
g(L)=(L/C)^α in (4). With the preceding uniform exception bound
the count at scale L is at most

    O_Δ(C^α c²/L^(1+α)).

Count the short rungs below c^(1/(1+α)) using at most c rungs
in total. Over dyadic L beyond this cutoff sum the displayed
estimate times 2L. The resulting total length, including any
rungs of length less than four and the uncounted 3c, is

    O_Δ(C^α c^(1+1/(1+α))) = O_Δ(C^α c^p).

A scale straddling the cutoff can be included on either side by
a factor of two. This proves B≤M_Δ C^α τ^p with a finite M_Δ
independent of C, since c≤2τ. Enlarge M_Δ to include bounded B
and the cases where a linear bound on τ was obtained directly.
Choose C with C^(1−α)≥M_Δ. This closes the induction and proves
(2).

The proof forces three separate long passages. An application to
cycles needs to specify which of these passages is used and how
it closes in the original graph.
