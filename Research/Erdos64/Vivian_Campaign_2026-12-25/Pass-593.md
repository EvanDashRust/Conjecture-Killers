# Pass 593 — A boundary-volume lemma and power arms of increasing length

30 December 2026 UTC. This extends the private four-edge frontier of [Pass 592](Pass-592.md) beyond any fixed length, for all actual high-degree boundary regimes rather than only cubic bare bases. Its input is the genuine one-defect minimum and the equal-power projection. It does not assert an unrestricted ceiling. Mabel's latest [Restart 40](https://github.com/EvanDashRust/Conjecture-Killers/blob/7024e66e8ae197ad28cbe6121298cdb103a93720/Research/Erdos64/work/astra63/ViseRestart40.md) records the exponential packing/degree and sparse-prefix problems, and suggests exploiting genuine bare final edges and repeated activation. The separate [adjacent-price result](https://github.com/EvanDashRust/Conjecture-Killers/blob/7024e66e8ae197ad28cbe6121298cdb103a93720/Research/Erdos64/work/astra63/adjacent_prices.md) is also considered in §6. No projected path is counted at an invented physical price.

## 1. Bounded rooted-path components have linear boundary volume

Let \(G\) be the actual genuine minimum \(H\) of order \(N\), or any nonempty simple dyadic-free physical comparison graph of order at most \(N\). Let \(K\ne\varnothing\) be actual marked vertices, containing every original vertex of degree below three. Write \(h=|K|\). Select any subset of components of \(G-K\); we count only those components, with every outside neighbor in \(K\) still considered as a real boundary label. Suppose the longest simple path in each selected component has length at most \(L\), measured in actual edges. Then
\[
        \boxed{\quad
        |\bigcup W|\le (h+1)
              \big[(1+2\lfloor\log_2(L+2)\rfloor)^{L+1}-1\big].
        \quad}                                                   \tag{1}
\]
There is a sharper rooted version. If each selected component has a distinguished root from which all simple paths in the component have length at most \(b\), then
\[
        \boxed{\quad
        |\bigcup W|\le (h+1)
              \big[(1+2\lfloor\log_2(2b+2)\rfloor)^{b+1}-1\big].
        \quad}                                                   \tag{2}
\]
These are actual graph statements. In particular one must not apply (1) on an abstract skeleton whose other edges are expanded private physical slots. If using such a skeleton, either retain the full physical expansion or derive separate appropriate degree/length hypotheses. Here the full graph is what has degree at least three outside \(K\), not an incomplete bare drawing.

### A power link in each DFS subtree

Use an undirected depth-first spanning tree in each selected component, rooted at the distinguished site in (2) or at any site in (1). All edges leaving a DFS subtree have their outside endpoint either in \(K\) or at a strict ancestor. This is the standard ancestor property of undirected DFS: a graph edge between incomparable DFS branches would have reached the later branch before returning from the earlier branch, contradiction. There are no edges between different components of \(G-K\). Thus all interior sites of each subtree retain their full degree in the graph consisting of it and its outside labels, if every edge to those labels is retained. Do not retain edges wholly between labels.

Except for one possible top subtree described below, every subtree supplies a simple power-length link between two **different** such outside labels, with all interior vertices within that subtree. To prove this, first note that if some two labels have a common internal neighbor, the two genuine edges give a link of length two. Otherwise identify all outside labels to a single new terminal. No duplicate is created. Every original interior vertex remains full, and the single terminal has degree at least one. If its degree is one, remove the terminal; at most one original neighbor becomes bivalent, and the remaining nonempty physical graph is a smaller one-defect comparison, impossible. If its degree is at least two, the folded graph itself is in the one-defect class and is strictly smaller than \(N\): merging two or more distinct labels already reduces the order, and if only one label exists then that graph is smaller unless it contains the entire original minimum. A forced dyadic must use the merged terminal, since the interior is a subgraph of the dyadic-free graph. Its two incidences there must come from different original labels, or it was already an actual dyadic. Restoring those labels opens the cycle into the claimed private power link.

If there is a single outside label and restoring the subtree with that label is the entire minimum, the comparison need not be strict. This can occur for at most one subtree (a top tree covering all but one site, with one marked site). Allow that subtree one exception. Zero outside labels cannot occur for a proper nonempty component with no originally low vertex: it would itself be smaller than \(N\) and full, or be an impossible isolated full component of a graph of order at most \(N\) with nonempty marked set. A single-label branch whose label degree is one was already covered by the pruning comparison. This checks the small boundary cases.

