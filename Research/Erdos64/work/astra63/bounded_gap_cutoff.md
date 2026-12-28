# An explicit order calculation in the bounded-gap case

This is a **conditional finite test**, with its remaining input identified below. Let \(X\) be a least-order ordinary body below N failing the unit-surplus test (W) of [bounded-gap singletons](bounded_gap_singleton.md). Fix an integer \(R\ge1\). Suppose all raw body spectra in this derivation, including the root, have successive differences at most R times the earlier price. No bound on physical or logical degree is used. All proper ordinary constituents have the two-lead weak interval by minimality. Use the actual private-slot geometry, the written estimates cited in that note, and the [two-mark](two_mark_step.md) and [one-pair](fixed_two_spare_step.md) step inputs of [the height proof](exceptional_price_bound.md).

## Input and output

The one missing **scale input** in this calculation is an integer \(M\ge3\) bounding the logical circumference of **every opened rigid atom** in this actual derivation. The marker does not count as an edge. The following explicit order bound requires no numerical multiplicative margin, no catalogue termination theorem, and no unknown \(B(J,\delta)\).

Define
\[
 \begin{split}
  b&=2\cdot3^{M^2+1},\qquad h=\left\lfloor(M-3)/2\right\rfloor,\\
  W&=(1000RM)^{2b+1},\qquad T=M^2 W,\qquad H=128T^2,\\
  D(R,M)&=b(1+2bh)^H .
 \end{split}
\]
Then \(|X|\le D(R,M)\). If an independent upper bound b on the logical orders is available one may use it directly, taking M equal to b if desired. Large integers here may be left in symbolic form. Even very small trial values make the estimates unsuitable for a literal listing on an ordinary machine.

**Verification.** The logical orders are at most b by [the depth-first count](recursive_width_bound.md#from-circumference-to-physical-order). This uses 2-degeneracy only on logical subgraphs, proved by fully restoring a minimum-degree-three subgraph. Hence there are at most \(2b\) logical edges per opening. The numerical width bound (5) in [the route calculation](bounded_gap_singleton.md) gives W throughout, so the height is less than H by [the explicit clock](exceptional_price_bound.md#an-explicit-height-bound).

There is also a child count independent of W. Every slot with k children has an interval of excess at least \(3k-(k+1)=2k-1\) using the raw intervals of its children and all its real joins. This includes k zero for bare edges, with excess minus one. On an actual simple circuit C independent summation gives excess at least \(2\sum_C k-|C|\). The minimum is at least three, so missing all dyadics requires excess at most minus three. Therefore
\[
                   2\sum_C k\le |C|-3 .
\]
Every logical edge is on a circuit of length at most M. In particular every slot has at most h children. The arity at any body is at most \(2bh\), and the whole derivation has at most \((1+2bh)^H\) nodes by summing level bounds. Each contributes at most b sites, since ordinary joins add edges and identifications can only decrease order. This proves the bound. It is unnecessary to turn the antichain price estimate into a second depth-first estimate. For an additional price filter use [the true maximum](exceptional_price_bound.md#an-antichain-bound-and-the-maximum), optionally using \(\bar q_R\) from the route calculation for the last occurrence of \(q_R\) in the result.

## What this decides if M is given

At increasing finite orders through D one can test the admissibility license by checking the one-defect class up to that order. Discovery of an actual one-defect example gives a negative solution by the [wedge construction](terminal_comparison.md#exact-reduction). Otherwise enumerate the ordinary two-terminal bodies at those orders and test the raw through menus, their actual decompositions and (W). To recognize a **minimum-order** failure at an order tested, exclude failures at every smaller order, including failures with a wide gap. This is a finite test for the bounded-gap case of a least failure with the given scale cap. A cap valid for at least one least failure when all least failures are in the bounded-gap regime would suffice to force the alternative. An example failing (W) need not miss even one required dyadic closing, so its appearance by itself does not resolve the graph problem.

The count also separates the no-defect issue. If every admissible ordinary body passes (W), a genuine-defect least graph is impossible. Delete its bivalent vertex and take the actual chain of k bodies. They cost at most \(k+1\) fixed edges in total around the ring, so its physical cycle sum has interval excess at least \(2k-1\). The remaining tie-broken case is [simple 3-connected cubic](serial_reassembly.md#the-branch-without-a-bivalent-vertex) and still requires its own comparison or exhaustive check. One may use [the effective embedded procedure](effective_embedded_loss.md) there subject to its written inputs. Its output is unevaluated.

## Audit of the feedback

1. An independently certified M would make every subsequent constant above numerical. A bound on **just the root** does not specify M. A bound on the order of N or an earlier threshold depending on the size of the unknown physical body would beg the question.
2. A hypothetical use of [the regional rounds](regional_rounds.md) with \(J=1,\ \delta=1/D(R,M)\) is circular as a derivation of M. Indeed with the scale cap granted, each slot price is at most \(|X|-1\) and positive additive excess pays that slope. But the round at that slope returns its own bound, and there is no proved inequality forcing the cap on a first larger atom. In particular an unbounded sequence of numerical cutoff proposals does not exclude a fixed finite witness.
3. The [private-first V choice](irreducible_singleton.md) can replace the order minimum for the width and clock arguments if the gap assumption holds throughout that derivation. It only licenses (W) on proper private constituents and on bodies below its V. For the [distant-exit argument](refined_price_shortcut.md) a separate [privacy check](private_refinement.md) now supplies the comparisons made on actual two-direction blocks. This does not extend to arbitrary altered smaller graphs.
4. [One missing price](one_hole_obstruction.md) can defeat even a replacement allowed to use a different menu in the same exterior, on real graphs if additional bivalents are allowed. A route to the missing scale bound or a direct descent needs to retain the degree or comparison information.
5. With a sufficiently large genuine relative gap the other branch gives real distant exits. [Vivian 362](https://github.com/EvanDashRust/Conjecture-Killers/blob/c13d2430d534a966c13eecb2f0f22c22fabcc2af/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-362.md) tests compatible optional intervals against actual dyadic targets and bounds clean contact mass. Those tests do not force a wide gap at a first failure. The finite comparison above concerns the complementary regime.

No value of M valid for all relevant failures has been certified here. The numerical order calculation has that explicit dependence even if every earlier written input is granted.
