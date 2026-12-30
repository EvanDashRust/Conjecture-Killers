# Using a descending certificate in a graph of physical crossings

30 December 2026 UTC. This extends [dense color activation](dense_color.md) to the recursive alternative of [label valuation](label_valuation.md). The loss in logarithm is polynomial in L. The estimate includes two uses with different choices of the ambient label set. That choice matters in applying the estimate.

## Interface

Let the ambient graph be finite, simple and dyadic-free. Let H be a set of h actual labels. There are t physically disjoint tree parts off H. All used turns between tips in a part are fixed at physical cost at most F. Allow as additional parts the individual sites of H, with no turn cost there. A crossing graph has those parts as vertices and is simple. A crossing has the following data, as in the separation for [healthy incidence](healthy_core.md#conditional-activation-after-the-reduction).

For the support requirements retain only the connectors, core passages and decorations actually used by the selected certificate down its descent. A dormant decoration used solely to justify a local inequality need not be retained. In particular any unused labels on it need not be in H.

* It has a certified 2-connected core B from [label valuation](label_valuation.md). The selected ports on B are reached from actual tips of the two end parts by fixed disjoint connectors. A connector may be trivial. They miss B except at their specified ports, and miss the core's inner decorations except for possible label endpoints. All passage lengths between the part tips, including both connectors, are at most \(P+4\), with \(F\ge P+4\). One can always take \(P=L^2\) for the whole original class in the applications. Each B and each connector interior is off H. All portions except up to two outer label leads, each of length at most two, lie inside one fixed original class of simple path bound P. Each label endpoint has one such lead, and a tree endpoint has none.
* The physical supports of different crossings including their decorations are disjoint off H and off their actual tree tips. A whole crossing meets the current tree parts only at its specified tips. Nonlabel tips can repeat between crossings in a single part when their connectors all have positive length. A tip with a trivial connector must be private to its crossing. Thus any B port at a tree site is private even though outer tree contacts of positive connectors need not be. The graph of parts still permits many tips in a single part. H endpoints and arm labels can repeat without restriction. Decorations do not touch H internally.
* A second-alternative certificate has a reference arm to one true label \(\sigma\) in H. In the unit case use the same-label prices and positive interval alternative of [dense color](dense_color.md#interface-and-separation), increasing F as necessary. In the descent case the fixed power arm costs at most \(P+2\), since its last decoration costs at most two. In either case its interior is disjoint from the reference crossing and the connectors. If a label coincides with a crossing endpoint it is only this endpoint that may lie on both.

The core may shrink in a recursive test, but the supports, the fixed original P and F and the universe of labels and parts stay bounded by those at entry. Every test selects separate options. No claim is made that the reference power arm can be used simultaneously with a new test on its nested support.

If the certificate depth is at most d, the number m of crossings satisfies
\[
 m \le \left(2^{C(P+1)\log_2^2(2F)}\right)^{d+1}(t+h).          \tag{1}
\]
Here C may depend on the absolute interval coefficient. In particular for \(P=L^2,\ F=L^{O(1)},\ d\le P\), the loss is at most \(2^{O(L^4\log^2 L)}\).

## Passages of gcd one or two

At any recursion stage the crossings with first-alternative certificates number at most \(2^{O(P+1)}F^{O(1)}(t+h)\). Translating by the fixed connectors preserves the difference gcd. Thin to a common actual menu at cost at most \(2^{P+4}\), take the parity subgraph from [the polynomial band proof](polynomial_band.md#6-price-control-before-lifting-a-balanced-subdivision) if the gcd is two, then use its balanced subdivision argument with the [common-menu calculation](healthy_core.md#conditional-activation-after-the-reduction). All physical tree paths are still fixed. In detail, after subtracting the minimum price and dividing by the gcd \(g=1,2\), the menu contains zero, has gcd one, and is bounded by \(P+4\). Modulo any one positive member b, every residue is a sum of at most b members. Thus k copies reach every integer from \((P+4)^2\) to \(k-(P+4)\) when k is sufficiently large, by padding with b and zeros. The earlier first-crossing argument uses the common lower offset \(g(P+4)^2\) and an initial clique cycle length enlarged by \(10(P+5)^2\). The resulting threshold on average degree is polynomial in F.

## Counting distinct endpoint and label pairs

Use the remaining, armed crossings. Order their two ends arbitrarily. Count distinct pairs \((A,\sigma)\), with A the first part and \(\sigma\) the actual terminal label of the certified power arm. Make the count also for the opposite order.

Here and throughout distinguish a label vertex of the crossing graph from a nonlabel part containing many actual sites. There are at most h pairs with \(A=\sigma\). For all other pairs take one representative per pair and independently color each tree part and each actual label red or blue with equal probabilities. Require A red, the opposite part blue and \(\sigma\) blue. This costs at most a factor eight in expectation, even when \(\sigma\) equals the opposite endpoint. Use the projected bipartite graph with red parts on one side and singleton blue labels on the other. It is simple by selection of the representatives.

In a unit case use the reference prefix from A to the arm and then that arm, as in [dense color](dense_color.md#expensive-arms-and-distinct-endpoint-counts). It may hit the opposite B port. If that is also the tip of a tree part it is blue and no used turn meets it. It is private to this crossing. If the opposite part is a label, **do not traverse its connector**. Thus the prefix has not already used any blue label. The arms with price bound above \(F_1=\lceil4F(1+1/\eta)\rceil\), with \(\eta\) the positive excess coefficient, form a forest in this projection. Each of the others gives an actual unit change at cost \(O(F)\). The same balanced-subdivision bound gives \(F^{O(1)}(t+h)\) edges from these cases. Moreover the expensive-arm count holds even **without** selecting distinct pairs, since a projected parallel pair would also have positive excess and lift physically. For an expensive original crossing consider either order in which \(A\ne\sigma\), which always exists. Taking expectations over the two orders discards only \(O(t+h)\) original crossings with such large price bounds. There are no expensive arms of the descent type.

In a descent case use the smaller certified C inside B. Its selected pair is \(e,d_0\), writing \(d_0\) for the old arm's final base. Take the connector from A to its B port and then the access to e in B from [the child construction](label_valuation.md#4-the-child-certificate-and-its-access). The connector on the other side is just the last one or two physical edges from \(d_0\) to \(\sigma\). This crossing thus runs between the **same projected parts** \(A,\sigma\). It has the following properties.

* All inner C sites, including \(e,d_0\), are off the old B ports. Neither the prefix from A nor the fixed final leg to \(\sigma\) meets any open C decoration, since that final decoration at \(d_0\) was omitted from the child. Both connectors meet C only at their respective ports. The access within B can pass through the old opposite B port, allowed by exactly the blue-tip argument above.
* Distinct retained crossings still have disjoint supports off H and off any shared outer contacts at red trees. The connector from the former opposite tip into B is omitted. Thus an old opposite tip shared by several positive connectors cannot appear internally in any new crossing. Drop the blue tree parts entirely. Any old blue tree tip now used internally is a private site, never used as a tree tip again on this recursion branch. Only red parts and singleton blue labels are now needed. A label retained as a red part was already a singleton, so the universe of parts plus labels does not increase.
* No recursive connector contains a label internally. The child arm may end at either endpoint label including \(\sigma\). We are making **no** independence assumption about those labels. At the next recursion step we count a coincident pair once and apply the same coloring only to distinct pairs.
* The price bound \(P+4\) is unchanged. All nonlabel material of the two connectors except for possible one- or two-step outer label leads is a simple path on each side in the fixed original class. Joined to a passage in C this is still one simple path there. When a label side is discarded its old lead is not used. A new label side always has just the specified final lead of length at most two. Thus the bound pays at most two such leads in total, independent of the depth.

Consequently the descent edges in this projection alone satisfy the hypotheses of (1) at depth one less, with the **same** upper bound on the total number of parts \(t+h\). They are therefore counted by induction. No depth-zero certificate uses this case.

## Returning to one label

For each \(\sigma\), let \(G_\sigma\) be the simple graph between the original parts at this recursion stage, keeping only crossings marked by this label, with the expensive cases dropped. Count only incident vertices. By the two counts and expectation,
\[
 \sum_{\sigma}|V(G_\sigma)|
 \le C_1\big(F^{C_1}+B_{d-1}\big)(t+h),
\]
where \(B_{d-1}\) denotes the preceding ratio bound, taken as zero at depth zero.

In \(G_\sigma\) first set aside all edges incident to the label vertex \(\sigma\) itself. There are at most \(|V(G_\sigma)|\) by simplicity. For every remaining simple path in \(G_\sigma\) none of its visited vertices is \(\sigma\). The fixed lifts and reference passages therefore avoid that actual site. Every other label vertex on the path is visited only once, as a singleton turn. The two chosen off-passage arms to \(\sigma\) have private open interiors and end at this same actual site. In particular one does not traverse an auxiliary arm issued by a subtest.

Apply [the single-label path argument](dense_color.md#one-label-and-a-path) with the present P enlarged to \(P+4\). That argument uses only the recurring power residue and the availability of the crossing change, never a unit arm at this stage. Group by the actual positive difference a and power c. A long simple path would give dyadic closure between two occupied positions, since \(2^{\nu_2(a)}\mid 2c\). The number of edges per incident vertex, even after summing over these groups, is bounded by \(2^{O((P+1)\log_2^2(2F))}\). Inserting the endpoint count and adding back the discarded edges proves the recurrence
\[
       B_d\le 2^{O((P+1)\log_2^2(2F))}(1+B_{d-1}) .
\]
This proves (1).

## Two distinct applications at a cut

The input h of (1) is the number of labels allowed **anywhere down the retained certificates**. If h is affordable only before separating the crossings, one must first take out every certificate with an appearance of an ordinary label, including at deeper levels. In particular a bad arm with a two-step or direct ending gives a pre-separation projection through its strictly interior child. That projection may use the full label set in (1), provided the pair projection is simple and its turns are price-refined. Only after those charges can one invoke (1) on a separated family with just special labels. Auxiliary comparisons determining the existence of the certificates can still use additional marks. Once a certificate is chosen its only needed labels are those on the prescribed arms at each level and any actual label endpoints.

For pre-separation via an inner parallel factor, the access from the pole of its omitted parent alternative to e may be retained as a positive connector. Its outer tree contact may be shared with many other such accesses. The interior through e and all of C remains private. Repetition at a tree contact uses just one site and a possible zero-length turn when two of these edges occur consecutively.

[Finite controls](check_recursive_color.py) and [receipt](check_recursive_color.txt) cover the coloring with coincident labels, the valuation identities on small weighted torsos and the physical access in nested parallel factors. In a tested exact length-five alternative a simple initial path to one internal bivalent can have either length two or six. The second value refutes a general prefix bound. These checks are separate from the written descent and do not formally verify it.
