# A simultaneous exterior test by disjoint binary bases

This strengthens the exterior-context and thin-support tests of [Vivian 388](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-388.md), [389](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-389.md) and [390](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-390.md) for an actual family of proper occurrences. It works without a shadow-failure hypothesis, an upper bound on the number of contacts crossed by any one witness, or a guaranteed change near every selected price. It gives a finite sufficient descent and an opposing **rank bound on every subfamily**. The new near-length tests are on the old graph. A successful descent need not preserve the raw root spectrum.

## Physical setting

Use either of the following two settings.

* X is an order-then-size least failed [weak singleton](first_departure.md), of order below the one-defect minimum N, with terminals s,t. Its raw terminal menu contains no integer interval \([l,2l+3]\), \(l\ge1\).
* X is an order-then-size minimum dyadic-free graph of minimum degree two or more with at most one bivalent, of order N. This branch does not need weak coverage in smaller bodies.

Take a finite indexed family of real two-contact pieces simultaneously exposed in X. Contacts are distinct on each piece and fixed. Interiors are pairwise disjoint, avoid all contacts and contain no root terminal or actual defect. Edges of pieces are disjoint. Different pieces may share contacts. Require that any of the proposed simultaneous installations, with fresh interiors, keeps the graph connected and simple, retains all nonterminal degrees at least three, and retains at least two incidences at each root terminal or defect. Each new piece must be internally dyadic-free. In the first setting the root terminals may gain degree. In the second setting the degree condition is that of the original minimum. All costs and orders include the actual external joins. This applies directly to any family of distinct whole slots in one rigid opening with the real block-chain replacements of [the two-contact test](first_departure.md#the-two-joins-at-a-proper-occurrence). Each anchor retains one incidence per direction. For adjacent **subpieces** verify the true residual counts, particularly at an old identification of two child poles. Alternatively expose entire slots, or thin to separate interfaces.

For piece i let \(A_i\) be its old set of transit lengths, \(d_i=\min A_i,\ p_i=\max A_i\). Assume \(p_i-d_i\le H\) and every menu contains an adjacent pair. Take G to bound their maximum consecutive gap, with \(1\le G\le H\), and put
\[
                         E=(G-1)(H-1).
\]
For bounded proper passing first departures the adjacent-pair hypothesis follows from the old raw interval, and H may be taken from the [first-departure order bound](first_departure.md) or computed on the supplied list. The theorem applies with any smaller H established on just the family being considered. The costs of other edges or slots have **no** bound.

## A fixed sparse list of holes

In the first setting write \(P=\max L(X)\). Among all intervals \([l,2l+3]\) ending at most P and still unstabbed, take the smallest l and record the **largest** integer absent from \(L(X)\) in this interval. Repeat. This gives a set F disjoint from \(L(X)\) hitting every such interval. If the last recorded value is a, the next eligible l is \(a+1\) whenever a further interval exists. Indeed earlier uncovered intervals had starting point at least the current l and their upper ends are increasing, while the recorded points increase strictly. Thus every second recorded point beyond a is greater than \(2a+5\), by maximality at the next step. In particular \(|F|\le 2+2\lfloor\log_2(P+1)\rfloor\). In the second setting use no terminal tests.

For replacements whose prices stay in their respective old hulls, every new root terminal path has length at most P. Replace every traversed changed piece by its old maximum, preserving the contact order and all unchanged arcs. This is a simple old terminal path by privacy. It follows that ruling out the fixed list F suffices to preserve failure. No target at a power minus two is postulated for the least weak failure.

## The exterior matrix

For an old simple cycle or old simple s,t path use one bit per piece, indicating passage between its contacts through the piece. This is parity of the used piece edges at its first contact. A cycle confined to the piece contributes zero. Terminal ends may be contacts. Define a binary matrix V of these rows for

* cycles at distance from 1 through E from some dyadic \(\ge4\),
* in the first setting, s,t paths at distance from 1 through E from some member of F.

Distance here means absolute difference of integer lengths. Write \(r(S)\) for the binary rank after retaining just the columns indexed by S. In the path version one can close paths formally by one extra edge to use cycle coordinates. It is never used in a physical comparison.

Here is why this **bounded** neighborhood suffices. In a simultaneous replacement take any new offending cycle at a dyadic or terminal path at F. It uses some changed pieces as transits, with index set T of size m. Their chosen new sum x must be absent from \(\sum_{i\in T}A_i\), because every old choice on these same supports lifts independently. Put \(d=\sum_T d_i,\ p=\sum_T p_i\). Hull containment gives \(d\le x\le p\). If \(m\ge G-1\), use an adjacent pair on each of \(G-1\) terms and then add all remaining terms in full. Their translates overlap or abut. The resulting interval is
\[
                  [d+a,p-b],\qquad a,b\ge0,\quad a+b\le E .
\]
When \(m<G-1\), \(p-d\le H(G-2)\le E\). Thus in either case x is within E of an old realizable extremum. Replace the entire changed contribution on the witness by that extremum. The lifted old path or cycle has the same traversal bits and lies in the stated matrix. When \(G=1\) there is no possible offender.

## A signed simultaneous substitution

Assume \(G\ge2\). At each i allow two real replacements, both with spectra contained in \([d_i,p_i]\). The plus replacement has minimum at least \(d_i+\alpha\). The minus replacement has maximum at most \(p_i-\beta\), with \(\alpha,\beta\ge1\). They need not be distinct. Put
\[
        k_+=\lceil E/\alpha\rceil,\qquad k_-=\lceil E/\beta\rceil,
        \qquad k=k_++k_- .
\]
One may increase either count. At any zero column require at least one individually cheaper alternative. For any common nonzero column span assume the total lexicographic change of order and size is strictly negative upon using the plus replacements on \(k_+\) disjoint bases and the minus replacements on \(k_-\) more disjoint bases of that span. For example, it suffices that every individual replacement is strictly cheaper. Even a more expensive plus alternative costing at most c vertices is allowed if the other saves at least b vertices and \(k_-b>k_+c\). All bases of that span have the same size. Do not require that intermediate installations in such a batch are below N.

Then **every nonempty S satisfies**
\[
                           |S|< k\,r(S).                         \tag{1}
\]
In particular when both alternatives are individually cheaper and miss their stated endpoint by one, the rank exceeds \(|S|/(2E)\). If one cheaper replacement per site omits both endpoints by at least one, use just E bases of that same choice and (1) holds with \(k=E\).

Indeed a zero column permits a strict single-site change by the matrix argument. Suppose there are k disjoint bases of the same nonzero span of columns, with all other pieces left intact. Install the indicated replacements. Every offending row produced in the preceding section is a linear functional on columns, nonzero on the span since it uses a changed piece. Thus it meets every basis. Its changed contribution x obeys
\[
                            d+E\le x\le p-E .
\]
If \(m<G-1\) this is impossible. Otherwise x belongs to the old interval above. Either way no offense exists.

The new graph in the second setting immediately contradicts minimality. In the first it is below N, and a terminal degree gain already violates that comparison. Otherwise if 2-connected it contradicts minimality since failure persists. If not, use the actual block chain. There is no branch away from the two ends by N, and a single nonbridge block with the prescribed degrees would be the entire graph. Each of two or more nonbridge blocks is strictly smaller than X, hence supplies raw excess at least three. At most one unit bridge separates consecutive blocks, so their true sum passes, impossible. This accounts for all new simple cycles and root paths without assuming that individual substitutions are safe.

## The linear algebra, including witnesses

The following short argument gives the needed basis alternative without an algorithmic or numerical threshold. If \(|S|\ge k r(S)\), take k disjoint independent lists from S of maximum total size. If they use all columns then all are bases, since no list exceeds \(r(S)\). Otherwise consider all configurations reachable by exchanging a currently unused column for a single member of a list while retaining independence. Let U consist of the columns ever unused. At any reachable configuration an unused column x is spanned by each list, else total size could increase. In its unique representation on a list every index with nonzero coefficient belongs to U, since it can be exchanged for x. Thus x lies in the span of that list's U-members. Each allowed exchange preserves the span of its U-members, as all nonzero coefficients belong to U and the removed coefficient is nonzero. Consequently in the original lists the U-members each span all of U, including every column unused only in a later configuration. They give k disjoint bases of that span. Zero-dimensional cases were handled separately. This proves (1).

When every site has an individually cheaper alternative, one may also use this procedure without computing V in advance. Keep the span of old witnesses discovered so far. If (1) fails for it, test the simultaneous strict installation on the selected bases, or use a cheaper zero column. If it is blocked, the old row obtained from the blocking path or cycle is outside the stored span, since it cannot meet every selected basis. Add this row and repeat. There are at most as many rank increases as columns. This finds a genuine descent or certifies the opposing rank by physical witnesses. It does not bound the cost of exact graph tests at a single iteration.

The degree conditions, the two extremal permissions and the cost rule are hypotheses. No general proof supplies them for every bounded departure. In particular the inequality is silent on a single irreducible departure with a full-rank exterior. It is stronger on low-rank families, and its finite test handles paths filling holes in the root even where the entire downward shadow passes. See [ratio donors](ratio_donors.md) for a uniform source of both permissions and [the controls](departure_controls.md) for an example requiring simultaneous change.
