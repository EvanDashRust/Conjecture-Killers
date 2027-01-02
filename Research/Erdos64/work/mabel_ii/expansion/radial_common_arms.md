# Cheap actual exits from large private parts at shared labels

2 January 2027 UTC. This replaces a particular use of the unrestricted path cap in [the terminal concentration proof §6](radial_path_rate.md#6-concentration-actual-expansion-and-boundary-size). The large component can have arbitrarily long paths with a free end. We find a short adjustable passage at **one designated anchor** by growing many components simultaneously. Their internal incidences to outside labels have no multiplicative charge in the argument.

## 1. Geometry and conclusion

Use X simple, dyadic-free and 2-connected with order \(n\le2N\) and z sites below degree three, under strict numerical comparison. Let \(\tau_s\) be the binary codimension of the span of cycles of length through s in X, \(s\ge3\). Require the [bounded private network lemma](finite_private.md#1-local-lemma) at a fixed positive integer k.

Let Q be an actual deleted list. In one component of \(X-Q\) use a simple 3-connected skeleton T on anchor sites with private two-contact expansions, as in [the majority geometry](expander_terminal_majority.md#2-geometry-with-terminal-weights). Use any family of disjoint connected open groups \(W_i\) with the following properties.

* Each has its own anchor contacts, one anchor or the two different ends of a link. All its other exterior contacts in X are in Q. Pick either anchor as the specified \(a_i\). Each anchor contact sees the group.
* No two open groups are adjacent. Each T edge can be realized between its anchors by an ordinary route avoiding the open groups other than those at that edge. The open groups contain no anchors and one-anchor groups are avoided in every link realization. There can be several groups at one pair or one anchor. At a two-anchor group W both contacts can be used on a through passage.
* Keep every X incidence meeting each tested open group. No edge between contacts is included in its test.

For \(K\ge1\) there are constants C depending only on k and the stated local inputs with this conclusion. Apart from
\[
                        O_k\big(1+|Q|+\tau_s+z/K\big)             \tag{1}
\]
groups, every group with more than \(C K\) open sites has a proper passage from \(a_i\) to another label, at cost through
\[
                             R=C' s(K+\ln(2n)),
\]
carrying k independent unit changes in a fixed bounded private network open inside the group. At one anchor the other label is a genuine member of Q. At two anchors it might be the other anchor. All choices herein are on one actual passage with fixed ends. There is no assertion of a short passage to a **specified** second label.

In particular if any group is known to give a complete residue list modulo \(k+1\) between \(a_i\) and some single other label, then except for (1) groups it does so at one pair through R. Indeed a small group has no price above its open order plus one. This final implication needs no bound on the order of a rich group before the test.

## 2. An initial short passage

If a group has no proper passage from the specified \(a_i\) to any other label through s, the parity of its incidences at \(a_i\) vanishes on all s-short cycles of X. Indeed a cycle with odd parity at this site gives a passage to a different exterior label at its next exit. Use these coordinates simultaneously over all f failures. We show
\[
                                  f\le3(|Q|+\tau_s).
\]
A linear dependence on the full cycle space is a binary cut, since along a spanning tree one can propagate site values and the cycle conditions fix all other edge differences. Give all failed groups their own coefficients. A realizing potential is constant inside each failed group and has no change except at the indicated anchor incidences. All other contacts of that group have the same potential as its open sites. There is some other contact, since otherwise a single vertex deletion would disconnect X.

Let b be the number of different T links at two-anchor failures, and c the number of components of T after those links are dropped. The potential on the anchors is constant in each of these components by the surviving physical connections. If c exceeds one, 3-edge-connectivity of T gives \(3c\le2b\) by counting the outgoing edges. Thus \(c-1\le2f/3\) also when \(c=1\). With one anchor potential normalized to zero, all coefficients are determined by these \(c-1\) anchor values and the at most \(|Q|\) values of the extra labels. Other components outside the test contribute no freedom in the coefficients. Consequently the rank of the coordinates on the cycle space is at least \(f/3-|Q|\), proving the claim since they annihilate the short span.

## 3. Keeping the specified anchor while sharing the rank charge

After that discard classify a group by the other label of one initial s-short witness. Work separately in the two classes.

* When the other label is in Q, the union of all initial witnesses has at most \(|Q|\) connected components, even for a sublist.
* When the other label is another anchor, the initial paths themselves connect the two anchor ends. Given any sublist add, **for the rank calculation only**, one actual realizing path for every T edge not already represented by that sublist. These paths avoid the tested open parts. The resulting union is connected.

In each tested group grow the initial witness in rounds. Every included edge has a proper witness from its specified \(a_i\) to another actual label of that group, of length at most \((j+1)s\) after j rounds. At a missing incidence at a reached ordinary site v, whenever an s-short mixed turn with an old edge f and a new edge exists, choose one. Follow that cycle from v through the new edge until the next hit of the old witness at f or of any exterior label. A stop before returning to v exists by the old-edge contact. At a hit of the old witness replace the section between v and that hit. This includes hitting \(a_i\) itself, in which case replace the initial section. At a new label retain the approach from \(a_i\) in the old witness and follow the new portion from v. The resulting passage is simple and proper in each case and contains the whole added portion. Add these simultaneously using previous-round witnesses only. No passage was made with a temporary label.

Write D for the number of ordinary sites across this class with a missing incidence at a given stage. At least
\[
                           D/2-|Q|-1-\tau_s                       \tag{2}
\]
have an available mixed turn. Here is the subset check on [the frontier rank argument](expander_front_rank.md#1-lower-bound-for-any-edge-wave). Use the union graph F with the rank-only additions when indicated, so \(c(F)\le|Q|+1\). The new edges added in rounds never increase the number of components. Take the parity coordinates of the present F incidences at just the D sites. Those present edges are unchanged by the rank-only additions.

In a dependence viewed as a cut, the potential at F sites equals the coefficient there plus a constant on each F component, with unselected coefficients zero. The potential is constant along edges outside F. Every component of these other edges incident to one of the D sites meets at least two F sites: if it meets only that one, deleting that joint disconnects X, and a single loop is impossible. At most \(D/2\) such classes consist entirely of the selected sites, and all the other relevant class values are fixed by the F-component constants. Thus the space of dependencies has dimension at most \(D/2+c(F)\), proving (2) after losing \(\tau_s\) on the short span. Each available turn contributes a new ordinary incidence, at worst counted twice.

## 4. Even the early growth is affordable

For a contradiction take a list of l failures in one class, all of order above \(C K\), with
\[
                        l> C_0(1+|Q|+\tau_s+z/K).
\]
Take \(C_0\) large and C large in terms of the private test. Write w for the total reached ordinary order, and e for the number of edges actually in the waves, omitting the rank-only additions. The count of labels is at most \(|Q|+2l\). Thus \(e\le C_2(w+l)\) by hereditary linear sparsity on actual edges. Use all these labels, original losses and all D missing-star sites as marks for the bounded private test on the joint wave.

If \(w\ge C_3(l+z)\), the test succeeds unless \(D\gtrsim_k w\), for a sufficiently large fixed \(C_3\). At success the unmarked open network is wholly in a single group. Use a witness at an open incidence; it traverses that network between its two contacts, since its label ends are marked. All k changes are therefore available with the fixed ends at bounded additional cost. Otherwise (2) gives a fixed multiplicative edge increase, available for only \(O_k(\ln(2n))\) consecutive rounds.

Before this threshold, at least half the groups have not reached their entire ordinary set since \(w<C_3(l+z)\le 2 C_3 K l\) and one may take \(C>4C_3\). Each such group has a missing ordinary star by connectedness, so \(D\ge l/2\). Hence (2) supplies \(\gtrsim l\) new edges per round. This earlier stage lasts only \(O_k(K)\) rounds by the same upper bound on e before the threshold. Thus the successful witness costs at most \(C' s(K+\ln(2n))\), including its final choice. This contradicts the definition of the list.

## 5. The terminal-scale use

Let h be a polynomial-sized retained terminal list as in [the path-rate test](radial_path_rate.md#1-a-lower-requirement-on-paths-and-the-upper-rate), \(n=h^{O(1)}\), \(z=O(h)\). For any small fixed \(0<\epsilon<1/4\) use \(s=\lceil h^\epsilon\rceil\), \(K=h^\epsilon\). Then by [the global fixed-power rank estimate](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) at a sufficiently high fixed exponent,
\[
                 \tau_s\ll h^{1-\epsilon}\ln(2n)+1.
\]
With \(|Q|=O(h/\ln^7(2n))\), only \(O(h/\ln^7(2n))\) groups are exceptional. At a bounded stabilized modulus H use \(k\ge H-1\), fixed, to obtain full residues at price \(O_H(h^{2\epsilon})\) from the specified anchor of each remaining large or rich group. If the available crossing test is specifically to a genuine deleted label, a passage to the second anchor does not pay it. In applications where all-residue anchor-to-anchor passages already contradict the stable rule, this first possibility is of course absent.

In particular this supplies short actual arms to repeated labels for [the last component grouping step](expander_terminal_majority.md#7-a-substitute-at-the-actual-small-order). The proof does not bound arbitrary paths in a private link, guarantee the earlier short simultaneous exits, or resolve the growing-modulus arming step.

If the stopping rule excludes all pairs of these offers from **different groups and distinct** usable starts at one common label, only \(O(|Q|)\) different source anchors can occur among the nonexceptional offers. Indeed a label used by two groups can have just one start over all uses. A label used by only one group has at most two starts. One may therefore pay the source anchors themselves, rather than require that a different entrance to a group still uses the identical last label. This is sufficient to discard each such connected private group by its saved source together with its other pole when the other pole also has an offer, or to discard the saved sources alone for the one-anchor stage.

[The joint finite controls](radial_common_arms_check.py) and [receipt](radial_common_arms_check.txt) check full cycle-space ranks on simultaneous private passages, restricted frontier coordinates, and root prefixes through a marked edge. The fixtures address these graph identities independently of the asymptotic price assumptions.
