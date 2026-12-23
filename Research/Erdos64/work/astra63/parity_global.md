# Many lengths in each parity at unrestricted degrees

All graphs are finite simple and undirected. Every length counts
edges on a simple physical path or cycle. Use the [one-defect
minimum](terminal_comparison.md) N, allowing infinity. All estimates
here are written arguments with the comparison and computer-assisted
inputs cited below. No formal proof is claimed.

## Statement

Let G have no cycle of length \(4,8,16,\ldots\) and \(|G|\le N\).
Choose distinct terminals with a path of the desired parity.
Let m be the largest such length and K the number of distinct
lengths **in that parity**. Count all sites of degree below
three in z. For an absolute C,
\[
         K+z\ \ge\ m\exp\big[-C\sqrt{\log(2m)\log\log(4m)}\big].
                                                              \tag{1}
\]
There is no maximum degree or order-to-length condition. In
particular \(K\ge m^{1-o(1)}\) for \(z\le m^{1-\delta}\) with
fixed \(\delta>0\).

At any finite N, through **every** edge of a least one-defect
graph of circumference c there are
\[
          c\exp\big[-O(\sqrt{\log(2c)\log\log(4c)})\big]          \tag{2}
\]
different lengths of each parity, as a lower bound. This will be
deduced below. Neither assertion guarantees a specified integer,
and a finite comparison order is not ruled out. The estimates
including (1) are uniform implications with the indicated order
tests. They do not presume a succession of distinct global minima.

## Reduction to the two sides and a middle region

We first prove the qualitative version. Suppose along a sequence
\(m\to\infty\) we have \(K+z\le m^{1-\eta}\) for fixed
\(0<\eta<1\). Call a quantity small if it is \(O(m^{1-\delta})\)
for some fixed \(\delta>0\), allowed to decrease a bounded
number of times. Take a longest path P of the specified parity.


Use the color of an ear given by its saving modulo two. Chords
count as ears. Recall the following rules.

