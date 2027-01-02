# A common set supporting every near-minimum separator

The combinatorial part applies to any finite simple graph. The estimates at a candidate minimum distinguish the path and contact inputs. All separators are vertex sets and all sizes count actual vertices. The theorem includes crossing families, not just one decomposition tree.

## 1. The construction and its finite guarantee

In a graph G take any label set Y of actual vertices. Two extra formal labels may optionally be attached, each to an arbitrary prescribed subset of vertices. Let \(Y_0\) consist of Y and these extra labels if used. The extra labels will be used only to specify pairs of terminal sets. They play no role in a cycle, degree or order comparison.

One round from \(Y_i\) is as follows.

* For each component C of \(G-Y_i\), take the list of **different** neighbors in \(Y_i\), including any formal ones.
* For each such name choose one actual neighbor in C. Inside C connect the chosen sites by a tree, pruning leaves that were not chosen. A singleton is permitted. Empty lists require no tree.
* Add the tree sites to \(Y_i\) to obtain \(Y_{i+1}\). The working graph is always the original graph with the fixed optional labels. No proximity edges, contractions or clique completion are used.

Let \(b_i\) be the sum of the list lengths. The new set is a union of at most \(4b_i\) vertex-disjoint physical paths, counting singletons. In a tree on a list of b representatives, all leaves belong to the list, and there are at most b branching sites. Delete the branching sites as singletons. Their summed degrees are at most \(3b\) by the degree identity, and the remaining paths number at most \(1+2b\). This also covers the cases of one or two representatives. Different components are disjoint.

**Lemma 1.** For any \(j\ge0\), arbitrary deletions within \(Y_0\), and fewer than j further vertex deletions, the induced graph on \(Y_j\) with the surviving formal incidences preserves **the entire connectivity relation** on surviving \(Y_0\) labels.

Here and below the zero-further-deletion conclusion starts at \(j=1\). For the proof let D be all deleted sites. Among the j disjoint batches \(Y_{i+1}-Y_i\) at least one misses D. Simplify any surviving path between old labels. Between successive visits to \(Y_i\), a direct edge needs no change. A nontrivial excursion has both ends contacting the same component C in that round. Join them via the chosen representatives and tree. Its interior is in the missed batch. This gives a walk in the surviving induced graph, which can be simplified. The reverse implication is by containment. The proof does not route several demands disjointly.

**Lemma 2.** Every vertex of every inclusion-minimal separator S between two labels of \(Y_0\), with arbitrary prescribed additional labels of \(Y_0\) removed first, and \(|S-Y_0|\le h\), lies in \(Y_h\). A separator here may also remove labels other than the two tested endpoints.

Indeed for \(v\in S-Y_h\), the two labels are connected after restoring v by minimality. There are now at most \(h-1\) deletions off \(Y_0\), so Lemma 1 supplies a path avoiding v. This contradicts separation. For h zero this is immediate. The same proof applies to the union of individual essential sites, requiring only that restoring the site in question reconnects the two labels.

**Theorem 3 (arbitrary minimum value, fixed additive excess).** Specify two subsets A and B, and allow a separator to delete endpoints. Let k be the least size of a separator. Take k pairwise vertex-disjoint A-to-B paths by vertex Menger, marking their union P. Use the two formal labels attached to A and B and \(Y=P\) in the construction. Then **every inclusion-minimal A-to-B separator of size at most \(k+h\)** lies in \(Y_h\). The same induced set preserves the separator tests for any failure pattern D with \(|D-P|<h\). At \(h=0\) the k paths themselves contain all minimum separators. At every threshold the sets are nested.

Every separator must hit all k paths and therefore spends at most h sites outside P. Apply Lemma 2 (and Lemma 1 for connectivity). A vertex in both A and B can be represented by a singleton path. This proof works for any **specified** disjoint packing of k paths, even below optimum, if the tested cuts have size at most \(k+h\). In particular sparse annular cuts can be measured relative to the actual packing at their own interfaces. To protect A and B from deletion one must separately arrange the disjointness convention. We use endpoint deletion throughout.

## 2. Uniform bounds in a true minimum and inside local tests

Write \(W\) for a region of order w with z marked vertices including all lost incidences and original low sites. The two needed input functions are

