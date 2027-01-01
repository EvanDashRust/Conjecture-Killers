# Divergence of the deficit divided by expansion at the improved exponent

1 January 2027 UTC. This combines [the rank and cost proof](expander_multiscale.md) with [the common-label exit argument](../wide_escape.md#3-using-the-same-exit-in-either-direction) and [the marked local bound](../leaf_choices.md#2-marks-and-arbitrary-damage).

## 1. Result

Take any fixed \(a=1/(3-\sigma)\) with \(0<\sigma<2\delta\) as in [the expansion proof](expander_multiscale.md#1-setting), and any fixed \(c>0\). On every growing sequence of 2-connected simple dyadic-free graphs X of order \(u\le2N\), with N the one-defect minimum, write d for the number of low sites and \(\alpha\) for any lower bound on vertex expansion satisfying \(\alpha\ge c u^{-a}\). Then
\[
               d=o(u)\qquad\Longrightarrow\qquad
                       \boxed{d/(\alpha u)\longrightarrow\infty .}  \tag{1}
\]
The same holds with a 2-connected block of order at least \(\beta u\) for any fixed \(\beta>0\). Equivalently, on 2-connected graphs, at fixed \(c,C>0\) there exist \(b>0\) and finite \(u_0\) such that \(u\ge u_0,\ \alpha\ge c u^{-a},\ d\le C\alpha u\) imply \(d\ge bu\). These are unevaluated thresholds. This is a statement within the given order guard and does not eliminate finite first failure.

Suppose (1) fails along a subsequence, say \(d\le C\alpha u\). By [the expansion upper bound](expander_multiscale.md#1-setting), \(\alpha\to0\). For \(t=\lceil1/\alpha\rceil\) we have \(d=O(u/t)\) and \(t=O_c(u^a)\). If \(t<u^{1/4}\), the [earlier escape proof](../third_escape.md#1-a-structural-conclusion-with-marks) applies directly, with \(t^3 L^4=o(u)\). That argument also works at \(u=2N\) since the only strict tests in it are on \(o(u)\) sites or on batches of size at most \(u/3+o(u)<N\). Thus assume \(t\ge u^{1/4}\) and use [the new structural proof](expander_multiscale.md#7-bounded-modulus-and-the-structural-conclusion). By its matching charge (11), H stays bounded by a fixed h. Use its bounded-H conclusion for this h in the initial graph J of its return construction. Denote the anchor set by A, the omitted explicit and implicit sets by Q,U and the surviving neighbors of U by Z. The costs there give
\[
       q=|Q|=o(u/t),\qquad |U|=o(u),\qquad |Z|\le q/3.
\]

## 2. Paying for the anchors and for long groups

First \(|A|=o(u)\). Remove all Q and U, all exceptional anchors of the bounded-H conclusion, and both ends of every link with a marked site in its open part. The removed set D has order \(o(u)\). Each remaining component has at most one anchor. For fixed b at most \(u/b\) components have order greater than b, and at most d smaller ones contain a mark. Any remaining small component has at least two outside neighbors by 2-connectivity of X. Keep its edges to those neighbors and merge the neighbors to a single site. A duplicate gives a true path of price two between different removed sites. Otherwise the merger has degree at least two, all remaining sites are full, and the order is at most \(b+1<N\). A dyadic opens to a power path between two different removed sites. At each fixed power these paths project to a simple dyadic-free graph on D, hence there are at most \(2|D|\) by strict comparison. This costs \(o_b(u)\) components. Let b grow after the upper limit. The anchor bound follows.

Group the components of \(J-A\) by their one or two incident anchors. Each group has size at most \(8t\). Discard those meeting Z at total cost \(O(tq)=o(u)\). Also discard any group containing a simple path of at least \(r/2\) sites. The groups are disjoint, so by [the long path count (2)](expander_multiscale.md#2-individual-starts-and-long-disjoint-paths) this costs at most
\[
         O(tu/t^{1+\delta-\rho})=o(u)
\]
sites. In particular every approach through one retained group to an exterior label, staying inside a component of that group between its ends, has length at most r, and this remains true after any substitution with the same endpoints and group.

## 3. One actual omitted label and all residues

Call a remaining group rich if some component W contains a connected set V, full in X, with exactly two exterior neighbors in X and with genuine through prices covering every residue modulo H. The outside neighbors of V need not be in W. At most q groups are rich.

Here is the physical test. If W has two anchor contacts and some chosen site of V lies on an anchor-to-anchor through path in W with its incident edges, the path must traverse V between its two exterior neighbors. All substitutions are available. This contradicts the fixed anchor residue in J. Otherwise the site lies off the chain of blocks of the through paths, in a hanging component meeting the chain at one internal joint. The component sees only that joint and omitted sites in X. For W with one anchor take W itself and use the anchor for the joint.

A path from the joint to one **actual** omitted label through the chosen site, with interior in that component, exists by 2-connectivity of X. As in [the one-exit argument](../stable_escape.md#2-actual-exits-have-a-missing-phase), the completion on the component, the joint and the merged exits, adding their direct edge and dropping duplicates, is 2-connected. Both types of contact exist since the joint cannot separate the component in X. After deleting an interior site every remaining component still sees a contact, or that site separates it in X. After deleting a contact the connected interior still sees the other. A fan in this completion gives the required actual path on choosing its last incidence. The label is in Q, since the group avoided Z.

For a two-anchor group prepend either part of one through route through the joint, approaching from the desired pole. This gives both starting possibilities to the *same* actual label. The exterior endpoints are off V, so simplicity forces a whole traversal through V, and every substitution remains internal to W except for the original endpoints. At any two groups using the same label choose distinct, usable starts by [the two-link test](../two_links.md#1-a-finite-four-choice-theorem) or by the one-anchor test of [the return proof](expander_multiscale.md#5-returns-and-the-arithmetic). The approaches are disjoint off the label. Their combined actual price is at most \(2r\) and can represent any residue. Take a dyadic in the middle of the return range (8) there, for example in \([2^{-35}u/t,2^{-34}u/t]\). Choose the two approaches so the residual price to the dyadic has the prescribed anchor residue. It still lies in (8). The resulting simple return misses the entire chosen passage including the label even if that label lies in the larger stable graph. This gives a dyadic cycle, proving the claim.

## 4. Removing the last groups

The rich groups cost \(O(qt)=o(u)\). Partition the remaining components into at most four batches, each of size at most \(u/3\), possible since each component has \(O(t)=o(u)\) sites. Augment each by A, Q and U, a total of \(o(u)\) sites, and take the induced graph on this augmented set. Each test has order \(u/3+o(u)<N\) or smaller. Mark all added sites and every old low site. Every unmarked star is intact. Every connected full two-contact set avoiding the marks lies in a nonrich component, and hence has fewer than \(h-1\) independent unit changes on a real traversal. By [the local marked bound](../leaf_choices.md#2-marks-and-arbitrary-damage) each augmented graph has order \(O_h(1+|A|+|Q|+|U|+d)=o(u)\). This contradicts retention of \(u-o(u)\) sites.

For the variant with one block B of size at least \(\beta u\), assume failure as in §1 and \(t\to\infty,\ t=O(u^a)\). Components off B attach at single joints. Their union at any fixed joint has order at most t by expansion. Indeed the side containing B minus the joint has order at least \(\beta u-1>t\), so only the opposite side can have order at most half. Every nonempty such union contains a low site by the sole-joint order test. Thus the number of low sites of B is at most d. The expansion of B is at least \(1/(2t)\) by adjoining hanging groups at a tested set and using the complement off its boundary if necessary, as in [the block argument](expander_power.md#5-removing-the-block-assumption). Applying the 2-connected result to B contradicts \(d=O(u/t)\). This proves the variant.
