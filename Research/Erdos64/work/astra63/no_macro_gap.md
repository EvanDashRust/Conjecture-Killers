# No macroscopic gap in the embedded terminal spectrum

## Result and scope

Let X be a finite connected simple dyadic-free subgraph of a finite simple 3-connected H. Assume \(|X|\le N\) for the [one-defect minimum](terminal_comparison.md), possibly infinite. Prescribe distinct terminals with actual increasing simple path lengths
\[
                        0=k_0<k_1<\cdots<k_m=B
\]
where the initial zero is artificial. Suppose at most \(C B^{1-\delta}\) sites of X lose any H incidence, with C and \(\delta>0\) fixed. Under the inputs of [disjoint gap sections](gap_sections.md), [exterior potential](exterior_potential.md), [recursive saturation](recursive_saturation.md) and [the congruence estimate](congruent_section_distance.md), as \(B\to\infty\),
\[
                 \max_{1\le i\le m}(k_i-k_{i-1})=o(B).        \tag{1}
\]
As throughout, these dependencies include earlier computer-assisted comparisons. We prove a contradiction to a growing sequence with a positive relative gap, so all finite auxiliary tests are available. We do not vary a fixed finite least order. No parity is imposed on the gap itself.

The contradiction will be a simple dyadic cycle in **X**, formed by two original tail contacts and ordinary passages between them. A near miss at a specified power is not enough to invoke (1) in reverse. For instance, a set with every dyadic deleted may have bounded gaps.

## Independent cells with two kinds of choices

