# The whole off-rim graph after contracting the occupied arms

31 December 2026 UTC. A stronger application of [terminal access](terminal_access_separator.md). The graph now keeps the **entire off-rim region**, including every interaction between different arms, before contracting just the open arm interiors. There is no need for a private second arm to a receiver. The count over distinct labels has no scale sum or relative-order assumption. With repeated labels we also control where any large disjoint set of linkages is forced to leave the arms.

## 1. Model

Let C be a simple circuit of a finite simple graph G with nonnegative edge weights. Suppose every simple circuit has weight at most U. Take a family of proper C-ears \(A_i\) at different starts \(x_i\), ending at sites \(y_i\) on C. The set of starts and the set of ends are disjoint. Ends may repeat. The open arm interiors are mutually vertex-disjoint, off C, and **nonempty**. Write \(w_i\) for the weight of the whole indicated arm. Only one path per i is needed. The alternative assumption that every simple path has weight at most U works as well.

Delete C and contract the open interior of each indicated arm to its own site \(t_i\), simplifying loops and parallel edges. Denote this graph by H. Keep the original endpoints of all actual off-rim edges in the contraction data, including the sites along an arm where a link leaves it. A simple path or disjoint linkage in H may be expanded on the visited blobs, using the arm order to join the two prescribed contacts. Each actual edge used between blobs is chosen individually. The expansions are needed for graph realizations, not for defining costs at virtual contacts.

