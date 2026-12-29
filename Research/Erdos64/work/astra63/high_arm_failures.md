# Counting high power openings through exterior labels

29 December 2026 UTC. This is a conditional counting argument for the failed folds in the strip calculation. It is important here that the two rails can be used **separately**. The count allows labels on either rail as well as labels in the open part off the original path. It does not discard a large price simply because there are many dyadic exponents available.

## Input

Use a simple dyadic-free physical graph G of order at most N, with p the maximum length between specified terminals, tending to infinity. Let P be a terminal path of length b immediately above a gap of size \(g=\Omega(p)\). Use two disjoint subpaths A and B, oriented in opposite directions relative to P. Assume \(|A|+|B|<g\) in edges, or directly the following two elementary tests of [corridor conversion](corridor_conversion.md).

* Joining two sites of the same rail off P requires at least their rail separation.
* If two rungs have strictly reversed orders in the A and B coordinates, the sum of their two coordinate separations is at most the sum of the two prices. This holds also for rungs meeting internally, by splitting at such a meeting.

A rung is a proper P-ear from A to B. In particular it has length at most p by substitution between its tips. Both tests must apply to **all actual rungs used below**, including those of large price.

Assume an A-only and a B-only layout. The first is a simple terminal path or a simple cycle containing the whole A interval and missing B, with the rest of the layout off the private interiors and exterior labels in use, except at sites of A. Assume its length after simple substitutions is bounded by \(O(p)\). The second has the opposite roles. Thus one may replace disjoint intervals on one rail simultaneously by internally disjoint passages missing that rail and the rest of its layout. They may use the opposite rail or open labels, with no repeated site in a single installation. There is no demand to install both layouts together. The length assumption is automatic for two terminal paths, or when the circumference is also \(O(p)\), as in the 2-connected setting.

Let \(t\to\infty\). We are given the following data with all constants fixed.

* Distinct sites \(x_i\) on A with assigned sites \(y_i\) on B. There is a private rung \(x_i\to y_i\) of price \(O(t)\) at each record. The \(y_i\) may repeat.
* Each \(x_i\) has one reference rung of price \(O(t)\) with A tip within \(O(t)\) of \(x_i\). The list of distinct references used is taken from a traversal with multiplicity bounded by a constant at each B tip. A reference may be used by many records. Fictitious boundary points \((0,0),(|A|,|B|)\) are allowed at the cost of two more reference tips. These are coordinate bounds only, with no claim of a physical edge. This permits a guide near a previous A site when the last A start moved by \(O(t)\).

* A set Z of \(o(p)\) exterior sites on A, on B or off P. Each failure is an actual simple path of dyadic price \(D_i\ge t^{40}\) between distinct \(z_i,w_i\in Z\). Its open interior may include \(x_i\), but no other P site or site of Z. We discard any record with \(x_i\in Z\) at cost \(o(p)\).
* To specify the privacy and connectivity required in a failure, let \(U_i\) be its open set off \(P\cup Z\). It can be taken connected, with incidences to \(x_i,y_i,z_i,w_i\), with coincidences among the last three allowed. These \(U_i\) are mutually disjoint. The low rung and the failure passage use only this support and their indicated ends, allowing also \(x_i\) internally on the failure path. In particular a route from \(y_i\) can reach any interior point of an \(x_i,z_i\) arm through \(U_i\), without using either end. These hypotheses hold for a connected hanging component with all three label contacts, its one joint and the private access to that joint. Include any joint off P in the open set. If the joint is \(x_i\) itself the hanging component is still connected without it.

**Conclusion.** There are \(o(p)\) such failures. With \(|Z|\log(2t)=o(p)\), the same holds for failures at all powers, including two for a duplicate, since the smaller powers have only \(O(\log(2t))\) possible values.

## 1. Locating a price

Order the records by their A starts and use the rank \(i=1,2,\ldots\) in this order as a second coordinate. Distance in rank is at most physical A separation. We first use the A,B coordinates themselves.

For each B site y there are a bounded number of A centers with the following property. Any proper rung of price T from a listed start to y has its start within \(O(t+T)\) of one of the centers. Take the largest A coordinate of a reference with B coordinate strictly below y, the smallest A coordinate with B coordinate strictly above y, and all reference coordinates opposite y itself, ignoring empty classes. In the case of equality the nearby reference gives the bound. If that reference is below y, the first center is either within \(O(t)\) on the left or on the right. In the latter case, unless at exactly the start, the second elementary test bounds the distance on the right by \(T+O(t)\). A fictitious left boundary can only serve in the former case. Reflect for a reference above y.

In particular a fixed \(y_i\) is assigned at most \(O(t)\) starts. Moreover
\[
               j-i>Ct\quad\Longrightarrow\quad y_j>y_i        \tag{1}
\]
for a fixed C. Indeed the two low rungs force weak order beyond a physical A separation of \(O(t)\). For an equal pair all the intervening positions in rank except \(O(t)\) near the ends must then have this very same target, giving (1).

