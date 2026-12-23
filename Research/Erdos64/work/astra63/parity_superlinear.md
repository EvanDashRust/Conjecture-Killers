# An exact power from the minimum in either parity with longer detours

Use the [prescribed distance hypotheses](prescribed_distance.md),
except for the upper bound on b. Thus G is a finite connected
dyadic-free subgraph of a 3-connected H, of maximum degree in G
at most Δ. For distinct s,t let m be the **least** s–t length
of some attainable parity, b the **greatest** in either parity
combined. The number z of vertices missing host incidences is
at most C m^(1−δ) for fixed δ>0. Assume the hereditary
[site estimate](site_deficit.md) for every connected subgraph
omitting at least one G vertex, licensed at order ≤N.

**Theorem.** Suppose b≤C m^(1+β). For fixed C,Δ,δ and β≥0
and all sufficiently large m the following hold.

* For β<3/20 and 20β/3<θ<1, all s–t lengths of the chosen
  parity in [m+O(m^θ),(2+γ)m] occur, for some γ>0. The
  near-end loss can be a constant at β=0.
* For β<3/17 and **any positive r=o(m)** with m+r even,
  some s–t length is D−r for a power D≥4. A simple return
  of length r internally outside G then closes a dyadic.
  In particular for the least even length take r=2.

The ordinary distance can be small or have the wrong parity.
The site input has computer-assisted dependencies. This is an
ineffective written result.

## Growth in one or two intervals

Start with a shortest path P in the chosen parity, remove its
[common cut](shortest_parity_cut.md) and use the one- or
two-interval sections and through pairings of
[prescribed distance](prescribed_distance.md#two-oriented-rails).
Recall that a is total rail length in a section, l is maximum
through price in either matching, and u counts its sites losing
H incidences. Two disjoint through paths always connect the
left ends to the right ends. Undamaged portions between groups
are kept fixed.

For every fixed σ>0, uniformly on these sections with
u≤a^(1−σ) and sufficiently large a, there is γ₀>0 such that

    l ≥ (2+γ₀)a.                                             (1)

Indeed for l>3a this is immediate, taking γ₀≤1. Otherwise run
the [bounded partition](prescribed_distance.md#a-bounded-partition)
and the following limit argument there **starting at the section**.
The inputs after deleting the common cut were only these.

* Each rail is a geodesic after deleting the other. For every
  r the short cross ears obey the inversion restriction of
  [the order lemma](shortest_parity_cut.md#order-of-short-connections-between-the-rails).
  Both properties persist after taking subintervals in the
  specified subgraphs, which omit all other P sites.
* The two intervals have total length a, the upper price is
  at most 3a, and there are O(a^(1−σ)) lost sites. Root on
  their union, using the two rail orientations. A bounded
  number of ends and the same section flags give the very
  same line argument, including when they start disconnected.

Thus one obtains disjoint single geodesic sections covering
an arbitrarily high fraction of a with arbitrarily large fixed
lower bound on their lengths and with marks ≤length^(9/10).
Apply the [strict margin](geodesic_margin.md) and compose the
maxima as there, proving (1). No claim about the minimum length
of another through matching is needed. All these comparisons are
in proper subgraphs of the original G.

## Quantitative partition

For the main partition set

    7β/3 < h < (1−β)/2,         h+β < w < 1−h.

For the first assertion also take h<θ/2−β and w<θ/2.
Use the [synchronized cuts](prescribed_distance.md#splitting-one-section)
with fixed k>32 so large that log_k 2<min(δ/2,1/2).
By the [improved paired separator](paired_ordered.md) replace
the gap parameter there by max(3,⌈l^(7/10)⌉). The mark cost
is 2u+O_(k,Δ)(l^(7/10)), and the loss in rail length is
O_k(l^(7/10)). The through choices compose independently as
in that proof, even with changes of matching.

Take p=k^J comparable to m^(1−h). By the same geometric sum
there are at most p sections with M=m/p and

    a_i ≤ M,          Σ l_i ≤ b,
    m−Σ a_i + Σ u_i = O(b^(7/10)p^(3/10)+2^J(z+1))
                     = O(m^(1−ρ))

for some ρ>0, since 7β<3h. Drop sections with a_i<M/2,
then those with u_i>a_i^(1−σ) for 0<σ<min(1,ρ/h), and those
with l_i>W=⌈m^w⌉. The respective losses in rail length are
O(m^(1−ρ)), O(M^σ m^(1−ρ)) and at most Mb/W, all sublinear.
We retain t=Θ(p) sections of total length m−o(m), satisfying
(1) and

    W=o(t),            U=Σ l_i ≥ (2+γ₀)m−o(m).

## Hitting the integer

Let Q be a median of the retained prices. Reserve 2W sections
of price ≤Q. They have total price at most 2WQ=o(U), since
U≥tQ/2. On each, [the two-rail run](two_rail_runs.md) supplies
two actual through totals differing by two, keeping the other
rail fixed when present. Relative to the original a_i their
increments may be negative. If the sum of their lower increments
is odd, return one contributing odd section to its original rails
for all choices. Thus the reserve gives all even increments
in an interval of width ≥4W−2, whose initial value has absolute
value at most 2WQ. The original minimality in the chosen parity
also makes that aggregate initial value nonnegative.

On the remaining sections take l_i−a_i singly for even values
and in pairs for odd ones, dropping at most one value ≤W.
These optional even increments are at most 2W each, so adding
them successively to the reserve interval leaves no gap on the
even grid. Reassembling with P yields all lengths of its parity
from at most m+2WQ to at least U−O(WQ+W). In fact adding the
maxima on all nonreserved sections already uses all but at
most 2WQ+W of U and all other actual costs are nonnegative.

When 2w<θ, the endpoint losses are O(W²)=O(m^θ), proving
the first assertion. The constant-loss statement at β=0
is the earlier bounded result. In general after adding r the
lower endpoint is ≤U/(2+γ₀)+o(U), the upper ≥U−o(U). The
shifted interval is on the even grid and contains a power of
two. This proves the second assertion.

For larger β the argument has no way to guarantee W=o(t)
while keeping the partition losses sublinear. A very long
ordinary maximum relative to **both** parity minima remains a
genuine gap. There is also no conclusion at bounded m.
