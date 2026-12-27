# A terminating upper-certificate search for the two-defect minimum

**Written conclusion under the listed inputs.** This is a finite algorithm with a termination proof. It has **not** been run to its final output. It gives an effective version of [embedded loss](embedded_loss.md) on graphs of order at most N, and consequently an algorithm to find the least two-defect graph or prove that there is none. There is no claim of practical computational size, no numerical upper bound reported, and no proof that a two-defect graph can be raised to a one-defect graph.

Use dyadic-free finite simple nonempty graphs. Write N for the least order with minimum degree at least two and at most one bivalent, M for the corresponding order with at most two bivalents, allowing infinity. Then \(M\le N\). The one-defect class is equivalent to failure of the unrestricted conjecture by [doubling at the bivalent](terminal_comparison.md#exact-reduction).

For a [shorter independent extraction](direct_star_cutoff.md#removing-the-inner-program-from-the-m-search) in the M application, one can now use a repeated-label charge for actual lost stars. This removes the linear programs from that application. The general [boundary certificates](boundary_certificate.md) still handle sparse vertex hitting sets.

## A bounded finite predicate

For \(s=128,129,\ldots\) do the following, starting afresh for that s.

1. Use the [boundary programs](boundary_certificate.md) for \(\rho=s^{-3}\), sparsity parameter 2. Compute integers \(C_s,k_s\) as there. Take \(\Delta=8C_s\) and \(K=2^{\max(2^{70},s^4,\Delta)}\).
2. Search finite graphs R of order \(1\le r\le K\) and sets \(D\subseteq V(R)\) for **all** these properties together.
   * R has maximum degree at most \(\Delta\), is simple and avoids all dyadic cycles.
   * \(|D|\le 2r/s\), and every site off D has degree at least three in R.
   * Every nonempty set avoiding D and having at least three other vertices in R has at least three distinct exterior neighbors in R.
   * There is **no one-defect witness of order at most r**, anywhere. This row can be tested by finite enumeration. If such a witness is found, one may stop immediately and verify the negative solution by the wedge construction. For computing the bound independently of this possibility, just reject this R.
3. If there is no qualifying pair \((R,D)\), return this s and the integer
\[
                         A_*=\max(k_s,6C_s,1).
\]
Otherwise advance s.

All rows are finite tests, including the last. No enumeration above the displayed sizes and no oracle for N is needed. Integer arithmetic may first clear all denominators.

**Termination.** By the earlier written embedded-loss theorem there is some finite A such that for every R of order at most N satisfying the third row, \(r\le A(1+|D|)\). Here we only use the **existence** of A. The last row gives \(r<N\) even if N is finite. It also forces D to be nonempty, since otherwise R itself would be a one-defect witness. Hence
\[
                      r\le 2A |D|\le (4A/s)r.
\]
For \(s>4A\) no such pair exists. Each round terminates by the boundary program result. No unbounded sequence of different finite minima is invoked.

## Verification of the returned bound

Let X of order \(n\le N\) be dyadic-free with a set Z such that every nonempty set off Z with at least three other vertices in X has at least three distinct outside neighbors. Then
\[
                            n\le A_*(1+|Z|).                       \tag{1}
\]

For \(n\le3\) or \(n\le k_s\) this is immediate. Otherwise pad Z to at least three sites if necessary, to get \(Z'\) of size at most \(|Z|+3\). Every low site lies in \(Z'\) by the singleton test. The comparison through \(k_s\) is legitimate since \(k_s<n\le N\).

The sparsity parameter 2 applies without minimizing the edges of X. Every proper induced subgraph is 2-degenerate, since its 3-core would be a one-defect witness smaller than N. By deleting a vertex in turn, every \(X-v\) has at most \(2(n-1)-3\) edges. Thus \((n-2)|E(X)|\le n(2n-5)\), so \(|E(X)|\le2n\). Any nonempty equal-power path family from the [certificate](boundary_certificate.md) uses fewer than n labels. Its projection is simple and dyadic-free by physical lifting, hence also 2-degenerate.

Apply [bounded region extraction](closed_region_cutoff.md#from-arbitrary-degrees-to-one-such-bounded-region) with these \(Z'\) and s. If \(n>2C_s |Z'|\), it gives a region W of size \(r\le K\) with a damaged set D of size at most \(2r/s\), maximum degree at most \(\Delta\), full original stars off D, and the three-neighbor condition off D. Indeed W lies in the closed neighborhood supplied by that result, entirely off \(Z'\). For every tested subset of \(W-D\), the original X stars and hence all neighbors are preserved. Crucially
\[
                            r\le n-3<N .
\]
So W passes even the last row of the finite search. This contradicts the returned exclusion at s. Therefore \(n\le2C_s|Z'|\), giving (1). This proves correctness of any returned bound without its termination argument. In particular one can verify a successful round without verifying all smaller rounds.

## What this computes for M

Suppose M is finite and take an edge-minimized witness in this class. It has exactly two bivalents. A single bivalent could be removed to give a smaller witness, and with no bivalent one can delete an edge to improve order or the edge tie-break. Every proper nonempty induced subset has truncated deficit at least three, since deficit at most two suffices after pruning a possible leaf. The [completion lemma](minimal_cap.md) now gives a 3-connected graph by adding the terminal edge. Put the two terminals in Z. The three-neighbor condition in X off Z follows, since adding their edge leaves all stars there unchanged. Thus (1) gives
\[
                                 M\le3 A_* .
\]

A finite search through this last number decides whether M is finite, and finds a smallest witness if it is. If none exists the unrestricted conjecture follows. If such a graph exists with two bivalents, one must still test whether a one-defect example exists. This search is much larger than any search reported here. Its termination follows from the proofs, and **there is no evaluated outcome for M**.

One may also use \(A_*\) in [the matching argument](matched_shores.md) and compute a coefficient for its first alternative by running the boundary program at \(1/(3A_*)\) with parameter 2. In that application at \(n\le N\) the local shore comparisons hold below n automatically. For \(n\) at or below the new comparison cutoff simply bound n by that cutoff. This supplies an effective threshold for a large matching at the one-defect minimum. **It does not supply a ceiling on N.** In particular this route has a remaining finite obstruction even beyond the costs of the certificate algorithm.

### Additional finite consequences

The argument also gives a computable upper threshold on the no-bivalent branch of N, since [that branch is 3-connected](serial_reassembly.md#the-branch-without-a-bivalent-vertex). The [fixed comparison version](fixed_comparison_matching.md) removes the ambient order bound in exchange for one global comparison up to a computable threshold. It includes a matching conclusion at the unrestricted minimum m. See the [independent review](effective_review.md) for the boundary and outer termination proofs.

### Dependency order

The old embedded theorem enters only to prove termination of the outer search. The expansion-away theorem used for the inner programs instead uses its own ordinary and line-root arguments. Bounded full-star extraction uses the numerical stable modulus budget on one induced expander, independently of embedded loss. The older [large-core transfer](truncated_transfer.md) and its 2811 alternative are not needed for this calculation.