For each record take actual arms from \(x_i\) to each of \(z_i,w_i\) as follows. Reach the open part of its failure path at a first hit through \(U_i\), or start there if \(x_i\) is internal to that path. Use the two tails as separate choices. Thus the two prices are
\[
                       h+e,\qquad h+D_i-e                       \tag{2}
\]
for a common approach cost h and \(0\le e\le D_i\). They need not be simultaneous. At a fixed label z **off P**, the positions of all its starts have a common center in A with distance at most the respective prices. Indeed a pair of the arms concatenates through z to a proper return, so the closed intervals of their radii about the starts intersect pairwise. For \(z\in A\) use that very site as center by the first elementary test. For \(z\in B\) use the preceding bounded list. Projecting any center to the number of starts at or before it changes the stated bounds in the rank coordinate by at most one. Therefore
\[
 \begin{gathered}
 \text{each label has }O(1)\text{ fixed centers in rank,}\\
 \text{and an arm of price T starts within }O(t+T)
       \text{ of at least one center.}                         \tag{3}
 \end{gathered}
\]
The centers are chosen once for all scales.

## 2. Long rungs with distinct tips

For \(T\ge t\), any family of vertex-disjoint actual rungs of prices at least T has size
\[
                                  O(p T^{-1/4}).                 \tag{4}
\]
We require disjointness of the interiors from the fixed part of the A-only layout used in the count. No assertion is made for rungs whose interiors conflict with that layout.

