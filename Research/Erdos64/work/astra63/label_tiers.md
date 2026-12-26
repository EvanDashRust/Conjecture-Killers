# Extracting sparse label sets from a cut of fixed fractional size

Use the [growing embedded setup](bare_high_linkage.md). Thus X is dyadic-free, of order at most the one-defect minimum N, in a finite simple 3-connected H. A maximizes the total order \(m\to\infty\) on at most \(h=o(m)\) paths. The initial cut C of size \(o(m)\) includes all lost incidences. Write \(G(B)\) for the return core in \(X-B\) with terminals \(T(B)=A-B\), for any larger cut B. All edges and paths in these cores are physical. For increasing cuts the cores decrease.

We first obtain a fixed positive tolerance simultaneously for every **sparse** recut. Then we allow a new cut \(C_0\supset C\) of sufficiently small but **fixed fractional** size. The distinction matters. The sparse-cut results are never applied directly to an arbitrary such \(C_0\).

## Uniform tolerance for sparse recuts

After taking a subsequence, there is an \(\alpha>0\) such that for every sequence \(B\supseteq C\) of size \(o(m)\), every region R in \(G(B)\) with
\[
                    |T(B)-R|+|\partial_{G(B)}R|\le\alpha m             \tag{1}
\]
has \(|R|/m\to\infty\). This remains true on all further subsequences.

To prove it, for positive integers k,j consider at index i the minimum of the left side divided by m for \(|R|\le km\), \(|B-C|\le m/j\). Pass to simultaneous limits for all fixed k,j. For fixed k these limits are nondecreasing in j. Call their limit as \(j\to\infty\) by the name \(b(k)\). For each fixed k it is attained asymptotically along a sequence of **sparse** recuts by choosing j increasing slowly. If \(\inf_k b(k)=0\), take the union of the corresponding recuts over k up to an integer increasing sufficiently slowly that the union is sparse. At every fixed k, intersect its region with the smaller core for this union. Neither the missed terminals nor the outside boundary can increase. This would give [bare localization](bare_localization.md) for every fixed tolerance on a single sequence, impossible. Thus take \(\alpha<\inf_k b(k)\), also below one. Any violation on a further subsequence would give \(b(k)\le\alpha\) at some fixed k, by testing each fixed j.

## Successful pieces and truly different labels

