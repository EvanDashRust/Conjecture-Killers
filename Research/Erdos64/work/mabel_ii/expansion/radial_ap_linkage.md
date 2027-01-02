# Marginal rank at a narrow terminal with a compact anchor

2 January 2027 UTC. We apply [the label reduction](radial_ap_label.md) to a possible third-rank obstruction inside a **narrow ordinary child**. Its two previous routes may have polynomial size. The outputs have the original exponent to arbitrarily small fixed loss. We distinguish this from assuming every finite distance after every subpower deletion stays subpower.

## 1. Test and conclusion

Let X be a true 2-connected simple physical block satisfying the angular inputs of [the price conclusion](radial_time_menus.md#1-statement-and-inputs), including the rank, bisection, private-set, numerical and service inputs. A strict-order ordinary block of the [two-color reduction](shared_rank_colors.md#2-a-single-ordinary-block-and-the-two-ending-colors) is allowed. Take a genuine two-terminal network F in X at x,b with no exterior except at those poles, completed by one formal marker xb. Its terminal menu through \(D\ge n^a\), at fixed \(a>0\), has no sublist of increasing prices with increments at most g and span at least \(k=n^{o(1)}\). It suffices that this hold **separately** in each color determined by the actual last incidence. This is the [stronger input inherited from the turn](radial_turn_gcd.md). Write n for the original order bound and take \(D\le n\). Constants g are fixed large enough for the comparison of [the label reduction §5](radial_ap_label.md#5-supported-descent-with-blocked-and-actual-labels-separated).

Keep a subpower support K in F, 2-connected with the marker, containing x,b and two further or coincident specified sites a,d, distinct from each other and nonadjacent in the completion. In particular K is connected in X without the formal edge. In the physical F with its marker at cost one, let \(M_j\) be the optimum total length at rank j between a,d. Suppose there are three internally disjoint paths and
\[
                              M_3\ge D^{1-o(1)}.               \tag{1}
\]
Then, after passing to a subsequence, we obtain one of the following.

* X itself has a connected set of subpower order giving an angular geodesic of length at least \(D^{1-o(1)}\).
* There are \(D^{1-o(1)}\) genuine final pieces inside the test with maxima at least \(D^{1-o(1)}\), disjoint except at their actual last labels, with the same increasing-sequence denial at each true last label through \(D/8\). Their other properties, including the individual strict comparisons, are those of [the supported alternative](radial_ap_label.md#5-supported-descent-with-blocked-and-actual-labels-separated).

A connected set in the first alternative is in the actual ambient graph X relative to which the puncture test is made. It is not a claim about projecting a geodesic through a formal marker. On the stated hypotheses one can instead obtain the true private pieces **in X** from the first alternative by [the activated turn argument](radial_turn_gcd.md#1-true-prices-at-one-label). Their test cap is then the near-linear first-kind cap of that argument.

## 2. A small first path and large second cost

The first cost is subpower via K. If \(M_2\ge D^{1-o(1)}\) on a subsequence, the [marginal geodesic observation](shared_rank_three.md#2-a-path-equal-to-its-own-distance) gives a path Q of length at least \(M_2/2\), geodesic in the completion after deleting a subpower number of sites of an optimal first route. This route and Q are ambiently close to K by [the centered-subarc calculation](radial_time_dual.md#5-physical-location-in-the-ambient-graph) using x,b as guards. It suffices to use K itself for the connected set in that argument, with no extra guards. Split Q at x,b and remove the formal edge, retaining a long real portion with those sites excluded. It is geodesic in X after the same further losses and deleting x,b, since a departure from F must hit a pole. The ends were originally at subpower distance in X through K. Thus the [finite puncture lemma](puncture_local.md#1-a-finite-metric-statement) gives the first alternative.

Otherwise pass to a fixed \(\eta>0\) with \(M_2\le D^{1-\eta}\). This is only a power saving. In particular deletion of the whole two-linkage does not directly qualify for the preceding argument.

## 3. Bracket the moving prefix

Fix \(0<\epsilon<\eta/10\), and put
\[
                h=\lfloor D^{1-\epsilon}\rfloor,\qquad
                l=\lfloor D^{1-2\epsilon}\rfloor,\qquad
                L=\lfloor D^{1-3\epsilon/2}\rfloor .
\]
Then \(M_2=o(l),\ l=o(L)\), and \(M_3>12h\). Apply [the prescribed-scale lemma](radial_time_dual.md#1-data-and-conclusion) using successive optimum augmentations from rank one. All the old and new physical sites and short connectors have subpower X distance to K, by the same calculation as in §2. In its first outcome, split at the two guard sites and remove the at most two extra losses. A real remaining subarc of length \(\gtrsim l\) is geodesic in this X deletion. The finite puncture comparison again applies with original subpower distance. This time it gives an angular geodesic of length \(\ge D^{1-2\epsilon-o(1)}\).

Otherwise keep **just one** true a,d path Q consisting of the h-step prefix R followed by its continuation W of cost at most \(3l+M_2\), in the completion. Write H for the old two-path union. Take S to be K, H and Q, with the formal marker available. It is 2-connected because a,d are in K. The real support costs \(O(h)=o(D)\). Define the blocked sites
\[
                 B=V(K)\cup(V(H)-V(R))\cup (V(W)-V(R)).
\]
They number \(O(l+n^{o(1)})\). Outside B the support is covered by subpower many real R portions. In particular a positive delay site **on R** is not put in B merely because it belongs to H.

Since R has subpower many K hits, one portion between two consecutive K sites has length \(h n^{-o(1)}\) or greater. Its interior avoids K. Use that portion with two disjoint approaches in K from x,b to its ends. Such approaches exist since K is 2-connected with the marker. They cannot use the marker because x and b are both starts. The long portion itself is real, since a use of the marker would have consecutive K sites bounding just that edge. This gives one genuine reference Q' of price \(O(h)\) whose only B visits are in K. Trim the long interior portion to its middle half P. It has the metric of R after deleting B by the geodesic property in the linkage lemma. In the physical X deletion the same holds, since x,b are blocked. Both K and the Q' exterior are inaccessible within L from a middle P position off B, the latter by the ordinary end margins on R. Both P and B are ambiently close to K as required by [the owner comparison](radial_ap_label.md#3-one-genuine-owner-at-a-time).

We have verified the [label reduction](radial_ap_label.md) with this P and B, with its parameter L as above, for some fixed \(\delta>0\) in its (1) since \(D\ge n^a\) and both margins have exponent \(\epsilon/2\) in D. Take Y initially to contain K. Replacing only the middle portion preserves the true ending color on Q'. The full-support extension to an individual true label uses the last incidence of the fixed terminal flank, except when the final component itself touches the colored pole. If the colored pole is the **base** of the new ear, the same issue could arise; here it is blocked and the end of the short access after trimming is outside B. Thus the pole, when used as an ear end, is the final label. At a folded pole split the final incidences back to their original labels when reading the price test. Each fixed such label has its fixed color. The actual open stars were never folded together except in the successful comparison itself.

The two outcomes at this L have lower exponents \(1-3\epsilon/2-o(1)\) in D. Applying the proof for arbitrarily small fixed \(\epsilon\) and then choosing a sufficiently slow diagonal gives §1. The angular price constants in the repeated use have a fixed positive lower exponent available, for example \(a/2\).

## 4. Scope

The argument does not establish (1). It rules out one costly third-rank escape conditional on the absence of same-scale private descendants and true turns. The compact K need not contain the two optimal paths, but its **own** subpower order was used in choosing the long gap on R and in obtaining the short original X distances. An arbitrary pair in a large 3-connected skeleton has not been shown to admit this K. Nor does the absence of a turn at exponent \(1-o(1)\) rule out all smaller-power deletion costs.
