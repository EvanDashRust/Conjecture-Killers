# A physical price obstruction at a saturated set of contacts

**Route C, independent of the congestion inequalities.** Suppose [the connected detour estimate](DetourBridge.md#1-from-2-connected-to-connected-keeping-actual-lost-stars) holds in the true minimum H at every fixed ratio. Thus any connected physical subgraph with e genuinely exposed sites and terminal maximum at most R times its minimum has terminal minimum at most \(C_R(1+e)\). One route is BC-STRONG and D2, and a second is BC-RADIAL, D2 and the strict unit input. Count an omitted H star even if the surviving degree is large.

Take a set T of actual contacts, for instance the saturated labels in [JointMatching](JointMatching.md), or a set containing them and a selected collection of physical anchor paths. Consider disjoint connected interiors \(Z_i\) off T. In each keep its open edges and incidences to a list \(L_i\subseteq T\) of at least two real labels. Let \(z_i\) count the open sites losing any H incidence or originally defective. Split \(L_i\) into two nonempty classes, separately in each test. Use \(d_i,p_i\) for the minimum and maximum lengths of **proper transverse** paths, with open part nonempty in \(Z_i\), different end colors and no intermediate label. No contact degree is charged as a number of different labels.

**Theorem.** For every fixed \(R\ge1\) and real \(a>0\) there are finite \(C,A\) independent of the number of tests, number of labels and ambient order with
\[
   \boxed{\qquad
        \sum_{\substack{i:p_i\le R d_i\\d_i>A(1+z_i)}}d_i^a
                                                 \le C |T| .\qquad}       \tag{1}
\]
In particular in a full open component after deleting T, a prescribed division with \(p_i\le R d_i\) has \(d_i=O_{R,\epsilon}(1+|L_i|^\epsilon)\) for every fixed \(\epsilon>0\). On a growing polynomial distance scale such a division cannot have bounded ratio. This works for every division, even when the two supplied endpoints are not prescribed. The global maximum need not be at the shortest pair.

This strengthens the conclusion used from M/radial_cut_power.md in this conditional class. There the exceptional moment is for a failure to have a signed interval. Here the **entire family of bounded-ratio tests** at these separations pays the moment. The proof is a branching argument on true components. It does not use a congestion assumption, a small order at the separator, or an upper bound on the number of routes through a hub.

## 1. One generation

We use the central-ear transversal of [M/expander_cut_torso.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/expander_cut_torso.md), with the correction for ears meeting the rest of the rail, and the individual branch geometry in [M/expander_cut_many.md §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/expander_cut_many.md). The former uses the path cover of [Locke](https://www.sciencedirect.com/science/article/pii/0095895682900363) and the marked A-path transversal of [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230#page=3). These are geometric inputs. No dyadic cycle is claimed in the auxiliary graph with two contracted colors.

Drop i. Suppose \(p\le R d,\ d\) sufficiently large and \(z\le c_R d\), choosing \(c_R\) small. Take a shortest transverse path Q, with coordinates 0 through d. Let J consist of sites between coordinates \(d/4\) and \(3d/4\). Every route from J to a first label costs at least \(d/4\), by joining it to the Q tail to the opposite color and erasing loops. Every subpath of the ordinary part of Q is geodesic in Z.

There are at least \(\beta_R d\) disjoint paths in Z from J to ordinary neighbors of the label set, allowing cuts on both ends. Otherwise take a Menger cut F of order below \(\beta_R d\), keep the components of \(Z-F\) meeting \(J-F\), restore F with edges and take the connected component containing J. No retained site off F has a label neighbor. The first and last Q sites in this graph are at distance at least \(d/2-2\). All their simple routes extend by the disjoint original Q tails to transverse paths, giving maximum at most \(Rd\). There are at most \(z+|F|\) exposed sites. Connected detour at \(4R\) contradicts this when, for example, \(\beta_R\le1/(64C_{4R})\), \(c_R\le\beta_R/10\) and d is sufficiently large.

Trim the disjoint paths to their last J and first label-neighbor sites. On each mark its first ordinary site at Z-distance at least \(d/100\) from J. These sites exist and the marked-path transversal gives a set S of at most \(s_R=O_R(1)\) actual sites hitting every J-to-J ear through one of them. Drop the paths meeting S. In \(Z-S\) form the core of all paths between distinct surviving J sites, including the surviving sites themselves. Every omitted component in a component meeting J has one joint to this core. Otherwise two different contacts in the core have disjoint approaches to different J sites, proved by the two directions on their defining paths and Menger. The excursion through the omitted component would enlarge the core. A component containing just one surviving J site has the same assertion with that singleton core.

No chosen mark is in the core. Each surviving path therefore enters a separate private branch \(U_j\) at its own base \(v_j\) and stays there, since returning would repeat its joint. The base is at distance at most \(d/100\) from J, by choice of the first marked site. At most \(2(|S|+1)\) branches meet Q, by considering the surviving runs. Discard them and the at most z branches with any open loss. While an S site meets just one or two remaining branches, drop these, at cost at most \(2|S|\) further indices. By reducing \(c_R\) and increasing the threshold, there are at least \(\beta_R d/2\) disjoint branches left. Each has as contacts only its base, some sites of S and some original labels, including at least one original label. Its entire H star is kept at every open site.

All proper prices at these contacts are at most \(2p\). Indeed a route between two original labels, even of the same color or returning to the same label with no repeated edge, has cost at most \(2p\). Approach its open part from an opposite label and take both directions separately. Extend any S ends of a branch route through different other surviving branches to original labels. At a base use the original access in the core to its first Q site and then a Q tail avoiding the possible other S end. These extensions miss each other's interiors and the tested open set, since all selected branches miss Q and the core. This verifies the price cap on actual paths.

## 2. Forced branching and a real power on each last branch

Color the contacts of \(U_j\) as follows. Choose an empty gap of length at least \(d/(16(s_R+1))\) among the distances to J of its S contacts in \([d/16,d/8]\), adjoining both endpoints of the range. Use the base and all S sites on the low side as near contacts. Use the remaining S sites and the original labels as far contacts. The nearest opposite pair costs at least
\[
                 \rho_R d,\qquad \rho_R=1/(32(s_R+1)).
\]
For pairs of ordinary sites use the difference of distances to J. For a true label use the \(d/4\) distance bound. Its maximum is at most \(2Rd\) by §1. Thus **every** retained branch is a new test with zero open losses, with a fixed new ratio bound. We need no successful arms from a majority of the branches to recombine in the parent.

There is also a private power path per branch between different contacts in \(S\cup L\), allowing its own base internally. Indeed keep the base separate and fold all the other contacts to one site. A duplicate is a length-two path. Any new dyadic cycle opens to a genuine power path between two different true contacts, since the same-label case was already forbidden. The price is at most \(4p\), splitting at the base if used. If neither happens, the folded site has at most two incidences. Otherwise the base is the only possible low site, and pruning it if it is a leaf gives a forbidden smaller witness. The order guard is strict, since the branch misses Q, the extra sites number two, and d is large.

In this last case keep the unmerged branch with its base and any one incident original label y, dropping the at most one remaining incidence to a different nonbase contact. This is a genuine connected test with at most three exposed sites. The minimum from the base to y is at least \(d/4-d/100\), while the maximum is at most \(2p\). This contradicts connected detour at \(10R\) for sufficiently large d. Thus **every** branch gives the asserted power path. Any use of the base is private to that branch.

## 3. The shared-label count

Treat a sublist of t starting tests with \(D\le d_i<2D\) at once. Fix an integer \(l>a+1\). Repeat the construction through l generations, keeping exactly \(\lfloor c_j D\rfloor\) children at step j per parent for sufficiently small fixed positive \(c_j\). This is possible by §2, since the lower and upper price multipliers at every fixed depth are constants. Choose A at the start large enough for all l steps. There are \(\Theta(tD^l)\) final branches. Their open parts and used bases are disjoint. The labels in the final power projection are in the original T, the S sets through the last parents, and the **earlier** bases, not the newly used final bases. Their number is at most
\[
                         |T|+O_l(tD^{l-1}).
\]
All final witnesses avoid this label universe internally. S sites of different parents and earlier bases may repeat as actual labels without being counted as different names.

At each power the projection is simple by doubling and dyadic-free by equal-length lifts through private interiors. Its order is strictly less than N if there is a witness, since an open site is omitted. Thus it is 2-degenerate. At \(O_{l,R}(\log(2D))\) powers through the final upper cap the comparison gives
\[
                tD^l\ll_{l,R}(|T|+tD^{l-1})\log(2D).
\]
Absorb the second term at large D. Summing the resulting bounds on \(t(2D)^a\) over doubling scales proves (1). No coefficient depends on N. The tree also proves a lower bound on the physical order of any individual bounded-ratio example, independently of its number of labels.

## 4. The actual saturation test

Take the saturated set T of a failed maximal packing, with at least two labels, and use all components of \(H-T\) separately. They all have at least two different contacts. At most one open site in total is defective. At any \(D\to\infty\), the number of components admitting **any** label division whose minimum is at least D and whose maximum is at most R times its own minimum is \(O_{R,a}(|T|/D^a)\), for every fixed a. Select one bad division per component and apply (1). Thus for \(|T|\le n,\ D\ge n^\epsilon\) there are none for large n. This is a physical test for **all choices made after observing the packing**.

For example let \(P_Z\) be the largest proper passage in one such component Z. At any fixed \(\eta,\epsilon>0\), join two of its labels if they admit a proper path of price at most
\[
                         \eta P_Z+C_{\eta,\epsilon}|T|^\epsilon .
\]
The resulting graph on its labels is connected. Otherwise use the missing cut, whose shortest crossing violates the individual consequence of (1) at \(R=\max(1,1/\eta)\). This graph is a list of separate real paths. It cannot be used as a virtual clique of independent turns.

The remaining difficulty is significant. A price-\(\le R_0\) mixed witness for each of many requests is not an upper bound on **all** proper prices in its component. Nor does a small minimum on a cut force many independent crossings through it. Consequently (1) eliminates polynomial-distance bounded-ratio chambers at saturated sites but supplies no estimate on the load exponent of a single high-ratio chamber.
