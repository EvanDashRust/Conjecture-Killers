# Review of [gap marked loss](gap_marked_loss.md)

I found no blocking gap in the proposed multi-rim transfer, conditional on the named earlier inputs. The argument is for fixed logical degree, relative-gap and margin parameters. It does not give a numerical cutoff, an unrestricted-degree assertion or a comparison on a synthetic graph.

## Price and packing tests

* At fixed L the uniform-site limit gives a positive packing fraction, possibly very small depending on L. A diagonal choice with this fraction times n tending to infinity and dominating z suffices. A different slow L is allowed for different contrary sequences.
* With \(T=\lfloor L^{1/4}\rfloor\) and j the size of any selected rim, \(j\ge L/T\). Thus the per-site exceptional score is \(O_R(T^2\log L/L)=o(1)\) uniformly, by monotonicity of \(\log(2j)/j\). Outside these exceptions the bounded-gap sum argument is entirely on independent prices. In particular it does not require those edges to be real. This gives \(S=O(m)\), \(z=o(m)\), \(q\le S/L=o(m)\), and a finite limiting p moment by first truncating at fixed H.
* The first part of [logical fans](logical_fans.md) permits arbitrary positive integral scores. Its second part states a fixed cap, but the fixed-cap use in the patch comparison is replaced correctly. The alternative high-score arc on a k-cycle of score above \(2k\) is necessarily active and costs at least half the total for each prescribed pair. The other paths through a designated active edge cost at most \(2k\) on that patch. The three private arms dominate the bounded local discrepancy in the latter case. The rank calculation uses the union of all components meeting surviving starts. A positive density of disjoint returning ears forces the required large union even if the rims are in different components.

## Flags and limiting law

After restoring all cut rim sites with rim edges only, each component meeting A contains a full rim. In that component a fresh center joined to A has its star in one block because any pair of its incident edges lies on a common cycle via the original connected component. A vertex in the block lies on a cycle through the center, giving a path between two distinct A sites after dropping the center. Conversely each such path gives such a cycle. Every retained off-A vertex therefore belongs to an ear between consecutive A visits. A restored site cannot be a tip of this ear, so the distance test transfers. Each removed branch attached at one retained site contains its own mark, since otherwise its entire original star is present and its outside boundary would have only one site. The complement exception is harmless because A is large.

The damage coefficient is independent of the eventual fragmentation tolerance, so the order \(\eta,b,\) accuracy is sound. The flag seen by a surviving component is counted once by dividing by **all** designated sites of that component. The two-level argument of [fragment m](fragment_m.md) and the subsequent limiting line-site transports only need this common denominator. A single finite rim is not required. Positive probability of a visible active edge follows by choosing \(\eta\) before b in the bare-loss contradiction.

## Ears and optimization

A bin cut triggered by a rejected edge may charge that edge once even if its price exceeds B. Splitting at all exceptions and at most one extra edge per rim gives \(o(m)+O(m/B)\) bins. A same-bin large ear improves the score since \(\sum\min(p,T)\ge\min(\sum p,T)\). The two-bin proof uses only disjoint bin paths and the two actual ears, including for bins on different rims. At fixed B take the sequence limit before letting B grow. This establishes finite chosen lower prices on visible ears, not yet on every interior edge.

The uniqueness proof of [visible line transfer](visible_line_transfer.md) uses only the limiting system of rays. After uniqueness and 2-connectivity, a finite arc whose old total p is bounded by H cannot have a substitute with p above H once \(T>H\). The local event here can be the compactified inequality \(p>H\) on one offending ear edge, not membership of one prespecified finite price in a possibly escaping menu. The substitute must miss all other A sites, except visits inside the arc being replaced. These are precisely local checks once the arc span is fixed. The single-rim replacement raises score strictly and hence preserves the threshold even for a rim at equality.

## Mixtures and numerical slots

The common real restoration on all logical sites supplies the needed order bound for bare subgraphs. In a fixed complete finite tile, bounded p on every tested edge eventually implies real realization because the numerical p threshold tends uniformly to infinity. The finite component and all its feet must be verified against the entire designated set at finite stages, as the draft requires. Then all nonanchor and retained unmarked anchor degrees used in the damaged margin are actual.

The order of tests handles mixtures. Obtain a fixed unit-switch density \(2\alpha\) first. The rims with switch fraction at least \(\alpha\) carry at least \(\alpha m\) sites. The \(2\epsilon m\) bad starts therefore cost at most \(2\epsilon/\alpha\) on at least one of those rims. The stated bound on \(\epsilon\) leaves at least \(ckj/2\) total gain there. Their minimum length tends to infinity, so the open cut, tiling and fixed reserve cost bounded gain only. The odd bare fallback is safe because this selected rim admits unit switches, whether or not its old rim edges include a nonbare edge. Remaining numerical intervals are used only in the independent numerical cycle test. No physical degree comparison involves those fallback pieces.

The rerouting paragraph now specifies \(p>H\) as the local test.
