# Actual vertex-disjoint cores at arbitrary degree

**Written deduction, 27 December UTC.** This uses [the hereditary gap boundary theorem](physical_gap_boundary.md) and [the localized uniform core gap](uniform_core_review.md#a-localized-form-of-the-comparison). All constants in the boundary theorem remain unevaluated. The later [boundary programs](boundary_certificate.md) give a termination proof for computing coefficients and comparison cutoffs under the stated sparsity conditions. Its inputs are written mathematical results. No statement here is a Lean verification of the limit proofs.

For a dyadic-free graph X let \(b(J)=\sum_v(3-d_J(v))_+\) on any subgraph J. Put \(f(s)=s/(100\log_2(2s))\). A qualifying set is nonempty with \(b(X[U])\le f(|U|)\), and a core is such a set minimal under inclusion. We use the following local implication with absolute \(K\ge2811,\epsilon>0\).

* In any nonempty finite dyadic-free J with \(b(J)\le\epsilon |J|\) there is a core of order at most K, or a one-defect witness of order at most **2811** embedding in J after at most one deletion. The latter support may be required to avoid one given site of J.

One-defect witnesses and supports have the definitions in the boundary theorem. In particular a support may use selected physical edges. The qualifying cores below are **induced**, with no identification or nonphysical site whatsoever. One choice of K and \(\epsilon\) is in [the explicit budget](explicit_core_cutoff.md). The unevaluated form of the local theorem works just as well.

## Universal packing with a separate small alternative

Put \(C=\max(1,C_\epsilon)\) for the constant of the boundary theorem. There is an absolute \(B=\max(2811,\lceil2C\rceil)\) such that for any finite simple dyadic-free X
\[
           |X|\le C\big(b(X)+Kr+Bt\big),                              \tag{1}
\]
where r is the maximum number of vertex-disjoint cores of order at most K, and t is the maximum number of disjoint supports of one-defect witnesses of order at most B. Both can be replaced by counts in arbitrary maximal families of their respective kinds. If \(t>0\), the unrestricted conjecture fails with an example through \(2B-1\) by the two-copy wedge if necessary. This is a logical alternative. No such example is certified.

**Bound the cost of a missing site first.** Suppose a graph F with no physical core of order at most K supports any one-defect witness after at most one deletion. Choose such a J of minimum order s for **this F**. If \(s>2811\), take X' equal to J and mark its possible bivalent and its possible omitted site as Z', with \(|Z'|\le2\). Then \(X'-Z'\) embeds physically in F and has no smaller one-defect witness with its own deletion. That would be a smaller witness for F using only **its own** deletion. In particular (T) holds in X' off Z'.

Every nonempty induced subgraph R off Z' has \(b(R)>\epsilon |R|\). Otherwise apply the localized uniform gap to R. Its one-defect alternative has order at most \(2811<s\) and embeds after one deletion in F, impossible. Its physical core gives a qualifying vertex set of order at most K in F on restoring any additional induced edges. Minimizing there gives a forbidden core. Thus (G) holds too. The boundary theorem now gives \(s\le2C\), proving the bound B. In this step R may have many bivalents. The cardinality bound of two is on Z', not on the boundary of R.

**Pack.** Let Z contain all low sites of X, meaning degree below three, and the two unions of supports from the maximal families. If \(X-Z\) supported any one-defect witness, the preceding bound there would give one of order at most B, contradicting maximality. The localized gap on any induced region off Z would, if its relative deficit were at most \(\epsilon\), produce either a core contrary to maximality or such a witness. This verifies (G) and (T), proving (1).

More generally if S meets every core through K and every support of a witness through B, then
\[
                       |X|\le C\big(b(X)+|S|\big).                     \tag{2}
\]
No maximum-degree or distance cost multiplies \(|S|\). In particular the sparse, high-degree hitting set alternative of the earlier edge packing does not persist at this comparison threshold.

## The order minima, including orders below the unknown constant

The following corollaries retain the **original** 2811 and 5621 cutoffs. They do not assume that a single fixed minimum can be repeated with growing order.

* At an actual one-defect minimum H of order \(N>2811\), **any** set S meeting all physical cores through K satisfies \(N\le C(|S|+b(H))\). Indeed include the possible bivalent in Z with S. Condition (T) holds directly below N, and (G) follows off Z using only the 2811 alternative. In particular S is nonempty, by applying the local result if \(b(H)\le\epsilon N\). For bounded N outside this rate test use ordinary qualification \(b(H)\le1\le f(N)\) and the [original truncated transfer](truncated_transfer.md), taking K at least its cutoff. The [explicit budget](explicit_core_cutoff.md) includes both tests. Thus \(N\le2C|S|\).
* At a minimum M allowing two bivalents, if \(M>2811\) then the identical argument gives \(M\le C(|S|+2)\le3C|S|\). Under that order hypothesis \(f(M)\ge2\), and \(M\le N\) licenses the smaller one-defect tests. This is a separate assertion about the two-defect minimum.
* At an unrestricted minimum of order \(m>5621\), S is nonempty by the physical core theorem and \(m\le2N-1\). If \(m>2B-1\), (2) applies with no other supports, giving \(m\le C|S|\). For \(m\le2B-1\) the nonempty S itself gives \(m\le(2B-1)|S|\). This is the point where a comparison of order between N and m would be unjustified without the order split.

Taking S to be the union of a maximal **vertex-disjoint** family gives the asserted true linear packing, e.g. at least \(N/(2CK)\) such physical cores at the first minimum. The family can be taken off any specified exceptional set T, with \(|T|\) charged alongside its union. For example at the first minimum it has size at least \((N/(2C)-|T|)/K\). The identical bound with the relevant constant holds in the other cases. One can take T to include every site above a sufficiently high fixed degree, by hereditary linear sparsity. In fact at the first minimum the degree sum is at most \(4N+2\) since deleting one edge gives a 2-degenerate graph by the one-defect order and edge tie-break. This last convenience assumes edges minimized second.

When \(N>K\), every core counted there has at least two bivalents and order at least 2452. For the unrestricted minimum this conclusion on each core uses \(m>2K-1\). It does not follow just from \(m>5621\) if K is larger. The corresponding statement at M uses \(M>K\), in which case at least three bivalents are needed.

## Arbitrary fixed tightening

The proof is modular. Let \(f_\lambda(s)=s/(\lambda\log_2(2s))\) for an integer \(\lambda\ge100\). [Vivian 279, section 1](https://github.com/EvanDashRust/Conjecture-Killers/blob/1d094fa3a0d3be1394c7c8c68072f376a206425c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-279.md) gives the corresponding relative gap with the small global comparison through \(b_\lambda=\lambda^2+3\). In using it at the minima there are two details.

1. For each fixed \(\lambda\), the small piece bound is \(\lambda^2\). The charge uses \(2^{\lambda/5}>6\lambda^2\), true at 100 and increasing in ratio thereafter, and the large-piece estimate uses \(2/1000<1/404\). The skeleton, two-link, spoke and projection estimates still have constants depending on that fixed parameter. The comparison order is \(\lambda^2+2+1\). We do not pass to a growing parameter within this argument.
2. When the global comparison is available, the uniform theorem for hosts of relative deficit at most \(\epsilon_\lambda\) suffices. Increase \(K_\lambda\) until \(f_\lambda(s)\le\epsilon_\lambda s\) beyond it. This handles direct ordinary qualification at smaller orders. For an unrestricted minimum, if a support off S of any one-defect witness exists, minimize its order as above. The global gap now gives (G) off Z' without a localized one-defect fallback. Thus its order is at most \(2C_{\epsilon_\lambda}\), so the same order split works with \(B_\lambda=\max(b_\lambda,\lceil2C_{\epsilon_\lambda}\rceil)\).

Consequently the finite conclusions above for vertex-disjoint physical cores hold for the tighter function, with constants depending on \(\lambda\) and cutoff \(b_\lambda\) for N and M or \(2b_\lambda-1\) for m. Indeed \(f_\lambda(b_\lambda)>2\). This gives no estimate uniform in \(\lambda\).

## The remaining step

A large minimum now requires disjoint induced physical low-deficit regions even when labels have arbitrarily high degree. Combining this with a proof that the supports of reducible configurations meet all those regions, or with an exact descent using their actual exterior, could close the remaining case. Merely extracting the regions does not bound the number of them. In particular (1) contains the term Kr even if there is no one-defect alternative. We have neither a host-order ceiling nor a solution for smaller minima.
