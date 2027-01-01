# Connectivity of the actual adjustable label pairs after arbitrary deletion

1 January 2027 UTC. This strengthens [the one-anchor estimate](shared_mark_growing.md) to all bipartitions of the actual labels, with a linear bound on total failed volume. It works at **arbitrary order** and directly on the unrestricted minimum. It uses [weighted star extraction](shared_weighted_cutoff.md), the [effective path threshold](shared_mark_finite.md), the [rooted prescribed-site argument](shared_mark_effective.md), the [leaf bound](shared_mark_scores.md), and [the finite torso lemma](shared_mark_torso.md). There is no marked slot loss or path exponent in the deduction.

## 1. The statement

Let X be a finite simple dyadic-free graph of order n, with d sites of degree below three. Let N be a numerical cutoff such that no nonempty simple dyadic-free graph of order strictly below N has minimum degree at least two with at most one bivalent. Infinity is allowed, with \(n/N=0\). Take any set Y of actual vertices.

For a component W of \(X-Y\), its labels are its different actual neighbors in Y. Fix \(r\ge1\). On the labels form a simple graph \(L_r(W)\). A pair uv is an edge when a simple u-to-v path with nonempty open interior entirely in W has the following property.

* It traverses r pairwise vertex-disjoint copies of a **single** ordinary 2-connected two-port body, in the same orientation up to isomorphism. Each copy has order at most an absolute computable constant \(D_*\) independent of r and lies **entirely in W**, including both ports. Its nonports retain their full stars in X.
* Any tuple of actual through options in these copies gives a simple u-to-v path with the same fixed exterior, in particular the same first and last incidence. The options at each copy include two lengths differing by one.

Thus each edge supplies a fixed-incidence interval of width at least r. No disjointness between different edges of \(L_r(W)\) is claimed.

**Theorem.** If X is 2-connected and \(|Y|\ge2\), then
\[
           \boxed{\displaystyle
            \sum_{W:\ L_r(W)\ {\rm disconnected}}|W|
                          \le C_r (|Y|+d+n/N).}                   \tag{1}
\]
Here \(C_r\) is computable subject to the stated inputs. Every nonempty W has at least two labels in this setting. The theorem holds even if some component has order greater than N, and without any restriction on the number of incidences to a single label. For example in a 2-connected minimum, at **every** choice of two distinct terminals, there is such a path once \(n\) exceeds an absolute threshold depending only on r. The first and last incidences can depend on the terminals and on r.

Here is a more general assertion proved at the same time. Drop 2-connectivity. For every W with at least two labels and disconnected \(L_r(W)\), choose any bipartition into two nonempty classes with no edge between the classes. Let \(P_W\subseteq W\) be the union of the open parts of all simple paths from one class to the other with interior in W. Then (1) holds with \(|P_W|\) in place of \(|W|\) on these components. In particular for arbitrary two terminals s,t in a connected graph, their whole through core has order at most \(2+C_r(2+d+n/N)\) if no path has the indicated switches. Take \(Y=\{s,t\}\). A direct edge with no internal vertex adds no other sites.

## 2. Two auxiliary finite order bounds

**Linear padding.** In any finite graph on f sites one can hit every connected set of order at least t with at most j distinct exterior neighbors by at most
\[
                     (1+j(j+1)/2) f/t                              \tag{2}
\]
sites for positive integer t. At a round with i exterior neighbors allowed, \(i=j,j-1,\ldots,1\), use a spanning forest of the current graph. In each rooted tree select a deepest vertex whose remaining subtree has order at least \(t/i\), ignoring that whole current subtree in the further selection. Repeat and then delete just the selected vertices, at most \(if/t\) in all. Every remaining forest component has order less than \(t/i\).

