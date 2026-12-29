# Counting signed terminal growth over disjoint interiors with a common set of labels

The [many-apex signed count](many_apex_count.md) pays once for each deleted label. In many chambers with the same labels it would be too expensive to pay that amount once per chamber. Here is an aggregate form paying once over the entire collection. It also permits some labels to occur as marked internal vertices of a chamber.

## Data and conclusion

Use one finite simple dyadic-free physical graph G below the one-defect minimum N. Require (W) for ordinary bodies of strictly smaller order than G. All lengths in this note count physical edges.

Let H be any set of h sites. Take **vertex-disjoint** physical subgraphs \(U_i\) of G. Prescribe two different connected roots \(x_i,y_i\) in each. Declare \(d_i\) sites exceptional in \(U_i\), including the two roots and all of \(H\cap V(U_i)\). Every other vertex has degree at least three counting

* its incidences in \(U_i\), and
* any selected missing incidences to sites of H in G.

One actual edge cannot count twice at the same site. Missing incidences will only be used to make arms or locally identified comparisons. A label in a chamber is allowed to act as a target for other chambers, or even within that chamber.

Take \(L\) sufficiently large with \(2^L\ge 8(\mu+2)\), where \(\mu\) bounds all simple path lengths in G. Let \(A_i\) be the spectrum of simple \(x_i,y_i\) paths in \(U_i\), \(m_i=\max A_i\), \(q_i=|3A_i-A_i|-1\). Put \(F=\max_{i}\Phi(6m_i)\) for the function of [one-apex growth](one_apex_count.md#statement-and-comparison) at this L, for a nonempty family. Then
\[
       \sum_i m_i
         \le L^{120}F\left(h+1+\sum_i(q_i+d_i+1)\right).        \tag{1}
\]
Call a difference gcd bad if it is neither one nor two, including a singleton menu. Independently,
\[
       \sum_{i:\,\mathrm{bad}}m_i
         \le 4000\left(2000hL^2+\sum_{i:\,\mathrm{bad}}(d_i+1)\right).
                                                                    \tag{2}
\]
Both bounds hold anew on any subcollection.

No use is made of an augmented graph obtained by adding a second copy of a label and assuming that this preserves dyadic avoidance. Instead the only identified comparisons are checked explicitly.

## Joint projection budget

Take a label set J containing H and some further actual vertices. A collection of true paths between different labels, with open interiors disjoint from one another and from J, and each of a power length at least two, has size at most \(2|J|L\). At fixed length p a parallel pair closes to \(2p\), and a simple dyadic in the projection lifts with multiplier p. The simple projection has order below N and no subgraph of minimum degree three, so has at most \(2|J|\) edges. A return at a genuine power length at least four to one label already closes a dyadic. As in the [single-count proof](many_apex_count.md#preserving-the-gcd-after-deleting-labels), if a family of internally disjoint candidate supports could contain sites of H internally, discard those supports first, at cost at most h per family. For a length-two test with distinct represented edges a return to one label would violate simplicity.

In the local fold of a connected set W we retain its internal edges, the indicated ordinary feet T and their incidences with W, and all its incidences to J which are in use. Replace each label end by one fresh apex. Use a physical edge only once, even when both kinds of incidence rules are available. Require \(W\cup T\) to miss J. A duplicate or a new dyadic in this test gives an actual power path between two distinct labels, using the complete comparison. Thus the budget applies **jointly** whenever the \(W\cup T\)'s are disjoint. If \(W\cup T\) is inside a single chamber and omits at least two of its sites then the successful comparison has order strictly below G, as required for all subsequent applications of (W).

## Proof of (1)

Suppose that (1) fails. Group the \(m_i\)'s into dyadic classes, at most L of them. Some class with \(P\le m_i<2P\), of size n, satisfies
\[
                  h+1+\sum_{i\text{ in class}}(q_i+d_i+1)
                    \le \frac{nP}{L^{115}F}.
\]
Indeed otherwise bounding every class by twice its lower price times its size and summing contradicts failure. Restrict to this class. Remove chambers with \(q_i+d_i+1>P/(L^{105}F)\), losing \(o(n)\). In particular \(P\ge L^{105}F\). We detail the changes in [positive foot matching](positive_matching.md), to avoid a hidden charge for the number of chambers incident with a label.

In each surviving chamber use a longest terminal path \(P_i\) in \(U_i\). The two elementary charges use only \(U_i\), its actual chord and off-path incidences and the undamaged components. Start \(S_i\subseteq V(P_i)\) as there, of size at most \(10^6L(q_i+d_i+1)\). In particular it contains all exceptional path sites and all feet of components containing an exception. Every component left under consideration misses H and has an incidence to H, since otherwise it would be full. In the local procedures the permanent exterior labels are all of H. The nonlabel sets of feet and the positive pairs are taken separately on each \(P_i\), with the same local definitions.

### Positive matches in most chambers

Call a chamber sparse if its maximal positive matching has size \(t_i<m_i/L^4\). If at least \(n/4\) chambers are sparse, perform the [small-matching contradiction](positive_matching.md#small-matching-would-force-forbidden-arms) together on just these chambers.

First put all of H, the \(S_i\)'s and all further feet of the \(t_i\) chosen components into one label set \(J_1\). Its size is \(O(h+\sum_i(L(q_i+d_i+1)+t_i))=o(nP/L^2)\). The remaining components have at most two nonlabel feet. Their two-foot paths are exact when there are two. Every comparison on W and its feet omits all but at most four sites of the long path in its chamber. In particular it omits enough even if a missing incidence ends at a site of H which is physically present elsewhere in the chamber.

For failed two-foot folds take a maximal disjoint family of their foot pairs. Its size is at most \(2|J_1|L\) by joint projection. Add these feet to the labels, obtaining \(J_2\) of size \(o(nP/L)\). Keep the exact-pair offers at the surviving feet of successful folds. Their routes miss the other foot and so still avoid any additional labels internally. The clean two-foot comparison in the cited proof uses only the success of that particular fold. At the other sites take the direct unit to a label of H if available, or the single-foot fold against \(J_2\). At most \(2|J_2|L=o(nP)\) of these further disjoint tests can fail.

Thus only \(o(nP)\) path sites in all lack the unit, weak or \([2,3]\) offer. Take consecutive blocks of six separately in each chamber. The triples test gives \(\Omega(nP)\) power openings at once, with all interiors private off \(J_2\). The only supports shared by offers are at two feet three positions apart whose pair is never used in two selected triples. This contradicts the \(2|J_2|L\) bound. Consequently fewer than \(n/4\) chambers are sparse. Now drop the temporary labels.

### Extraction in the remaining chambers

Use the remote-foot and ordering arguments inside each remaining chamber. They concern only actual savings on \(P_i\) and cost \(O(Lq_i)\) extra labels there. Write \(J_i\) for the local path labels including \(S_i\) and the remote sites, and put \(J=H\cup\bigcup_i J_i\). Then
\[
              |J|\le h+O\left(L\sum_i(q_i+d_i+1)\right)
                      =O(nP/(L^{114}F)).
\]
There are no new path labels on \(P_i\) from another chamber, and every H site on \(P_i\) was already in \(S_i\). Use the globally disjoint foot sets at the selected bisection depth of each chamber. Among the folds now needed, at most \(2|J|L\) fail altogether. Lose the \(o(n)\) chambers with more than \(P/L^9\) such failures each. In the rest the failure payment is still negligible at the place it enters the ordering argument, after retaining \(m_i/(20 L^5)\) records before the final local losses.

The remaining extraction on each such chamber is unchanged. One gets at least \(m_i/L^{15}\) records, grouped in \(O(m_i/D_i)\) ladders of a common local scale
\[
            \frac{m_i}{L^{10}(q_i+d_i+1)}
                     \le D_i\le m_i,\qquad D_i\ge L^{95}F.
\]
In particular this last scale is large enough for every comparison of the oriented maxima to the \(L^{10}\) contact hulls. Each oriented fold has exactly the one fresh apex, all other internal stars full, and at most four exceptional feet. Its nonapex graph is an actual subgraph of \(U_i\), with path lengths bounded by \(\mu\). All smaller-order ordinary comparisons are available. The [one-apex theorem](one_apex_count.md) and its difference rule therefore give oriented menus R with
\[
          D_i/2\le\max R\le6D_i,\qquad |3R-R|\ge D_i/(4F),
          \qquad \gcd(R-R)=1\ \text{or}\ 2 .
\]

### One joint price payment

Cut all ladders at J sites, deleting any hit hulls. The number of lost rungs is \(O(|J|)\), and the number of surviving lists is at most
\[
       O\left(|J|+\sum_i m_i/D_i\right)
          =O\left(|J|+L^{10}\sum_i(q_i+d_i+1)\right).
\]
Group each list into packets of \(\lceil F L^5\rceil\) consecutive rungs. Incomplete packets and deleted rungs together cost \(o(nP/L^{15})\) records. Each complete packet supplies a power opening between actual labels in J by the [simple weave](apex_packet.md#forcing-a-power-between-two-end-arms). The count parameter there can be \(2F\), and the end signed costs are at most \(4D_i+1\). No interior of a packet can use a J site. Supports are disjoint across packets by the separate cuts and the disjoint chambers. But
\[
                   2|J|L\lceil F L^5\rceil=o(nP/L^{15}),
\]
which contradicts joint projection. This proves (1).

## Proof of (2)

Restrict to the bad chambers. Take the disjoint union R of their actual terminal return cores. Apply the [marking proof](many_apex_count.md#preserving-the-gcd-after-deleting-labels) on this union. Here are the joint charges, including the possible occurrences of H in R.

At most \(\sum d_i\) sites are original exceptions or joints of hanging components containing one. Each remaining bivalent has a unit arm or a hanging component reaching H. The latter's single-joint fold, taken on just one component per site, costs at most \(2hL\) failures. The joints are internal, so the fold omits the two distinct poles. In every retained arm the actual endpoint can vary with the price. These arms miss H until their endpoints, and use no edges of R.

For a maximal disjoint packing of two-step paths between marked sites, first charge the at most h paths having an H site internally. The remaining paths cost at most \(2hL\) by projection with their arms. Let Q consist of the sites of these paths, at most \(9hL\). Unmark every site in or adjacent to Q. Each adjacent mark outside Q has an edge to Q and its own arm, supplying a private power between labels in \(H\cup Q\). If its end labels coincide, the unit case would duplicate an edge, and the longer power gives a true dyadic. The adjacent charge is thus at most \(2(|Q|+h)L\). For adjacent marked pairs involving a weak arm use the same maximal disjoint test as before, at cost at most \(4hL\) marks. Paired sites now have unit arms.

For six-step paths between paired sites the price including the two arms is always eight. The preceding argument gives a maximal disjoint packing of at most \(h+2h=3h\) paths, and a set Q of at most \(21h\) sites. Enlarge Q by **all** H sites in R, so \(|Q|\le22h\). The distance-two estimate of the marking proof holds for any set \(A\supseteq Q\) in R, namely at most \(7|A|+4h\) paired sites within distance two. Indeed every interior used in its four-step test is outside A and hence automatically outside H. The same applies to the shortest distance-three tests at Q. Enlarging Q by their chosen supports gives \(Q'\) of size at most \(22h+6(22h+h)=160h\). Thus unmarking every paired site within distance three of Q costs at most \(1124h\) marks.

In total the number of internal bivalents left unmarked in R is at most \(\sum_i d_i+2000hL^2\). Each component of the union meets the hypotheses of [paired clean strands](paired_clean_strands.md) with its own unmarked count. Summing gives (2). This argument pays for all incidences at a high label only through the actual projection rules.

This is a written consequence of the named comparison and arithmetic results. It neither assumes nor supplies a through-price margin for the nonlabel subgraphs.
