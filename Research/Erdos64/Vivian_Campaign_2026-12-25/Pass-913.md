# Pass 913 — Leviathan: terminating normalization of asynchronous gaps across every actual label cut

Pass912 strips a widely separated gap common to *all* proper-pair menus while carrying the actual exterior bank of each pair. That left asynchronous gaps. We can do better: use only the paths crossing one arbitrary true color cut to form a low hull. Same-color old-label pairs are deliberately not claimed to have high proper prices. Preserve all pair banks anyway, and measure the growing minimum by the bottleneck of the true label metric. At the descent endpoint, the graph of actual proper price offers is connected at every intermediate multiplicative scale, not merely nonempty. This is finite physical geometry and a genuine well-founded comparison, without an ambient order-dependent mesh assumption.

## 1. The actual invariant and the correct all-cut minimum

Use the state of Pass912: actual full connected ordinary region U in H with k>=2 true used exterior labels L, closed order <N, all ordinary stars preserved with at most the original possible defect. Omit edges between labels. Every pair x,y of distinct labels has an actual exterior interval [l_xy,u_xy] independently realizable in H, interior outside U. Its paths may visit other labels, since the corresponding proper path has no internal old label. Keep W=min(u_xy-l_xy), F=max(0,max(2l_xy-u_xy)). Let d_xy be the least price of any proper path through U between x,y, P the largest proper price across all pairs. Connectivity of U and the actual incidences give nonempty pair menus.

Define
```
D_* = max_{nontrivial cuts A|B of L} min_{x in A,y in B} d_xy.
```
Equivalently D_* is the smallest integer at which the graph joining pairs with d_xy at most that integer is connected. This holds by considering a disconnected component and its complement. No triangle inequality on the proper minima is needed. In particular D_* is the largest edge cost of a minimum bottleneck spanning tree in the complete graph on the true labels weighted by d_xy. For k=2 it is the ordinary two-terminal minimum. Use the invariant F<=eta D_* for a fixed eta>0, satisfied initially by the positive ordinary bank.

Every nontrivial label cut has **transverse maximum at least P/2**. If a greatest proper path already crosses the cut this is immediate. Otherwise its ends are in one color; choose a label in the other color and take an ordinary approach through connected U to the first hit on the open part of the greatest path. Keeping its longer continuation gives a real transverse proper path of at least P/2. Its approach and continuation have no internal true labels and no repeated ordinary sites. This maximum fact is purely local and does not assert that any particular pair is large.

## 2. A transverse low hull is closed to transverse paths

Fix any nontrivial coloring A|B of the old true labels. Suppose no actual transverse proper price lies strictly between attained transverse prices a<b, with b>6a+4. Within-color prices are unrestricted, including inside (a,b). Form F as all old labels and ordinary sites on **transverse** proper paths of length at most a, keeping every actual induced ordinary edge and its incidences to the labels. No label-label edges are used.

The low-closure proof of Pass880 works with this specific transverse path family. Indeed choose a least high transverse path Q wholly in F, length p>=b, with starting color say A. Its midpoint lies on a defining low transverse witness. Follow the witness tail toward its B endpoint. At two successive hits of Q on this approach, a strictly shorter connecting piece can replace the corresponding Q interval, retaining the same true ends and proper simplicity. Before the first such shortening all Q hits are within a of the midpoint, since each displacement costs no more than its actual approaching segment. Hence the first shortening cannot erase so much of Q as to leave a price <=a: its starting position is within a of the midpoint and p>6a+4. The result would be a shorter high transverse path wholly in F, impossible. If there is no such shortening, all hits stay within a of the midpoint. The B label at the end is not a Q endpoint (whose position could not be reached with this bound), so join the initial Q part to the remaining tail at its last hit. This is a proper transverse path wholly in F, of price between floor(p/2)-a and floor(p/2)+2a, hence strictly between a and p. Contradiction. Thus every transverse proper path wholly in F has price <=a. We have not asserted this for paths whose two ends have the same old color.

An attaining transverse path of price b must have a nonempty ordinary excursion outside F. Take an actual component Z of U minus the ordinary low union containing one such excursion, with actual contact set M in F. The two contacts of this excursion are distinct. If both are old labels, they are the old transverse endpoints (the path has no internal old label), so have opposite colors. Otherwise at least one contact is a low-union ordinary site. Color the new label set M by keeping the old colors of its original old-label members and freely coloring its ordinary low-union sites so that this contact pair has opposite colors. This is possible and gives a nontrivial new cut. All actual contacts are retained; we have not merged or discarded same-color labels.

## 3. The opposite-color two-fan and all-pair bank inheritance

For any different sites c,d in M we need independent low approaches to distinct old labels; for a crossing pair of the chosen new coloring we require the two old ends to have different original colors.

