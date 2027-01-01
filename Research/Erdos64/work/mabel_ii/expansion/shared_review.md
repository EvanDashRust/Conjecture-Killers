# Adversarial checks on ambient weak sides and block families

1 January 2027 UTC. The conclusions of [ambient extremality](ambient_extremal.md) and [the simultaneous block selection](extremal_banks.md) survive the following checks. The qualification on the hinge in §1 below matters to the proof. The constants remain those of the two arguments, including their unevaluated asymptotic inputs.

## 1. Labels at a hinge

Use the notation of [the almost spanning block](ambient_extremal.md#2-an-almost-spanning-genuine-block). For \(r_x>0\), a label in \(P_x\) can see the hinge x itself if \(x\in U\). Therefore the set of U-sites to test for exclusive labels at that hinge is
\[
                     R=(P_x\cap U)\cup(\{x\}\cap U).
\]
This is proper for large h since \(r_x\le t=o(u)\). Every B label in \(P_x\) sees U only in R, and at most the hinge in R sees \(U-R\). The initial safe bound is
\[
                  b_x<1+\theta(r_x+1),\qquad
                  (u/r_x)^\gamma\theta r_x
                         \le b_x+1<2+\theta(r_x+1).
\]
This gives \(\theta r_x=o(1)\) uniformly for fixed \(\gamma>0\), since \(((u/r_x)^\gamma-1)\theta r_x<2+\theta\). Also \(\theta\to0\), so \(b_x\le1\) by integrality. At this point the version without the extra \(\theta\) holds as well. If \(x\in B\), use \(R=P_x\cap U\) with no outgoing U neighbor in R and get \(b_x<\theta r_x\), excluding that case by the sole-contact test. Thus no label was presumed private when it also sees a hinge in U. The size and expansion conclusions stand unchanged.

Keeping \(\gamma\) fixed is necessary for that asymptotic argument as written. The simultaneous selection uses a varying \(\gamma\) **only** in the finite expansion inequality of the first section. It never invokes the preceding small-hinge bound uniformly in that parameter.

## 2. Degree-free expansion transfer

In the finite test of an A-set inside the closed graph W, if A consists entirely of B labels, it still has at least one neighbor in U. Thus neither U portion used in the proof equals the whole of U. When the exterior size \(y<a/8\), the estimates \(u_1\ge a/(1+\theta)-y\) and \(u_2\ge u-a-y\) each give at least \(a/2\) since \(\theta\le1/8,\ a\le9u/16\). This verifies the internal expansion even when the private part is disconnected.

For a block K of a connected graph P there is no need for K to be nearly spanning when transferring expansion. On enlarging A in K by all its hanging parts, no remaining hanging part can meet its enlarged interior. If the enlarged order exceeds half, the complement off its boundary is at most half and has size at least \(|A|-|\partial_K A|\). This gives the claimed \(\alpha/(1+\alpha)\) lower bound also when the complement is empty.

## 3. Multiple rounds and the common volume charge

For the count of uncovered sites use the **whole remainder of each original private group** after removing all selected interiors and exterior names. Taking arbitrary subsets of the remainder could introduce new neighbors. No site still in that remainder can see a removed interior, since it would itself have been removed as a label. Thus the summed exterior bill over these remainders is at most \(B_0+D_j\), with each additional occurrence of a removed label charged in just one original private group. Maximality applies even to a disconnected remainder. Therefore
\[
                  l_j\le(e^{1/4}+1/r_j)Q_j\le 2Q_j
\]
for large R. A label used privately elsewhere is charged again just at its single private occurrence. The two-graph overlap requirement for the next step holds.

[Pass 794 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/26f702c9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-794.md) states its general setup with an edge tie-break. The block count alone uses only 2-connectivity, \(n\le2N\), at most one ambient low site and the indicated privacy. The [signed distance estimate](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison) and [common forest charge](../../astra63/local_steiner.md#1-estimate) do not require high independence. In particular the same calculation applies separately on each of the two true lobes in the cutvertex case.

The serial chains retained there have full stars off their poles and share no edges. A bypass follows by avoiding a single internal articulation in the ambient 2-connected graph. Any simple path entering an open chain would traverse the entire chain, hence meet that articulation. The bypass may use other chains, as permitted by [the region theorem](../../astra63/signed_steiner.md#1-result). No simultaneous disjointness of all bypasses is required. The radical terms sum using the actual bound \(O(n)\) on summed chain orders. Finally each block-mark excess over two is charged by the degree sum in the corresponding incidence tree. The selected blocks have order at most \(2s<N\) even inside a lobe because the ordinary minimum is at most \(2N-1\) and at least \(4s\).

These checks establish the stated deductions conditional on their cited inputs. They give no independent implementation of the asymptotic comparison theorems.