In fact [the direct matching argument](guided_activations.md#a-matching-at-one-price-scale) gives exponent \(1/2\), independently of references and even for unlisted A starts. Here are the details to specify the placement. Bin by price \([L,2L)\), \(L=2^jT\), so \(L\le p\) in every nonempty bin. Partition just A into consecutive blocks of \(\lceil4L\rceil+1\) sites with a possible short last block. Take one parity of these blocks. Between different selected blocks, every B tip of a later one lies strictly above every B tip of an earlier one, by the second elementary test and distinctness.

In each block with m rungs take at least \(\sqrt m\) of them in strict monotone order on B by Erdős–Szekeres, using A order, and drop at most one to keep an even number. Take them successively, using segments of B between the first and second, third and fourth, and so on. These segments are disjoint, regardless of which monotone order occurs in B. Use A forward between the second and third and so on. Different blocks have disjoint ranges on both rails and all the chosen rungs are private. Thus they give a single simple replacement on the A-only layout and the sum of the selected prices is \(O(p)\). Adding one error per block gives \(\sum\sqrt m=O(p/L)\). Since \(m\le6L\), this bounds the number of rungs by \(O(p/\sqrt L)\). Taking both parities and summing geometrically proves (4).

## 3. Large arms and exceptional labels

In (2) consider all arms to labels of Z. We require the following bound at any \(T\ge 4t\), after omitting once and for all records with a label having only one occurrence in the original list of failures. These omissions cost \(O(|Z|)\). Keep the omitted witnesses available as auxiliary routes.

First note the following alternative at a label \(z\in A\) reached at price at least T. Connect \(y_i\) through the connected \(U_i\) to the **first hit of the open interior** of the selected \(x_i,z\) arm, avoiding both ends. Keep the longer portion of the arm from that hit. This gives either an \(x_i,y_i\) rung or a \(z,y_i\) rung of price at least \(T/2\), avoiding the unused end and all other labels. This is a change of passage within the same private set. The number of records giving the first alternative at threshold T is
\[
                              O(pt T^{-1/4}),                   \tag{5}
\]
by (4), allowing for the \(O(t)\) multiplicity of \(y_i\), and at most two choices per record. In the second alternative z need not be a listed start, which is why we used the unrestricted version of (4).

We have
\[
 \#\{z:\text{a remaining occurrence gives an arm of price at least T to z}\}
                          =O(pt T^{-1/4}).                     \tag{6}
\]
Choose one occurrence for each such label. For labels on A use (5) and the second alternative, the latter once more thinning the \(y_i\)'s by \(O(t)\). For labels on B the selected arm itself is a rung, and one can use (4) directly after discarding repeated uses of a record.

For a label z off P choose a different original occurrence j of z and append to the arm from \(x_i\) a path from z to \(y_j\) through \(U_j\), avoiding \(x_j\). This gives a rung from the listed start \(x_i\) with cost at least T. All such choices are possible individually, since \(U_j\) is connected and sees both sites. Each record is used for at most two labels, one per projected endpoint, including as an auxiliary occurrence. Keeping a constant fraction makes the used pairs of records disjoint. Then thin by \(O(t)\) for distinct B targets. The resulting rungs are disjoint, so (4) proves this last case of (6). In particular, membership in the high-label list is paid by actual alternative accesses to the labels, not by charging each exponent independently against the whole exterior.

## 4. Reducing to one long end and one cheap end

Fix a dyadic price \(D\ge t^{40}\). The simple projection of its failures to Z has at most twice as many edges as sites, also when restricted to any subset of its sites. Indeed a parallel pair lifts to a cycle of length \(2D\). A simple dyadic cycle lifts with multiplier D. The actual failure paths have disjoint interiors outside Z. Thus this simple projection is dyadic-free, and the strict order comparison precludes a minimum-degree-three subgraph. In a growing denial sequence every finite order comparison is available. This also proves the small-price assertion of the statement.

Discard failures for which **both** arms in (2) cost at least \(\sqrt D\). Restrict the projection to the labels paid in (6) with \(T=\sqrt D\). This costs \(O(ptD^{-1/8})\) at price D. At every remaining failure orient the long end as z, the other end as w, giving arms with
\[
                D-\sqrt D\le c_z\le D+\sqrt D,\qquad c_w<\sqrt D ,
                                                                    \tag{7}
\]
by (2). For a long end on A, use the alternative construction in Section 3. Discard the first alternative at cost \(O(ptD^{-1/4})\). Thus in this case we now have an actual long arm **from \(y_i\) to z**, of cost at least \(D/3\). Still use the original prices (7) for locating the record. For other long ends use the original \(x_i\) arm. All discards so far, summed over \(D\ge t^{40}\), are \(o(p)\). By (6) only \(O(ptD^{-1/4})\) different long labels occur at a fixed D, with an absolute factor allowed for lowering the threshold to \(D/2\).

## 5. Concentrated groups

Fix \(0<\epsilon<1\). A group consists of all remaining records with the same price D and the same long label z. Call a group dense if it contains at least \(\epsilon D\) records. The number of records in all dense groups is \(o(p)\) for fixed \(\epsilon\).

Indeed by (3),(7) all ranks of one dense group lie in a bounded number of intervals of radius \(C_1D\), for a fixed \(C_1\). Split it according to these intervals, using the following selection. Choose just the **largest** part of each dense group, thereby retaining at least a fixed positive fraction of its records. Assign a record in overlapping intervals to only one of them. This largest part has at least \(c_1\epsilon D\) distinct w labels, by simplicity at price D. The fixed centers in (3) show that each such w has a center within \(O(t+\sqrt D)\) of its record's rank.

Enlarge each chosen interval to radius \(C_2D\) containing these centers. Take disjoint enlarged intervals greedily in nonincreasing D order. Any discarded interval is covered by tripling the radius of the interval that blocked it. Since all original start ranks are distinct integers, the selected largest parts together contain \(O(\sum D)\) records, with the sum over the disjoint enlarged intervals. Yet those intervals need \(c_1\epsilon\sum D\) centers, and there are only \(O(|Z|)\) centers globally. Multiplying back by the fixed fraction gives \(O(|Z|/\epsilon)=o(p)\) records, as claimed.

## 6. Sparse groups and simultaneous payment

Each remaining group contains fewer than \(\epsilon D\) records. By (3),(7) partition its ranks into \(O(1/\epsilon)\) clusters of diameter at most \(\epsilon D\). If the long end is outside A, discard singleton clusters. Otherwise discard the clusters with just one distinct assigned \(y_i\). The latter cost at most \(O(t)\) records per cluster by Section 1. Summing by (6) costs
\[
                  O\left(\epsilon^{-1}
                      \sum_{D\ge t^{40}}pt^2 D^{-1/4}\right)
                              =o(p)
\]
over dyadic D.

We now have one candidate for every surviving record. Use another record in its cluster, requiring distinct \(y_i\)'s when z lies on A. When z is outside A, the two arms through z give a genuine return between the two starts on A. When z lies on A, the two arms from the \(y_i\)'s give a genuine return on B, internally visiting z, with no other B hit. Each price is at least \(2D/3\). The two records have rank distance at most \(\epsilon D\). We use separately the A-return and B-return families.

In either family select greedily in nonincreasing D order. Forbid repetition of z and require the closed **rank intervals** between the two records of any two chosen candidates to be separated by more than \(Ct\), using (1). Therefore all selected actual return spans are disjoint on their respective active rail. This is immediate on A. On B, (1) puts every tip of one candidate strictly before every tip of the other when their rank intervals are separated in this order. Different selected candidates use distinct records. Their open interiors are disjoint, since their only possible common label outside the active rail was a repeated z. Thus the appropriate one-rail layout really permits all the selected returns **at once**, giving
\[
                                 \sum D=O(p)
\]
in each family.

A selected price D blocks only \(O(\epsilon D+t+1)\) candidate starts by the rank interval rule. Its own interval has length at most \(\epsilon D\) and every later interval has length at most that much. The **whole** charge by repetition of z is also \(O(\epsilon D)\), since the remaining records for that z at each smaller dyadic \(D'\) number at most \(\epsilon D'\) by sparsity. This geometric sum is the reason to count dense groups first. As \(D\ge t^{40}\), the number left in these two selections, including all candidates they blocked, is \(O(\epsilon p)+o(p)\) with an absolute coefficient depending only on the input constants. Letting \(\epsilon\downarrow0\) proves the theorem.

This conditional argument uses no estimate on the number of dyadic exponents above the polynomial threshold. The graph geometry supplies the centers and the simultaneous price tests. The counting of projected paths alone would still incur a logarithm of the largest actual path price. [Finite controls](check_high_arm_failures.py) and [receipt](check_high_arm_failures.txt) illustrate the ordered matching, group count and interval rule. The asymptotic assertion remains written mathematics.
