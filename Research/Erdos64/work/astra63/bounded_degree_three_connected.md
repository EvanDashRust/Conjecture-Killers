# Sufficiently large 3-connected graphs at bounded maximum degree

**Written theorem, 23 December 2026.** For each integer Δ there is an
\(n_\Delta\) such that every finite simple 3-connected graph of
maximum degree at most Δ and order at least \(n_\Delta\) contains
a simple cycle of length \(2^j\) for some integer \(j\ge2\).

The proof gives no explicit value of \(n_\Delta\). It is independent
of smaller instances of Erdős #64, the one-defect minimum, and
any hypothesis on minor exclusion. It is a mathematical argument
with substantial written dependencies. No Lean certification is
claimed.

## Main path statement

Take a sequence of finite simple graphs G of maximum degree at most
Δ with **no** such cycle, inside finite simple 3-connected hosts H.
Let P be any simple path longest between its ends in its prescribed
attainable parity. Assume its length m tends to infinity and the
number z of sites of G missing any incidence of H satisfies
\(z=o(m)\). Then, for some \(\gamma>0\) along the sequence and
each sufficiently small fixed \(\eta>0\), all sufficiently late
examples realize **every** length of the parity of m in
\[
                   [(1/2-\gamma)m,(1-\eta)m]
\]
between those ends, retaining any prescribed \(o(m)\) sites or
edges of P. In particular a length \(D-r\) occurs for a power D
of two whenever \(r=o(m)\) is positive and \(m+r\) is even. Use
\(\eta<2\gamma\) and the greatest dyadic \(D\le(1-\eta)m+r\).
The conclusion does not by itself provide a compatible return of
length r.

By [the escape theorem without either local test](minor_escape.md#stronger-statement-for-paths-without-minor-exclusion)
we need only prove
\[
               \lim_{R\to\infty}\limsup p_R/m=0.              \tag{E}
\]
Here \(p_R\) is the maximum number of vertex-disjoint P-ears
which reach **graph distance** at least R from P in G. Ear tips
are included in the disjointness. There is no bound on \(|G|/m\).

## Excluding escape by simultaneous fans

If (E) fails take a subsequence with at least \(\rho m\) disjoint
ears reaching distance \(R\to\infty\), for fixed \(\rho>0\).
Choose \(b\to\infty\) slowly with \(\Delta^b=o(R)\).
Apply [the three-fan packing theorem](patch_fans.md) with one
step of size two. It gives at least cm bounded patches of order at
most K, with three disjoint links apiece to distinct P sites.
Every link has length at least b. Different patches and all
their link supports, including tips, are mutually disjoint.
Links meet no patch internally. The constants c,K do not depend on
b or on the total graph order.

For each patch and each pair of its tips take the two links and
one of two passages between their contacts in the patch, with
length difference two. This gives physical P-ears with prices
\(p,p+2\). The shorter price is the sum of the actual stem lengths
plus a number in \([1,K]\). Thus all three prices are at least
\(2b\), and the largest is at most the sum of the other two plus
K. In particular it is at most twice that sum eventually. These
passages may share vertices within a patch. They are used only
one at a time per patch.

The [unequal-price count](fan_scales.md) with \(2b\) in place
of its lower bound and 2 as comparison constant gives
\[
          cm \le O\!\left(1+m b^{-2/9}\log^{14/3}(2b)\right)
                                                        =o(m).
\]
This contradiction proves (E). Notice that the third stem could be
arbitrarily longer than both others. The multiscale part of the
count takes account of this asymmetry.

## Graph conclusion

Suppose there are dyadic-free 3-connected H of maximum degree
at most Δ and order tending to infinity. Their diameters tend
to infinity by the degree bound. Between two sites at maximum
distance there are three internally vertex-disjoint paths by
Menger. Two have the same parity, giving one even simple cycle
at least twice that distance. Thus the length m+1 of a longest
even cycle tends to infinity.

Delete just one edge e of this cycle from H. In \(G=H-e\) the
remaining path P is longest in the odd parity between its specified
ends, since any longer odd path closes through e to a longer even
cycle. We have \(z=2\). The path statement with \(r=1\) now
gives a simple path of length \(D-1\) in G between the endpoints
of e. Restoring e gives exactly one simple D-cycle in H, a
contradiction. This proves the theorem.

## Proof map and scope

* [Three-fan packing](patch_fans.md) uses the union of
  near-minimum cuts, an integral vertex flow and a bounded patch
  in a uniform-root limit. The latter uses the written
  [physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md),
  the block accounting in [integrable ends](integrable_ends.md),
  [two-ended exclusion](../shore_push/VertexSeparatorLimit.md)
  in the absence of finite regions behind two sites and the
  [universal interval argument](universal_turns.md).
* [Unequal-price count](fan_scales.md) uses the
  [adjustable projection bound](adjustable_projection.md)
  for sparse multiplicities. Its physical cycle lemma is
  [projection through bins](projection_cycles.md), which uses
  [permutation rungs](permutation_rungs.md). High multiplicities
  are handled by reversals in P and an interval count.
* [Exact interpolation under (E)](minor_escape.md) incorporates
  [the marked detour estimate](marked_detour.md) in the
  [escape argument](escape_paths.md). These links spell out
  why neither local comparison test from the old statement is
  assumed. The [review](minor_escape_review.md) separates the
  no-trap two-ended argument from the numerical comparisons.
* For the [minimum-graph reduction](terminal_comparison.md),
  [the cubic minimum](serial_reassembly.md) is 3-connected.
  This only bounds its order in the branch without a bivalent.
  A minimum **with** a bivalent need not be cubic or 3-connected.
  The theorem does not exclude a finite small example in either
  branch. It therefore does not resolve #64.

## Separate readings

[Projection audit](adjustable_review.md) covers both regimes of the
adjustable projection argument, including the earlier physical projection
and permutation lemmas. Its thinning factor and doubled-unit fixes are
incorporated. [Trimming audit](iter_review.md) gives a quantitative
version of (E) and a second iteration under a stronger loss hypothesis.
Its last paragraph predates the independent removal of both local
comparisons. File references in both readings have been updated.
These checks do not amount to an independent end-to-end proof of
the entire chain.