* If c,d are both original labels, take the two trivial paths. They have opposite colors whenever the new pair does.
* If exactly one is an old label, use a trivial approach from it and the other site's low transverse witness tail to the *opposite* color. This tail avoids the first label. Its price is at most a.
* If both are ordinary, choose one actual transverse low witness through each. Their union contains disjoint approaches from c,d to old labels of opposite colors, totaling at most 2a. For precision apply the directed vertex version of Menger: allow both directions on ordinary edges, but incidences to an old label may only enter that label, and from it proceed to the sink corresponding to its original color. Use the two distinct sources c,d and the two distinct color sinks, demanding disjoint paths including endpoints. No single vertex can separate these sets: removal of any one source leaves the other source with its witness tails to both colors, at least one surviving (the two tails have disjoint ordinary interiors); removal of an internal vertex or old label leaves a tail to a surviving label; and removal of one sink leaves access to the other. This reasoning also covers a removed vertex on both witnesses, since within either witness the two tails share only their start. Two disjoint paths therefore exist, with distinct sinks. Their ordinary paths stop at first real old labels and use only edges from the two actual witnesses. The total edge cost is at most the sum of their lengths 2a.

The actual choices can be made separately for every new pair. In fact in the last two cases the old ends are opposite even if the new pair has the same color; this extra restriction is harmless. For two same-color old labels we use their original same-color exterior bank, which exists by §1. Thus **all** pair banks are inherited, not just those on the new cut.

If c,d are joined to old labels x,y by the chosen disjoint approaches of total length t_cd<=2a, set
```
[l'_cd,u'_cd]=[l_xy+t_cd,u_xy+t_cd].
```
Exactly as in Pass912, every member is realized by a true simple exterior path avoiding Z internally, and all actual ordinary stars of Z and its boundary incidences are retained in the new test. The old exterior path misses U internally; the added approach interiors lie in F and meet no other old labels. Hence the new concatenation is simple, even when the old exterior visits extra old labels. It may meet extra new labels, which is legitimate for a proper interior closure.

For a crossing pair in the new coloring, any proper path through Z lifts by the two approaches to a genuine **old transverse** proper path. Its open part uses a site outside F, so it cannot be low. Its lifted price is at least b. Thus the new cut minimum is at least b-2a, while a same-color new pair might have arbitrarily small prices. The new largest cut minimum D_*' is at least the minimum for this particular cut. We obtain
```
D_*' >= b-2a,    W' >= W,    F' <= F+2a.
```
The strictly decreasing integer remains |Z|<|U|, since a defining low proper witness has nonempty ordinary interior removed from U. The new closed order may be equal to the previous one but cannot increase; it remains <N. Nothing is claimed about new true-minimum order or same-color low-price gaps.

## 4. Terminating descent and the connected band graph at every scale

Fix lambda>=max(11,3+2/eta). At any current state, for every integer v>=D_* define a graph J_v on **all true labels** by adding edge xy if some actual proper path between them has price in [v,lambda v] (round upper endpoint down if necessary). Suppose v<P/(2lambda) and J_v is disconnected. Choose a nontrivial cut A|B with no J_v edge. By definition of D_* a transverse low price <=v exists, necessarily strictly below v. By §1 a transverse price at least P/2>lambda v exists. If a is the largest transverse price below v and b the least above lambda v, these are adjacent transverse prices and a<v, b>lambda v. In particular b>6a+4 (a>=2 because proper) and the previous construction applies.

Its new largest cut minimum obeys
```
D_*' >= b-2a > (lambda-2)v >= (lambda-2)D_*.
```
Since F<=eta D_*<=eta v,
```
F' <= F+2a < (eta+2)v <= eta D_*'.
```
All pairs keep actual banks of width at least W, so next time we may choose an entirely different coloring; no persistent color condition was imposed on the exterior debt. Each step removes actual ordinary sites and never increases closed test order. Consequently the process terminates in a true physical open-region state with the same invariant and
```
J_v is connected for every integer D_* <= v < P/(2lambda).
```
If this range is empty, P<=2lambda D_* (up to integer rounding). Otherwise every nontrivial cut of the true labels is served by a proper passage in **every** intermediate multiplicative band [v,lambda v]. This is stronger than the no-common-gap conclusion of Pass912, and normalizes asynchronous cut gaps without a polynomial relative price scale in the ambient N. It does not mean all pairs individually have a dense spectrum, or that any arbitrary connected set of offered paths is compatible on one cycle. It also does not imply a bound on D_*, P or the number of labels.

The same geometric debt observation as Pass912 holds with a_i replaced by v_i: D_* grows by at least lambda-2 and total accumulated debt stays a fixed small fraction of the current D_*. Actual all-pair exterior intervals are individually retained; no comparison installs multiple unrelated exterior routes simultaneously.

## 5. Remaining obstruction

The normalized state can have either bounded P/D_* or a connected graph of proper offers at every intermediate scale. The hard task is now physical: use the connected band graph to obtain compatible adjustments, or find a strict smaller degree-repaired graph. In particular same-color high paths are not incorrectly folded away, nor are arbitrary offered edges counted as independent. Compare the all-label packing/hub alternative of Pass874 and the recent guarded Mabel activation and label-tree estimates, preserving their dependencies. This finite cut-descent itself uses no signed-price comparison or uniform path-power estimate; it does not prove BC-WEAK, BC-STRONG or Erdős #64.

[Controls](check_pass913.js) and [receipt](check_pass913.txt) enumerate true transverse low hulls, disjoint approaches of different colors, same-color old contact pairs, actual high lifts, cut half-maximum checks and the exact integer debt inequalities. The artificial graphs have bivalent vertices; the degree-minimum and graph-existence hypotheses are not certified by sampling.
