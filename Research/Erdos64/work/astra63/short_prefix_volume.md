# An ordinary lower-prefix count by physical volume

31 December 2026 UTC. Here the reference s,t passage can have **arbitrary length**, with no assumption that the full menu stops at the observed prefix. The two counts used are [bounded changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) and [the ordinary tree count](tree_normalization.md#an-ordinary-terminal-count). The maximality hypothesis for the latter is manufactured by thinning **leaf positions**, not by changing either terminal.

## 1. Statement

In a finite simple dyadic-free graph of order n strictly below the one-defect threshold N, let z count sites of degree below three. Suppose there is an actual simple s,t path P of m edges. Let k count the different simple s,t lengths **at most \(2m\)**. For an absolute C,
\[
                             m^3\le C n^2 (k+z+1).               \tag{1}
\]
In particular for linear volume \(n=O(m)\) and \(z=o(m)\), the ordinary count within this prefix is linear in m, even at unrestricted degree. There is no claim about a prescribed parity in (1).

An optional application to a 2-connected graph with maximum terminal price p uses [vanishing gaps](vanishing_gaps.md): whenever \(z=o(p)\) and \(H\ge c p\) for fixed \(0<c\le1\), take \(m\in[H/4,H/2]\) for large p. Thus \(p^3=O_c(n^2(k+z+1))\) for the count k up to H.

## 2. Every assigned foot of a full component admits a change

Here is a separate exact lemma. Let W be a connected component off the sites of an arbitrary simple path P. Suppose every site of W is full in the ambient graph. A foot is a site of P adjacent to W. At **each prescribed foot x** there is a proper passage from x to another foot through W with length different from its span on P. The passage may lengthen the path.

Indeed one foot alone is impossible by the one-defect comparison after pruning that foot if a leaf. Suppose every proper passage from x to a different foot y has length \(|x-y|\) in P coordinates. Take B consisting of W with x and all edges in W or joining W to x. Other feet are regarded only as exit labels. For any vertex w of W adjacent to a label, all simple x,w paths in B then have the same length, since the same last edge can be appended.

Suppose B has a nonbridge block D. Enter D at the projection u of x, meaning x itself when it belongs to D, and otherwise the vertex where its component outside D is attached. Every exit label edge is represented at a site of D by its endpoint in D, or the projection of that endpoint. If such a representative v differs from u, all u,v paths in D have equal length: the fixed approach from x to u and the fixed continuation from v to the label are disjoint off D because they lie in distinct attached parts or are trivial. There is at most one such v. Indeed for two of them the 2-connectivity of D gives a path from u to each through the other by a two-fan, so each common length would exceed the other.

Every site of D off u and these representatives is full within D. Otherwise an attached part there away from x with no exit to a label would yield a forbidden smaller one-defect graph after restoring its sole joint, pruning a possible leaf joint. A missing incidence directly to a label would already have made that site a representative. Thus if no v occurs, D itself contradicts the order bound. Otherwise only u,v may be bivalent, both necessarily so, and the [ordinary unit change](unit_passage.md) contradicts the fixed price. Hence B is a tree.

In this tree x has degree one since W is connected. Root it at x. A deepest leaf w at depth r has at least two edges to labels, necessarily both P sites at distance \(r+1\) from x. Two deepest leaves give a square through those two sites. Thus the deepest leaf is unique. If \(r=1\), the two-step path through w to either label and the two-edge P interval give a square. Otherwise w's parent v lies in W and has only the one child w. It therefore sees a label at distance r from x, which is adjacent on P to one of w's two labels. This too gives a square, completing the proof.

## 3. Counting short changes

For a list of r proper ears of length at most D, meeting P only at their two tips, open supports private and edges distinct, suppose each ear changes its own P span and has one designated tip, distinct over the list. When \(r\le m+1\), one has
\[
                          r=O(D(k+1)).                          \tag{2}
\]
Separate left and right designations, reflecting if needed. Keep the most frequent single cost at least once per D members of the larger side in aggregate. Retain at most \(\lfloor m/D\rfloor\) of that class, so every simple traversal in their union with P costs at most \(2m\). The size retained is \(\Omega(r/D)\), or else \(r=O(D)\) already. Apply [bounded changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) with one cost to get (2). A tree passage may be used as a single ear by retaining just the indicated path.

By (2) at unit cost, P chord ends number \(O(1+k)\), using one chord per designated endpoint before separating the orientations. If both ends chose the same chord it occurs only once per orientation. Outside of these sites, the two terminals and the low sites, every site of P has an incidence to a component off P. Assign it to one such component. We can assume the number assigned is at least \(9m/10\), since otherwise (1) follows directly.

Take \(D=\lceil 10^5 n/m\rceil\). If at least \(m/100\) different components are used, at most z contain a low site and at most \(n/D\) have order at least D. Unless z already gives (1), at a fixed positive fraction of m different full components choose one assigned foot and take the changed passage of §2. Its length is at most D. This yields (1) by (2). Thus we can assume fewer than \(m/100\) components in the rest of the proof. No fullness is needed there.

## 4. Cutting the trees into groups of small radius

In each used component take a spanning tree and append its assigned sites by a single incident edge each. Trim to the minimal tree containing the assigned leaves, discarding groups of one or two if necessary. Root each tree at an internal vertex. While at least three assigned leaves remain, take a deepest vertex v having at least three remaining assigned descendants. Remove its whole remaining descendant subtree as one group, keeping just the v-to-leaf paths. Thus the group subtrees are vertex-disjoint, each has at least three assigned leaves, and at most two assignments per original component were lost.

Every edge within the recorded subtrees belongs to at most two of the paths from a group center v to a leaf, by the choice of deepest v. Thus their total length is at most \(2(n+m+1)\). Remove leaves farther than D from the center. Drop groups reduced to fewer than three leaves. Each such dropped group costs at most two further leaves per removed leaf. There remain at least \(m/2\) assigned leaves. Every two-leaf price within a group is at most \(2D\), and the groups are disjoint.

If there are at least \(m/(1000D)\) remaining groups, choose three leaves in their P order in each group. Their three tree distances cannot all equal their P spans: the sum via the middle leaf overcounts the outer tree distance by at least two since the middle leaf is pendant. Use a changed pair as a private ear in (2) with cutoff \(2D\). This gives \(m=O(D^2(k+1))\), as required.

## 5. Making P longest

With fewer groups, take a left-to-right greedy sublist of all remaining leaves maintaining separation at least \(4D\) in P coordinates. This retains at least \(m/(8D)\) leaves. Prune each group tree to its retained leaves, omitting groups with fewer than three, at cost at most \(2m/(1000D)\) further leaves. Use P and these new trees only.

Every simple s,t traversal using r tree passages has \(2r\) distinct P tips of those passages. Indeed a leaf has only one edge into its tree and belongs to no other tree, so two such passages cannot follow each other there. The used path on P consequently omits r intervals between successive tips in their P order: immediately after each tip the use of P edges toggles, beginning with the used state at s. A possible tip at s or t gives just a zero exterior interval. Thus at least \(4Dr\) P edges are omitted, and at most \(2Dr\) tree edges are used. In particular P is now longest for these terminals, and **all** the counted prices are below the test threshold.

In disjoint triples of consecutive retained leaves within each tree every tree passage is strictly shorter than its P span. Thus the [ordinary tree count](tree_normalization.md#an-ordinary-terminal-count) gives \(k\gtrsim m/D\). This proves (1) also in the final case.