Suppose \(p=k_i,\ g=k_i-k_{i-1}\ge\eta B\) for fixed \(\eta>0\). Fix P with price p. Use I, F, Y and the k disjoint sections \(F_j\) along intervals \(J_j\) from [the separator argument](gap_sections.md#disjoint-sections-retaining-the-original-labels-only). Use the same \(\lambda>0,\ k=\lfloor B^\lambda\rfloor,\ h=B/k\). Each distance \(d_j=|J_j|-1\) is \(\Theta(h)\). The total of internal marks is \(O(B^{1-4\lambda})\), and \(|Y|=O(B^{1-1000\lambda})\). All unmarked sites retain every H incidence counting edges to Y in X. Any choices across these sections substitute simultaneously on P. In particular their maxima \(b_j\) sum to at most B. Call a cell good when \(b_j\le 2h\), leaving at least \(k/2\) good cells.

**Short arms.** A good cell has more than \(B^{1-3\lambda}\) disjoint approaches from distinct \(J_j\) sites to Y, allowing repeated last labels. Use only \(F_j\) up to the last edge and no further P sites. Otherwise in \(F_j\) separate the interval from all sites with an edge to Y in X. A disjoint linkage trims to approaches at its last interval sites, including a direct label edge at a common site. Thus a cut of order at most \(B^{1-3\lambda}\) exists. Drop components missing the remaining interval, restore the cut with induced edges and take the component containing the interval. Away from the cut, all retained sites lack Y edges and lose no new incidences. Its distance is unchanged and its maximum is at most \(2h\), but its number of sites losing H incidences is \(O(B^{1-3\lambda})=O(h^{1-\lambda})\). This contradicts [recursive saturation](recursive_saturation.md) for growing h. The contradiction is uniform by taking a sequence of exceptional cells if necessary.

Combine one such packing per good cell and apply [simultaneous shortening, assertion 2](short_gap_approaches.md), in the **original F** with the original P and Y. All but \(O(B^{1-\mu})\) of these approaches have simultaneous realizations of price at most \(B^{1-\nu}\), with the same starts and targets. Recall \(\lambda=\min(\mu,\nu)/1000\). Discard also every shortened approach meeting a marked site of any of the final sections before reaching Y, costing \(O(B^{1-4\lambda})\) across the entire family. Every remaining arm stays in its own \(F_j\) up to its label edge. Indeed an unmarked site cannot have an edge in F leaving the section, since Y is outside F. There is at least one such arm in each good cell. Choose one, writing \(x_j\) for its start coordinate on P, \(y_j\) for its actual label coordinate on P outside I and \(\ell_j\le B^{1-\nu}=o(h)\) for its price.

**Ordinary menus.** Write \(K_j\) for the actual spectrum of \(F_j\) and \(L=\log_2(2B)\). The maximum of any simple path is \(O(B^2)\) by the cleaned path bound. Apply [the exterior theorem](exterior_potential.md) with \(M=O(B^2)\). Its mark and label errors are \(o(h/L^{202})\). Therefore
\[
    |3K_j-K_j|\ge c h/L^{202},\qquad b_j-d_j\ge c h/L^{202}.  \tag{2}
\]
For the width use the length of the truncated band. The difference gcd \(e_j\) is one or two. Otherwise apply [congruent sections](congruent_section_distance.md) with the offending modulus. Include the terminals as marks, drop hanging components with a mark off the core and transfer that mark to the attachment. The other hanging components at unmarked sites see at least two real labels by 3-connectivity. The order slack is automatic in the contrary sequence, and the resulting bound on \(d_j\) is \(o(h)\). This proves the gcd assertion.

We record the useful consequence of (2). In any t good cells of a common gcd e, with t growing at least as a fixed positive power of B, the available gains over their straight intervals include **all even integers** in
\[
                 [\,C_1 h L^{204},\ c_1 t h/L^{202}\,].       \tag{3}
\]
Translate each \(K_j\) by its minimum and divide by e. The resulting \(A_j\) have minimum zero, gcd one, width at most \(2h\) and signed cardinality unchanged. For any finite nonempty integer set Z the [Plünnecke–Ruzsa bound](https://arxiv.org/pdf/1101.3507#page=2) gives
\[
                   |Z+A_j|\ge |Z|^{3/4}|3A_j-A_j|^{1/4}.
\]
Use blocks of \(r=\lceil 8\log\log(4B)\rceil\) fresh cells, with natural logs, ignoring a last incomplete block. Iterating from a singleton gives at least \((ch/L^{202})^{1-(3/4)^r}\ge c h/(2L^{202})\) ordinary sums per block. The block gcd is one since each menu contains zero. In [the uneven sumset estimate](uneven_sumsets.md) the maximum block width H is at most \(2rh\), total width W lies between \(c'th/L^{202}\) and \(2th\), and the sum of excess cardinalities is at least \(c'' t h/(rL^{202})\). The endpoint losses are \(O(r^2hL^{202})\) on each side. Multiplying back by e proves (3), taking \(c_1\) sufficiently small. The unused cells may stay straight. Every addition here takes one ordinary passage in a distinct cell. Only the cardinality inequality uses a signed set.

## Order forced by the gap

Keep one parity of the **cell indices**, then a common tail of P and a common bin of length at most \(g/4\) on that tail, a common \(e_j\), and a common bit
\[
                            x_j-y_j+\ell_j\bmod 2 .
\]
There are only a bounded number of classes depending on \(\eta\), so \(m'=\Omega(k)\) indices remain. Renumber them in increasing order. For consecutive or more distant retained indices \(i<j\) we have \(x_j-x_i\ge c_2 h\), since a full cell intervenes.

Necessarily \(y_i\ge y_j\). If \(y_i<y_j\), the two arms have interlacing ends on P, whether their common bin is before I or after I. Use the first arm, reverse the middle segment, then use the other arm, ordered by the four tips on P. This gives a simple terminal path with saving
\[
                    x_j-x_i+y_j-y_i-\ell_i-\ell_j .
\]
It is positive since the arm prices are \(o(h)\), and less than g since \(|I|<g/10\) and the labels are in one bin. This contradicts the gap. Put \(z_i=x_i-y_i\). These positions are increasing with gaps at least \(c_2h\) and total range at most \(2B\). For any two the distance \(z_j-z_i\) counts exactly the straight I segment and the segment on the common tail, including zero for a repeated label.

## Hitting slightly below a power

First keep a positive fraction of indices i for which
\[
            z_j-z_i\le C_2 h(j-i)\qquad\text{for every } j>i. \tag{4}
\]
Scan from the left. At a violation skip all indices from i through \(j-1\), then continue from j. The skipped counts total at most \(2B/(C_2 h)\) by disjointness of the position increments. Otherwise keep i and advance by one. Choose \(C_2\) large enough. Indices on the right of (4) always count the original common class, before the scan.

Set \(q=\lceil205\log_2 L\rceil,\ n=2^q\). There are two retained positions with difference S and a power D satisfying
\[
         D\ge B^{1-\lambda/2},\qquad
                 4D/n\le D-S\le 8D/n .                       \tag{5}
\]
Indeed enclose all positions in one half-open interval of dyadic length between \(4B\) and \(8B\), translated as needed. In a cell of length \(2D\) divide into n equal subcells. A pair with index gap \(n/2-3\) gives (5) whenever both subcells are occupied. Otherwise pairing the first \(n/2-3\) with the next \(n/2-3\) shows at most \(n/2+3\) occupied children. Iterate on occupied cells while \(D\ge B^{1-\lambda/2}\). All scales are dyadic and the number of divisions tends to infinity since \(\log n=O(\log\log B)\). In the absence of (5) the final occupied length is \(o(B)\), and the last cell lengths are still at least \(2B^{1-\lambda/2}/n\gg h\). Spacing at least \(c_2 h\) then gives \(o(B/h)\) positions, a contradiction.

## An actual dyadic

Take i,j from (5). There are \(t=j-i-1=\Omega(D/h)\) intervening common-class cells by (4). In particular \(t\gtrsim B^{\lambda/2}\). The required gain
\[
                         D-S-\ell_i-\ell_j
\]
is even by the bit choice, and is between \(3D/n\) and \(8D/n\) since \(B^{1-\nu}=o(D/n)\). This fits (3). Indeed \(hL^{204}=o(D/n)\), whereas \(D/n=o(th/L^{202})\). Apply (3) only in the intervening cells.

Follow I from \(x_i\) to \(x_j\) with those substitutions, take the second arm to \(y_j\), follow the common tail to \(y_i\) and take the first arm back. When the labels agree use just the one common vertex. The two arms are in different end sections until the last edges, and meet P only at their two respective contacts. The substituted interiors lie in other disjoint sections, meeting P only within the replaced intervals. The tail misses I. Thus the cycle is simple, in X itself, and has price exactly D. This proves (1).

For example, for a simple 3-connected dyadic-free H of order at most N one may take \(X=H-e\) and the ends of e. The only damaged sites are its two ends. Hence the cycle lengths through e have gaps \(o(c_e)\) including the first price, for growing maximum \(c_e\). This consequence alone does not hit a prescribed power. Neither the proof nor that application covers arbitrary losses of host connectivity or a fixed finite minimum. No Lean proof is claimed.

## Local controls

Run **python -B check_gap_sections.py**. The [checker](check_gap_sections.py) and [receipt](check_gap_sections.txt) cover every supergraph of a fixed five-site spine on seven labelled sites, with all minimum cuts between its two test intervals and all minimum second cuts before restoration. They check the full incidence of every retained unmarked site. Separate priced controls cover both tail orientations, reversal, opposite bits with even-only menus, and exact closure for distinct and repeated labels. The occupancy and slope arguments have small exhaustive checks. These controls test finite steps only. There is no search for a graph satisfying all the comparison hypotheses here.