\[
 \begin{split}
 {\cal P}_W(t)&=\max\big\{\text{number of sites on at most t
                          disjoint paths in W}\big\},\\
 {\cal B}_W(t)&=\max_{|Y|\le t}\sum_{C\ \mathrm{component\ of}\ W-Y}
                                   |\partial_W C|.
 \end{split}
\]
Repeated high-degree contacts count once **in each component**. Use \(z\ll w\) only for nontrivial estimates. The next inequalities are finite statements about these two functions.

There are \(O(1+z+t)\) components of \(W-Y\) in a candidate H. In a proper subgraph take a 2-degenerate ordering, valid by strict order. The earliest vertex of a component either is low or has an earlier neighbor in Y. Each deleted vertex pays for at most two such components by its later degree. For H itself start with a vertex of degree at most three, then use the strict order. The first vertex pays for at most three or is the one uncovered start. A vertex of degree at most three exists by minimality since otherwise deleting one site leaves minimum degree three. Hence the two formal labels, if used, add at most \(O(1+z+t)\) list entries. Uniformly, with \(y_i\) counting only actual sites,
\[
 y_{i+1}\le y_i+{\cal P}_W\big(4{\cal B}_W(y_i)+
                                         O(1+z+y_i)\big).        \tag{1}
\]
For a start consisting of arbitrary labels alone there is no component correction.

The following conclusions are separate.

