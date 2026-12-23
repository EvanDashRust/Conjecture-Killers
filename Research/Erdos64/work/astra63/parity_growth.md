# Almost linearly many path lengths of a prescribed parity

Use the notation and result (4) of length_growth.md. Again G is finite simple dyadic-free of order below N. Now fix an attainable parity and a longest simple s,t path P of **that parity**, with m edges. Write k for the number of distinct terminal lengths of the chosen parity. Write z for the number of vertices of degree below three, \(\Delta\ge1\) for the largest degree on P. No off-path degree bound is imposed.

**Claim.** If \(m\to\infty,\ z\le m^{1-\delta}\) for fixed \(\delta>0\), and \(\Delta=m^{o(1)}\), then
\[
                            k=m^{1-o(1)} .
\]
This uses the ordinary growth lemma, the elementary exact-chain and terminal price comparisons in square_root_gap.md, and the 2-connected no_lines.md theorem with its computational inputs in the final bounded-order case. First read the proof with bounded \(\Delta\), where the last section simplifying the four-foot structure is unnecessary.

## The common-color form of the growth lemma

Color every ear by its saving modulo two. Use only families of one color (possibly odd). Then the two-ear reversal has even saving, so inequality (2) still holds, as does strict increase of A and B under strict comparison. Use as E the menu of **even** savings retaining the full middle segment. The inclusion (5) remains true since its physical choices use an even number of ears of common color. Nesting preserves these properties. In the grouped form using tree routes, for a fixed y keep just the larger color class of the x's. For x,x' with the same color to y, their tree ear x to x' has even saving since the two y paths cancel their common part mod two. Thus the tree inequality for equal y and all within-x choices used in (4) of length_growth.md remain valid.

We need also a version for arbitrary prices with **both** tip coordinates distinct across records, with disjoint interiors. Replace \(b(D)\) by the maximum size of a strictly nested list in D. This is monotone and superadditive over strictly nested families. For the small-case estimate partition into at most b strictly increasing chains by longest strictly decreasing subsequence ending at each record in x order. Each chain has size at most \(|E|+1\) by (2), using its first member against the rest. The single-y bound is trivial. The proof of (4) then applies unchanged. Throughout write
\[
                \Phi_e(q)=L^{C/e^2} q^{1+e}
\]
for the resulting bound, adjusting the absolute C as needed.

We use once the following accounting for a disjoint family of P intervals, with disjoint exterior supports for all modifications of different intervals. If each has a nonzero signed substitution, the number of intervals is \(O(k)\). Indeed every nonzero even answer is positive. Pair odd answers of the same sign and switch them together. A pair of negative odd answers would already contradict maximality in the chosen parity. The resulting independent positive even answers add successively. Also if \(K_i\) is the set of even savings obtainable by modifications in interval i alone, including zero, then \(\sum_i(|K_i|-1)\le k-1\). All the same statements hold **locally** with k replaced by the corresponding menu size of a containing interval using the indicated components.

## Three feet that admit a nonneutral inside pair

Use a balanced binary bisection of P. Assign each full nonchord component W to the first node J where its feet lie on both sides of the split. There are at least two feet by the one-defect comparison. Let \(K_J\) be the set of even savings including zero realizable in J using its assigned W only. Every W gives some nonzero substitution inside J: folding all its feet forces a power ear, and equality to its span is a dyadic. This works regardless of the color or price size. Thus at any fixed depth
\[
                      \sum_{J\text{ nonempty}} |K_J|=O(k).
\]
In what follows put \(k_J=|K_J|\).

Count those W having two feet in one child of J with **some** ear not equal to their span. Choose those two feet and any third foot in the other child. Reflect if necessary, naming the three tips \(x<y<z\) with x in the first child, y,z in the second. Take one witness on each pair including the nonneutral y,z witness. Greedily keep triples with disjoint sites, losing a factor at most \(3\Delta\), and fix the three pair colors, losing another factor at most eight. The passages on different pairs of one triple need not be mutually disjoint.