If a target U misses the selected vertices, each component of the forest restricted to U has an edge to a vertex of the current exterior of U. Otherwise U would contain a whole original tree in this round and meet the selection there. If no exterior neighbor had been selected either, each of the forest components on U would be in one of at most i surviving forest components containing those neighbors. Their total order is strictly less than t. Thus at least one current exterior neighbor has been deleted. U is still connected, and its exterior has decreased by at least one. Use **one common next round** on the remaining graph, with no branching by the identity of the deleted neighbor. At zero exterior neighbors take one vertex per remaining component of order at least t. This proves (2), refining the [forest padding argument](../../astra63/unrestricted_anchor.md#padding-to-hit-all-large-sides-at-small-vertex-boundary). In particular the cost at \(j=2\) is at most \(4f/t\).

**Removing strict order from two local consequences.** In this proof we may require \(N>N_0(r)\) for any fixed computable cutoff set below. Otherwise (1) follows from the trivial charge \(n\le N_0(r)n/N\). Here are three observations used at larger N.

1. We may use \(4v\) as an edge bound in **every** simple dyadic-free graph of order v, regardless of v. For a proof take \(s=128\) and \(K=2^{s^{10}}\) from [direct star extraction](../../astra63/direct_star_cutoff.md), requiring \(N>K\). A nonempty subgraph of minimum degree five with no initial damage would yield an induced subgraph of order at most K with all but a \(2/s\) fraction retaining these degrees. Its average degree exceeds four. At its strict order it must be 2-degenerate, a contradiction. Thus all the graphs in question are 4-degenerate. This use of a large fixed threshold is optional if one uses a separate hereditary edge bound.
2. Fix k. The prescribed-site bound of [the effective path argument](shared_mark_effective.md) holds at arbitrary order for \(N\) above a computable \(N_0(k)\), with an increased computable coefficient A. More precisely if marks Z cover the low sites, M meets every unmarked connected set with at most two exterior neighbors, and all paths off Z have at most k M sites, then the graph's order is at most \(A|Z|\). To verify this put \(s\ge\max(2^{20},8B_k)\) integral, where \(B_k\) is the strict-order coefficient. Use \(N>2^{s^{40}}\). If \(|Z|\) is at most \(1/(2s^5)\) of the order, apply [weighted extraction](shared_weighted_cutoff.md#1-finite-lemma) at constant weight one and \(\mu=1/2\). The extracted order v is below N, with at most \(2v/s\) damaged sites, at least one by strict comparison. Use these as marks. Every open star is unchanged, so M still hits the required sets and every surviving path obeys the cap. This gives \(v\le B_k(1+2v/s)\le4B_kv/s<v\). Hence one may use \(A=2s^5\).
3. The [finite path search](shared_mark_finite.md) at fixed \(B,\eta\) works at arbitrary order for \(N>2^{s^{40}}\) with its **returned** s. Its proof uses strict comparison only for the extracted graph of order at most \(2^{s^{40}}\) and the preliminary through-order \(s^9+3\) test. The bounded-contact and path mass assumptions are unchanged.

## 3. True stars before merging any labels

Choose one failed bipartition as in §1 in each counted component W. Temporarily merge the labels of the two classes to vertices x and y, retaining individual incidence records at each end, suppressing duplicates and adding \(xy\). No dyadic test is made on this graph. All internal sites adjacent to Y are on a simple x-to-y path through W by connectivity of W. The component \(P_W\) of used sites is exactly the interior of the through core after deleting the formal edge. Each off-core component has a unique attachment there, by the block-tree description of the union of all terminal paths. It has no Y incidence, so its attachment is a site of \(P_W\). It follows also that \(P_W\) is connected, since W is. In a 2-connected X no such omitted part can exist. Thus \(P_W=W\) in that case.

Take F to be the **actual induced graph of X** on Y and all these \(P_W\), and write \(f=|F|\). Mark Y, all original low sites of F (meaning low in X), and every attachment to an omitted part. Each lost joint costs a different omitted component. One without an original low site has at least \(N-1\) sites, since keeping its joint and pruning that joint if a leaf would otherwise give a smaller one-defect graph. Thus this marking costs at most \(|Y|+2d+2n/N\). At infinite N there is no such part without an original low site.

At finite N add the padding (2) in F at \(t=N-2,\ j=2\). Here and below use integer N. This costs at most \(8n/N\). For \(N=\infty\) no padding is needed. Denote the total marked set by Z. Then
\[
               |Z|\le e:= |Y|+2d+10n/N .
\]
Every unmarked set in F has unchanged X stars. Each nonempty connected unmarked set with at most two outside neighbors has order at most \(N-3\) when N is finite. Thus all actual closed two-contact comparisons on such sets have strict order. As usual the case of at most one outside neighbor is impossible by restoring and possibly pruning the joint. Call the remaining two-contact sets shores.

Take M to consist of one site per inclusion-minimal shore, and \(D_*=3A_0\) as in [the path packing proof](shared_mark_paths.md#2-prescribed-sites-and-a-short-path-alternative). Those minimal shores with both contacts included are actual bodies of order at most \(D_*\). Their open parts are disjoint and no contact is in another open part. These statements use the [minimal-shore proof](shared_mark_groups.md#3-placing-one-site-in-each-minimal-shore), with the following order check. In uncrossing two shores, the connected union if it had at most one exterior neighbor is itself hit by the padding unless it has order at most \(N-3\). Hence the lower bound two on its exterior holds without testing a large graph. The disjointness and two-incidence arguments then go through.

## 4. Applying the failed cut

In the formal graph at W keep \(P_W,x,y\) and the edge \(xy\), calling the result H. It is 2-connected since every ordinary site is on a simple x-to-y passage. After an ordinary deletion each remaining part still reaches one of the two terminals, which are joined by \(xy\), and either terminal can be deleted leaving all ordinary sites connected to the other. Each x-to-y path other than this formal edge uses at each end one recorded actual incidence into the corresponding label class. Restore one original incidence at either end. They are different labels since the classes are disjoint. The result is a simple physical path.

Let J bound the number of oriented body types of order at most \(D_*\) as in [the short path proof](shared_mark_paths.md#2-prescribed-sites-and-a-short-path-alternative), and set
\[
                   t=2rJ+2,\qquad B=t b_t,
\]
where \(b_t\) is the [leaf-score order bound](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound). Every x-to-y path in H visits at most t sites of M. Indeed on its actual opening each such site is on a full traversal through its own minimal shore. Drop the at most two traversals using the first or last incidence. Any others lie entirely in W, contacts included. If more than t marks occurred, orienting the path and taking every second occurrence in a most numerous oriented type would supply the required r disjoint complete choices with the same first and last incidences, contrary to the cut. All replacements take place inside one real path.

Every shore in F has order at most B. It is in one \(P_W\). Take a formal x-to-y path through one of its sites and open it to its two actual labels. The shore has only two actual contacts, so the entire shore passage can be replaced while keeping this pair of labels. If its order exceeded B, the [leaf-score argument](shared_mark_paths.md#2-prescribed-sites-and-a-short-path-alternative) would supply a through route visiting at least \(t+1\) different sites of M. It works even if a through option changes the first or last incidence, since the actual labels remain fixed. The new path still projects to an x-to-y path, contrary to the preceding bound. Here each leaf's open ordinary interior contains a minimal shore, and one selects that leaf passage through its prescribed site. Distinct visited leaves use disjoint open interiors. All orders used in this argument are below N by the padding.

## 5. Two formal terminals in the torso calculation

In H take \(S=(Z\cap P_W)\cup\{x,y\}\). Construct D through S by the ears of [the torso proof](shared_mark_torso.md#1-terminal-hypothesis-and-conclusion). Its sites outside the two formal terminals are covered by at most \(|S|\) disjoint real paths inside \(P_W\). Every cycle of H has at most \(2t\) sites of M, by the two disjoint approaches from x,y to the cycle and the two separate terminal paths. This charge uses cycles in H for counting, never as physical closed routes in X.

We need the following version of that proof with **both** terminals allowed to stand for many labels. Compress maximal connected two-contact sets avoiding \(S\cup N_H(x)\cup N_H(y)\). They have actual exterior and hence order at most B. For a path avoiding D and lying in one block of \(H-\{x,y\}\), project it as in [§2 of the torso proof](shared_mark_torso.md#2-removing-the-small-two-contact-pieces). If either formal terminal is deleted among the at most two tested sites, connectivity on the surviving path sites follows from the original physical block after at most one further loss. If neither is deleted, any component of the projected deletion missing S would lift to an open set behind at most two sites avoiding both formal neighborhoods, contrary to maximality. Since D is 2-connected, a separation then requires two sites of D removed, in which case the path itself survives. Thus the same inseparability and [Locke calculation](shared_mark_torso.md#3-counting-the-marks-inside-one-block) give a bound of \(5t+4B+3\) in one block.

For a path through a chain of blocks of \(H-\{x,y\}\), pay this bound for its first and last blocks. If any middle blocks remain, the portion between the two extreme internal joints has an extension to a terminal at each end. Indeed beyond each of those joints toward the corresponding endpoint there is an entire open branch, and it must see x or y since H minus the joint is connected. The two extensions are in disjoint branches. If they reach different formal terminals this gives an x-to-y path. If they reach the **same** formal terminal it gives a single simple cycle in H. Either charges at most \(2t\) visits to M. Thus in all cases a path missing D has at most \(k=20(t+B+1)\) such visits.

## 6. Summing the actual costs

Take A from §2 item 2 for this k. Choose \(R\ge16A\) at least the threshold of §2 item 3 for \(B,\ \eta=1/(16A)\). Let
\[
         b=10^4R,\qquad L=1+\lceil\log_2(b+2)\rceil,\qquad T=10^6RL .
\]
Include \(b+2\) and all fixed cutoffs required in §2 in \(N_0(r)\). Suppose \(N>N_0(r)\). With m the number of tested components, \(m\le e+f/b+4|Y|L\). Indeed at most \(|Z|\le e\) have a marked site in their open core, and at most \(f/b\) have more than b open sites. In each remaining core every ordinary site retained all incidences and had degree at least three before the fold. Merge all exterior contacts into one vertex. A duplicate or a one-defect test through order \(b+1<N\) gives a proper power path between two different actual labels, including price two. The projection at each power is simple and dyadic-free by doubling and lifting on disjoint open cores. Use §2 item 1 even if \(|Y|\ge N\). This proves the count.

If \(f>T e\), the number p of paths in the disjoint covers of all the \(D-\{x,y\}\) satisfies
\[
             p\le 2m+|Z|,\qquad
             |Z|+2p\le (7+16L)e+4f/b\le f/R.
\]
When there is any tested component, \(|Y|\ge2\), so \(f>R\). These paths are physically disjoint across different open cores. The finite path transfer gives total covered order at most \(\eta f\). Add their union to Z. By §5 every path avoiding the new marks visits at most k sites of M, and M still hits every remaining unmarked shore. Item 2 of §2 gives
\[
                             f\le A(|Z|+\eta f)<f,
\]
a contradiction. Consequently \(f\le T e\). Including the small-cutoff case, we can use \(C_r=\max\{10T,N_0(r)\}\) in (1).

## 7. Reading the result

For \(r\ge h-1\) every surviving pair in \(L_r(W)\) supplies **all** residues modulo h on one fixed pair of real incidences. Connectivity means every bipartition of the actual labels has at least one such crossing pair. It does not assert simultaneous paths for distinct pairs, or all residues at every prescribed pair of a multi-label component. The term \(|Y|\) charges distinct names only, without incidences. In particular, with \(|Y|\ge2\) and an actual 2-connected minimum, all but \(O_r(|Y|+1)\) surviving vertices lie in components with this connectivity. Letting r grow by the inverse of the computable \(C_r\)'s gives a quantitative test at the actual ratio \(n/(|Y|+d+n/N)\). The thresholds are very large and have not been evaluated.

[Finite controls](shared_label_check.py) and [receipt](shared_label_check.txt) test 2,419 actual label bipartitions, 22,888 restorations of endpoint incidences, 9,848 connectivity tests after projection, and 339,398 connected padding targets. The synthetic graphs are used only to verify the combinatorial operations. No assumption of dyadic exclusion or numerical evaluation of the threshold is inferred from those fixtures.
