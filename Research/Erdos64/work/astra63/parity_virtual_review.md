# Audit of parity_virtual.md and parity_middle.md

I checked the 268-line virtual proof and 158-line middle proof, together with the relevant parts of length_growth.md, parity_growth.md, parity_exact.md and length_rank.md. The matching arguments work. I found no gap in monotonicity, the number of bounded signatures, or the use of their physical corrections. Two hypotheses should be clarified in the middle note. The second can be bypassed entirely by a direct argument. I give a stronger unconditional bound at the end.

## The middle proof

* Write explicitly **assume \(l\le r\)**. This is a case distinction and does not follow from having odd ears. A path with one chord spanning two edges gives a longest path in its own parity and \(l>r\). When \(l\le r\), the argument includes \(l=r\). Remove both anchor components before selecting the matched records. An anchor that is a chord needs no removed component.
* Every I,I or T,T passage is even in saving by extremality of the anchor endpoints. The first-hit construction changing one endpoint of an odd I,T passage is valid, since the path from the replacement endpoint through W has no further P contact. Its two continuations have different colors by cancellation. Repeat on the other side. These choices need never coexist inside one W.
* The signed triple switch starts and finishes on the same rail. For a triple of ranks \(i<j<k\), its two successive-pair changes minus the extreme-pair change give \(2p_j>0\). At least one nonzero change exists, and that change preserves parity. Different triples use disjoint ranges on both rails and distinct W. Integer sumset growth applies even if the chosen base path is shorter than P or individual changes have different signs.
* In I,T choose the odd rungs. The fixed exit uses W at rank 1 only. The final choice at rank n toggles the parity and stays between \(x_n\) and \(y_n\) on P once that choice is made. The optional ranks 2 through \(n-1\) are clear. For I,J with odd rungs, the two endings at \(y_n\) use the direct P segment or the preceding odd rung followed by P backwards. The latter uses W at rank \(n-1\), so the fixed exit through rank n stays private. The finitely many very short lists, including \(n=1\), can simply be discarded in these estimates.
* For even-only I,J pairs the third-foot continuations from either tip to T exist and are odd. After removing ties at \(a,l\) and choosing a side of a, one has \(x_n<l<y_n\). If \(a<x_1\), the P part from l back to \(x_n\) misses the rail ranges except for its end, and the optional outward switches leave the first W unused for the exit at \(x_1\). If \(a>x_n\), finish the optional inward switches at \(x_n\), then use the odd anchor inside \([x_n,y_n]\), then the last W for the exit. In both arrangements the anchor and exit contribute two odd substitutions. The same-side nested-list observation has identical disjointness, including when the exit ends at the first site of the parity anchor. The local argument works with that anchor before the side interval too.
* The distinct-tip growth lemma takes the nested-list bound as its b weight, and the retained-middle even menu as E. These are monotone, superadditive under strict nesting with the subtraction of one from menu sizes, and give \(q=O(K)\). The maximal matching is taken separately by pair type with the W and tips both required to be distinct within the type. If an unretired W still has an outside-C pair of that type, both tips and W were free in the corresponding matching. Repeated third feet create no obstruction.
* The last price citation in parity_middle.md needs a minor scope correction. The cited large_odd_ear.md states \(|G|<N\) and requires a full W, while the middle note has \(|G|\le N\) and allows general W in its matching. Here **every I,T passage through a remaining W meeting J has price at most \(2m\)**. Approach its interior from any J foot to first hit through W. The two continuations give actual I,J and J,T passages whose prices sum to at least the original price. Either passage, if even, substitutes directly. If odd, correct with the right anchor for I,J or the left anchor for J,T. Touching at a shared endpoint is allowed. Thus each continuation has price at most m by prescribed-parity maximality. This proves the bound without any order or fullness hypothesis. At a fixed power all projected edges have distinct W and interiors off P, so two parallel passages would give a dyadic, and a projected dyadic lifts to a physical one. If any W is being counted, \(|C|\le |P|<N\) because W is off P. This justifies the linear bound on projected edges at that power. The existence of a designated odd power passage in each W at this last application remains a separate premise.

## Virtual records and signatures

Within a cell the x positions are in a d-site bin, so they all precede all y positions. At fixed scale and residue class the physical cell ranges are separated by more than \(8d\). The distinct-tip growth estimate gives (1) since the even local menus, less one per cell, sum to at most \(K-1\). This is true even for cells whose menu is just zero. On any chosen nested list the last innermost exit gives \(n_j=O(K)\) by the preceding traversal.

