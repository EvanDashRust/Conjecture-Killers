# Audit of the two-neighbor cutoff and common-apex search

I find no obstruction conditional on the written inputs. The numerical boundary input has now been omitted. Two minor conventions are worth making explicit.

## Eliminating C

The proof omits the boundary inequality from both the input and the candidate predicate of [apex region search](apex_region_search.md). Use the existing proof up to deletion of ordinary type 4. In a contrary sequence take actual simultaneous integer assignments. If complement exceptions are allowed, pad the damage to at least three sites **before** augmenting by the common apex. This is a proof-only operation costing at most two further sites. Otherwise a complement of size two in G could have size three after augmentation. The two neighbor tests now give three outside neighbors in the augmented graph for every nonempty undamaged set. Weak tightness deletes only \(o(m)\) ordinary edges, and marking their ends still leaves \(o(m)\) damage.

Write F for the surviving ordinary graph and Z for all current marks. For any nonempty \(U\subseteq V(F)\setminus(Z\cup J)\), where J denotes terminals, test
\[
                F[U\cup\partial_F U],\quad\text{marking }\partial_F U .
\]
Every U star survives intact, so degrees and the three-neighbor test hold off these marks. Its real restoration on all retained sites is a subgraph of the common tested restoration of types 1 and 2, hence strictly below N. The full recorded ordinary cycle tests persist. Type 2 has the absolute charged margin by ordinary block comparison, and every type 3 has \(p>s,\ d\le s/4\), hence \(p-2d\ge p/2\). Fix the weaker common margin once.

The numerical version of [gap marked loss](gap_marked_loss.md) therefore gives
\[
                         |U|\le C(1+|\partial_F U|)
\]
uniformly over **all** U and every sufficiently large round in the contrary sequence. The cutoff for numerical maxima there depends only on the fixed data and is eventually exceeded by s. Neither it nor C nor the margin enters any decision. The weakened one-apex loss now applies directly. The forward extraction only gets easier. A usable alternative integer C for real inputs is \((2s_0)^3\) from the first empty ordinary round by the identical neighborhood test on real edges.

## Which endpoint tests are used

Fix one chosen interval per active ordinary edge and one arm per terminal globally, shared across every test. Test all distinct terminal pairs, allowing interior terminals. This gives every weak cycle test after augmentation and precisely the choices in the two marked laws. In [logical ladders](logical_ladders.md) the long route uses chosen lows and the adjustment is a unit on a chosen interval or an entirely bare alternative. The four-position windows, unary groups, dispersion and final leaf combinations each use chosen prices on a single tested path. The two-bin ear arguments away from the apex use ordinary cycles. The reference paths, same-bin replacements and both weaves need [arm chain bound](arm_chain_bound.md) with the full ordinary menus and the two selected arm intervals. The absorption argument under failure constructs an interval of nonnegative excess contained in that sum. Thus the second endpoint test suffices. No isolated power outside chosen prices is required.

The translated intervals in the finite test are \([A+x_i,2A+c+x_i]\). Consecutive ones join exactly at gap at most \(A+c+1\), and the excess from index i through l is \(c+x_l-2x_i\). For a run with nonnegative excess the avoidance constraint is \(A\le\max\mathrm{gap}-c-2\), including the singleton convention. Positivity permits finite enumeration of every variable in such bounds. All remaining carry rows have subset coefficients because paths and cycles are simple. Use one common variable per unknown across rows. Type 4 is removed before any use of the second condition. Prefix restriction only removes options.

## Extraction and forward implication

The bare proof uses the explicit stable ledger at \(R\ge2^{71},\ \log_2(2n)\le R,\ n\ge R^{1000}\). With odd divisor \(q>1\) of H, the order-two anchor potentials vanish modulo q, excluding every power of two including one and two. In a free piece any one-joint branch contradicts the two-neighbor test with ample complement. The completed through graph is 2-connected. The zero-exception proof in [clean strands](clean_strands.md) uses only the two-edge bivalent exclusion and the absence of squares and octagons. Hence every free link has exactly two interior sites and these links form a matching, even at damaged common anchors. With \(b\le a/2,\ e<a/2\), one has \(j/2>a/4\) and \(a+e+2b\le5a/2\), sufficient for the displayed charge. The centroid branch argument likewise needs only the one-joint exclusion. After deleting selected edges every unmarked bivalent keeps its exact original star.

The chosen two-edge terminal-path test excludes distinct undamaged bivalents at that separation. Extraction uses only ordinary circuit avoidance beyond the fixed path cutoff K. Every output path has at most \(K-1\) steps. The positive mark requirement holds whenever the padded marks meet each input component because a nonempty output without losses contains a whole component. With \(z\ge1\) padding costs at most a factor of three, so \(4S^3 z\) suffices in the specified local form. No search was run.