Use an optimal-width [lean tree decomposition of H](https://www.math.uni-hamburg.de/home/diestel/papers/LeanTDs.pdf). The fact needed is that in **one bag** any two equal-sized sets in that bag have their full vertex-disjoint linkage. In particular one can demand that extra sites of that same bag be avoided: include those sites in both demand sets. The linkage must use each of the common sites on its own trivial path since all demands at both ends are met and the paths are disjoint. This avoidance convention is stronger than merely linking disjoint prescribed subsets in the original graph.

Then on **every bag** T we have
\[
        \sum_{y}\ \max\{w_i:t_i\in T,\ y_i=y\}
                             \le C_0 U                              \tag{1}
\]
for an absolute \(C_0\), taking empty maxima as zero. No assumption is needed on the number of labels or multiplicity. The sum includes long arms whose last step into the receiver carries almost all their weight. The weight charged is the entire arm maximum for each represented different label. This is for the fixed arm list and uses no possible second private arm to reach the bag.

## 2. Weight to the leaving sites

Fix a bag T and write \(\mathcal I=\{i:t_i\in T\}\). Take any \(J\subseteq\mathcal I\) with \(|J|\le|\mathcal I|/2\). In H take any disjoint linking paths from those names to different names of \(\mathcal I-J\), with interiors off the marked sites of this bag. Such a system exists by leanness, but our conclusion is for **any** one, including any choices of the original incident edges of each path. Let \(v_i\) be the actual interior site of \(A_i\) used on the edge by which that path leaves \(t_i\). Write \(a_i\) for the arm weight from \(x_i\) to \(v_i\) and \(b_i\) for the weight from \(v_i\) to \(y_i\). Thus \(a_i+b_i=w_i\) without any charge for the leaving edge.

We prove
\[
         \sum_{i\in J}a_i=O(U),\qquad
         \sum_y\max\{b_i:i\in J,\ y_i=y\}=O(U).                 \tag{2}
\]
Take as base graph W the entire off-rim graph with **all open interiors indexed by J removed**. The other marked sites in the bag are still mutually node-well-linked in H with the J sites deleted, by the avoidance convention. In W take one actual representative on each remaining marked arm, fixed in advance. They remain node-well-linked by expanding disjoint paths in H: when a prescribed endpoint is a blob, take the arm subpath from the chosen representative to the required contact. No other linkage path visits that blob.

For each \(i\in J\), the indicated edge out of \(t_i\) lands at an actual site \(z_i\in W\). In W there are disjoint paths from these \(z_i\)'s to different representatives among the linked sites just described. Use the remaining portions of the given disjoint linkage with the same expansion rule. The \(z_i\)'s therefore have closed-side separation bound at most three in W, by the path transfer of [terminal access §5](terminal_access_separator.md#5-all-prices-at-once-in-each-bag). A cut of order r hits at most r of the selected paths. All others keep their endpoints on the same open side, while the representatives themselves have bound at most two.

For the first sum use the approaches from \(x_i\) up to \(v_i\) and then to \(z_i\). These are completely disjoint with their interiors off W and C. They have weights at least \(a_i\). Use all the \(z_i\)'s with their bound three, thin by the weighted tight-side rule of [Vivian 621 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d7bc3574c346c5e5c0c9696dce153c76da3eabd/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-621.md), pair the starts consecutively along C and apply [weighted linked cycles](linked_cycle_traversal.md#4-weighted-consequence-with-two-separate-bases-allowed). This is the argument of terminal access with one base path and no initial interference. The one unpaired term and bounded-list cases cost \(O(U)\) because \(a_i\le w_i\le U\) by closing its original ear along C. For a path budget instead use the path version directly.

For the second sum take **one** i attaining the maximum per y and use the approaches starting at \(y_i\) and walking toward \(v_i\) before using the same exit to \(z_i\). Once again these are private and meet C only at their starts. Use the same proof with \(b_i\). These two families are tested separately. In neither one does a single route use two different contacts at the same prescribed start. This proves (2).

For (1) split the bag names into two halves when their number is even. When odd set aside one name at cost at most U and use the two equal halves. In each half apply (2) on any linkage to the other. For a label y its maximum in one half is at most the sum of the \(a_i\)'s there at y plus the maximum of its \(b_i\)'s. Sum over both tests. This proves (1).

## 3. The forced direction for repeated arms

Even without taking a single representative per label, (2) makes a further restriction. For any disjoint linkage of the stated kind at most \(O(U/D)\) of its exits can be of weight at least D measured from their own **start**. In particular the following Menger test is uniform over all choices. Given two disjoint sets of names from this same bag, forbid the other marked sites of that bag and require a path to have no intermediate visit to any of its marked sites. For a first-set site allow departure only via a true incident edge leaving at an interior site of its arm at cost at least D from the start. The maximum size of such a linkage to the second set is \(O(U/D)\), even with repeated recipients on C. Indeed any disjoint choice uses at most half the bag names, and its remaining names still give the linked representatives of §2. A vertex cut of order \(O(U/D)\), allowed to hit the starts or ends, therefore hits all these restricted links. Use the ordinary directed version of vertex Menger, with exits only at the initial sites, entrances only at the target sites, and the indicated admissible edge list. This is a cut **in H**, so an omitted blob represents its entire open arm. No estimate on the cost of deleting that whole blob in G is inferred.

Consequently if a sublist of size \(s\gg U/D\) can be linked to as many other bag names, almost all of its paths must depart at cost less than D from the individual start. If those same arms have weight at least \(2D\), most of the opposite halves have weight at least D but are received at only \(O(U/D)\) different labels in this test. This distinguishes concentration at repeated contacts from lack of linkage.

## 4. Logical application

At the actual [maximum mixed-score rim](individual_clearance.md#1-setting-and-conclusion) use one designated route of greatest score for each arm. A step's score is the fixed constant plus the maximum slot price clipped at M. By [the circuit estimate](clipped_routes.md#1-scope) every circuit in the whole logical graph pays \(U=O(M)\), including in the unenclosed case. The hypothesis on positive open interiors matters: a single logical slot between two rim sites has no such contracted representative. There is no issue if other offers for the same arm have different shapes since only the designated route is used. For a width-failure root the same decomposition, with the weights of [the nonbare bill](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root), gives \(O(w)\) instead in (1) and (2), counting only this clipped nonbare weight. The two weights need not have simultaneous maximizing routes.

Since H is a minor of the opening, [the root-independent treewidth estimate](unqualified_treewidth.md) also gives bag cardinality \(o(M)\). At a balancing separator chosen by arbitrary demands on the arms one can therefore require **both** the small cardinality and the simultaneous price tests (1)–(2). In the original graph this is a statement that one may put aside \(o(M)\) whole arms, together with \(o(M)\) other off-rim sites, to separate the rest of the off-rim graph. It is not a statement about the number of individual vertices in the arms that were put aside. No uniform charge for the sum of all the repeated last portions into one occupied site is supplied.

## 5. A simultaneous cut isolating every late station, with one cost independent of the number of stations

There is a stronger conclusion for a **single bag**, valid even when all receiving sites are the same. Take any subset I of its marked arm names and choose on each one an internal station \(r_i\) such that the prefix from \(x_i\) to \(r_i\) has weight \(p_i\ge D\). Work off C in the original graph, deleting only the open interiors of these prefixes. Denote this graph by F. It retains every station and all later parts of the arms up to the removed C vertices. There is a set of
\[
                            O(1+U/D)                             \tag{3}
\]
**ordinary sites of F** whose removal separates all the remaining \(r_i\)'s from one another. This is one cut for all pairs, allowing cut sites at the stations. No charge for the size of an entire contracted arm is used here.

Indeed take any packing of vertex-disjoint paths between distinct stations in F. Orient the paths arbitrarily and let J and K be the disjoint lists of source and target arm names. We prove the stronger bound
\[
              \sum_{i\in J\cup K}p_i=O(U).                        \tag{4}
\]
To pay J, restore the open prefixes of **all names except J**, keeping C out. In this enlarged graph the targets \(r_j,\ j\in K\), are node-well-linked. In the contracted graph H the target names all lie in the one bag, and all linking demands between them can avoid the J sites by leanness. Lift these paths through intact arm interiors outside J, to the prescribed points \(r_j\). They use no point of an arm of J. This argument only establishes linkedness. The original J-to-K packing may freely intersect such hypothetical linking paths or pass through other arms' surviving tails.

The packing itself implies closed-side separation bound at most three for the **source** stations in this same enlarged graph, by the disjoint path transfer of §2. Their prefixes from C are all present as exterior approaches whose only hits on that graph are at their station endpoints. Thus the argument of §2 pairs a constant fraction by weight and pays the whole source sum. Reverse the roles and perform the independent test on the opposite enlargement for the other half of (4). The actual labels on C beyond the stations were not used in either proof.

The number of disjoint station paths is therefore \(O(U/D)\). Apply [Gallai's theorem on A-paths](https://arxiv.org/abs/2512.17232) to F and this set of stations. A hitting set of size at most twice the packing maximum suffices. A component containing two surviving stations would give an unhit path, by taking consecutive station visits, proving (3). Any station whose own remaining tail meets the cut may be dropped. There are at most as many such arms as cut sites, since those tails are private. Thus the whole **intact tails**, up to their receiving C sites, are isolated from one another at the same charge.

Here are two useful choices.

* With the score in §4, let the station be the first strict internal position reaching score D. Since every logical step has score at least one, fewer than D logical sites per selected arm were removed in making F. Putting \(s=|I|\), the combined cost in the **full graph off C** is \(O(sD+1+M/D)\) actual sites, regardless of the number of other arm interiors. In particular for a prescribed bag of size \(s=o(M)\), a threshold \(D=\sqrt{M/\max(1,s)}\) gives \(O(1+\sqrt{M\max(1,s)})\) actual sites, for the arms reaching that threshold before the last step. When \(sD\gg M\) and all selected stations are present, (3) costs \(o(s)\) in F even when the initial portions were not cheap to remove.
* If the first step alone pays at least D and has an interior tip then no prefix sites need be removed. This gives (3) directly in the full graph off C. In the path-budget version one may also charge only clipped nonbare costs, with the same statement **inside F**, regardless of the number of bare steps before the station. No logical order bound on the initial portions is then asserted.

The extra isolation in (3) uses the common bag, whereas the more general [tail fragment estimate](repeated_arm_sections.md) takes arbitrary positions in the bank. The shared-label condition by itself does not force those names into a common bag.

[Local checks](check_contracted_arms.py) and [output](check_contracted_arms.txt) test lifting at arbitrary actual incidences, opposite-direction accounting and surviving tails in seeded off-rim models with complete contracted contacts. No model is taken to satisfy the full physical comparison, and the analytic uses of the cycle lemma and Gallai are written proofs.