Let \(D=G(C_0)\), \(T_0=T(C_0)\). Consider different joints linked simultaneously to \(T_0\) in D, allowing trivial paths. In a hanging component at each joint take a successful W, possibly at the end of a fixed bounded number of failed bridges. Its base a is either its joint or reached from that joint by the bridge path. The spare is a itself at lead zero, and the inward neighbor at lead one. W has the [actual three sockets](folded_spacers.md#physical-reading-for-private-records), possible unit lead and two distinct labels y,z in \(C_0\). The open bodies miss A and all cuts at issue. Let M be the longest internal path length in the open body. For this step we assume the stated successful-piece geometry, not a global fold conclusion at \(C_0\).

Here are two different estimates as the minimum M of the selection tends to infinity.

1. If each has at least one label off A, the number of records is at most
\[
                              2|C_0-A|+o(m).                     \tag{2}
\]
Use an off-A label at each. The linkage trimmed at its last \(T_0\) site, bridge prefix and lead, and the actual W passages give private arms with a unit change and diverging maximum. Apply [the private arm inequality](ui_scales.md) with point set \(C_0-A\). It has no sparsity requirement on that set.
2. Suppose both labels are on A and one can designate **distinct** y's across the records. Then the number is \(o(m)\), irrespective of the cardinality of \(C_0\).

For the second estimate let p be the maximum price from the source x to its designated y via the fixed access and W. All records are private off their last labels, and their sources are disjoint from \(C_0\). The price p diverges and there is a unit menu below it by the [three-socket bounds](short_exterior_connections.md#proof). Label z gives a third tip. From its inward socket travel toward the y socket on a cycle in the trimmed 2-connected body, taking an arc avoiding the spare. Stop at first contact with the longest main passage. This is an internal site. The cost of the arc is at most the circumference, at most twice p by disjoint links from the spare and y socket. The resulting third prices to x and y are \(O(p)\) with sum at least p. As usual they are separate alternatives.

Both formal separations to z tend uniformly to infinity. From x this follows by the same diverging maximum to z and packing optimality. For y,z it is important to avoid x even if x is the spare. Delete the spare from the trimmed body. The two label sockets are still connected, and every remaining vertex lies on a simple path between them. Otherwise a component outside this terminal core would have only its joint and possibly the spare as H neighbors outside, contrary to 3-connectivity. No label socket can be in such a component. If the maximum socket-to-socket length in this graph stayed bounded, every site would be within bounded distance of the sockets. Restoring the spare and the two actual label edges as boundary, [the radius bound](radius_N.md) would bound the order. Equivalently, take the three exceptional sockets as boundary before deletion. This contradicts \(M\to\infty\). Thus the y,z passages through the body **avoiding the spare** diverge in maximum price. Their interiors miss all packing sites. By optimality the formal separation diverges, as asserted.

Color the labels to keep designated y's separate from all retained z's, losing at most a constant factor. The [three-tip estimate](r2.md#a-counting-consequence-of-r1) applies with the **two diverging separations** alternative, and its fixed-menu version for the unit. This proves the second estimate. We use the numerical packing estimate only. No supposition that X is at the two-defect minimum is made.

## Choosing a fixed budget

Choose \(0<\epsilon<\alpha/100\). There is a fixed \(\delta\in(0,\epsilon)\) so that for every \(|C_0|\le\delta m\) as above, eventually the joints violating the [joint and full tree conclusions](joint_degree.md) have linkage at most \(\epsilon m\) in D to \(T_0\). Include every failure of the old successful-piece geometry or of the original failed-bridge descriptions in this test. Otherwise cuts at successively smaller fractions on successively later indices give a sparse-cut sequence violating those conclusions. Use Menger to hit all those links, paying \(\epsilon m\). At every remaining reachable joint the number of original hanging components is bounded, the failed parts are actual bridge trees of total size at most sixteen and depth at most ten, with at most one successful decoration per base. In particular the total number of successful pieces per such joint is bounded by an absolute constant. The assertions refer to the original D before applying this separator.

By (2) there is a fixed threshold for M at which joints with any qualifying off-A labeled piece have linkage at most \((2\delta+\epsilon)m\) eventually, restricting to joints passing the preceding tests. Otherwise take thresholds tending to infinity and one such record per linked joint. Separate these joints too. Their labels need not be negligible individually, and the term \(2\delta\) is paid just once.

## A different sparse set for each demanded accuracy

Let \(\theta_j>0\) be **any** sequence tending to zero. For each fixed j take a small \(\beta_j>0\), with \(\beta_j\le\theta_j/2\) and \(\sum_j\beta_j\le\epsilon\). Choose increasing finite thresholds \(L_j\), above the off-A threshold and above any prescribed finite lower bounds at each j. By estimate 2 they can be taken so that eventually the maximum number of jointly linked different joints carrying W's with \(M\ge L_j\), both labels on A and **distinct designated labels**, is at most \(\beta_j m\). All thresholds are for the one sequence, uniformly over cuts of the allowed size by the same contradiction argument.

Fix an achieving family at this threshold. Let R be its set of starts on the joint side and \(Z_j\) the set of designated labels. Every new joint with a qualifying W having a label outside \(Z_j\) can add no rank to R. Otherwise retain all the old starts with rerouted paths and add this new start with that new label. Thus the union of R and those joints has rank \(|R|\) by submodularity of vertex linkage. Take a separator of size at most \(\beta_j m\) meeting all their paths to \(T_0\), including the old starts in the family to be separated. The separator need not contain the starts. In particular any joint still reached outside the separator has **both** labels of every such W in \(Z_j\). The \(Z_j\)'s need not be nested.

Use this for all \(j\le J_i\) with \(J_i\to\infty\) sufficiently slowly that the assertions hold together. Let F be the union of these separators and the first two. Its cost is at most \((3\epsilon+2\delta)m\). Set
\[
                                C_j=C\cup Z_j .
\]
At surviving reachable joints every W with \(M\ge L_j\) has both labels in \(C_j\). No site of its open body can belong to \(G(C_j)\): the labels are absent and its only other exit is the one base. This applies also below failed bridges. We use \(D\subseteq G(C_j)\) rather than assuming any old hanging component remains one whole component at the other cut.

## Recovering the order of the actual smaller core

For **any** further deletion \(P\subset D\) of at most \(\epsilon m\) sites, let R be the component union of \(D-(F\cup P)\) reached by the remaining \(T_0\). Then
\[
                              |R|/m\longrightarrow\infty .       \tag{3}
\]
Suppose instead \(|R|\le K m\) for a fixed K along a subsequence. At joints in R list the M's of all successful pieces. The list has length \(O_K(m)\). Pass to limits of counts divided by m at each finite value. Choose a fixed b so large that the sum of these limits over **finite** values greater than b is less than \(\epsilon/2\). Take \(j_i\to\infty\) sufficiently slowly with \(j_i\le J_i\) such that the number of entries in \((b,L_{j_i})\) is at most \(\epsilon m\). This is possible by the limits at each fixed upper cutoff. Delete the corresponding joints, a set E of at most \(\epsilon m\) sites. The large tail at \(L_{j_i}\) was not paid for by this discard.

Now \(B=C_{j_i}\) is sparse. In \(G(B)\) delete the sites of
\[
                             C_0\cup F\cup P\cup E
\]
that are present, and take the remaining component union meeting the remaining \(T(B)\). It satisfies (1), since each of the two bills is at most the displayed deletion size and \(2(\delta+5\epsilon+2\delta)<\alpha\). All starts are in \(T_0\). Any part in D is contained in R: paths in \(X-C_0\) cannot leave D and return at another site. Each additional vertex is in a component hanging at a joint of \(R-E\) in \(X-C_0\). Only the bounded bridge trees and the pieces of maximum at most b can contribute, since the larger ones either cost a discarded joint or miss \(G(B)\). Each small piece has bounded order in terms of b by [bounded radius](radius_N.md) with its base and two actual labels as boundary. There are boundedly many at one joint. Thus the whole region has order \(O_{b,K}(m)\), contradicting (1). This proves (3).

The argument is at the fixed-fraction cut only after the initial uniform tolerance has been secured. It uses the real packing for all order comparisons, and tests (1) only at the genuinely sparse sequence \(B=C_{j_i}\). The sequence of references in the proof of (3) can be chosen afresh for that contradiction. A separate diagonal is needed to use the resulting large region.