1. For \(W=H\), V806 gives \({\cal P}_W(o(w))=o(w)\), since H is 2-connected. For a proper induced W, [Proposition 2 and its corollary](BridgeTheorems.md#2-the-additional-force-of-bc-strong-off-balls) give the same when \(z=o(w)\) under BC-STRONG. This does not need a power exponent. The statement also holds on any 2-connected W at strict order with \(o(w)\) lows without BC.
2. Use the qualitative boundary-name bound \({\cal B}_W(o(w))=o(w)\) with \(z=o(w)\). One route is M/shared_tree_carriers.md §2. A weaker-input option follows the same proof in S/all_boundary_names.md §§2–5. Given \(y+z=o(w)\), take \(V=\min(N,w/(1+y+z))\to\infty\), \(R=\lfloor V^{1/500000}\rfloor,\ B=\lceil C_0R^{1000}\rceil\). Use the stated fragmentation and actual-bin inputs there with \(\sigma=1/3000\). At the only path-power step, apply W's **block-contained** bound V806 §2 to the disjoint fragments in S §4. There are \(O(w/B^\sigma)\) of them, so the cost is \(o(w)\). The projected bridges cost \(O(B^2 y)=o(w)\). The collinear estimate in §5 then adds \(O(B^{1/10000-\sigma}w+B^{101} y)=o(w)\). This replacement uses the bin, projection and point-count inputs of that proof and their own comparison guards. It makes no claim to reprove them. If one has the marked partition from E, one may take the auxiliary deletion directly at scale B with H's prescribed sites and the lows marked. Its size is \(O(w/R)\) by any fixed partition exponent above \(1/1000\) and small mark exponent. Components have order at most B and \(B+2<N\) eventually. Alternatively a bounded degree in W gives \({\cal B}_W(y)\le\Delta y\) directly.
3. Under these inputs (1) implies that for **each fixed h**, if \(k+z=o(w)\), then
\[
       \boxed{\left|\bigcup_{\substack{S\text{ inclusion-minimal }A,B\\
                                              |S|\le k+h}} S\right|
                                                  =o(w).}        \tag{2}
\]
Indeed \(y_0\le{\cal P}_W(k)=o(w)\) and each round preserves this property. With \(o(w)\) initial actual labels, all the connectivity and minimal separator tests of Lemmas 1–2 have the same conclusion. The constants are independent of A, B, the degree and the number of tests. A fixed number of applications of uniform estimates is essential.
4. With P of the ledger for \(W=H\) or a 2-connected W, and the quantitative boundary-name estimate with guarded path substitution, take fixed \(0<\delta_1,\delta_2<1\) for the two functions, so that each divided by w is \(O(((1+z+t)/w)^{\delta_i})\). On exposed W under BC-STRONG one can use M/radial_uniform_bridges.md (1), with the first exponent reduced to \(\delta/(2-\delta)\). Then with \(\chi=\delta_1\delta_2\),
\[
   \frac{1+z+y_h}{w}
       \le C \left(\frac{1+z+y_0}{w}\right)^{\chi^h}
       \le C'\left(\frac{1+z+k}{w}\right)^{\delta_1\chi^h}       \tag{3}
\]
in the Menger start. The constant from the recurrence is raised at most to \(1/(1-\chi)\). This allows \(h\le(1-\epsilon)\log\log(w/(1+z+k))/\log(1/\chi)\) at a growing ratio, with fixed \(0<\epsilon<1\). In the actual-label start only the first inequality is needed. The extra quantitative input is not inferred from V806.

These arguments use the multiple occurrences theorem only for each current list of actual labels. They do not assume a low count in the induced graph on \(Y_h\). That graph can lose most of its own incidences. This is why a small connectivity-preserving subgraph is not immediately the required induced test.

## 3. A localization law for all separators at once

For a graph W let \(D_h(L)\) be the union of all separators S with \(|S|\le h\) for which two different components of \(W-S\) each have at least L sites and each touches **every** member of S. The components need not be the largest. Such an S is minimal for every pair taking one site of each of the two components. Conversely, an inclusion-minimal separator between specified surviving sites has this full-neighbor property at their two components. Indeed restoring any single member must reconnect the pair.

**Theorem 4.** Under the qualitative inputs of §2 with \(z=o(w)\), for every fixed h and \(L\to\infty\),
\[
                    |D_h(L)|=o(w).                              \tag{4}
\]
With (3), for \(L\ge2\),
\[
           |D_h(L)|\ll w\big((1+z)/w+1/L\big)^{\chi^h}.          \tag{5}
\]
Constants in (5) can be taken independent of h. In particular at the true 2-connected minimum fixed-order separators cutting off large pieces have vanishing union, **including crossing and high-multiplicity ones**, without invoking BC. BC-STRONG extends the same analysis into a sparsely exposed proper induced region, measured against its own order.

Choose independently each site as an initial actual label with probability \(1/L\). For each vertex in the union fix just one witnessing cut and two full components. With probability at least \((1-e^{-1})^2\) both receive a label. The vertex is then in \(Y_h\) by Lemma 2, even if other marked sites lie in S. Sum over vertices. For (5) use concavity in (3) at the mean initial label count \(w/L\). For (4) one can restrict to at most \(w/\sqrt L\) labels at cost \(o(1)\) probability by Markov. There is no union bound over the number of separators. Equivalently at a uniform vertex the size of the smaller full side of any fixed-width minimal cut through that vertex is tight. For fixed h the quantitative version gives a positive moment strictly below \(\chi^h\) when \(z=O(1)\), by summing dyadic thresholds through w.

**A consequence for a long nested hierarchy.** A strict chain of different minimal cuts from §3 need not have different vertices at every position. But when their shores are nested and each cut is the exact exterior of the inner shore, which is a full component, one can count changes by sites. For an increasing sequence of connected shores \(U_i\) of this form, if a next shore contains any new site it contains at least one member of \(\partial U_i\), by connectedness. Charge this site in \(U_{i+1}-U_i\). Thus at most \(1+|D_h(L)|\) such cuts occur on a chain with both full sides of order at least L. The charge adds over disjoint open gaps. This applies to any fixed h at once without classifying h-cuts one by one.

There is an even simpler form for a near-minimum chain separating **the same two terminal sets**, with fixed additive excess. The change count is bounded by (2) plus one, using no full-side size condition, when each increasing connected shore has its exact cut as boundary. For instance this works for successively later cuts on a path of annuli, once their comparison is to the same two terminal sets inside the same graph. Each cut being cheapest for its own different pair is insufficient.

## 4. Where to seek the missing lower bound

The obstruction to (4) would be a fixed positive density of sites on small cuts with two large full sides. Under the inputs it is excluded directly. This rules out a potential strategy of charging each vertex to just such a separator. The surviving tree-like alternative can hide almost all mass in the private interiors behind small cuts. In particular a nested three-port construction can have a vanishing density of deep cut sites. A new lower theorem must access the interiors or force growing additive excess, without treating an old boundary as if all its incident edges were disjoint.

An exact sufficient extension in the opposite direction is a linear density of essential sites on cuts of excess bounded by the growing h in (3), for just one pair of terminal sets with \(w/(1+z+k)\to\infty\). This would give a direct contradiction independent of the expansion upper bound if the separate path and name inputs are available. Such density is not proved. The construction also shows why the distant contacts counted by a short-cycle relation are not automatically essential sites on small physical cuts.