For the innermost record i, let its gate be at distance \(t-x_i\) from \(x_i\). Its distance from \(y_i\) is \(y_i-t-s_i\). For a strict ancestor j, the prefix through the left turn costs
\[
 x_j+(y_j-x_j-s_j)+(y_j-y_i)+(y_i-t-s_i)+p
      =2y_j-t+p-s_j-s_i.
\]
The suffix through the right turn costs
\[
 m-y_j+(y_j-x_j-s_j)+(x_i-x_j)+(t-x_i)+p
      =m-(2x_j-t)+p-s_j .
\]
For a singleton the direct values are \(t+p,\ m-t+p-s_i\). These are two alternatives. No realization uses both turns of a virtual record, nor two records of its physical cell, since all selected z's in a signature are distinct. A turn touches P within its own cell only on the omitted side of its turn site, apart from the turn itself. The exit to z has interior disjoint from Q as stipulated. Thus the physical through-routes of (5) work with no collision even when the L and R alternatives were paired from different ancestors. A cell farther out on the first rail does not intrude on another cell's retained P edges.

The v values have the parity of t, so X and the virtual price are integers. For paired ancestors j,k one has \(X=x_j+y_k-t\) inside the cell, since \(x_j\le t\le y_k\). Both v lists individually increase strictly and the paired records inherit both orders. Also \(v^L\ge X\ge v^R\). Within a cell \(v^L-X=X-v^R=y_k-x_j<3d\), and each v lies at distance less than \(2d\) from its cell, since each chosen ancestor spans less than \(2d\). These estimates also cover the singleton convention. Therefore across cells all three coordinates increase in the same order. At common exit price p, weak increase of z in X order implies strict increase of both A and B. This follows directly, independent of the sign of virtual savings.

For an inverted pair c,f the signed contribution is
\[
 \delta_{cf}=v^R_f-v^L_c+z_c-z_f-2p .
\]
For a final ascending pair g,i the contribution is \(A_i-B_g\). Summing these gives the virtual value of (5). Physical lengths restore a **nonnegative** saving correction consisting of at most two ordinary Q savings per selected record. It comes from the displayed prefix and suffix costs above, orientation unchanged even on reversing a traversed portion. Every turn has color \(z-t-p\bmod 2\), and an even number of turns is used. No parity anchor is needed for a signature. A single left use, in contrast, has virtual saving \(z-v^L-p\) and may require one common anchor. This adds the same constant across that fixed-color class and leaves the earlier cells intact.

The low-growth identity survives exactly:
\[
                A_i-\delta_{if}=B_f-2(X_f-X_i).
\]
The representative flags \(f_{j-1},f_j\) of distinct suffix-minimum levels have strictly increasing z and lie in different cells. Writing \(d_j=X_{f_j}-X_{f_{j-1}}\), one has
\[
 B_{f_j}-B_{f_{j-1}}
     \ge v^L_{f_j}-v^L_{f_{j-1}}
     \ge d_j-3d\ge d_j/2
\]
by the spacing. The initial representative contributes one more interval at its scale, harmlessly. Thus the bounded-overlap estimate for (7) holds directly, and (6) deals with actual cardinalities of signed integers. In particular one never needs the possibly false inequality \(A_j\ge B_i\) for a virtual ascent.

## Monotonicity and the cost of signatures

