# Small initial slack forces simultaneous detours at most contact sites

2 January 2027 UTC. This combines [SlabPacking](SlabPacking.md) with the all-pair owner accounting in [ExteriorBill](ExteriorBill.md). The short exterior construction is finite. The price-ratio conclusion is conditional on the actual connected-exterior payment used in that note. A separate weaker ratio version uses Mabel radial_exterior alone.

## 1. A connected representative for any contact list

In the low graph G of MovingSlabs let A be **any** set of t actual sites. Write \(\sigma_G(A)\) for the minimum edge count of a connected subgraph containing A (zero if empty). Under the finite conditions of SlabPacking with integer scale L,
\[
                \boxed{\quad
                     \sigma_G(A)\ll L(1+t)+z(1+d/L) .
                     \quad}                                    \tag{1}
\]
Take a maximal \(100L\)-separated set of **all** sites, using strict separation. Every site reaches a selected one at cost through \(100L\). Join two selected sites when their distance is at most \(200L+1\). This graph is connected: follow a physical G path, mapping each site to one of the nearby selected sites, and use the triangle inequality. Realize a spanning tree by these actual paths and also join each member of A to its selected site. The sum of costs, before removing overlaps, gives (1) by the packing bound. Bounding every tree link by the entire diameter instead would lose a power.

