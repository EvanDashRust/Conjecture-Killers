# A bounded set of common labels for every fixed threshold

1 January 2027 UTC. A completion of the structural alternative in [any k](any_k.md) and [chambers](chambers.md). The positive packing tests here do not bound the order or degree of any single label. All separations are in the original graph G.

## 1. A matching outside the repeated regions

Use finite simple 3-connected G, designated F and \(k\ge5\), and let \(r=\lceil k/2\rceil\). For a vertex set T and a marked edge f consider the following possible witnesses.

* A nonempty connected open set D with \(N_G(D)=T\) and f internal to D. Here \(3\le |T|\le k-1\).
* A nonempty connected open set D with \(N_G(D)=T\cup\{x\}\) for one joint x outside T. Here \(2\le |T|\le k-2\). The edge f is internal to D or joins it to x. From x each of the labels in T can be reached on a simple path through f with open part in D.

In these formulas N is the **external** neighborhood of the set. Require h witnesses with the very same T, for fixed \(h\ge2\), of the same type, with the D's and their indicated joints when present mutually disjoint. Every witness must carry a designated edge, which may be different in each region. Call a mark repeated if it occurs as the indicated f in such a family. Then
\[
                \boxed{\quad
                 \operatorname{matching}(\text{marks not repeated})
                         \le C_{k,h}(1+\nu_k).\quad}                      \tag{1}
\]
As usual \(\nu_k\) counts marks covered by an edge-disjoint packing of simple cycles with at least k designations.

