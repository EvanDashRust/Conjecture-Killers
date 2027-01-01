# Linear many independently adjustable returns to a prescribed cycle

1 January 2027 UTC. This is a physical packing theorem in any 2-connected receiver with few defects. The prescribed cycle may be a [minimum gap exchange](radial_exchange.md) with long common strips. All constructions here use the receiver before deleting its strips.

## 1. Statement

Let H be 2-connected, simple and dyadic-free, of order \(n\le2N\) for the numerical one-defect test strictly below N. Write z for its sites below degree three. Prescribe any j vertex-disjoint simple cycles and let S be their union of m sites. Take a sequence with
\[
                         m\longrightarrow\infty,\qquad
                                   j+z=o(m).
\]
A single cycle in a true 2-connected series receiver of order below N and at most three low sites is allowed.

For every fixed positive integer r one of the following holds with a lower coefficient depending only on r, using the written inputs in §2.

1. There are \(\Omega_r(m)\) vertex-disjoint simple paths between distinct S sites, internally off S.
2. There are \(\Omega_r(m)\) simple arms with distinct starts in \(S-Q\) to a set Q of actual hubs. Their open parts avoid \(S\cup Q\), and after removing the last site they are vertex-disjoint. Every used hub receives at least two arms. One may pair the arms **arbitrarily at each off-S hub** to obtain simple S-to-S paths sharing only the possible hub. For a hub on S each individual arm is itself a proper S-to-S path.

In both cases each listed path or arm has a fixed exterior and traverses r disjoint copies of an identical ordinary two-terminal body. The body has order at most an absolute \(D_*\) independent of r. Its nonports have their full stars in H. Every tuple of through options works, and even the supports including the entire selected copies have the asserted disjointness away from the hubs. A unit change in each copy gives a consecutive price interval of width r. Here a copy is oriented along the chosen path. The body may differ between arms. One can keep a linear number of a single oriented type among the disjoint paths, or a single pair of types among paired arms, by finite pigeonhole.

More precisely, if the maximum number in the first alternative is \(o(m)\), one can take \(|Q|=o(m)\) while retaining a fixed positive proportion of m arms. Along a mixed sequence the alternatives need not be uniform. For a single cycle, each proper path (including a pair at an off-S hub) closes with **either** arc of the prescribed cycle to give one genuine simple cycle, with all its replacements. No simultaneous use of intersecting arcs on the prescribed cycle is implied. Pairing two arms at the same on-cycle hub instead allows the unique arc between their starts avoiding this third cycle site. For several cycles the two ends may be on different cycles.

The supports and connector prices outside the r bounded copies have no absolute bound in this assertion. Section 6 records the simultaneous cost bound that follows directly from their physical disjointness.

## 2. Two kinds of local target