There is a second, finite-input version of the low counts in both preceding notes. With G of **strict order** below N use [Astra site_deficit §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md), as pointed out for the private arms in V966. Its computer-assisted strict finite comparisons remain inputs. In any of our connected local tests with distinct poles and \(z'\) sites below degree three, each contributes at most two units of the truncated deficit there. Thus at spread at most k and minimum l that theorem gives
\[
                              l\le k+3z'-1.
\]
All the former uses of \(128(k+1)^2+5z'\) can therefore use \(128(k+1)+5z'\) with the same margins. In particular \(\min(d,W)<10^{14}(k+1+z)\), and (1) works already at \(L\ge10^{18}(k+1)\). This route needs no asymptotic estimate for the spread. The elementary quadratic version is independent of those additional finite computations.

## 2. The actual receiver

Use the true two-pole opening C in the one-defect minimum H, with full ordinary stars, strict closed order and an actual exterior bank \([l,u]\). Assume the through completion. Let d be the true shortest price, \(T\) the first dyadic at or above \(d+l\ge3\), and
\[
                 W=u-l,\qquad a=T-u-1,\qquad k=a-d .
\]
Thus \(k\ge0\). Take G to be the induced low hull \(F_a\). It has the same minimum and all its sites have their low witnesses. No G price occurs in \([a+1,a+W+1]\). No bound on \(P_F\) or the actual size of G is used.

Let A be the set of **distinct** actual hull sites with a neighbor outside the hull in C, and put \(t=|A|\). Here z counts the sites below degree three in G and \(z\le t+3\): a low ordinary site other than the possible original defect lost at least one edge, and both poles may be low in G. Keep all actual outside components Z with their entire label lists \(M_Z\subseteq A\). Each has at least two labels, by through completion. Their ordinary sites retain all their H incidences. They are also components off the deletion A in the full H, since the only other possible contacts were already hull sites.

By the opposite-pole joint access estimate in [AccessTree](AccessTree.md), for every contact pair in every such Z there are disjoint flanks of total price through a in the true G. Any proper passage through Z then gives a path outside the low hull. Consequently
\[
                        d^Z_{xy}\ge W+2                         \tag{2}
\]
for **each actual pair**. The lack of a gap ratio or of an upper bound on the number of excursions of a maximum does not affect this inequality.

For the elementary finite version set \(K=(k+1)^2\); with the additional site-deficit input set \(K=k+1\). Suppose
\[
                          d\to\infty,\qquad
                    \sqrt d+K=o(\min(d,W)).                    \tag{3}
\]
Then \(t\gtrsim\min(d,W)\) by MovingSlabs. In particular there must be outside owners. Choose
\[
                       L=\lceil10^{18}(\sqrt d+K)\rceil ,
\]
which meets the slab guard eventually. Since \(d/L\le L\), (1) yields
\[
                     \boxed{\sigma_G(A)\ll
                             (1+t)(\sqrt d+K)=o(Wt).}          \tag{4}
\]
The choice of contacts may be highly concentrated at particular ages, and the graph realizing (4) may reuse edges in many of the preliminary joins. We keep the actual connected union.

## 3. Sparsity of the moderate alternative

Fix any \(R\ge1\). Call an owner pair-moderate if every actual pair in \(M_Z\) has \(p^Z_{xy}\le R d^Z_{xy}\), with p the genuine maximum at the same pair. Apply [ExteriorBill §1](ExteriorBill.md#1-statement) to the connected graph just obtained and the deletion A, using all names in each such owner. Its local signed comparisons, repeated-contact, chain and marked-visit assumptions are retained. If \(q_R=\sum_{\rm moderate}|M_Z|\), the numerical minimum tree weights in that result are at least \((|M_Z|-1)(W+2)\) each by (2). Hence
\[
                \tfrac12 q_R(W+2)
                         \le C_R(1+\sigma_G(A)+q_R).
\]
This gives
\[
                  \boxed{\quad q_R \ll_R
                      \frac{(1+t)(\sqrt d+K)}{W}=o(t).\quad}    \tag{5}
\]
Thus apart from \(o(t)\) old contact sites, **every single owner at each such site** has an actual pair with price ratio greater than R. The pair need not contain the site being counted. An owner used at many sites is charged there with all its names, so a choice of a favorable owner at each site is insufficient to evade (5). This is a common-hull conclusion at every prescribed fixed R. The constant in the estimate is not uniform over R.

With only the guarded [Mabel radial_exterior §1(2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/af2454d8d889d650b9d391245afeb202142d2f03/Research/Erdos64/work/mabel_ii/expansion/radial_exterior.md) result, apply it to the selected owners satisfying the more restrictive \(\max_{xy}p^Z_{xy}\le R\min_{xy}d^Z_{xy}\). The minimum and low-count guard holds by (2) for growing W. All labels are connected off the selected opens, so every selected incidence is cyclic. That result gives (5) for this **smaller** family. This version alone does not force a high ratio on the same pair.

In particular for one owner with all the contacts, (5) excludes bounded same-pair ratios under (3) and the stronger inputs. If \(W\) and d are comparable, (3) asks for \(k=o(\sqrt d)\) in the elementary version and \(k=o(d)\) on the strict site-deficit input. The estimate still needs actual small slack; it does not cover \(W=O(\sqrt d)\), a first low cluster of large spread, or the unrestricted high-ratio owner.

## 4. Removing the square-root restriction on W

Use now [AmplifiedSlabs](AmplifiedSlabs.md) in place of the first packing estimate. Under the same graph conditions and with \(K=(k+1)^2\) in the elementary version, or \(K=k+1\) using the strict site-deficit input, assume only
\[
                           K=o(\min(d,W)).                    \tag{6}
\]
At \(L=\lceil10^{40}K\rceil\) a maximum \(100L\)-separated set has size \(O(1+z/L)\). The same connected representative as in §1 gives, for **any** t sites,
\[
                           \sigma_G(A)\ll K(1+t)+z.             \tag{7}
\]
Moreover \(z\gtrsim d\) under (6). To see this apply (7) with just the two original poles. Any such connecting graph has at least d edges. Absorb the \(O(K)\) term using (6). Thus in the receiver \(t\ge z-3\gtrsim d\), even if \(W/d\to0\).

Now the very same proof of §3 gives
\[
                    \boxed{\quad q_R\ll_R K(1+t)/W=o(t).\quad}       \tag{8}
\]
This applies at a common prescribed ratio R with the stronger connected-exterior inputs of §3, and at the all-pair maximum/minimum ratio with its weaker input. In particular, neither the physical rank of the low graph nor a lower power relation between W and d is required. A first low cluster with \(k=O(1)\) forces linear loss in d and the single connected support of all the lost-site owners has order \(O(t)\), already on the elementary inputs.

The inference about the high ratios in (8) is conditional even in that last case. A very large **same physical owner** can account for all those positions. Nor does (8) bound the number of large-ratio pairs involving any particular old label. These are the two remaining quantifier issues in using this contact count.
