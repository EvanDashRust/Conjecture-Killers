# Operation Vise · live proof dependencies

27 December 2026 UTC. **Open.** Each entry distinguishes what is available at one finite witness from what would be sufficient to rule out that witness. For older audits, sources and executable records see [the restart index](ViseHandoff.md). The new coverage theorem is written mathematics conditional on its routing inputs.

## The two finite targets

If there is a counterexample, minimize order among nonempty simple dyadic-free graphs of minimum degree at least two with at most one bivalent. Break ties by edge count and then prefer having a bivalent. Call the result H and its order N. The two-copy wedge proves the converse. Hence excluding H resolves the unrestricted problem.

1. **Defect present.** Delete its unique bivalent q. In the connected remainder B the bivalents are its two neighbors s,t, with no common neighbor. All other degrees are at least three. Any simple s,t path of length \(2^j-2\) in B closes through the deleted vertex.
2. **Defect absent.** H is 3-connected cubic. Delete any q. The three neighbors are bivalent, all other sites cubic. The same target at **any** one pair suffices.

These two alternatives cover all orders. See [terminal comparison](terminal_comparison.md#exact-reduction) and [serial reassembly](serial_reassembly.md). The latter uses a genuine same-order tie break on a two-edge cut. A pair of lengths differing by two, plus some power somewhere in the same menu, does not force the upper length of the pair to be that power. The [bounded-switch control](terminal_comparison.md#a-uniform-obstruction-to-bounded-switches) makes this distinction concrete. In a chain of several blocks the actual test is the sum of their passage menus **plus** the actual joining costs. Existence of a power after reducing those costs is insufficient.

An alternative complete proof would produce from every H a strictly earlier graph in this same order, or an unconditional contradiction in an equivalent well-founded minimization. A new graph with fewer vertices and two bivalents does not by itself accomplish this.

### What a successful finite replacement must use

[Tree rigidity](tree_rigidity.md) shows that every smaller patch with the one-defect budget for a forest of trivalent trees, allowing a single bivalent, shortens some distance between distinct exterior contacts. This allows arbitrary degree and multiple incidences at a retained contact. [One simultaneous exterior](simultaneous_exterior.md) makes **every** such shortening fatal. In particular every pair of first and last edges at the deleted defect can have an arbitrarily large interval around a single power with just the required offset \(-2\) missing. The power may depend on the prescribed pair. The globally avoiding control has extra bivalents. The degree-restored control necessarily has a larger dyadic. Neither is a minimum.

For a general cyclic patch use [the linked pairing test](universal_exterior.md). One exterior suffices to test every replacement of bounded order for universal validity over arbitrary exteriors. Any proposed comparison failing that test must use specific exterior information, such as the degree conditions together with **all** dyadic exclusions. The finite replay at the three-site patch covers [18,569 labeled candidates](check_simultaneous_exterior.txt), with [source](check_simultaneous_exterior.py). It tests the construction, with no restriction on the order of a hypothetical minimum.

## Comparison licenses

| Symbol | Class and available comparison | Restriction |
|---|---|---|
| m | Unrestricted minimum degree three. A comparison of order smaller than m in that class must have a dyadic. | A one-defect comparison of order a costs at most \(2a-1\) sites. Check strictness before use. |
| N | One-defect minimum. \(N\le m\le2N-1\). No order \(<N\) one-defect comparison can avoid dyadics. | A conclusion for N bounds m when it actually bounds N. Having a comparison for N doesn't make N equal m. |
| M | At most two bivalents, arbitrary other degrees at least three. \(M\le N\). [General finite search through 31](clarence_m32.md). | If finite, its edge-minimized witness has a [3-connected completion](minimal_cap.md) by a virtual edge. Eliminating this class suffices. A finite lower bound for M is no upper bound on N. |
| \(M_3\) | Subcubic two-defect minimum. \(M\le M_3\) with infinity allowed. [Subcubic computation](cap_order.md). | Binary projections into this class have to be subcubic. At a cubic H one can delete a cycle edge to get a two-defect subcubic graph of order N. No such cubic reduction is automatic in the other branch. |
| \(R_1,R_2\) | [Connected rank minima](rank_split.md), order second. An increase in order is allowed only with strict rank decrease. | A hub split can create a dyadic from two cycles with dyadic **sum**. A rank comparison alone gives no order-minimum license. |

## Universal coverage, including the case of concentrated hubs

For a graph X write \(b(S)=\sum_{v\in S}(3-d_{X[S]}(v))_+\). A core is an inclusion-minimal nonempty subset with \(b(S)\le f(|S|)\), \(f(s)=s/(100\log_2(2s))\). It need not be a smallest set of that kind in the entire graph.

**Finite small alternative.** If there is a one-defect example through 2811, the original unrestricted problem has a negative answer with a witness through 5621. This is an alternative, not a found example. The bound 32 does not exclude it. The [large-core transfer](truncated_transfer.md) gives this alternative or a dyadic when the **core** is sufficiently large. It cannot be invoked just because the host is large.

**Stronger covering implication.** In the absence of the small alternative, [the uniform deficit gap](uniform_core_gap.md) gives absolute \(K,\epsilon>0\). Enlarge K to the old cutoff if necessary. Each of the following holds in a dyadic-free X of order n.

* Every nonempty induced region of relative deficit at most \(\epsilon\) contains a genuine core of size at most K. This uses the old logarithmic test for the output.
* At an edge-minimized order minimum, for every maximal packing of these cores disjoint on vertices of ambient degree at most three,
\[
           (3+\epsilon)tK>\epsilon n-b(V(X)).
\]
  Here t counts the cores. They share no edges, since the high vertices are independent. This is an actual linear packing in m above 5621, and in N above 2811 with the possible one-unit subtraction. The constants are not evaluated.
* For a maximal **vertex-disjoint** packing with union S, every nonempty U disjoint from the closed neighborhood of S satisfies
\[
          |\partial_X U|+\sum_{v\in U}(3-d_X(v))_+>\epsilon |U|.
\]
  The [proof](uniform_core_review.md#fractional-coverage-by-vertex-neighborhoods-independent-of-maximum-degree) pays for distinct vertices, not their degrees. Adding the defect sites to S gives \(|\{v:d_X(v,S)>r\}|\le n(1+\epsilon)^{-r}\). With bounded maximum degree the number of vertex-disjoint cores itself is linear. With no degree bound, (3) of the uniform gap gives a crossing-edge alternative.
* A nonempty region outside the closed neighborhood of S with full stars, behind at most two exterior vertices, has at most 2451 sites. For three use 3876. This bounds the indicated shore separately from either the core size or n.

This rules out a sparse family of small cores on **both** ordinary and high sites. It allows a sparse hitting set at very high vertices and also allows a linear collection of physically separated small cores. Neither is a descent. The [second proof](tilted_transfer.md) and the [review](uniform_core_review.md) retain the written stable modulus, actual two-link reachability and bounded spoke inputs. The original [2811 accounting](truncated_transfer.md#checking-exactly-which-small-comparisons-enter) still applies.

## The smallest remaining implications in this approach

| Input now available | Needed to turn it into a contradiction | Status or adverse example |
|---|---|---|
| A bounded qualifying core, with only two or three true deficits in the favorable case | A smaller completion whose every new dyadic has an exact physical lift, or a complementary pair of old terminal prices | [Directional seam tests](directional_seams.md) distinguish shift and physical contacts. One set of charged values alone admits separated scales. |
| A linear packing, possibly meeting on high labels | A theorem extracting interchangeable returns with an actual common length, or a valid reduction in the concentrated case | The packing argument preserves shared labels. Treating those occurrences as different vertices would allow a nonsimple lift. |
| A small hitting set S and exponential distance decay | A way to eliminate repeated terminal contacts or extract an induced qualifying set missing S | [Bounded radius](radius_N.md) assumes **all** ordinary vertices are near the boundary, or charges the far exceptions with a radius-dependent constant. No rate comparing that constant to the new exponential tail has been proved. |
| High incidence bounds at a single finite minimum | A bridge from allocated neighbors to a simple cycle, simultaneously respecting repeated labels | The [29,523-declaration replay](IncidenceReplay.md#fractional-factor-replay) gives the fractional result only. [Sharp integral countermodels](factor_barrier.md) can pass the listed local tests while having larger dyadics. |
| Integral covers on the strict subcubic class | Forced compatible changes in the cycle lengths, even when no one factor covers the relevant pieces | [Seven local obstructions](fano_obstructions.md) constrain a matching, not cycle lengths. [Pentagons](covered_core.md) and [overlapping chorded hexagons](chorded_qualification.md) now each miss some of every qualifying subcubic region. No proof forces either coverage. |

The finite targets at the top remain necessary research priorities even if the asymptotic packing alternatives are completely settled. A numerical search becomes a closing step only with an effective comparison range covering all unresolved orders.

## Collaborator interfaces

* [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence) supplies the corrected incidence and greedy-packing results and the arbitrary-degree finite solver, locally [replayed in full](clarence_m32.md). His earlier Lean package was separately replayed. The uniform bound removes the need to assume a low maximum degree to obtain linear **edge** packing.
* [Vivian 276](https://github.com/EvanDashRust/Conjecture-Killers/blob/da19435ddfe384fce020e474591af12c3ca563db/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-276.md) gives the distinct-high-site bound under the written many-hub input at M. For a 3-connected unrestricted minimum the outcome can instead be many bounded three-port pieces. [277](https://github.com/EvanDashRust/Conjecture-Killers/blob/2134007aa489ab28c9f3f2408e14378617d421cc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-277.md) constrains repeated physical hub pairs and gives a return palette hitting shifts zero through two. A genuine exterior distance in a hit class, or a different finite reduction, is still needed. The hypotheses are not imported between classes.
* [Vivian 274](https://github.com/EvanDashRust/Conjecture-Killers/blob/a9115f47b80bd5d6fcbee96b02b5816e2ba866bc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-274.md) extends integral matching to several prescribed and forbidden incidences. [275](https://github.com/EvanDashRust/Conjecture-Killers/blob/ed905648b1fb38ff88932493c268737bba3e115d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-275.md) identifies the cubic wiring at a sharp one-hub separator. Both leave the physical length problem open. No further numerical row is an assumption here.