Use the strictly nested list form of (4) first on x,y. To bound the nested list size take any such list and apply (4) again to x,z. In a nested sublist for x,z both y and z now decrease as x increases. The y,z passages thus form a list whose two ends are strictly increasing in one order, all nonneutral.

Such a y,z list has length \(O(L k_J)\). Assign its pairs to their first separating nodes inside the second child. At a fixed depth these intervals are disjoint, the exterior supports private, and each nonempty node has a nonzero substitution by choice of y,z. Within one such node, (2) with the first record of the increasing list gives distinct even reversal savings on that interval. Sum the local menu sizes plus one by the preceding accounting and then sum the depths. This proves the list bound. Consequently the number of these W for J is at most
\[
       O\left(\Delta\,
          \Phi_e\big(k_J+\Phi_e(k_J+O(L k_J))\big)\right).    \tag{A}
\]
These are nested applications to sublists only. For each coordinate pair used in an application all first tips lie before all second tips. No joint three-ear route in one W is asserted.

## Exact pairs and two-foot components

In every remaining W, every pair in one child of J has only exact passages between them. There are at most two feet in either group, by the three-leaf identity. Use the elementary bounds of square_root_gap.md, sections “Exact passages” and “Removing large prices without charging their total volume”. A double group has an exact chain with at most \(6\Delta\) internal sites. If the groups are both double these two chains meet and cover W, giving order at most \(12\Delta\).

With two singletons use W as a full nonbare two-pole. With one singleton and a double group, if W extends outside the exact chain use a component outside it. That component has one attachment to the chain, must reach the singleton and has all interior degrees. The full two-pole comparison gives both parities at prices within five of zero or a power. Access from a double foot to the attachment along the chain costs at most \(6\Delta+1\). Thus except in the cases of order at most \(12\Delta\), one can choose an even-saving cross ear with price in a list of size \(O((1+\Delta)L)\), since such a price is at most m. This includes neutral answers.

Fix the price and choose one record per distinct first tip. There are at most \(\Delta\) occurrences per first tip. Apply (4) in the fixed-price case with \(b\le k_J\) since the selected savings have the prescribed parity. Positivity of a single saving is unnecessary. Thus at most
\[
                   O(\Delta(1+\Delta)L\Phi_e(2k_J))           \tag{B}
\]
more W in J are charged. In the bounded-degree proof all the remaining full W have bounded order and at most four feet. The stronger last section below shows this order bound is absolute even for growing degrees.

## From charged W to bounded components and chords

