# A direct block input and more allowed damage

1 January 2027 UTC. The stronger local claim below does not need the small folded graph cover in the [all-scale path theorem](../../astra63/all_scale_paths.md). It permits the block packing saving before that cover loses powers.

## 1. A substitute exponent

Take \(0<\theta\le 1/4\). Let \(0<\beta\le1/10\) be any fixed exponent such that every 2-connected simple dyadic-free graph X of order \(u\le2N\), with at most \(u^{1-\theta}\) low sites, has
\[
          \sum_{P}|V(P)|=O(u^{1-\beta})                          \tag{1}
\]
for every family of at most \(u^{1-\theta}\) vertex-disjoint simple paths. Such a \(\beta\) exists by [block path packing](../../astra63/block_path_packing.md#1-statement). In particular one can use the long-path exponent there at \(\epsilon=\theta,\ s=\theta/2,\ C_0=1\), decreased to at most \(\theta/2\) and \(1/10\), since shorter paths cost at most \(u^{1-\theta/2}\).

Use
\[
            \delta_b=\frac{3\beta}{1+2\beta}\le\frac14,\qquad
            p=3-2\delta_b=\frac3{1+2\beta},\qquad
               F_b(u)=u^{-1/p}L(u)^{29/p}.
\]
Then the [endpoint upper bound, block escape, and partition](expander_endpoint.md) all hold with \(F_b\) in place of F. Equivalently one may use any fixed power
\[
                                a<(1+2\beta)/3
\]
with no logarithmic factor in the upper bound and partition, with the escape threshold \(\alpha\ge c u^{-a}\). One may use the better of this endpoint and the [all-scale endpoint](expander_endpoint.md), since the order comparison in both is \(u\le2N\). None of these power savings has been evaluated numerically.

Indeed take \(\theta<1/4\) initially. On \(u^{1/4}\le t\le C_0/F_b(u)\), every \(O(u/t)\) paths fit (1) for large u. Also
\[
                    t^{\delta_b}=O(u^\beta)
\]
by the definition of p. Thus (1) gives exactly the required path bill \(O(u t^{-\delta_b})\) at every application in [the two-cost proof](expander_multiscale.md). This is the only use of all-scale paths there, including in [the short fan argument](expander_short_fans.md). It counts paths in the original block regardless of later losses. The structural proof in fact permits \(d\le u^{1-\theta}\) original low sites here, and any additional marks. For \(\theta=1/4\), work at \(t\ge u^{1/4}\lceil\log_2(2u)\rceil\), so that all fixed constants on \(u/t\) fit the threshold. At smaller t the [older one-third argument](../third_escape.md) supplies the same matching and divergence, with \(t^3 L^4=o(u)\), and [the finite estimate](expander_finite.md) handles the general low-count bound. The older order guard extends to \(2N\) as checked [here](expander_escape.md#1-result).

For clarity the largest exponent allowed by the proof here is \(\delta_b=1/4\), even if (1) is available with larger \(\beta\). In the logarithmic endpoint scales \(u\gtrsim t^{5/2}L^{29},\ r\ge t^{3/4}L^{10}\) still give \(t^2L^4=o(u)\), \(m\gg t\), and \(t^{3/2}L=o(r^2)\). These checks ensure that all optional visits fit, both ambient tests have enough anchors, and the long-linkage delay bound holds. The partition only needs \(1/p<1/2\) and \(\epsilon/2<1/3\) there. In particular the [vanishing coefficient argument](expander_endpoint.md#4-vanishing-coefficient) applies with these scales.

For the general block escape and expansion bounds one can in fact take **any fixed \(0<\theta<1/3\)** in (1). Increase the lower t cutoff for applying the new argument to \(u^\theta L\) when this is higher. All smaller t satisfy the older \(t^3 L^4=o(u)\) test. The division at \(u^{1/4}\) is used only to keep \(L=O(\log t)\), so keeping the larger of the two cutoffs also works when \(\theta<1/4\). The partition uses the resulting block escape statement, and thus also permits this choice of \(\theta\).

## 2. A larger marked regime

With the exponent from (1) fixed, suppose X is 2-connected, \(u^\theta L\le t\le C_0/F_b(u)\), and has at most \(u^{1-\theta}\) original low sites. It may have many more than \(u/t\) such sites. If t is below \(u^{1/4}\) use the old structural theorem as above. Otherwise [the new proof §§2–7](expander_multiscale.md#2-individual-starts-and-long-disjoint-paths) applies **before** its last low-count contradiction. It yields the matching of \(\Omega(u/t)\) links with \(\Omega(H)\) original low sites on each when H is large. At any fixed H bound, [the omitted-label proof](expander_escape.md#2-paying-for-the-anchors-and-for-long-groups) needs only \(d=o(u)\) and that same path bill. Hence the resulting H diverges throughout this larger regime. The claim is about the modulus of the chosen stable trial, with no prescribed lower rate for H. This conclusion does not hold just by passing the all-scale theorem a newly reduced value of d after pruning.