When \(c(G-S)\le b(1+|S|)\), it suffices to test **only the second type**, and only for
\[
                                  2\le |T|\le r-1 .                           \tag{2}
\]
Allow the constant to depend on b. In particular k five and six need just two labels and k seven and eight need at most three. The common T in (2) may be required to consist of vertices of degree at least h, since the witnesses themselves already force this. One need not bound the number of arbitrary internally disjoint paths between two vertices as in [the earlier estimate](any_k.md#2-two-real-receiving-sites).

## 2. Recording a small list of sets

Use suppliers of unordered pairs of different S vertices, with private paths each using at least a marks, as in [connectivity §2](connectivity.md#2-packing-representatives-from-choices-of-label-pairs). Let \(l=\lceil k/a\rceil\ge3\). Remove and lift cycles of at least l edges on distinct suppliers until impossible. At most \(\nu_k/a\) suppliers are consumed. Assign distinct pairs to as many remaining different suppliers as possible, stopping at any maximal assignment. The assigned simple graph J on S has circumference below l, hence an ordering with at most \(l-2\) later neighbors at each vertex. Indeed on a longest path in each remaining graph an end with \(l-1\) neighbors would give a cycle of at least l vertices. There are \(O_k(|S|)\) assigned suppliers. All allowable pairs of any unassigned supplier are now in J.

Write \(N^+(v)\) for the later neighbors of v and list all subsets of \(\{v\}\cup N^+(v)\) for all \(v\in S\). This gives at most \(2^{l-1}|S|\) sets. We need only **one** such set at a supplier, not the union of all its possible labels.

## 3. A component retaining a mark

Take each component W of \(G-S\) retaining a designated f as a supplier, each with \(a=1\). Assume \(|S|\ge3\). The possible label pairs through f form a complete multipartite graph on the actual neighboring labels, with every part having complement of size at least two, by [connectivity §3](connectivity.md#3-what-a-component-or-a-private-attachment-can-offer). Apply §2 with \(l=k\).

At an unassigned W let v be its first label in the ordering of J, and let A be its part. If A is a singleton then the entire neighborhood of W occurs in the list, giving a first-type witness with the indicated size bound. Otherwise let T be the complement of A in the neighborhood. It is contained in \(N^+(v)\). The [compulsory vertex argument](chambers.md#2-exposing-the-chamber-behind-a-specified-edge), taking v as the distinguished input, gives a site x in W compulsory for all inputs of A on their way to f. Indeed all those other inputs are nonlinkable with v to the two ends after deleting f. For the component D of \(W-x\) containing f or its remaining end, no neighbor from A is then possible. Every member of T is accessible from v through f, so the paths enter D through x and give the required x-to-T traversals. Thus \(N_G(D)=T\cup\{x\}\) exactly. This supplies the second-type witness. All supports \(D\cup\{x\}\) are contained in distinct W.

If the marks under consideration include no h-family in §1, fewer than h of each type can choose any one T. Consequently
\[
                  c_F(G-S)=O_{k,h}(1+|S|+\nu_k).
\]
For smaller S use connectivity. Under the extra component bound this entire step is omitted.

## 4. Active joints

In the [core argument](transversal.md#2-connecting-a-set-of-sites-to-itself) with \(|S|\ge3\), at each active site choose one off-core W and one designated f as there. Let \(L_x\) be its possible labels via f, so \(|L_x|\ge2\). The number with \(|L_x|\ge r\) is \(O_{k,h,b}(1+|S|+\nu_k)\), with no b needed in the first formulation. Indeed pack disjoint paths between those sites in the core. Their extensions are suppliers with \(a=2\). Each offers a cycle on between r and \(2r\) labels by [connectivity §3](connectivity.md#3-what-a-component-or-a-private-attachment-can-offer). The distinct-supplier argument, Gallai cut and component count of §3 give the claim.

Now pair only sites with \(|L_x|\le r-1\) by disjoint paths. Apply §2 at \(a=2,\ l=r\). At an unassigned supplier with endpoint exit sets A and B, every distinct cross-pair is in J. If the earliest member v of \(A\cup B\) is in A, then \(B\subseteq\{v\}\cup N^+(v)\). Otherwise interchange A and B. Thus **at least one entire exit set** lies in the list, and has size in (2). Use [the compulsory-vertex construction](chambers.md#2-exposing-the-chamber-behind-a-specified-edge) on that side, producing the second type. The resulting witnesses have mutually disjoint open supports and joints, since the packed paths have distinct joints and the original off-core parts are private. Even when the new joint moves into such a part, it remains inside its old support.

Under the nonrepetition hypothesis there are fewer than h suppliers per chosen set. Including the two discard counts of §2, the total pairing number is \(O_{k,h}(1+|S|+\nu_k)\). Gallai and the component bound again pay for every such active site. Thus both estimates of [the path-pair proof](connectivity.md#4-packing) are available, proving (1) by taking as designations just the nonrepeated marks. The witnesses of any prohibited h-family in this restricted designation set would already have made its members repeated in the original one.

## 5. A simultaneous certificate

There is also a simultaneous version. Take a matching of \(m\to\infty\) marked edges and suppose \(\nu_k=o(m)\). On a subsequence there is a common \(S\) of \(o(m)\) actual sites, and \(\Omega(m)\) private witnesses of one type with their label sets drawn from **\(o(m)\) different sets T in S**, each retained T occurring a uniformly diverging number of times. The T's have the stated bounds at §1 and are the entire neighborhood apart from the indicated joint in the second type. Under the component hypothesis only the second type in (2) is required. For k five and six [the forest certificate](chambers.md#3-the-joint-pair-graph-at-threshold-five-or-six) gives simultaneous connections as well.

Indeed if a component count at an \(o(m)\) cut is linear, run §3 to get the assertion, omitting the \(o(m)\) assigned and retired suppliers. If no such cut exists even after subselection, the component count at every \(o(m)\) cut is \(o(m)\). Now the [descending induction in its qualitative form](any_k.md#3-the-stronger-qualitative-obstruction) either gives a linear active-site count at a cut of \(o(m)\) or contradicts m. The argument uses the component count only after deleting \(o(m)\) sites, so the qualitative replacement suffices. Section 4 leaves a linear disjoint pairing with the smaller exit sets. Applying §2 to that pairing gives the asserted list. In either case discard all groups with fewer than a sufficiently slowly diverging number of suppliers. This last loss is negligible since the list length is sublinear.

The certificate works for a subfamily of any designated matching chosen before the argument, including a maximum one in an arbitrary set. It asserts the existence of many simultaneous private regions in the failure case. It does not say that every small separator precludes efficient packing.

## 6. Return to the donor bill

At a qualified rigid opening in [the setting of any k §4](any_k.md#4-returning-to-the-price-budget), let k be the fixed donor threshold. With the component bound of that setting we get a stronger alternative for an adverse band of true prices in \([s,2s)\). If \(\nu_k=O(1+n/s)\), all edges except the second-type repetitions (2) have a vertex cover of size \(O_{k,h}(1+n/s)\). Here n is logical order. At fixed h this uses no growth factor for the number of parallel two-terminal passages. If the designated degree in this remainder is bounded by \(C s^{1-\delta}\) for some \(\delta>0\), then at most \(O_{k,h,C}(s^{1-\delta}+n s^{-\delta})\) edges remain to pay per band. Summing over doubling bands above a large fixed threshold gives the same small fraction in the [unit-price calculation](unit_toll.md#2-keeping-the-entire-exterior), since \(s\le O(M\log^C(2M))\) and \(M\le n/c\). There is still the fixed-price check below that threshold. The repeated regions themselves need a separate bill. Their off-S contacts in (2) are real and all paths in one selected traversal use private slots, but a single simple circuit cannot visit a label more than once.