Here are the fixed-scale inputs. [Physical scores](shared_mark_scores.md#3-actual-open-shores) and [the unit switches](shared_mark_paths.md#2-prescribed-sites-and-a-short-path-alternative) handle true two-contact regions. [The bounded two-contact cycle packing](shared_mark_cycles.md#3-packing-the-actual-cycles) handles the remaining case. [Finite extraction](shared_weighted_cutoff.md#1-finite-lemma) allows the starting order to reach \(2N\). [Uniform disjoint paths](radial_uniform_all.md#1-statement-and-order-convention) will be used at actual orders in §§3 and 6. Only qualitative weak coverage as in [Vivian 806](https://github.com/EvanDashRust/Conjecture-Killers/blob/c2e1e2e9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md) is needed in §3. The argument does not need a quantitative version of any score threshold.

Select two maximal families independently in H. A designated site f of each target is fixed once, before either of the subsequent path selections.

**Two-contact family.** Take a maximal family with disjoint **open interiors** U of the following targets. The nonempty U is connected, avoids S and has exactly two distinct exterior contacts in H. The contacts are allowed in S. In the subgraph consisting of U and these two contacts, with edges between contacts omitted, there is a genuine through path with the r independently adjustable copies of §1. Mark one arbitrary \(f\in U\). There is no bound on \(|U|\), and different targets' contacts can repeat.

**Cycle family.** Take a maximal family, disjoint on **closed supports**, of actual cycles off S with \(2r\) disjoint identical bounded copies as in §1 around the cycle. Keep the full copies as part of each support, require its order to be at most \(D=D(r)\) below, and require the whole support to avoid S. Mark one nonport f of one selected copy. Its nonports have no exterior incidences outside this copy. Each support is connected.

There are absolute \(B=B(r),D=D(r),C=C(r)\) such that the following **local test** holds. In a graph F of strict order below N which is an induced subgraph of H, mark a set E covering all S sites present, all low sites, and all sites missing an H incidence. If \(|F|>C(1+|E|)\), then F contains one of the two kinds of targets, with the first kind having all its open sites off E or the second kind having its whole support off E.

Indeed, every nonempty connected set off E with at most two outside sites has exactly two. A sole attachment, restored and pruned if necessary, would violate the one-defect test at the strict order. Such a set retains its actual exterior in H. If it has order greater than B, use the ordinary block chain and the [prescribed-site consequence of the score bound](shared_mark_paths.md#2-prescribed-sites-and-a-short-path-alternative). Fix \(J_0\) bounding the number of oriented ordinary types of order at most \(D_*\), and take \(t=2rJ_0+2\), \(B=t b_t\) in the notation there. A larger set supports a true through path visiting at least t distinct chosen minimal-shore sites by that result. Each visited minimal shore is traversed between its two contacts, with closed order at most \(D_*\). We may discard a possible first and last traversal. Consecutive visits alone can share a site, necessarily a port. Keep every second occurrence of a most frequent oriented type. This gives the first kind of target, since all selected nonports are off E and retain their H stars. If there is no such large set, the bounded two-contact hypothesis holds in F with B and E. The [cycle packing at \(2r\)](shared_mark_cycles.md#3-packing-the-actual-cycles) gives the second type. Explicitly, if its packing coefficient is A, then for \(|F|>2A(1+|E|)\) there are at least \(|F|/(2A)\) disjoint closed supports. One has order at most \(D=\lceil 2A\rceil\).

The only order comparisons occur on F or a smaller physical body. No one-defect test is used on a folded hub graph.

## 3. Linear many disjoint approaches to one target family

For one of the two families there are \(k\gtrsim_r m\) vertex-disjoint paths from S to its designated sites, with distinct ends. This includes disjointness at the starts.

Suppose instead that on some sequence the maxima for both are \(o(m)\). By vertex Menger take the union T of two hitting sets for these approaches, of size \(o(m)\). In \(H-T\) take all components meeting \(S-T\), restore T and take the induced graph. It contains all of S. It has no designated site outside T, since such a site in the selected components could be reached from S.

For each two-contact target whose open interior meets T, discard the sites of that open interior outside T from this graph. There are at most \(|T|\) such targets, by disjointness. Call the resulting induced graph Y. Mark the following sites present in Y.

* T and all original low sites.
* Both contacts of every discarded interior.
* The entire supports of cycle targets that meet T. There are at most \(|T|\) such supports, each of size at most D.

These marks cost \(o(m)\) and cover every loss of a star from H. Indeed before the discard only T could lose a star. Each further loss away from T and the discarded interiors themselves is at its actual contact. Every two-contact target whose interior missed T had its **entire interior** outside the selected components, by connectivity of that interior to its designated site. Every cycle target missing T likewise had its entire support outside. Consequently, after adding S to the marks, the unmarked sites cannot contain the open interior of a fresh two-contact target, nor the closed support of a fresh cycle target. Either would extend the respective maximal family. This argument never multiplies \(|T|\) by the orders of the discarded open interiors, and does not require a cap on the number of targets sharing one contact.

Yet \(w=|Y|\) must satisfy \(w/m\to\infty\). Otherwise Y has order \(O(m)\), low count \(o(m)\) before charging S, and contains the j prescribed cycles. Opening each at one edge, the disjoint path theorem gives
\[
                       m\ll w^{1-\delta}(1+o(m)+j)^\delta=o(m),
\]
since \(w/N\le2\). Thus even after adding S the marks are \(o(w)\).

Use [finite extraction](shared_weighted_cutoff.md#1-finite-lemma) at unit weight, \(\mu=1/2\), on Y with all these marks. Choose a sufficiently large fixed s after C in the local test. Since \(n\le2N\) and \(m\to\infty\), all its fixed tests hold eventually and the extracted graph F of order at most \(2^{s^{40}}\) has strict order below N. Its marks E, including any additional star losses, number at most \(2|F|/s\). They cover the H losses as well. They are nonempty by strict comparison. Taking \(s>4C\) makes the local test apply. This contradicts maximality as just proved, establishing the disjoint approaches.

## 4. From reaches to complete returns

Use the family of §3, and let T now denote its designated sites. Take p to be the maximum number of disjoint simple S-paths through T, meaning distinct ends in S, open parts off S and each visiting T. By [Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) in the form of [the colored return argument](shared_activation.md#4-a-transversal-with-prescribed-starting-terminals), there is a hitting set Q of order at most \(2p\) for these paths.

Write \(d_0=1\) for two-contact targets and \(d_0=2D+1\) for cycle targets. If \(p\ge k/(20d_0)\), retain the p disjoint paths for §5. Otherwise put \(G=H-Q,\ S'=S-Q\). Let R consist of \(S'\) and all sites on simple G paths joining two different \(S'\) sites. It misses T, since any such path through T splits at successive \(S'\) visits to give a forbidden S-path. Each component of \(G-R\) touches at most one site in R by the [return-core lemma](../transversal.md#2-connecting-a-set-of-sites-to-itself). This holds also for disconnected G, including components containing a single surviving start.

Discard from the k disjoint approaches those hitting Q. Discard also those whose target has open interior meeting Q in the two-contact case, or whose target support meets Q in the cycle case. This loses at most \(2|Q|\) in all. Each surviving approach, trimmed to begin at its last S site, enters one component V of \(G-R\) through its sole attachment v in R. Use the portion from the start to v, which stays in R since a simple path cannot make an excursion to a one-attachment component. The attachments v, and hence these V, are all distinct by disjointness of the approaches. Each V contains the designated site of its approach.

Each V has another exterior neighbor in H by 2-connectivity, necessarily in Q. There is a simple path from v through its designated site to **some** Q label with open part in V. To verify this, merge its Q labels to a single site q, keep the real incidences to v, suppress parallel edges and add \(vq\). The graph is 2-connected. Deleting either label leaves connected V attached to the other. After an interior deletion every remaining part still sees a label, by 2-connectivity of H. A two-fan to the two labels from the designated site gives the path. Lift the actual last edge to its Q label. Prepending the retained approach produces an arm. The arms are disjoint except at possible common ends in Q, since their initial parts are disjoint in R and their later parts are in the distinct V.

The perfect disjointness of the initial S contacts survives. A possible Q site on S counts as an on-cycle hub. It cannot be used as an off-cycle hub while retaining both possible closing arcs.

## 5. Restoring the simultaneous choices

For each direct path in the first case of §4 choose one of its visited designated sites. For each arm in the second case use its specified site. The selected targets are distinct by disjointness away from the hubs, and no target interior of the selected two-contact type or closed support of the selected cycle type meets a hub.

* In the two-contact family every selected path visiting the specified open interior enters and leaves at the two different contacts. It cannot do this in multiple visits by simplicity. Its ends lie outside that open interior. Insert the supplied through path between those same two contacts. No other selected path can have met this open interior, since it too would then have used both contacts, contrary to sharing at most one site. This reasoning also shows a contact of one selected target cannot belong to another selected open interior. Therefore even if the contacts of two chosen targets coincide at the same hub, all claimed choices preserve disjointness elsewhere.
* In the cycle family a selected path through f meets both ports of the copy containing f, since both of its ends are outside the target support. Its first and last visits to the full support are distinct sites, neither in the open part of any selected copy by the full stars there. Thus they are on its base cycle. One of the two arcs between those visits contains at least r complete selected traversals, because the cut sites are outside the open traversals. Use this arc in place of everything between the visits. The portions outside it have no other support sites. In either orientation the selected traversals retain their common ordered type. To preserve disjointness between paths, first join two paths by a conflict if either original path meets the other's selected support. The support of one path meets at most D other paths because it misses the hubs. This gives a directed graph of outdegree at most D and hence an independent set of size at least a \(1/(2D+1)\) fraction by the average-degree bound, valid on every sublist. Restrict to that set before substituting. The selected supports are themselves disjoint by their original packing.

The first branch of §4 keeps at least \(p/d_0\) paths. In the hub branch at least \((k-2|Q|)/d_0\) arms survive. Dropping at most one per hub, if necessary, still leaves at least
\[
                (k-2|Q|)/d_0-|Q|
                          \ \ge\ k/(2d_0),
\]
because \(|Q|\le2p<k/(10d_0)\). We may keep either the on-S or the off-S hubs with at least half the arms. If the first alternative of §1 has sublinear maximum then \(p=o(m)\) by the direct-path part of this same argument. Hence Q is sublinear in that case. Pairing uses the actual common hub exactly once. This completes the theorem.

## 6. Cost at the enclosing order

Use the path exponent \(\delta\) from §2 and \(P=1/(1-\delta)\). For each retained path or arm i write \(p_i\) for its greatest price using the fixed exterior and the indicated r copies. For any sublist I with \(l=|I|>0\),
\[
                  \boxed{\displaystyle
           \sum_{i\in I} p_i
                        \ll n^{1-\delta}(1+z+l)^\delta.}         \tag{1}
\]
Choose the maximizing variants separately. In the arm case trim the final hub from each. This leaves \(p_i\) distinct sites on that path and the paths are disjoint. Apply uniform disjoint paths in H itself. For direct paths no trimming is needed. The same sum estimate for full supports uses the additional charge \(rD_*l\). In particular a linear subfamily has
\[
                            p_i=O_r((n/m)^{1-\delta}).
\]
The count of prices exceeding a cutoff L is \(O_r(1+z+n L^{-P})\). Neither estimate identifies the fraction of the whole price paid by the bounded copies. The menu has cardinality at least \(r+1\), possibly a vanishing fraction of \(p_i\).

There is a useful localized version for **a single prescribed cycle**. Take any set \(U\supseteq S\) in the same 2-connected H, and put \(B=\partial_H U\). Assume \(|B|+z=o(m)\). The alternatives of §1 have realizations in \(H[U\cup B]\), and the order n in (1) can be replaced by \(|U|+|B|\) if z is replaced by \(z+|B|\). There is no requirement that the induced graph be 2-connected.

Keep the two original target families in H. In §3 ask for approaches in \(H[U]\) to designated sites there. For a hypothetical sublinear cut add B to the hitting set and use only the components of its complement meeting the surviving S sites. All these components stay inside U, and the same proof works in their closure since \(|B|=o(m)\). This gives linearly many disjoint approaches in U. Discard those whose selected two-contact open interiors or closed cycle supports meet B, at most \(|B|\), and use only the remaining designated sites for §4. By connectivity each such interior or support lies in U, allowing a two-contact port itself in B. Run §4 on \(H[U]\) and add B to Q when taking the exterior of a hanging component. The fan proof uses 2-connectivity of H since every exterior site of such a component is still v or in the enlarged Q. The added \(|B|=o(m)\) is absorbed by taking a slightly smaller lower coefficient. All replacements stay inside the closure. In particular every paired arm still lies on a genuine simple cycle in the closure, as does every direct path, by §1. For on-S hubs use single arms. Each trimmed path therefore belongs to a nonbridge block of this closure, enough for the disjoint path estimate there. This proves the local claim.

See [logarithmic approaches](radial_near_arms.md) for a sharper menu guarantee in the sparse-transversal alternative with one switch. The [finite controls](radial_packet_check.py) and [receipt](radial_packet_check.txt) cover both notes. They check 3,574 return cores, 2,316 actual fan arms, hub pairs of both kinds, 8,652 simultaneous switch assignments and 10,415 residual-flow frontier comparisons. These are finite geometry checks and do not evaluate the asymptotic constants. Run `python -B radial_packet_check.py`.