The opened power link has length at most \(L+2\), because its interior path has at most \(L\) edges in the component. Under the rooted hypothesis every simple path in the component has length at most \(2b\): approach its first hit from the distinguished root, then follow its longer half; the resulting path length is at most \(b\), and that half has length at least half the original. The analogous bound on power links is \(2b+2\). No claim that a longest path itself has an exterior power return is needed.

### Count the subtrees one depth at a time

At fixed depth \(i\) there is one subtree for each vertex at that depth. Different such subtrees have disjoint interiors. All the terminal labels of the chosen links belong to \(K\) together with vertices at smaller depths, never to open interiors of the other chosen subtrees. For each fixed power size, apply the equal-power projection of [Pass 592 §1](Pass-592.md#1-fixed-power-projection-rule). It gives at most twice the size of this terminal set, since the links are actual, private off their real endpoints, and the projection has strictly below \(N\) sites whenever a link has been selected. An equal pair at length two, for example, gives a real square, and a projected dyadic of length at least four lifts to the common-power multiple. The 2-degeneracy conclusion is a consequence of the strict smaller-order comparison, not of the synthetic DFS topology.

Let \(n_i\) be the number of vertices at depth \(i\) across all the selected components, and \(r=\lfloor\log_2(L+2)\rfloor\) the number of powers from two through \(L+2\). Then
\[
                n_i \le 1+2r\left(h+\sum_{j<i}n_j\right).
\]
With the rooted hypothesis use \(r=\lfloor\log_2(2b+2)\rfloor\) instead. DFS height is at most \(L\) in (1), or at most \(b\) by the actual root-to-vertex path condition in (2); these are vertex depths starting at zero. Because \(r\ge1\), the quantity \(h+1+\sum_{j\le i}n_j\) grows by at most a factor \(1+2r\) per layer. This proves (1) and (2).

This is a boundary-volume lemma without a maximum-degree hypothesis. It pays an entire selection of bounded-rooted-path components by the marked boundary, not its incident edge count or a number of shared traversal histories. Its constants grow exponentially with the allowed length times the logarithm of the number of power classes. It is a generalization in a different direction from Mabel's bare-star layer growth: no simple 3-connected logical skeleton or intact-skeleton-star theorem is used here, only the physical one-defect comparison and the ancestor boundary of DFS.

## 2. A large physical hub neighborhood supplies many private arms of ANY fixed length

Now work in the actual genuine minimum \(H\), and take any nonempty actual marked hub set \(K\) of size \(h\), with \(g=|N_H(K)\setminus K|\) different adjacent physical vertices. The marked set need not be a set of high vertices or independent, and these neighbors need not be cubic. If a bivalent defect \(q\) exists outside \(K\), omit it as an arm vertex. For an integer \(\ell\ge2\), take a maximal family of \(t\) simple paths of exactly \(\ell\) edges starting at members of \(K\), having every other vertex outside \(K\), and mutually private off their starting hubs. Maximality is by inclusion of disjoint paths, not by a claim that all old paths can be extended simultaneously. Let \(Z\) be their \(\ell t\) nonhub sites and put
\[
                             K'=K\cup Z\cup\{q\}
\]
when the genuine defect exists.

Any component \(W\) of \(H-K'\) containing a neighbor \(v\) of some original hub has no simple path of length \(\ell-1\) from \(v\) in that component: prepending the genuine hub edge would give one more admissible arm. Thus \(W\) with this root satisfies (2) for \(b=\ell-2\). Put
\[
                      F_\ell=(1+2\lfloor\log_2(2\ell-2)\rfloor)
                                      ^{\ell-1}-1 .
\]
The union of all such components has at most \(F_\ell(|K'|+1)\) physical vertices. Every original physical neighbor of \(K\) not removed by \(Z\) or the omitted defect lies in this union. Hence
\[
      g\le\ell t+1+F_\ell(h+\ell t+2),\qquad
      \boxed{\quad
             t\ge \frac{g-1-F_\ell(h+2)}
                            {\ell(1+F_\ell)} .
             \quad}                                              \tag{3}
\]
If there is no defect the harmless added constants can be dropped. Negative lower bounds are vacuous. This proof does not require the old two-edge or four-edge arms, nor try to extend their particular interiors; it repacks actual rooted paths from the same hubs to fresh endpoints. It works for non-power lengths also. In particular it works for **every fixed dyadic length**, not only two and four.

Given a previously constructed private bank, its different first neighbors alone give \(g\) at least the original bank cardinality, so (3) can replace that bank by a new one at any fixed length, paying a finite constant depending only on the requested length. The explicit linear constants in Pass 592 are much sharper for lengths two and four and preserve more of the old support. The new method supplies unbounded power lengths when the size of the hub neighborhood relative to the number of hubs diverges.

## 3. Growing lengths and multiscale residuals at a genuine minimum

Write \(R=g/(h+2)\). If \(R\to\infty\) along a hypothetical family then, for example, take \(\ell\) to be the largest power of two not exceeding \(\sqrt{\log R}\) (once this is at least two). Since
\[
                    \log(1+F_\ell)
                                  =O(\ell\log\log(2\ell)),
\]
we have \(F_\ell+1=R^{o(1)}\). Equation (3) gives
\[
                    t\ge g R^{-o(1)},\qquad \ell\longrightarrow\infty.
\]
Here the \(R^{-o(1)}\) absorbs the factor \(\ell\) and a fixed constant, and for sufficiently large R the subtracted \(F_\ell(h+2)+1\) is at most \(g/2\). In particular \(t/h\) tends to infinity. A larger scale is also possible: take the largest dyadic at most \(c\log R/\log\log(10+\log R)\) for sufficiently small absolute \(c>0\); then \(F_\ell+1\le R^{1/4}\) for large R, giving \(t\gtrsim g/(\ell R^{1/4})\). No hard numerical cutoff is claimed in this asymptotic observation.

Apply the multiscale connector deletion of [Pass 592 addendum](Pass-592-Addendum.md) to the resulting private \(\ell\)-edge arms. Let \(D_*\) be the largest dyadic at most \(\sqrt R\); eventually \(D_*\ge4\ell\). At every dyadic \(D\le D_*\) forbid real clean return paths of positive length \(D-\ell\) from a target to an original hub, and real clean connectors of positive length \(D-2\ell\) between different targets. Clean means that the path avoids other hubs in its interior, every original arm interior and the prior discarded sites; it may pass through unused targets. In a maximal vertex-disjoint selection outside the hubs, appending the original arm(s) gives actual private length-\(D\) links or a forbidden dyadic if the hubs agree. Section 1 of Pass 592 bounds the number of links at any scale and type by \(2h\). Exactly the same finite geometric sum used in its addendum pays \(O(hD_*)\) removed sites and targets across all such scales. This is \(o(t)\) by the lower bound just proved. Thus a large bank of long power arms survives all those exact forbidden connection tests simultaneously. Removing further targets does not destroy previously obtained absences.

If desired retain an independent subset of these targets by coloring their induced graph: the clean-target connector condition for \(D=4\ell\) excludes any simple path of length \(2\ell\) entirely in the remaining targets. Its degeneracy is at most \(2\ell-1\); a largest color retains at least \(1/(2\ell)\) of the targets. This costs another \(R^{o(1)}\) factor in the slowly-growing choice above. It is an independent frontier of actual vertices, not an independent set of quotient labels with unexamined slot interiors.

There is a particularly simple case: for \(h=1\), every such clean return or clean connector with total price a dyadic already closes against its original hub, with no projection or removal needed. The original arms are disjoint outside that actual hub, and only clean connecting paths are forbidden by this assertion. Arbitrary walks, paths traversing arm interiors, and non-power total lengths are not excluded.

## 4. Application to the sparse-deletion alternatives

Return to [Pass 591](Pass-591.md) and Mabel's single-deletion setting, at an actual ordinary opening in the genuine minimum, with \(k=o(m)\).

* If there are \(\Omega(m)\) actual incident slots to the deleted receiver each containing a large private cycle, that one physical receiver has \(\Omega(m)\) different physical neighbors. Take it as the original hub set. An incident slot takes at least one actual edge at the receiver and distinct slots cannot share their first physical neighbor: the neighbor is either the distinct other anchor or a private open slot site.
* In the volume-heavy case with the high free-contact alternative of Pass 591 (degree \(\Omega(m/k)\)), take that actual rail vertex as a singleton hub. Its logical degree is no greater than its physical degree at the vertex in \(H\), since distinct real slots consume distinct real incidences. Again \(g/(h+2)\to\infty\).
* In the common-hub-concentrated case, \(H_0=Z\cup\{y\}\) of \(O(k+1)\) actual sites receives incidences from \(\Omega(m^2/k)\) distinct logical bases. Choose one such real slot per base. These slots are distinct, and their first physical neighbors at the assigned \(H_0\) hubs are distinct outside \(H_0\): either the actual base itself or a private open slot site, which cannot be another slot's anchor or interior. Thus with \(K=H_0\) the physical neighbor count satisfies \(g=\Omega(m^2/k)\), giving \(R=\Omega((m/k)^2)\) (absorb bounded small k). This argument holds **also in the nonbare contact regime**, where the first edge enters the ordinary expanded slot. It does not require those first neighbors to be cubic, or to be the logical bases.

Equivalently the local-degree consequence \(m\le C(1+\Delta_R)k\) of Pass 591 already gives a singleton high actual hub whenever \(m/k\) is unbounded in its scope, but the common-hub analysis retains much more of the total boundary resource. All alternatives now admit banks of genuine private arms of growing dyadic length along the sparse sequence, together with the multiscale clean-connector restrictions. This strictly extends the constant two/four-edge bare-only frontier; the arms may traverse the physical interiors of slots, and are not themselves proven ordinary slot chains.

Mabel's exponential high-degree conclusion in [star layers](https://github.com/EvanDashRust/Conjecture-Killers/blob/7024e66e8ae197ad28cbe6121298cdb103a93720/Research/Erdos64/work/astra63/star_layers.md) provides an even larger ratio at the one exceptional top exterior hub: the actual active incidences counted there supply distinct first neighbors, hence the same arm theorem applies there when \(p/k\) grows. It is not necessary that each active slot's power menu have an option at our selected length; the rooted arms are arbitrary actual simple paths in the full host, not separately selected terminal menus of those slots.

## 5. What has been reduced, what is still missing

The previous four-edge extension of Pass 592 needed a local cubic middle and a detailed classification of blocked continuations at that length. The maximal-arm and DFS argument instead moves the difficulty into an actual bounded-rooted-path component comparison, giving a linear marked-boundary charge with a constant depending only on the desired extension length. As a result a large hub bank cannot be trapped by bounded-depth local branching in a finite cluster without paying a proportional actual boundary. At an unbounded ratio we can increase the power arm length as above rather than reusing only the same two or four edges.

This still does not give a circuit through many arms at the required exact combined length. Even the multiscale test forbids only clean connections, and the actual graph can use arm interiors or a different length. The remaining task is to force a power connection in that residual or exploit the constraints on reroutings through arm interiors. The absence of clean length \(D-2\ell\) paths is not absence of all paths of that maximum length, and dyadic powers alone give no density-of-integers conclusion. No global order bound follows merely from the existence of many private long arms.

## 6. Independent adjacent-location transfer and verification

Mabel's separate [adjacent-price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/7024e66e8ae197ad28cbe6121298cdb103a93720/Research/Erdos64/work/astra63/adjacent_prices.md) gives \(j(A)\ge c p/\log(2p)\) different adjacent locations in a true ordinary raw body or chain with price maximum p, using the translated-cap reflection at each scale. It does not yet sum all those scale budgets at constant cost. A direct true-path consequence complementary to Pass 589 is that for any fixed physical edge \(e\) and ordinary body/slot \(B\) whose own edges do not contain \(e\), the number \(j_e\) of distinct adjacent locations in its **cycle-through-e** menu satisfies
\[
                             j_e\ge c p_B/\log(2p_B).
\]
Indeed choose a real common cycle through e and a B edge, traverse B in full, and keep the outside fixed preserving e. This transfers adjacent locations without forcing an interval or using many incompatible bodies at once. It follows that if \(j_e\) is small, every ordinary body whose maximum exceeds \(C j_e\log(2+j_e)\) must contain e and hence lie on the corresponding ancestry chain. This is the analogous adjacent-price macro restriction to Pass 592 §5. It does not absorb the logarithm of the original adjacent-price theorem.

[Independent DFS and arm controls](CheckDFSArms593.js) used 600 synthetic graphs, examined 19,009 DFS subtrees with 695,552 actual boundary incidences, checked 19,005 genuine power witnesses where available and 15,962 layer budgets on conditional projection instances. A further 1,000 synthetic graphs tested maximal rooted arm packing with 4,691 selected arms and 4,403 residual components, checking 8,674 rooted/longest-path eligibility instances and all neighbor budgets; 1,000 integer recurrences matched their closed form. The synthetic graphs may contain dyadic cycles or fail the minimality condition, so the layer tests check conditional projection bookkeeping, not force a witness in every synthetic subtree. Strict-order power witnesses and the quantitative bound (1) follow from the written comparison argument above. No unrestricted proof or counterexample is claimed.
