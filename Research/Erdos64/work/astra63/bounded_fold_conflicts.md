# A narrow through graph with bounded packing of conflicting label paths

31 December 2026 UTC. Written extension of [narrow decorations](narrow_decorations.md) and [the last-edge assertion](linear_terminal_unbounded.md#4-a-consequence-of-narrow-service-at-the-actual-last-edge). A single large fold can fail. The control below pays for this failure at the **few common poles** of minimal failed blocks. It keeps a separate exponential-price alternative.

## 1. Assumptions and conclusion

Use a connected finite simple through graph F, the union of paths between two specified distinct ends, with true bare terminal lengths between \(b-h\) and b. At most k internal sites are marked, and \(b\to\infty,\ h+k=o(b)\). At every other internal bivalent there is one private decoration from the site to outside labels in L. It may be a direct edge, or a connected open interior with its incidences to that site and to a nonempty subset of L. Each such interior is full, meaning all its sites have degree at least three with these incidences counted. These interiors are mutually disjoint and miss F and L. Each decoration meets F only at its own site. The true union is simple and dyadic-free. Assume all one-vertex mergers below that give a simple graph have order strictly under the one-defect comparison N; in particular it suffices for the full graph with all labels collapsed to have order below N, counting even a formal collapse with duplicates for this size test.

Call a **conflict** a path of power length at least two between different labels, with open interior missing L. Assume a family of conflicts with disjoint open interiors has size at most a fixed integer q, with endpoints allowed to repeat. In addition L is partitioned into at most a fixed number r of classes, with no conflict whose ends lie in one class. The application has \(r=2\).

On restriction to a subsequence there are two alternatives:

1. There is an actual terminal passage P of F, of length \(t\in[b-h,b]\), with \(\Omega(b)\) distinct internal stations carrying power arms. These are private outside their label ends, meeting P only at their own stations. Each uses a last decorating passage to its **actual** label of length \(\Omega(b)\). At those same ends it has a unit step and a diameter at least a fixed fraction of its own maximum, with the prefix option of [the last-edge argument](linear_terminal_unbounded.md#4-a-consequence-of-narrow-service-at-the-actual-last-edge). The last decorations used here individually permit a dyadic-free simple merger of their own labels.
2. There is a single physical site v of F with \(\Omega(b)\) paths from v to outside labels at **distinct power prices**, each avoiding all other labels, with interiors pairwise disjoint and with distinct edges. In particular a price of at least \(2^{\Omega(b)}\) occurs.

An isolated split requiring a large price elsewhere cannot be charged as a large actual last passage in the first alternative. We prove the latter assertion directly.

## 2. Preparing a splitting tree

If an individual decoration fails on identifying its label ends, a duplicate or new dyadic opens to a conflict in that decoration including possibly its base. These conflicts have disjoint open interiors, so mark at most q more sites and omit their decorations. Keep all the other decorations in full.

Use the [bare rail splitting proof](narrow_decorations.md#2-a-path-with-near-total-service) with weight \(w_U=12h_U+k_U\), retaining all choices in a finite decision tree for the moment. Start on all nonbridge blocks of F, using their two chain contacts as poles. Stop at a positive-weight U when \(b_U\le100w_U\). At a split take the two jointly longest distinct disjoint-interior pole paths and their through sides V,W with the usual new marks. The estimates in [the spread split](folded_spread.md#2-the-decomposition-and-what-it-costs) use no exterior merger:
\[
  T_U=2b_U-b_V-b_W,\quad
  h_V+h_W\le 2h_U-T_U,\qquad k_V+k_W\le k_U+6T_U.
\]
Use this same bare split at weight zero. All terminal paths there are exact and two disjoint ones exist; their common length is at least three by simplicity and square exclusion. Thus \(T_U=0\). No assumption that the poles are already bivalent is being made. A free split is one with \(k_U+T_U=0\). All new internal sites retain their bare stars at a free split, in the sense that an interior site of either through side keeps its incident bare edges; the split has no internal rung contacts.

Each free side has at least two internal bare bivalents. For positive weight this is the [undecorated bound](folded_spread.md#3-a-free-split-and-its-leads) applied to the side with maximum \(b_U>1200h_U\) and spread at most \(h_U\). At weight zero a path has this many, and otherwise use a nonbridge chain block. With fewer than two internal bivalents there, [the spare unit theorem](spare_unit.md) would vary its passage and hence the side. These unit tests concern the original dyadic-free graph with no merged labels. Every such internal bivalent of a free side has its original decoration.

At any node U call it bad if its bare block and the retained decorations based at its strictly internal sites admit a conflict. This includes the possibility of a witness using a pole of U. Otherwise call the node good. At a **good free** node the usual merger to a common exterior is simple and dyadic-free. The two sides supply at least four internal bivalent decorations in total, so the merged exterior is full. Both poles of the block must be bivalent in the block by the one-defect comparison, since the unmarked internal stars are all full with their decorations. Thus each through side has a single incidence at each pole. All the ordinary free-split power offers in [narrow decorations §2](narrow_decorations.md#2-a-path-with-near-total-service) are available here, with the last physical edge specifying a true label. They do not visit the other pole internally.

## 3. Bad blocks and the pole obstruction

The tree includes both sides and all their nonbridge subblocks, regardless of future choices. It is finite by strict decrease in the order of the split blocks. At incomparable nodes the bare supports can intersect only at poles of both nodes. Indeed the first separation of their histories is either at two sides sharing only their poles or at members of one block chain sharing at most a joint. An original end of a through network cannot become a strictly internal site of a descendant block. Decorations at strictly internal sites therefore do not introduce extra intersections apart from label ends.

Take all bad nodes having no bad descendant. In this antichain keep a maximal collection with pairwise disjoint closed bare supports. It has size at most q, by one conflict per node. Let H contain both poles of each kept node. Every unkept node of this antichain meets H, by maximality and the intersection rule. Every bad node contains such a minimal bad node, hence meets H. In particular
\[
                       |H|\le 2q .
\]

Realize the fair choices as in the cited splitting proof. For each \(v\in H\) the expected number of visited nodes having v **strictly inside** is at most two: v can be interior at only one starting block, and from a visited interior occurrence at most one side and one following block retain it as interior. Once it is lost or becomes an end it cannot recur as an interior site. Meanwhile the expected total of stopped weights, marks at chain joints and \(k_U/2+3T_U\) at visited splits is \(O(h+k+q)=o(b)\) by the original averaging proof. Choose a realization where the sum of these charges and the interior-occurrence counts is \(o(b)\). Use its actual terminal path P. The nonfree splits, stops, marks and bad nodes with an interior H site exempt only \(o(b)\) positions, since a stopped path has length at most 100 times its weight, and other splits need only exempt their poles.

A bad free split not counted in that loss has a pole \(v\in H\). For a fixed v consider all the **different** opposite poles u of such visited splits, choosing one split for each. In each chosen split take just the unused side with its internal bivalent decorations. The side interiors are disjoint even under nesting, and they miss the realized P except at their poles. Identify v **together with all exterior labels of this side**. There is no direct edge from a decorated base at v, since only decorations of strictly internal sites are taken. Nor is there a direct \(v,u\) edge in the side, since its minimum through length exceeds one. The merged degree is at least three unless a duplicate occurs. After pruning u if a leaf, the merged degree is still at least three and there is at most one bivalent. Thus a duplicate or the forced dyadic gives either

* a conflict between two labels avoiding v, or
* a power arm from v to one label with no other visit to a label, of length at least two.

In either case the path can use u. This costs no disjointness, since the opposite poles were chosen distinct. The first case occurs at most q times. In the second case any two equal powers to labels in one class are impossible. For equal labels they close a doubled power. For different labels in that class they form a conflict through v of twice the given power. Hence there are at most r occurrences per power, with no upper bound needed on the powers. If linearly many opposite poles survive at some v we have alternative 2. Otherwise the remaining bad free splits cost just \(o(b)\) **different** P sites in total, since H has bounded size and arbitrarily many uses of one fixed pair of poles still cost just those poles.

## 4. A fixed number of cuts on the price line

Away from the \(o(b)\) exceptional positions just obtained, use each unmarked bivalent's own decoration or the usual spare offers at good free poles. The same coverage argument as in [narrow decorations §2](narrow_decorations.md#2-a-path-with-near-total-service) applies. We have actual arms at all but \(o(t)\) positions of P. They are private off P and the labels except for a possible matching of pairs served by the same unused side. A power can be one or two. Fix one such witness at each served position.

Consider all pairs outside that matching whose two prices and intervening P distance sum to a power. They cannot have equal labels; at different labels the two arms and the P segment give a conflict. Look at their closed P spans. In a disjoint collection of such spans, each span can conflict with at most two others through the matching of unused sides. Thus at least a third of that collection yields conflicts with mutually disjoint open interiors, and there are at most \(3q\) disjoint spans. Stab all these spans with at most \(3q\) sites. Drop the hit positions and cut P there.

Put \(B_0=\lfloor t/(100(3q+1))\rfloor\) and take the least dyadic S strictly above \(2B_0\). On each surviving piece place the two images \(i+a,\ i-a+S\) at all positions having assigned power \(a\le B_0\). Collisions between different positions are possible only in the matching, since all other power conflicts were stabbed. At most one of the four images in a matched pair is lost. For completeness, mixed signs can collide only in one order, an equal-sign collision in either sign requires distance \(|a-a'|\), and equality of that distance to \(S-a-a'\) would give \(S=2\max(a,a')\). Both equal signs cannot collide at different positions. Thus the number of these low positions is at most
\[
                \tfrac23(t+1+(3q+1)S),
\]
strictly below t by a fixed fraction. We retain \(\Omega_q(t)\) stations with power above \(B_0\), thinning the matching to at most one station from any one unused side.

## 5. Actual last prices

Assume alternative 1 fails, passing to a denying sequence. If at a positive fraction of the retained stations the chosen **actual price** of the final decorating part is a fixed fraction of t, the [last-edge proof](linear_terminal_unbounded.md#4-a-consequence-of-narrow-service-at-the-actual-last-edge) applies separately in each of the successful individual decorations. Restoring the selected last edge keeps the actual endpoint. The spare unit and two-terminal count tests there apply to those individual simple folds. The shorter approach to a base inside an unused side uses only that side by its through property. Thus this gives alternative 1.

Otherwise retain a linear family with those last actual prices uniformly \(o(t)\). Use [narrow decorations §§3–5](narrow_decorations.md#3-shortening-high-spokes) with lower power bound \(c_q t\) in place of \(t/100\). The only use of the global one-apex prohibition to be changed here is its **last** step. Indeed the bare prefix length bound \(4D^2\) on an unused side of maximum D and the fixed-modulus prefix shortening are inside the bare side, with the last decoration and its chosen actual passage fixed. The lower power bound gives \(D=\Omega_q(\sqrt t)\). The nesting and simultaneous savings estimates apply to the good free splits alone. At each good free node its unused side has the required true maximum and its chosen side starts and ends with compulsory leads. At intervening bad or paid nodes it suffices that any disjoint descendant passages inside the chosen side can be made together. An ancestor maximum still bounds the sum of their maxima and the remaining fixed portions. Thus one has the nested list (4) of the cited proof,
\[
          w\gtrsim_q\sqrt t,\quad w^2/D\to\infty,\quad
          cD\le b_i\le D=O(t),\quad b_{\rm first}-b_{\rm last}=O_q(w),
\]
with strictly nested pole pairs along P and stations at their left ends. Here w is the list size and D its scale.

Split this list into \(q+1\) consecutive sublists of as equal sizes as possible. Each satisfies those same estimates up to fixed factors. In each, apply the [bounded-step gains and final residue test](narrow_decorations.md#5-actual-gains-and-closing-a-power), including its two shortened end arms at the original last transits. The arms go to their actual labels, never a label inside an unused side. The test uses only the segment of the left rail between the extreme left poles in that sublist, the corresponding right segment, and the unused sides with their last decorations in this sublist. The two end arms avoid their own opposite poles. The choices from separate sublists therefore have disjoint supports off the exterior labels: the two rail segments are disjoint across sublists and every used off-rail part is private to its own split. Equal end labels would give a genuine dyadic. Hence each sublist gives a conflict at its two different labels. This yields \(q+1\) conflicts with disjoint open interiors, impossible.

This proves the alternatives. Every use of an auxiliary merger either has its own successful comparison or explicitly gives an opening paid by the argument. A bounded number of *disjoint* conflicts was used; the proof does not assume a bounded vertex transversal in the original graph.
