# Pass 917 — Leviathan: bottleneck classes have disjoint physical low hulls

This pass attacks the small-bank-side alternative of Pass916 by separating the actual low-price hull into different intrinsic label classes. No large common spectral gap is required. A full connected component joining these classes can be restricted to a single actual representative per class. Under a bounded bottleneck ratio and short exterior paths, Mabel's two-label-distance detour theorem precludes every such restriction unless it creates a linear number of genuine ordinary low sites. This gives a multi-contact obstruction independent of the total original arity, and not just a graph-order bill.

## 1. Low witnesses of different bottleneck classes cannot meet

Use a retained actual connected open test U with true exterior labels L, no label-label edges, closed order <N. Allow z ordinary low sites as in Pass916. Define d_xy, D_* (maximum cut of the least proper crossing price) and P as in Pass913. Assume D_*>=3; otherwise the numerical bound sought here is vacuous.

Form the label graph joining pairs with proper minimum strictly less than D_*. Its connected components are the bottleneck classes, of which at least two exist. Any proper path with labels from different classes has length at least D_*; conversely all proper paths of length less than D_* have endpoints in the same class. This uses no triangle inequality between proper minima.

For any integer 0<=r<=D_*-1 take, separately for each class B, the union of its true labels and the ordinary vertices of every actual proper path of price <=r having its ends in B. Call this hull K_B. A singleton unused label is retained as its own site in that class. Each ordinary site of K_B has a genuine path of length at most floor(r/2) to a label of B, using the shorter tail of one such defining path and meeting no other true label internally. For a true label use the trivial approach.

If two hulls of different classes met at any ordinary vertex v, join such shorter tails at v, erasing loops (or stop at their first intersection), to obtain an actual proper path between different classes of length at most 2 floor(r/2)<=r<D_*. Contradiction. Thus these hulls are **physically disjoint**, including their ordinary parts. Moreover when r<=D_*-2 there is no actual edge in the test joining the two hulls. Such an edge together with the shorter tails on both sides supplies a simple proper crossing path of cost at most 2 floor(r/2)+1<=r+1<D_*. The tails are disjoint by the first conclusion. Old label-label edges are not present. This argument concerns actual paths between actual labels, not distances in a graph obtained by folding classes.

The individual class hull need not be connected for this value of r, and no assertion that its induced maximum is at most r is needed. This is a different low-set construction from the induced low-closure theorems: it uses the bottleneck separation between classes, not a missing interval in the union of lengths.

## 2. There is a real multi-class component with long cross-contact prices

Take r<=D_*-2, put F equal to the union of these class hulls, and consider each actual component Z of U minus the ordinary sites of F. Its full contact list M in F inherits the actual class names of those contacts. A proper path in U between labels of different classes exists by connectedness of U. Its endpoints lie in different hulls. Since those hulls have no interclass edges, following the actual path shows that some component Z outside F has contacts in at least two classes: otherwise every exit from F would reenter the same class and no class change could occur. An outside component may be visited several times; this existence argument does not assume simultaneous alternative choices.

For contacts c,d of Z in different classes use their shorter defining tails to old labels x,y in those classes. These tails lie in disjoint hulls, each of cost at most floor(r/2), and do not meet Z. Every proper c,d passage through Z lifts to an actual old proper x,y path in U. Hence, for all such crossing pairs,
```
D_* - r <= every crossing proper price in Z <= P.         (1)
```
The lower bound does not involve a true minimum between same-class contacts. The actual exterior path between c,d obtained by the two tails and an existing real exterior path of x,y misses Z internally and costs at most h+r where h is a uniform upper bound on available exterior path lengths for the old pairs. The old exterior path is off U, and the tails have no internal old labels. Thus the new outside connection is an actual simple path, even if it visits other labels of the new component; a proper path in the new test has no internal label.

In the shared-bank situation of Pass916 one may take h=l0+T<=W+F (or h=W+epsilon D_* under the inherited translation bound and positive initial surplus). This is an actual outside-path cost, not an assertion about a common metric inside U.

## 3. Take one actual representative from each class, charging only real damage

Fix any multi-class Z just obtained. Select **one** actual contact from each of its classes (or from any nonempty selection of at least two classes); retain those labels and all their actual incidences to the whole connected ordinary Z. Do not merge them. All other contacts' incidences are omitted from this test. Every remaining pair is now a different-class pair. Its proper prices satisfy (1), so the new all-pair minimum is at least D_*-r and its maximum at most P. All exterior pair connections still have cost at most h+r, by the actual construction above. The closed test is strict below N.

In the full Z test every ordinary site has its old U-test degree: all its old neighbors lie either in Z or its complete contact list in F. Let m be the number of ordinary sites of Z that were full-degree in that complete test but become low after all the unselected contact incidences are omitted. The new actual ordinary low count is at most z+m (sharpen to original lows in this Z if desired). This counts distinct newly low sites, not label multiplicity or number of removed edges. In particular if there was already at most one contact in each class and we retain all of them, m=0.

Apply the guarded [connected-label detour theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d35fae053c415d094aadb4032dbd22f48cdc946/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) to this actual test. If P<=R D_* and r<=D_*/2 its ratio is at most 2R, independently of the number of retained representatives. Thus with C=C_(2R) enlarged to at least one,
```
D_*-r <= C(1+z+m+h+r),
m >= (D_*-r)/C - 1 - z - h - r.                     (2)
```
This is a genuine new physical condition under the bounded bottleneck ratio hypothesis. It does not use the prescribed-cut theorem with a polynomial label-count guard: the all-pair condition after representative selection is exactly what licenses label_detour. The price comparison is on the actual strict closed test, and the named signed finite-test dependencies of label_detour remain attached.

For example choose r=floor(D_*/(16C)) with r<=D_*-2, and assume h,z<=D_*/(16C). For large D_* every such multi-class component and **every** one-representative-per-class selection must incur m>=D_*/(2C). This applies in the short-exterior regime of Pass916 if W/D_* and the allowed shift and damage fractions are sufficiently small for the fixed R. It does not require a bound on the overall original k, on the number of classes, or on their internal path maxima.

In particular a multi-class component cannot be one-contact-per-class or have only a bounded number of low-degree redundant contacts in this regime. The surviving cost is not merely a large physical order: its same-class contact redundancy must be essential to the degree repair of linearly many actual ordinary sites. If all redundant ordinary hull contacts are cubic in H, each has two incidences in a defining low path, hence can have at most one neighbor outside its class hull; deletion of those contacts can damage at most their number of sites in Z. Thus in that additional degree case (and when any redundant old labels have comparably bounded actual incidences) the bound charges a linear number of different omitted contacts. At arbitrary degree one high redundant label may account for many, and that concentration is a real structural alternative, not silently counted as distinct labels.

## 4. Scope

This physical class separation works irrespective of gaps in the overall proper-price union and in particular after the cut and cheap-boundary normalizations. It supplies a different bounded-ratio obstruction to the packing bound of Pass914 in the small-exterior regime. The next task is to exploit the mandatory same-class degree repair, especially when it is concentrated on a few high hull contacts. We do not assert that the representative deletion preserves all ordinary stars with negligible damage; inequality (2) proves precisely why that assumption fails in a surviving instance. Nor do we extend label_detour to a cut by folding same-color labels into a fictitious single vertex. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass917.js) and [receipt](check_pass917.txt) compute exact proper-pair minima, their bottleneck classes, the physical low witness hulls, nonadjacency, multi-class component existence and actual disjoint-tail path lifts on small artificial graphs. The guarded signed detour estimate and true minimum are not established by the numerical controls.
