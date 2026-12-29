# A uniform bound on the activated names in a full replicated canopy

29 December 2026 UTC. Written argument. A repeated tree can have unbounded logical diameter and arbitrarily many direct unary names in this theorem. The conclusion bounds the distinct labels in its activated leaf blocks and the number of names that can see any active passage from one of two specified centers. It uses [the two-name chain](finite_two_name.md), [pruned terminal entropy](pruned_tree_entropy.md), [the label replica metric](replica_tours.md) and the actual full-star comparison at the one-defect minimum. The finite geometry is given below.

## Hypotheses and conclusion

Use the finite rooted tree of [canopy branching](canopy_branching.md#statement) with arbitrary weak slots. Its terminal leaves carry disjoint bounded activated blocks attached at their respective joints. Every internal site either has at least two children or has one child and a direct unary spoke. The pair tests on arms through the tree, including the two-step prohibition on unary sites, and the rare-label condition in every rooted descendant subtree are required. Each leaf has at least **two distinct** names, a bounded number of names, and the terminal interval of width at least three and bounded signed cost used by the entropy argument. All these bounds are in terms of a fixed \(B\). They concern logical sizes and signs, allowing arbitrary chosen lows.

For each occurrence of a name use a twig at its tree site. On a leaf use the arm convention from [replica tours](replica_tours.md#statement). Fix an active route if available, with its low, full interval and unit change, otherwise use a bounded bare menu of difference gcd one or two and its minimum. For a direct unary spoke take its interval or the bare unit. The twig length in the metric is its chosen low. A twig from a bounded bare menu carries zero width for the width count below. All activated leaf twigs have, after translation, a change menu in a fixed finite list.

Separate the names into \(\mathcal A\), those occurring on at least one leaf, and \(\mathcal D\), those seen only at direct unary sites. A name in \(\mathcal A\) can also have direct occurrences. **Joint replication of all unary names is unnecessary.** Require disjoint replicas off the labels for each pair link actually used, with its two actual endpoint names and its geometric data. The permitted links are

* any pair involving a name of \(\mathcal A\), including when the selected occurrence of that name is direct,
* any pair whose chosen route carries a positive-width interval.

No other link will be used. In particular any path between two names in \(\mathcal D\) that is only bare must be avoided in a projected order. All transfers are on chosen intervals. No original label can be revisited on one simple projected circuit.

These are valid separate requirements in the [finite replica argument](leaf_label_recurrence.md#1-a-finite-pattern-can-be-repeated-with-its-actual-label-names). In the first case include a leaf occurrence of the \(\mathcal A\) name in the tested finite pattern, even if a different occurrence is used for travel. This supplies a variable menu between the names via the leaf and the tree, or within the leaf for two of its interior labels. In the second case the link itself supplies a unit change. Thus the distinct two-name assignments for each fixed bounded footprint cost \(O(|Y|)\) by [the bounded-menu projection](repeated_leaf_groups.md#1-a-linear-number-of-different-label-sets). The other names need not be kept in that count. In a typical finite transfer each of the finitely many requested pairs has arbitrarily many copies with the required two names. Choose the copies successively, avoiding previous off-label supports. Each new physical route uses no other labels internally. The constants in the counting step can depend on the particular fixed footprint and its price data. They are not used in (1) or (2).

Then there is a constant depending only on the stated fixed bounds such that
\[
               \boxed{\#\{\text{distinct leaf-block names}\}=O_B(1).}       \tag{1}
\]
The same bound holds for the number of names with **some** positive-width route from its class center specified below, including any direct unary name. No bound on the number of different bare unary names is claimed in (1). In an exhaustion of a one-ended component by full such descendant trees, the constants are independent of the tree. Therefore that component cannot have infinitely many activated leaf names.

The proof has two estimates. Write \(d(T)\) for the count of names with some radial width at least an integer \(T\ge1\). Using the same two centers for every \(T\), we obtain a station spacing \(b\) and a projected count
\[
 b\le C_B(1+d(T)+T^{60}),\qquad
 d(T)\le C_B(1+b/T)\log(2+b/T).                              \tag{2}
\]
The second inequality uses **any** valid spacing \(b\), including the one obtained at a different threshold. With that spacing the number of activated leaf names is also at most \(C_B(1+b)\log(2+b)\).

## Preparation of the tree

Drop the initial unary chain before the first branch, ignoring its labels for the count. This chain has bounded length by the two-step test. The remaining tree is the span of its terminal leaf joints. If there is no branch, the count is immediate. Write \(H\) for the logical diameter of this tree, \(\delta\) for its metric at the chosen lows with the twigs appended. As in [the all-occurrences cover](canopy_branching.md#keeping-all-occurrences-of-almost-all-names-at-finite-scale), we discard \(O_B(1)\) names to have metric diameter \(O_B(H+1)\) on **every occurrence** of the remaining names. That proof uses only the signed bounds on the twigs, and treats direct bare twigs by their unit price. Every tested link in that proof has low greater than its logical length, hence uses an active slot. Thus those links qualify for replication even between two direct names. In brief, an initial maximal selection of mutually \(2(H+2B)\)-separated points with different names and different underlying sites has at most three members by the seven-interval test. Deleting the names at these sites leaves the three-ball cover. Two far-separated balls each with enough names on different sites give a nine-link \(K_{3,3}\) and hence the same obstruction. Thus all but a bounded number of names lie in one bounded enlargement. The discard only affects which roles are **counted**. The tree, terminal offers and rare-label comparisons remain intact.

In each class \(\mathcal A,\mathcal D\) separately choose one occurrence of each counted name. Let its class center be a vertex of the tree such that each branch from it, counting the twigs, holds at most half these representatives. Walk into an overweight branch until there is none. For an empty or singleton class take any tree center for that class, for example the representative's base if present. For each occurrence its radial width is the sum of the chosen tree widths from the corresponding class center to its base plus the twig width. Count the name in \(d(T)\) if any of its occurrences reaches \(T\).

Set aside these \(d(T)\) names and all discarded names. A descending side subtree containing neither center has total width below \(T\) from its root to **any incidence** of any remaining name, even at a unary site. This follows by extending the tree path back to the appropriate center. Use [pruned entropy](pruned_tree_entropy.md#the-pruned-estimate) with the following slight extension. In the stopping rule a good name can be on a unary spoke as well as on a leaf. Stop at an original leaf or the first site with a child subtree empty of good names. Every stopping prefix has a good incidence extension, possibly the unary mark at the stop itself, and hence has tree width below \(T\). Use the terminal offer through the all-bad child, exactly as in the cited proof. If the entire subtree is bad, the rare-name descent there already bounds the depth. All bad subtrees meet the same label-count bound, since the definition of an all-bad subtree now includes its unary spokes. This proves a distance bound to an **actual terminal leaf**, not just an exit through a unary mark. The chosen downward trajectory in the entropy proof goes to such a leaf.

On any tree path an interior branching site, except possibly the projections of the original root and the two centers, has a descending side child missing the path and both centers. Three consecutive unary sites are impossible. Therefore every interval of \(b\) logical steps has an interior station with two exits to different names via an off-path leaf, of logical length and signed cost at most \(b\), for
\[
                             b\le C_B(1+d(T)+T^{60}).
\]
Enlarge \(b\) to at least \(B\). Exits from different selected sites have disjoint open supports. On a whole leaf-to-leaf path one can include both end leaves as stations, with any prescribed role at an end and a second, different name there. This is the first part of (2).

## Physical spacing on every long metric path

There is a constant \(K\) independent of \(T,b,H\) and the prices with the following consequences of this mesh. Put \(Q=K b\), rounded up to an integer.
* Either every counted metric distance is at most \(Q\), or every counted twig costs at most \(Q\) and the mobile paths described next have the asserted exits.
* Consider a simple path extending from a tree site \(w\) to any counted role, of total lower price \(R>Q\) including its twig. At every integer \(s\) between 0 and \(R\), there are two different station names at an interior tree site, each with a choice having total lower price from \(w\) within \(Q\) of \(s\). Each exit uses a branch off the path. The assertion is needed when the entering anchors reach the path only at \(w\).

Here are details ensuring independence of \(K\) from the graph. If \(H\le 2^{70}b\), the all-occurrences cover already gives the first alternative by increasing \(K\). Otherwise take a long leaf-to-leaf path. Use one station per successive \(b\)-step subinterval, omitting any final short one and using the terminal leaves at both ends. The stations can be taken in the interiors of the subintervals. Gaps are at most \(3b\). On paths of length at least \(H/4\) the [finite two-name estimate](finite_two_name.md) applies with \(t=3b\). The steps cost \(O(b)\) each and the two end twigs selected for the test cost \(O(b)\) each. An arbitrary logical segment of at most \(b\) steps on this path meets at most a fixed number of the consecutive gaps, hence costs \(O(b)\).

The same short-segment assertion holds anywhere on the tree. Take an endpoint of a logical diameter path at distance at least \(H/2-b\) from the segment. Split the segment at its nearest point to that endpoint. Either nonempty half extends to a leaf-to-leaf path of length at least \(H/4\) using the distant endpoint. Similarly every leaf is on a long path to some diameter endpoint. For a direct unary spoke start a test path from its base to a distant leaf. At this origin one name suffices. Indeed the thirteen-window proof of the finite estimate needs the two-name comparisons only on the windows away from the origin. Thus the direct spoke low is also \(O(b)\).

If the logical part of a prospective mobile path has length at most \(2^{68}b\), summing the short-segment bound and adding its twig gives \(R=O(b)\). Choose \(K\) above this constant. Otherwise take one internal station per \(b\)-step interval along this path. The two-name comparison caps every such selected exit low by \(O(b)\). The gaps, including the omitted end portions and final twig, have physical lengths \(O(b)\) by the short-segment bound. This proves the two assertions.

## Reflection on two mobile insertions

Suppose a path of metric length \(R>Q\) starts at \(w\). Use sixteen lists, each a family of possible cyclic orders on a **fixed private supply of anchor names**. Supplies for different lists are disjoint. In each order keep two reserved pairs consecutive, with all four anchors approaching the mobile path from outside its starting direction at \(w\). Also preserve an independent reserve of every even increment from \(E\) through \(E+40Q\), where \(E=O_B(1)\). In an order of baseline \(L\), inserting one station on a reserved pair \(u,v\) increases its price by
\[
                   \delta(u,w)+\delta(w,v)-\delta(u,v)+2q,
\]
where \(q\) is that station's total low from \(w\). Use both incidences in different replicas. The displayed constant is even. Write \(F\) for the sum of the two constants.

For each integer \(0\le s\le R\) choose the two exit names in the spacing assertion. Call \(s\) safe for a list if neither name belongs to its anchor supply. At least fourteen lists are safe at every coordinate. Some list is safe on at least seven eighths of the coordinates. Suppose a dyadic \(P\) has the following property for every list. There is an order in that list with
\[
                       R\le P-L-F-E-20Q\le3R .                   \tag{3}
\]
Use that order for the list with many safe coordinates. Half the middle expression is an integer \(z\) in \([R/2,3R/2]\). There are at least \(R/2\) integers \(s\) with \(s,z-s\) both in \([0,R]\). At most \((R+1)/4\) fail safety at one position, so choose two safe positions summing to \(z\). Take different names there. Their actual prices from \(w\) differ from these coordinates by at most \(Q\) each. Thus the required extra even increment lies between \(E+16Q\) and \(E+24Q\), and \(P\) is realized. Each projected link uses its own private replica. No family of simultaneous pairings on the different lists was assumed.

## Bounding a group of wide names

Fix the spacing \(b\), independently of the integer threshold \(T\) used in this section. Ensure \(K\) in \(Q=Kb\) is large enough for the fixed constants below. Treat either class separately, writing \(m\) for its contribution to \(d(T)\), and \(r\) for that class center. We show
\[
                     m=O_B(M\log(2M)),\qquad M=\lceil 100 Q/T\rceil+10.
\]
Suppose \(m/(M\log(2M))\to\infty\). Obtain two sets of \(\Omega_B(m)\) different names on separate classes of branches at \(r\), with all supporting sites distinct, and radial width at least \(T\) on every member of one set. Indeed choose one wide occurrence per wide name and the original centroid representatives on the other side. Color the branches red or blue independently. Each first-side choice has at least half the original list in different branches. By expectation some coloring leaves at least one eighth of the product in red-blue ordered pairs, so at least one eighth of each list survives on its respective side. Retain a small fixed fraction of the first list on different sites and delete their names and sites from the other list. Each site costs at most \(B\) names. Thin the other list to different sites. This is the same separation as in [canopy branching](canopy_branching.md#two-sets-of-labels-in-different-branches). Each cross pair now offers a full interval of width at least \(T\) at its metric distance. In particular it is eligible for replication, even in class \(\mathcal D\).

Write \(\lambda\) for the larger median radius of the two sets, where radii are measured from \(r\). Both sides have \(\Omega_B(m)\) roles of radius at most \(\lambda\). Let \(R\) be the largest radius in either set. Then
\[
                             R=O_B(M\lambda+Q).                    \tag{4}
\]
Otherwise take sixteen disjoint lists, each using \(M\) cross pairs on the lower halves of the two sets. Keep each pair consecutive on its own edge, giving the reserve with \(E=0\). Keep two more consecutive pairs per list from the low roles on the side opposite the farthest point. In class \(\mathcal D\) start with an alternating cycle and insert two additional opposite-side roles beside two such roles already on the cycle, keeping the reserved cross pairs untouched. Both resulting same-side gaps will **always** be replaced by mobile insertions using leaf names. Thus only the positive-width cross links and links involving leaf names need to be realized. In class \(\mathcal A\) all other connections are permissible. Use \(w=r\) and the path to the farthest point. Each initial baseline plus its two constant corrections is \(O_B(M\lambda)\). A power in \([5R/4,5R/2]\) satisfies (3) on all lists when \(R/(M\lambda+Q)\) is large enough, impossible.

Call the side with larger median \(B'\), and the other \(A\), independently of which was wide. Keep the roles on the \(A\) side of radius at most \(\lambda\). On the \(B'\) side consider those of radius at least \(\lambda\). If a positive fraction of these also have radius at most \(Q\), start with \(M\) lower-half cross pairs kept consecutive to provide the reserve. Use a separate consecutive \(A,B'\) pair of low roles. Start with the two sets alternating. Insert fresh pairs on this latter edge in alternating order, one fresh \(B'\) role then one fresh \(A\) role, continuing on the final cross edge. Each pair increases the baseline by twice the sum of its radii, at least \(2\lambda\) and at most \(4Q\). The even intervals overlap, starting at \(O_B(M\lambda)\) and reaching \(\Omega_B(m\lambda)\), impossible.

Otherwise a positive fraction of the upper \(B'\) roles exceed \(Q\). By (4), the ratio from the largest to the smallest such radius is \(O_B(M)\). By dyadic bins retain \(\Omega_B(m/\log(2M))\) of these with radii between \(D/2\) and \(D\), taking \(D\) to be the largest retained radius. Thus \(D\ge\lambda\), \(D>Q\). On each side the count divided by \(M\) tends to infinity.

**Direct-only names.** In class \(\mathcal D\) use one alternating list with two opposite-side gaps, as in the proof of (4), and a separate cross edge for growing the list. Here the mobile path starts at \(r\) and goes to a selected point of radius \(D\) on the \(B'\) side. Both gaps are between roles of \(A\). Every mobile choice uses a leaf name, so it is automatically distinct from all permanent names. For any two integer coordinates in \([0,D]\) choose distinct mobile names, possible since each coordinate has two choices. This realizes every even length in
\[
                         [L+F+4Q,\ L+F+4Q+4D].
\]
Indeed represent the desired extra amount beyond \(L+F+4Q\) as twice the sum of two such coordinates. The total error in the actual two insertions is at most \(4Q\), absorbed by the integer reserve starting at zero. Here \(L\) is the baseline computed **before** the mobile insertions, an arithmetic reference only. Every realized list uses the insertions. On the separate cross edge insert fresh \(B',A\) pairs simultaneously, maintaining alternation. Each jump is at most \(4D\) and at least \(D\). There are many more than \(M\) such pairs, and the first price is \(O_B(MD)\). This gives a dyadic without ever requiring a bare link between direct-only names.

**Names seen on leaves.** As in canopy branching, root at \(r\) and take a deepest site \(w\) with at least 100 descendants in the selected \(A\), using distance from \(r\) for depth. Write \(x=\delta(r,w)\le D\). Use the mobile path from \(w\) through \(r\) to the point at radius \(D\) in \(B'\). Its length is \(R'=x+D>Q\). Take sixteen disjoint supplies, reserving four of those 100 descendants for the two mobile pairs of each. Each supply includes \(M\) fixed cross pairs and one further consecutive cross pair \(a_0,b_0\) for insertions. Use \(a_i\) for points in \(A\), \(b_i\) for those in \(B'\).

There are still many more than \(M\) additional pairs per list, such that the \(a_i\)'s including the initial \(a_0\) have pairwise common ancestor depths at most \(x\). Indeed each class strictly beyond depth \(x\) has fewer than 100 members, by maximality of \(x\). Take one per class and treat vertices at or before depth \(x\) as separate. All sets are chosen before testing safety.

On the last edge \(a_{i-1},b_0\) insert \(a_i\) and then insert \(b_i\) between \(a_{i-1},a_i\). With \(\ell_z=\delta(r,z)\) and \(f\le x\) the common ancestor depth of these two \(A\)-points, the successive increases are
\[
                    2(\ell_{a_i}-f),\qquad 2(\ell_{b_i}+f).
\]
Both are nonnegative and at most \(2R'\), and their sum is at least \(D\). The width reserve uses edges outside this changing part. The initial \(L+F+E+20Q\) in each list is \(O_B(MD)\). The final value divided by \(MD\) tends to infinity uniformly over the sixteen lists. Choose one power well beyond the initial values plus \(3R'\) and below all final values. On each list the jumps of at most \(2R'\) supply (3) with \(R'\) in place of \(R\). Reflection gives the contradiction and proves the claimed width count for this class also. Summing gives the second bound in (2).

## Activated names and absorption

The same count applies to the number \(m\) of counted leaf names, with \(M=O_B(Q+1)\), even when the radial widths vanish. Choose a centroid for these leaf roles, splitting its branches into two sets each containing at least a third of the roles. Thin to different supporting blocks, keeping fixed fractions. The physical mesh conclusion concerns every required mobile path, independent of this choice of center. Instead of the \(M\) fixed cross pairs use a fixed multiple of \(Q+1\) activated low roles on the two sides, thinning to a common translated menu where needed. Their two independent occurrences per cycle give all even increments in \([E,E+40Q]\) by the finite sumset argument. The initial baseline at low radius is again \(O_B(M\lambda)\). Use the insertion argument for names seen on leaves. In the short-radius case the starting interval now begins at the baseline plus \(E\), which is harmless since \(\lambda\ge1\).

To finish let \(m_1=d(1)\), and use the mesh from the pruning step at \(T=\lceil\log^2(2+m_1)\rceil\). If \(m_1\to\infty\), that mesh has
\[
                    b=O_B(1+d(T)+T^{60})=O_B(m_1).
\]
The width count at \(T\) gives
\[
              d(T)=O_B\left((1+T^{59}+d(T)/T)\log(2+m_1)\right).
\]
The coefficient of \(d(T)\) on the right tends to zero. Therefore \(d(T)\) and hence \(b\) are polynomial in \(\log(2+m_1)\). But using this **same** mesh in the count at threshold one makes \(m_1\) polynomial in its own logarithm, impossible. This proves \(d(1)=O_B(1)\).

Pruning now supplies an absolute mesh. The activated-name estimate with that mesh proves (1), restoring the bounded number of discarded names at the end. Neither this nor the price estimate bounds the number of bare direct labels or their repetitions. The rooted tree must actually keep its internal degree obligations. Treating a general block with several attachments as a single edge or assigning a fresh color to repeated occurrences would not satisfy these hypotheses.

## What can still repeat

In each tree, except for \(O_B(1)\) names, every occurrence of every name is direct and its spoke and its path to the direct-class center are bare. Thus all remaining occurrences lie in one bare subtree. For a countable increasing exhaustion, pass to a diagonal subsequence of the exceptional-name sets, including all leaf names. Their sizes are uniformly bounded. In the limit all but a fixed finite number of names still have only bare direct occurrences, and the tree path between any two of them is bare by a sufficiently late finite test. If there are infinitely many such occurrences their tree span is infinite. In a locally finite tree this span contains a bare ray. This leaves the finite activated-name case with a bare backbone. The conclusion does not bound the number of names on that backbone.
