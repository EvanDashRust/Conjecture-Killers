# A sum bound for returns between different rails

2 January 2027 UTC. Use [the maximum rail family](expander_ap_gallai.md#1-finite-calculation). This calculation only uses cardinality maximal **among all such families**. It is independent of the transversals and all arithmetic inputs.

## 1. Path budgets

Let T be a finite graph with at most n vertices. Let q be the maximum number of disjoint paths of \(\ell\) edges, with \(\ell\ge1\). Then any list of b pairwise vertex-disjoint simple paths has at most
\[
                               (q+b)(\ell+1)                    \tag{1}
\]
vertices in total. Split each path in its own order into consecutive disjoint groups of \(\ell+1\) sites, omitting a final incomplete group. There can be at most q complete groups.

Take any b disjoint rails, each a simple path, and any family of disjoint return paths between different sites of the rails, open parts off the union of the rails. Distinct return paths are disjoint even at their ends. The sum of the lengths of the returns **between different rails** satisfies
\[
                    \boxed{\quad
                      \sum |E(R)|\ \le\ (q+b)(\ell+1)n^{o(1)} .
                         \quad}                                \tag{2}
\]
The factor may be taken as \(O((1+\log_2 n)F(n))\), where \(F(n)\) is the loss factor in [almost-linear traversal](../../astra63/almost_linear_rungs.md#1-statement). It suffices to use the endpoints and the true disjointness. No order compatibility is needed.

Put each rail independently in one of two classes. Some choice keeps at least half the summed price in cross-class returns. Take one dyadic range \([r,2r)\) retaining at least the reciprocal logarithmic fraction of this. Concatenate the rails in each class by formal edges in arbitrary order. The two concatenations are disjoint. All retained returns are rungs between them with private interiors. With at least two rungs, take the prescribed-end traversal from the cited result, keeping a fraction at least \(1/F(n)\) of these rungs. With one take that return alone.

Remove every formal edge from the path obtained, leaving at most b disjoint real paths. Every preserved whole rung contributes at least r **real** edges, also if one of its tips is immediately beside a deleted formal edge. Thus (1) proves (2). This use of an augmented path supplies no physical connection across a removed formal edge.

For the original q rails and their \(b=q n^{o(1)}\) surviving portions in [the two rigid settings](expander_ap_gallai.md#2-long-consecutive-bare-pieces), the right side of (2) is \(qD^{1+o(1)}\). If there are \(qD^{1-o(1)}\) cross returns, all but a vanishing proportion have subpower length on a slow diagonal. This conclusion also holds for the sum and the individual lengths at physical minima since the minimum price of each logical link is subpower. The test does not put an upper bound on a maximum available adjustment.

## 2. Same-rail moments

Restrict now to b disjoint rails of at most \(\ell+1\) sites. For each same-rail return use its span s in rail edges and its length r in actual edges of T. Then
\[
              \boxed{\quad
                 \sum r s+\sum r\min(r,\ell+1)
                   \ \le\ (q+b)(\ell+1)^2 n^{o(1)} .\quad}     \tag{3}
\]
For the first sum, cut each rail in one uniformly random gap, with no cut on singletons. Every return becomes a cross return with probability at least \(s/\ell\). Use (2) with at most \(2b\) pieces and take expectations.

For the second sum fix a range \([t,2t)\) for r, and bisect each rail successively, assigning a return to the parent at the first separation of its tips. Work at one depth. With f nonempty parents we can insert one return per such parent into the original rails. Indeed the chosen spans are disjoint even at their tips. No inserted path visits another retained or removed rail site internally, or any other inserted path. Apply (1) to these at most b modified paths. Thus
\[
                              ft\le(q+b)(\ell+1).
\]
If \(t>\ell\), the returns themselves each contain an \(\ell\)-edge path, so number at most q. Their total length is bounded by \(2q(\ell+1)\) by (1), paying their truncated second moment. Otherwise let \(N_0\) be the number of assigned returns of this depth and price range. In each parent use the two children as disjoint rails and all the assigned returns as rungs. Take one prescribed-end traversal by [the same theorem](../../astra63/almost_linear_rungs.md#1-statement) or the rung itself for a singleton. The resulting f simple paths are disjoint. Hence
\[
       N_0 t/F(n)\le(q+f)(\ell+1),\qquad
       N_0 t^2\le 2F(n)(q+b)(\ell+1)^2 .
\]
There are \(O(\log^2(2n))\) choices of depth and range, proving (3).

For all surviving rail portions of [the transversal](expander_ap_gallai.md#2-long-consecutive-bare-pieces), if the returns also miss Y, their interiors miss all original rails. Maximality therefore gives \(r\le\ell+1\). The second sum is the full square sum. We have not inserted a prescribed-end traversal on the left side back into the original rail passing through the right side. It may already have consumed right-side vertices. Only disjoint path counts are used at this step.

## 3. A power below the square root

At the two rigid settings the original choice of \(\ell=D^{1-o(1)}\) can be decreased by a subpower factor so that for some fixed \(0<\lambda<1/8\), writing \(t_*=\lceil D^{1-\lambda}\rceil\),
\[
               A(t_*)\le qD^{1/8},
\]
where A(t) is the maximum number of disjoint t-edge paths in T and \(q=A(\ell)\) for this new choice. Indeed \(A(\lceil D^{1-1/j}\rceil)\) is between one and \(D^{O(1)}\) eventually for each fixed integer \(j>8\). On a subsequence take the limits of their exponents to base D at each such j. The limits decrease to some f. Choose \(j_*\) with limit within \(1/16\) of f and use \(\lambda=1/j_*\). Take j tending to infinity sufficiently slowly to permit \(\ell=\lceil D^{1-1/j}\rceil\) within the original cutoff and with \(q=D^{f+o(1)}\). The transversal and the earlier bounds hold with the new choice throughout.

Take all the surviving rails, \(b=q n^{o(1)}\). In §2 for \(t\le D^{3/4}\) keep the first inequality on ft, but apply (1) on the disjoint parent traversals at \(t_*\) instead. This gives
\[
              N_0 t^2
                 \le F(n) (A(t_*)t+ft)(t_*+1)
                 \le q D^{2-\lambda+o(1)} .
\]
For larger t the old estimate gives \(N_0\le qD^{1/2+o(1)}\). Thus in total at most
\[
                         qD^{1-\lambda/2+o(1)}
\]
same-rail returns have length at least \(D^{1/2-\lambda/4}\). These long exceptions form a vanishing fraction when the count under test is \(qD^{1-o(1)}\). The exponent can be increased slightly to absorb any subpower cost per link.

[The nested construction](expander_ap_nested.md) allows individual exponents arbitrarily close to one half in the purely geometric setting. [Directional counting](expander_ap_directions.md) takes account of some further physical conditions there. [Finite checks](expander_ap_returns_check.py) and [receipt](expander_ap_returns_check.txt) exercise the three calculations.
