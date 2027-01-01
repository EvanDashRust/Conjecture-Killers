# Pathwidth paid at the order of a block

1 January 2027 UTC. This strengthens the descent of [Vivian Pass 798 §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/df1315bd/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-798.md). The improvement uses the all-scale estimate locally before charging the serial block chains. No upper degree hypothesis remains. In the bound on the union the exponent is independent of pathwidth and strictly greater than one half.

## 1. A local expansion bound

Let n be the ordinary minimum and N the one-defect minimum. Suppose X is a 2-connected dyadic-free graph of order \(v\le n\), so \(v\le2N\). Mark a set Z of z sites containing every site below degree three. Suppose \(X-Z\) has pathwidth at most p. With \(0<\delta\le1/4\) from [all-scale paths](../../astra63/all_scale_paths.md#1-the-result), there is an absolute \(A>1\) such that
\[
             \boxed{v\le D_p(1+z),\qquad D_p=A^{\delta^{-p}}.}   \tag{1}
\]
No assumption is made on the number or degrees of sites in Z. In particular this tests a marked deletion, even if X itself has much larger pathwidth.

At any \(D\supseteq Z\) the number of components of \(X-D\) is at most \(2|D|+1\). In fact choose a degeneracy order of X with at most two later neighbors, allowing three for the initial site only. At strict order the minimum-degree comparison gives 2-degeneracy. At equality, if no vertex has degree at most three, a single deletion leaves a smaller full counterexample. Subsequent deletions apply the strict test. The earliest vertex of any remaining component has a neighbor earlier in D unless it is the initial exceptional site. Count the distinct oriented edges from D to these earliest vertices. This is the [cut count](shared_pairing.md#5-any-cut-including-weak-sides-well-below-the-minimum) with the old low sites included in D.

Start with \(D_0^{\rm set}=Z\), using the superscript for deletion sets to distinguish them from the coefficient in (1). In each remaining component take one path meeting every bag of a path decomposition, exactly as in Pass 798. Select sites in the first and last nonempty bags and join them in that component. Their path meets every intervening bag because adjacent sites have overlapping bag intervals. Delete these paths simultaneously. All are in the original block X. Thus with \(x_j=(1+|D_j^{\rm set}|)/v\)
\[
             x_{j+1}\le C x_j^\delta,\qquad
             x_p\le C^{1/(1-\delta)}x_0^{\delta^p}.
\]
Here \(1/N\le2/v,\ z\le |D_j^{\rm set}|,\ x_j\le2\) and the path count was at most \(2|D_j^{\rm set}|+1\). Singletons cost at most that same count. All surviving bags after p rounds have size at most one, so the component estimate gives \(v\le3|D_p^{\rm set}|+1\). One can take \(A=3C^{1/(1-\delta)}\) with \(C\ge1\) large enough in the one-step bound. This proves (1) including \(p=0\).

## 2. A common power on arbitrary regions

In a true 2-connected ordinary or one-defect minimum G of order n take any collection of connected proper induced regions \(W_i\). Within them mark \(Z_i\) including every missing star and originally low site, with every intersection marked on both sides. Assume \(W_i-Z_i\) has pathwidth at most p. Put \(Z_*=\sum |Z_i|\), \(U=\bigcup_i (W_i-Z_i)\) on physical vertices, and \(b=1/(2-\delta)>1/2\). Then
\[
       \boxed{\displaystyle
        |U|\ll D_p\, n
          \left(\frac{1+Z_*}{n}\ln\left(2+\frac n{1+Z_*}\right)\right)^b .}  \tag{2}
\]
One can replace the parentheses to the power b by \(((1+Z_*)/n)^\beta\) with \(\beta\) from [signed power](signed_power.md), by decreasing the saving. The exponent is independent of p. Arbitrary deletion sets D in G are also covered directly by taking all of G as a single 2-connected piece in (1) when all components off D have the required width, adding any original low site.

Indeed the [joint contact calculation](expander_bank_return.md#2-sharpening-the-block-count) bounds the total number m of blocks of these regions by the right side of (2) without \(D_p\), for \(Z_*\le n\). Only the disjointness convention, 2-connectivity of the ambient graph and the genuine bypasses of the retained chains are needed there. The same result with the weaker exponent \(\beta\) follows from [the robust support theorem](robust_rank.md#1-supporting-any-quotient) at zero deletion, using one parity coordinate for each multi-block chain. A single such chain can be certified separately amidst all the others by its own exterior return avoiding an intermediate joint. For larger \(Z_*\) the claimed bound is trivial.

In each block mark its old marked sites and each articulation of its region that it contains. For the new marked counts \(z_K\), the [incidence sum](extremal_banks.md#3-dealing-with-every-corridor-at-once) gives \(\sum_K z_K\le2m+Z_*\). The unmarked sites have full stars, and their induced graphs inherit pathwidth at most p by restricting bags. Apply (1) to each nonbridge block separately. Bridges have no private unmarked site. This bounds the total order by \(O(D_p(m+Z_*))\) and proves (2). Single-vertex marked components can be omitted. At the ordinary cutvertex use the same calculation in the two lobes, marking their common site. If the initial regions do not mark this common vertex, at most one contains it privately, so the number of additional marks is \(O(1+Z_*)\). A restriction of a connected region to a lobe is connected when nonempty. Whole lobes may instead be tested directly by (1).

## 3. Consequences for a weak side

For a nonempty proper S in G, take the connected components of \(G[S\cup\partial_G S]\), marking its actual exterior and a possible original defect. If \(G[S]\) has pathwidth p then (2) applies. In particular S may be the union of any components of \(G-D\) of pathwidth at most p. Its exterior contains at most \(|D|\) distinct labels, even when the same label hits many of those components. If the closed graph has a nonbridge block containing a fraction \(\lambda>0\) of S, its marked count is \(O(1+|\partial S|)\) by the degree excess over two at the block nodes. Directly from (1) this gives
\[
                    |S|\ll \lambda^{-1}D_p(1+|\partial S|).
\]
In a 2-connected host use the full closed graph separately if it is the whole host. In the cutvertex case the same count follows by the one extra mark at the articulation and restricting to one or both lobes. This applies to [the exterior-minimal regions](ambient_extremal.md#2-an-almost-spanning-genuine-block) with growing h, where \(\lambda\) can be taken to be a fixed constant. It also gives on **every** retained block of [the simultaneous selection](extremal_banks.md) that
\[
           \operatorname{pw}(K-Z_K)\ge
                 \frac{\ln\ln R}{\ln(1/\delta)}-O(1)
\]
by (1) and the polynomial decay of \((1+z_K)/|K|\). The same calculation gives the analogous lower bound at the full order and at any growing exposure ratio in a true 2-connected minimum. This is a lower bound on pathwidth. The resulting exponent or coefficient does not yet prohibit enough pathwidth in a true weak side.