* A component W off P is full if all its sites have degree at
  least three. The at most z nonfull components have a small
  union of feet. More generally a small collection of components
  always has a small union of feet by the grouped assignment
  in [parity growth](parity_growth.md#from-charged-w-to-bounded-components-and-chords).
  For M components the bound used there is
  \(O(M+L^{O(1/e^2)}(M+K)^{1+e})\) by choosing one component
  per assigned site, with \(L=1+\lceil\log_2(m+1)\rceil\).
  One may take e sufficiently small at each step.
* Every full W incident to P has an ear of power price, counting
  two. This is the one-site fold from [the ordinary count](length_growth.md).
  Its price cannot equal its span since the two paths would
  make a dyadic cycle. Every price in a full W is \(O(m)\) by
  [the large ear lemma](large_odd_ear.md).
* For any subfamily of full components whose contacts are in
  two separated intervals with all same-side passages even in
  saving, [the two-side proof](parity_hulls.md) and its
  [singleton case](parity_singleton.md) allow retention of
  components of total order \(O(m)\) covering all but a small
  set of the subfamily's feet. To apply those proofs first choose
  at most one representative W per site that needs coverage.
  The singleton proof discards the components with nonbare
  external branches after charging their feet. Both-singleton
  components are ordinary two-terminal pieces. No restrictions
  on ears of other components are needed for this argument.
  Only the same-side hypothesis for the tested subfamily is used.
  It is immaterial if a gap separates the intervals.


Choose the [extreme odd anchors](parity_middle.md) if any.
If none exist, or \(l>r\), the two-side assertion covers every
full W at once. Otherwise set \(I=[0,l), J=[l,r], T=(r,m]\).
Remove from consideration the at most two components supplying
the anchors. Charge W having any of the following power ears.

1. An even-saving power ear.
2. An odd-saving power ear with its left end at least l.
3. An odd-saving power ear with its right end at most r.

For each type take one per W in that type. At one price and
per distinct first tip keep just one selection. Use ordinary
bisection of P, assigning each to the node where its ends split.
In type 1 the even middle-preserving menus in one depth add, with
sum of cardinalities minus one each at most \(K-1\).
At the same depth the distinct positive single savings in each
node, with zero, also add. Thus both terms of the weight in
the fixed-price growth argument sum to \(O(K)\). The number of
first tips is small by (4) of [the growth proof](length_growth.md),
summing over depths.

For type 2 use the left odd anchor before the ear, sharing an
endpoint if needed. For type 3 use the right one after it.
At any node the distinct single savings are bounded by K by
adding the fixed anchor saving. To **sum** this budget at
one depth, pair up nonempty nodes arbitrarily. For each pair
one can choose a single substitution in each, obtaining at least
the sum of their respective numbers of different single savings
minus one in even answers. Include zero. All the resulting menus
add across the pairs. In addition the number of nonempty nodes
is \(O(K)\) by pairing arbitrary single choices of each sign.
A negative pair contradicts maximality. Thus even with one
leftover node the single budget sums to \(O(K)\). The
middle-preserving menus of even changes still add at that
depth. The common-color form of (4) therefore works also for
these two types.

Reflect for the second tips. The entire selection at this price
projects to a simple dyadic-free graph on those tips as the
interiors are disjoint. Its order is below N since some W is
present, so every subgraph is 2-degenerate. Summing over the
\(O(L)\) powers proves that all the charged W are small in
number. We may discard them at a small cost in feet.

Every remaining full W has an odd power ear joining I to T.
Those missing J use the two-side assertion on I,T. For those
meeting J apply the [middle matching argument](parity_middle.md)
to obtain a small set C of paid labels and discard a small number
of components. Any other W has all its unpaid feet in one
interval. If none are in I or T it was charged by projection
between C sites. Otherwise [the free-label reduction](parity_reduce.md)
applies. Its required matching input is precisely
[the corrected two-direction estimate](parity_virtual.md).
Indeed passages within I have even saving and a single exit
to J can use the right anchor for parity correction. Reflect
for T. This charges all the remaining feet at small total cost.
The two-side and middle arguments cover the possibilities even
when \(l=r\), when a repeated endpoint occurs, or when both
anchors are supplied by the same component.

Retain P, the chords and the indicated full components with all
their incidences, obtaining an actual subgraph of order \(O(m)\).
All except \(o(m)\) sites have degree at least three. Here is
the degree check. An interior site of P originally of degree
at least three keeps an extra incidence unless it belongs to
the discarded feet or the small exceptional set in one of the
two-side selections. Other sites in retained components keep
every incidence. The endpoints contribute at most two losses.
P is still longest of its parity. Apply [the chosen-parity
version of the localized exact theorem](local_exact_chain.md#chosen-parity-and-a-sublinear-optimality-allowance),
taking the whole retained graph in (L). This gives a linear
number of lengths of the chosen parity, a contradiction. This
last step invokes earlier computer-assisted physical comparisons.

## Uniform quantitative loss

Here are details to recover (1) without asking for any quantitative
threshold in the final localization step. Put
\[
        R=\exp(\sqrt{L\log L}),\qquad e=\sqrt{\log L/L}
\]
for large m. Otherwise along a contrary sequence we may assume
\((K+z)R^a=o(m)\) for **every fixed** a. Use this latter property
as the definition of smallness in the preceding argument.
Use the [rank form](length_rank.md) of (4) throughout, which
replaces \(L^{C/e^2}\) by \(L^{C/e}\). On weights at most a fixed
power of m the cost of one growth estimate is now at most
\(R^{O(1)}\) times the weight. The same is true when applying
the estimate to the sum of weights at a depth or over separated
cells. Sums of a bounded number of small quantities and products
of any one of them by \(R^{O(1)}\) are small. In particular the
grouped transfer, triple transfer, one-free-label and matching
charges are valid with this convention. All fixed powers of L
and \(1/e\) are absorbed. The constants in the counting arguments
outside the growth estimates are absolute or polynomial in these
parameters.

For [the two-direction argument](parity_virtual.md) take the same e
and its \(H=O(1/e), h=2H\), but put \(F=2^{1/h}\). Thus (3)
there costs a factor two. The number of restarts is at most
\(1+h\log_2 K\). Both the factor \(hL\) in (4) there and the
number of restarts are polynomial in L. The virtual bound uses
the union of signatures of at most H records, so the rank version
applies, as verified by the monotonicity and tie checks there.
Consequently the number of matched accessible pairs is at most
\(R^{O(1)} K\), also small.

For the nonbare middle in [the hull argument](parity_hulls.md)
take \(T=\sqrt{m/(K+z)}\). Both \(m/T\) and T times
\(R^{O(1)}K\) are small. Indeed each is at most
\(R^{O(1)}\sqrt{m(K+z)}\). The number of free-label matching
rounds stays bounded. Thus the same retained graph still has
order \(O(m)\) and \(o(m)\) low sites. This is enough for the
same contradiction. Enlarging an absolute constant to cover
small m proves (1).

## Both parities on every edge at the comparison order

Let H be a graph of order N realizing the one-defect minimum.
It is 2-connected. For an edge \(e=uv\) let \(G=H-e\), with
terminals u,v. There are at most three sites of degree below
three. G cannot be bipartite. Indeed in a bipartite graph of
order at most N with part sizes a,b, minimum degree two and
\(z_a,z_b\) bivalents in the parts, [the capacity bound](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees)
gives
\[
                 3a-z_a\le a+2b-2,\qquad
                 3b-z_b\le b+2a-2 .
\]
The only order test here is on a nonempty projection in one
part, strictly below N. Hence \(z_a+z_b\ge4\). To include a
leaf if e meets a defect, count its loss as two in the same
inequalities. In all cases G has total deficit to degree three
at most three. This proves nonbipartiteness.

Any odd cycle in G admits disjoint links from u,v to distinct
first hits. Apply Menger in H, allowing trivial links. The added
edge e cannot occur as both ends u,v are used as separate starts.
Thus both parities are attainable in G. The same argument with
a longest cycle of H gives an unrestricted maximum M in G at least
\(c/2-1\). If e belongs to this cycle, use the complementary arc.

Write m for the maximum in the other parity. Then \(M=O(1+m)\).
To see this take a u,v path Q in G of length M and use the
central argument of [the large ear proof](large_odd_ear.md)
on Q itself. Details follow to make clear that Q need not be
an ear of another path. We may suppose \(M>2m+2\).
At a site j with \(m<j<M-m\), every chord and every proper
passage through a component off Q to any other site h of Q
has parity \(|j-h|\). Otherwise the substitution has opposite
parity and retains more than m unchanged edges. In each
component touching such a j the same is true for every pair
of different Q labels, by first-hit approach from j.

Each such component has at least two Q labels, since H is
2-connected and the deleted edge has both ends on Q. An
internal odd cycle would have two disjoint links to distinct
Q sites, stopped at first hits, again by 2-connectivity.
Its arcs then give the two different parities, impossible.
Thus the component is bipartite and its colors agree up to
a flip with the Q coloring on its incidences. The comparison
with a second label enforces this even for several edges at
one label.

Keep Q, all components touching a central site with their
Q incidences, and chords touching central sites. This is a
bipartite graph with at most \(2m+2+3\) low sites. The
[bipartite volume bound](physical_three.md) gives the claim
as in the large ear proof. Hence the maximum of **either**
parity is \(\Omega(c)\) for large c. Apply (1) to each and
restore e to obtain (2). For bounded c the existence of both
parities suffices after enlarging the absolute constant.

The remaining gap to Erdős #64 is exact arithmetic. The count
in (2) is consistent even with omitting many more than all
the dyadic lengths. There is no assertion of enough disjoint
or independently variable arcs to add these sets freely.