1. At fixed scale, residue, exit price and color, Z consists of earlier independent single options, so \(|Z|\le K\). On a failed block enlargement the next Z contains the former Z plus every item of the failed union individually. This gives the claimed strict growth even when the admitted block was empty. For a nonempty minimizing subset \(Z'\), the overlap in each next translate is itself a translate of a subset of \(Z'\). Enlarging that overlap by U gives at least its size times the minimizing ratio, all already in the previously enlarged union. This proves (2), with arbitrary repetitions of U allowed.
2. All physical block signatures, their nested sums, and the single left options after a common parity correction leave every earlier cell intact and use no earlier component. Even an anchor before I ends no later than the first site of I, and coincidence at the boundary does not inhibit an earlier substitution. Thus \(R+Z'\) lies in the physical even menu for each of these R collections. Encoding one chosen representation of a difference and one point of \(Z'\) by the two translates proves (3). This step does not claim that \(hU\) is a physical sumset.
3. If \(D_1,\ldots,D_t\) are strictly nested, then no cell is shared, since each cell has one z. Whole cell ranges occur in the X order and are strictly separated between the families. Physical modifications of an outer family keep the entire region between its cell range and z range, possibly reversed. It contains every inner family's modifications, and all their components are private. This is true also for an ordinary Q belonging to any cell touched by the outer family. Thus \(R(D_j)\) add physically. A virtual signature can be negative, but all its corrections are ordinary savings among \(R(D_j)\), hence individually at most \(M(D_j)\). In particular \(M=0\) forces \(V=\{0\}\). For positive M, the inclusions in lines 204–207 hold exactly.
4. On a dyadic scale \(b\le M<2b\), translate the sets of virtual signatures by preceding physical maxima as in (4). Their shifted intervals have overlap at most \(2h+4\). Each shifted element is a physical sum, with just **one** of its summands corrected by at most h terms of U. It therefore lies in the same \(R-hU\) for this scale. No factor depending on the number of nested families enters the exponent of U. Summing over at most L scales proves (4).
5. Every candidate nested list of subfamilies of D remains a candidate on enlarging D. Its score depends only on the fixed data of those subfamilies. Similarly b counts a set of values, so q is monotone. For strictly nested nonempty families the b-value ranges are disjoint because z decreases strictly and \(v^L\) increases strictly. Their maximizing lists concatenate to a permitted list in the union. This proves superadditivity. Taking the single-family list \((D)\) and \(b(D)\ge1\) gives \(q(D)\ge|V(D)|\), including zero. A fixed z class has distinct b values. At a fixed b value z increases strictly in X order, and reversals against the first record give distinct virtual values because A strictly increases. At most one such value can be zero, yielding at most \(q(D)+1\) records per b value and \(|D|\le2q(D)^2\). The tie budget is paid independently. There is no need for a common choice of a virtual correction across several different signatures.
6. The induction on q with bounded signatures is valid. With \(\rho=e/3\), any prefix of at most \(\lceil1/\rho\rceil+1\) history entries in the presence of g and a later nonempty family supplies sums whose translate by a fixed final pair lies in V. This uses at most \(2(\lceil1/\rho\rceil+1)+2\) records, below H. If a longer history were reached one could use just this prefix and the same final pair, since all comparisons are strict across the intervening families. Successive factors greater than \(q^\rho\) would contradict the q bound. Appending a history entry always drops g, so at most one terminal phase without g can evade the test. Fresh inductive subproblems have empty history. The small-q appeal to the already proved \(2e\) case may keep the same q, because the number of required signatures decreases as e increases. This explains why no hidden dependence on a growing history or a changing definition of q is needed.

## Stronger bound without a deficit hypothesis

Change only the choice of F. For \(0<e\le1\) use the prescribed H and \(h=2H\), and put
\[
                         F=\max(2,K)^{e/h}.
\]
Then \(F>1\), \(F^h\le2K^e\), and each class needs at most \(1+h/e\) blocks and at most \(h/e\) set-asides by growth of \(|Z|\le K\). This handles \(K=1\) too. The weight of a block is \(O(hL K^{1+e})\). The first growth application gives
\[
                 \sum n_j\le L^{O(1/e^2)}K^{(1+e)^2}.
\]
The sum includes all classes and set-asides, since their number is polynomial in L and \(1/e\), and \(h=O(1/e)\). Using (1) gives the unconditional matching estimate
\[
                   |\mathcal M|\le L^{O(1/e^2)}K^{(1+e)^3}.
\]
Taking \(e=\epsilon/4\) for \(0<\epsilon\le1\) gives \(L^{O(1/\epsilon^2)}K^{1+\epsilon}\). This recovers the claimed deficit bound, with room.

I also checked the rank proof in length_rank.md for these data. The sets \(U_t(i)\) there use the union over varying ordered histories, all covered simultaneously by \(V(D)\) after translation by one fixed successor pair. Thus their cardinalities are bounded by q. The two estimates in the low-cost rectangle hold by the same signature count and the low-growth identity above. Class extrema are antichains, whose equal-z portions are strictly nested. In separated bins of one color a weak increase of z would force both the later predecessor distance and the earlier successor distance above twice the smaller chosen scale, impossible. The weight sum and strong induction therefore apply with the same q. Using this proof in both growth applications improves the last factor bound to
\[
                     |\mathcal M|\le L^{O(1/\epsilon)}K^{1+\epsilon}.
\]
In particular one may take \(\epsilon=\sqrt{\log L/L}\) at large m and obtain \(K\exp(O(\sqrt{\log m\log\log(4m)}))\). For the original matching theorem with the price-list constant fixed, the argument needs only the stated path, parity, private-component and anchor data. Fullness and dyadic exclusion are relevant to obtaining such data in a larger application.