Suppose along a subsequence \(k\le m^{1-\eta}\) for some fixed \(\eta>0\). Sum (A),(B) using the depth bound on the sum of \(k_J\). The family of charged W has size
\[
          O_e\big(\Delta^2 L^{C'/e^2} k^{(1+e)^2}\big).
\]
Take e sufficiently small in terms of \(\eta,\delta\). Thus the charged W and all deficient W together number at most \(m^{1-\eta'}\) for some fixed \(\eta'>0\) and all large m.

Their **union of feet** is \(o(m)\). Assign each such foot to one incident member. As in Section 6 of length_growth.md, choose one node with balanced assignments per member having at least two, one fixed right y and at least \(f_W/(2L)\) left x sites. Use the grouped version above, retaining at least half these x by color, splitting the two colors if needed. The sum of b over one depth and color is bounded by the charged and deficient member count. In one depth and color the sum of \(|E|-1\) is at most \(k-1\) by independent substitutions on disjoint intervals. Thus by (4) the union of feet has size at most
\[
      O_{e'}\big(L^{C''/(e')^2}(k+m^{1-\eta'})^{1+e'}\big)
                              =o(m)
\]
for sufficiently small fixed \(e'>0\). The tree used here only needs parity-correct within-x passages between the retained sites, not a price upper bound at every y.

Retain P, its chords, and the remaining bounded-order full W with all incidences. There are \(O(m)\) sites by the linear total incidence bound when \(\Delta\) is bounded. For growing \(\Delta\) the absolute classification below gives the same conclusion. Only \(o(m)\) sites have degree below three. Every retained ear is in a block with its P section, and every remaining W belongs entirely to the block of its extreme ear. Indeed all its contacts are in this block via ear cycles with P sections inside the extreme interval, and a component off the block would have at most one outside vertex, impossible by N.

There are \(o(m)\) nonbridge blocks. Each has a nonneutral substitution using a chord or full W. Indeed P meets blocks in contiguous sections and all edges outside P belong to such connections. Taking every other nonbridge block in the order along P gives disjoint sections. The preceding independent sign argument bounds their number by \(O(k)\). The block tree is a chain since P visits every block. There are \(o(m)\) bridges as well, since two consecutive bridges have a deficient junction. Thus only \(o(m)\) junctions occur.

A contradiction follows by no_lines.md at fixed positive density. More explicitly, the sum of orders over the nonbridge blocks is \(O(m)\), and the total number of their local bivalents is \(o(m)\), counting junctions twice when needed. Their P sections together have length \(m-o(m)\). For any fixed small density threshold the blocks with density below it cost at most that threshold times the total order, and bounded-order blocks cost \(o(m)\). The remaining linear total length requires blocks of growing order, positive density and vanishing local bivalent fraction. Each fixed comparison of no_lines.md holds eventually since \(m<N\) and the same physical inputs as in positive_parity_measure.md apply. This contradicts that theorem.

## An absolute bound in the two double cases

For growing \(\Delta\) charge in (B) **every** W to which the described pole comparison applies, regardless of its size. Thus the only remaining W have one double group with W contained in its exact chain, or two double groups. We show each has exactly two sites and a two-edge ear. The projection of one such ear per W onto P sites is then simple by square exclusion, and every projected dyadic lifts by the disjoint interiors. By the order test it has at most \(2(m+1)\) edges, giving the linear total order used above.

Here are details. With a double group a,a' and one other label b, let Y be the chain of all a,a' passages. Assume W is contained in Y. Each internal bivalent sees b. Use the series-parallel decomposition of an exact chain proved in square_root_gap.md. At a deepest parallel split the children are paths of the same length at least two, whose first internal vertices are bivalent and have a common neighbor. Both would see b, a square. Hence Y is a path. Three consecutive internal sites seeing b would give a square, so by the lower bound three on the exact length there are exactly two internal sites. Both see b and the prices from a to b include two and three. The same is true from a' to b.

Now let the two double groups be a,a' and b,b', and again let Y be the a,a' chain. Any component U of W outside Y has a unique attachment u inside Y, and sees at least one of b,b'. Some incidence to b or b' from W outside U also exists. Indeed a length at least three exact chain has at least two internal bivalents by the size bound in square_root_gap.md. Their exits are at distinct sites and at most one can use U.

If U sees just b, use both parities from u to b through this full two-pole and extend to b' through the rest of W, contradicting exactness of b,b'. If U sees both, name the labels so the rest of W sees b. Hence all passages in U from u to b' have the same length, by continuing to b outside U. Also all passages in U between b,b' are exact of length at least three. Use their chain \(Y'\). A component of U off this chain attaches at just one site of the chain and has to reach u. Thus it would give both parities from its attachment to u by the full-pole argument, contradicting the constant length to b'. If there is no such component, apply the preceding single-double case inside U with u as the third label, again contradicting the constant length. This rules out U.

Thus all internal bivalents of Y see b or b' directly. None can see both since their common separation is at least three and their passages are exact. If Y has a deepest parallel split, take a split end w inside W. Such an end exists since a parallel split between a,a' themselves disconnects W upon their deletion. The two path branches have common length at least three by square exclusion. Their first bivalents after w must see different labels by square exclusion, giving common b,b' price four. The next bivalent on the first branch is at distances one and three from the first two respectively, using the branch edges and w. Its label differs from one of theirs, giving price three or five, impossible. So Y is a path. Every internal vertex sees exactly one of b,b', both labels occur, and consecutive unequal labels force price three between b,b'. Three consecutive internal vertices are impossible, since the first and third either give price four or see the same label in a square. Again exactly two sites remain. This argument uses no bound on degrees at the doubles.
