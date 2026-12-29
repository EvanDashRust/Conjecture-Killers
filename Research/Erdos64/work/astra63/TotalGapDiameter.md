# Large geodesics with only a total gap bill

29 December 2026 UTC. This removes the individual upper bound on gap prices from [large diameter](LargeDiameter.md). The geodesic uses the actual reference metric. A path that is long only because of one very expensive edge need not have many sites.

Keep the common-end two-path graph, independent turn families, global parity and gap **lower** bound \(100b\) from that argument. Suppose the sum of all gap prices is at most \(nW\), where \(W\ge100b\) tends to infinity. For fixed \(a>0\), assume
\[
                    \log_2 n/(\log_2 W)^{6.2}\longrightarrow\infty .
\]
Then no shortest reference path can have \(m\ge n/W^a\) sites. This includes the case of ordinary hop diameter at least \(n/W^a\).

Assume the contrary and fix such a geodesic \(P\). Use the residual Euler tours, one residual open trail, their prices \(w_i\), and the three-strand construction of [large diameter](LargeDiameter.md#three-paths-through-the-chain). In particular \(\sum_i w_i\le4nW\), and the rank span of the contacts of component \(i\) is at most \(2w_i\). When a closed trail uses \(t\gg b^5\) passages, with ratio tending to infinity, the usable radius around its specified reference is \(t/4\), with all even prices realized. We pay for this by counting actual passages.

## Regular blocks and long components

Write \(\lambda=\log_2 W\), \(K=W^{a+10}\), and \(V=2^{\lceil\lambda^{4.1}\rceil}\). For a rank block of \(R\) consecutive sites on \(P\), where \(R\) is dyadic, call it regular if every rank interval \(I\) of size at least \(R\) meeting the block has path bill at most \(K|I|\). Charge each gap and the turn at its head to that head, taking zero turn at the final site. Use the sum of these charges on \(I\). The number of sites in irregular blocks is \(O(nW/K)\) at each scale. Indeed choose disjoint offending intervals in decreasing order of size, rejecting each interval meeting one already chosen. Every affected block lies in a constant dilation of a chosen interval since the rejected interval and the block are no longer than the chosen one. The chosen lengths sum to at most the total bill divided by \(K\).

For every fixed \(c>0\) the components with \(w_i>VR\) touch, in total with repetitions, at most
\[
                          O(nW^{1-c}/R)                           \tag{1}
\]
**regular** blocks. For a fixed component take one contact per every third occupied regular block in rank order, omitting boundedly many endpoint exceptions as in the earlier estimate. Two chosen contacts with rank difference \(q\) satisfy \(q\ge R\). In the coordinates of [geodesic contacts](GeodesicContacts.md#geodesics-in-the-compressed-graph) they satisfy
\[
                    100bq\le |\Delta x|\le 2Kq.
\]
The upper bound follows from regularity. In Euler trail order the \(y\)-gaps between chosen contacts are at least \(R\) by (2) of that note, using the third-block spacing even for \(R=1\).

Divide both coordinates by \(R\) and put \(N\) equal to the least power of two strictly above \(w_i/R\). The scaled \(x\)'s are pairwise separated by at least one. For a chosen pair the real closure along \(P\) uses at least \(q\) visits. Thus if its scaled \(x\)-difference is at least \(100K W^{10}\), its reference interval has unscaled radius at least \(|\Delta x|/(8K)\). The \(O(b)\) reference error from the two endpoints does not obstruct a hit within scaled distance \(|\Delta x|/(100KR)\) of the predicted metric sum. Scaling back multiplies a power by \(R\), itself a power. The Lipschitz estimate also has scaled error at most \(W^{10}\).

Apply [contact translations](ContactTranslations.md) with parameters \(A=W^{10}\), \(100K\) in place of its \(K\), and these scaled positions. If there were \(k\ge N/W^c\) chosen contacts then \(\log_2 N=O(\lambda^4)\), impossible since \(N>V\). The ignored contacts cost only a constant. Summing the resulting count over components yields (1).

## Nested eligibility and charge densities

Take
\[
         J=\lceil\lambda^{2.1}\rceil,\qquad
         r_j=V^{2j+1},\quad R_j=Vr_j,\quad
         g_j=R_j/2^{\lceil 6\log_2\lambda\rceil}
                  \qquad(0\le j\le J).
\]
Use \(r_{J+1}=VR_J\) as the final threshold. All sizes are \(o(m/W^C)\) for any fixed \(C\). The central part of a rank block of size \(R_j\) omits \(g_j\) sites at each end. For large \(W\) these are integer margins aligned with all smaller block sizes. Fix a representative contact for each residual component with contacts, independently of all scales. Put its whole weight \(w_i\) there to define a measure \(\mu\) on the ranks. Its total is at most \(4nW\).

Use aligned blocks of size \(R_j\), with cleanliness as in [the nested block argument](LargeDiameter.md#nested-blocks-and-the-price-band). Thus the block must be full, free of contacts of components with \(w_i>r_{j+1}\), and avoid the common end sites of the two spanning paths, the ends of \(P\), and the contacts of all components containing one of those sites. Also require regularity at this scale and \(\mu(B)\le KR_j\). The number of ranks in blocks failing the last inequality is \(O(nW/K)\) at each scale. Together with (1), the regularity count and the earlier bounds for exceptional components, at most \(o(m)\) ranks are lost over all scales. The central margins similarly cost \(o(m)\) in total.

As before a level-\(j\) block is admissible if clean and contained in clean blocks at every larger level \(k\), with the **doubled** margins \(2g_k\) omitted at those larger levels. Let \(G_j\) be the union of the central parts of these admissible blocks. Then \(G_j\subseteq G_{j+1}\), with all of each admissible block, including its margins, in \(G_{j+1}\) when \(j<J\). In fact its entire \(2r_{j+1}\)-neighborhood is in \(G_{j+1}\). The containing level-\((j+1)\) block is admissible by alignment, and \(2r_{j+1}<g_{j+1}\) eventually.

Let \(\nu_j\) count the fixed representatives in \(G_j\) of components with \(w_i\le r_j\), at full weight, and \(S_j\) its total. Then \(\nu_j\le\nu_{j+1}\) as measures. Moreover
\[
                            m/2\le S_0\le S_J\le 4nW.
\]
Indeed at \(R=1\) regularity and (1) exclude \(o(m)\) ranks from the test for prices above \(r_0=V\). A contact of any remaining component more than \(2r_0\) ranks inside a central part of \(G_0\) has its representative in that part. These extra margins omit another \(o(m)\) sites. There is at least one unit of tour price per counted contact.

## Finding uniformly distributed short charges

We need some control of **where** the charges lie within a block. For \(\alpha=1/\ln W\), use \(f(x)=x^{1-\alpha}\) and
\[
                     F_j=\sum_B R_j f(\nu_j(B)/R_j).
\]
Pad the ordered sites through the last block by zeros, compatibly at all levels. All nonzero densities in the formula are at most \(K\). For constants depending only on \(a\), \(c_0 S_j\le F_j\le S_j+m\le3S_j\). Indeed \(x^{-\alpha}\) at \(K\) is a positive constant and \(f(x)\le1+x\); blocks of positive mass lie in the original \(m\) sites.

The change from \(F_{j-1}\) to \(F_j\) consists of two nonnegative parts. First coarsen the blocks at fixed measure \(\nu_{j-1}\), using concavity. Then add the new mass. The second change is at least \(c_1(S_j-S_{j-1})\) by the derivative bound at \(K\).

For the first change consider a block with positive old mass \(A_B=\nu_{j-1}(B)\). Write \(q_i\) for the densities in its smaller blocks divided by the old mean density in \(B\). They have uniform mean one. For \(0<\alpha\le1/2\), the coarsening gain there is at least
\[
        c_0 A_B\,\big(1-\operatorname{mean}_i q_i^{1-\alpha}\big)
             \ \ge\ c_0 A_B\,(\alpha/4)
                        \big(\operatorname{mean}_i|q_i-1|\big)^2.
\]
Indeed \(z^{1-\alpha}\le(1-2\alpha)z+2\alpha\sqrt z\). Averaging gives a loss at least \(\alpha\operatorname{mean}(\sqrt{q_i}-1)^2\). Apply Cauchy–Schwarz.

Since \(\ln(F_J/F_0)=O(\lambda)\) and \(J\alpha/\lambda\to\infty\), choose \(1\le j<J\) with
\[
                  F_{j+1}-F_{j-1}=o(\alpha F_j).
\]
This follows by averaging the two consecutive logarithmic increments and then exponentiating. In particular \(S_{j+1}-S_{j-1}=o(S_j)\). By the coarsening estimate and Cauchy–Schwarz, summing the absolute deviations of the old mass in each smaller cell from its blockwise uniform share gives \(o(S_j)\). Adding the new mass costs at most twice its total for the same deviation estimate with \(\nu_j\).

Fix this \(j\), writing \(r,R,S\) for \(r_j,R_j,S_j\) and \(S_B=\nu_j(B)\). Except for blocks of total charge \(o(S)\), every rank subinterval \(I\subseteq B\) satisfies, uniformly,
\[
              \nu_j(I)/S_B=|I|/R+o(1).                           \tag{2}
\]
Indeed take the blocks where the total absolute deviation divided by \(S_B\) is \(o(1)\), using Markov with a threshold tending slowly enough to zero. Two partial cells of size \(R_{j-1}=o(R)\) are harmless by the same estimate.

## Paying for overlaps without a maximum gap

Call any residual component with \(w_i\le r\) short. Call one medium if \(r<w_i\le r_{j+1}\) and it touches an admissible block. Its representative belongs to \(G_{j+1}\), since the rank span is at most \(2r_{j+1}\) and the doubled margins were used. Thus all medium prices sum to \(o(S)\).

Use [the insertion observation](LargeDiameter.md#paying-for-full-and-partial-overlaps) on any actual closed trail containing a segment or segments of \(P\). Splicing an unused full short tour at a retained contact increases reference by between \(w_i/2\) and \(2w_i\). This only uses the lower gap bound. If the initial trail has reference \(F\) and already has \(\Omega(R)\) passages, it follows that the sum of available prices of the indicated distinct short tours is at most \(2F\). Otherwise the reference crosses a power in steps at most \(2r\), with usable radius \(\Omega(R)\gg r\) from the retained visits throughout. This form uses no comparison of \(F\) with passage count.

For a medium component whose span on \(P\) covers a full admissible block, close its span by an arc of that Euler tour. The initial reference is at most \(3w_i\) as before, with at least \(R-1\) passages. Thus the **combined** short charge of all the blocks it covers is at most \(6w_i\). The total charge of fully covered blocks is \(o(S)\). Outside those blocks each medium can meet at most two admissible blocks, so their summed medium cost, counted at each such block they meet, is \(o(S)\).

Select a remaining admissible block \(B\) satisfying (2),
\[
                     S_B\ge R/10,\qquad
          \sum_{\text{medium }i\text{ touching }B}w_i=o(S_B).     \tag{3}
\]
Indeed the low-charge blocks cost at most \(m/10\), and the other discarded families have charge \(o(S)\). Moreover every medium span meets \(B\) in only \(o(R)\) consecutive ranks. If it contained at least a fixed positive fraction along a subsequence, the same full-span closure would have \(\Omega(R)\) passages and the assigned short charge in that intersection would be a fixed fraction of \(S_B\) by (2), contradicting (3) and the insertion bound.

## Retaining enough visits in three strands

Use the middle half of \(B\). As in [the chain proof](LargeDiameter.md#a-chain-covering-part-of-the-block), at most one cut is uncovered by the spans of components touching this block. Take a run in that middle half of at least \(R/4-O(1)\) sites with every cut covered. Its assigned short charge is at least \(S_B/5\) by (2). Select a minimal covering chain for this run, using the same three-strand notation \(I_i=[a_i,b_i]\), \(w_i\), \(U=\sum w_i\). Each chosen component touches \(B\), and each span of the chain meets the run. Each meets \(B\) in \(o(R)\) ranks since short spans have size at most \(2r+1\), and we proved the medium assertion. In particular all these spans are entirely in the central part of \(B\) for large \(W\). Every short one is counted in \(S_B\) at its own representative. The hull of the chain extends beyond the chosen run by \(o(R)\) ranks at most.

**Small total in the chain.** If \(U<S_B/1000\), the assigned short charge in the run outside the chain is at least \(S_B/5-U\). As in the [small-total case](LargeDiameter.md#two-ways-to-reach-the-target), allocate this charge to the strands using the assigned sites. Allocate also the **number** of hull edges of \(P\) to their strands. Choose two strands retaining at least one third of each total by averaging the two fractions over the omitted strand. Their whole closure has \(\Omega(R)\) passages and reference at most \(10U\). The unused short tours have total charge \((S_B/5-U)/3\) or more, above \(20U\), contradicting insertion.

**Large total in the chain.** Let \(U\ge S_B/1000\). We first prescribe the junction choices in the three-strand construction so that whichever two strands are taken later, they cover many hull sites on every long part of the run.

Label the three strands uniformly in the first layer. At each next layer choose uniformly and independently between the two incoming tour strands to go forward on \(P\). The other goes backward across the overlap as before. The choices of which new arc to follow may be arbitrary. If \(X_i\) is the label of the forward part at layer \(i\), then \(X_{i+1}\) is uniform on the two labels different from \(X_i\). The label on the following backward overlap is the third one. Thus each edge of the hull has each label with probability \(1/3\).

Fix a grid on the run with cells of \(\lfloor10^{-8}R\rfloor\) consecutive edges of \(P\), dropping any final incomplete cell. In a given grid cell let \(A_i\) be the number of its edges in the forward portion and following backward overlap at layer \(i\), and \(Z_i\) the number of these receiving a specified strand label. Thus \(0\le Z_i\le A_i\), \(\max A_i=o(R)\) and \(\sum A_i\le R\). The random variable \(Z_i\) depends only on \(X_i,X_{i+1}\), or \(X_i\) alone for the last layer. For \(j>i\),
\[
            |\operatorname{Cov}(Z_i,Z_j)|\le 2 A_i A_j\,2^{-(j-i-1)} .
\]
Indeed the three-state transition matrix acts by \(-1/2\) on vectors of sum zero. Conditioning on \(X_{i+1}\) changes the probabilities of \(X_j\) from their uniform values by a total absolute difference at most \(2\cdot2^{-(j-i-1)}\). This proves the bound after conditioning \(Z_j\) on \(X_j\). Hence the variance of the label count in the grid cell is \(O((\max A_i)\sum A_i)=o(R^2)\). Chebyshev's inequality and the union bound over the fixed number of cells and three labels give a choice with no label occupying over half any complete cell.

Now take the two strands of largest combined gap bill. Use the cumulative layer references \(F_i\) of [the large-total argument](LargeDiameter.md#two-ways-to-reach-the-target), with \(F\ge U/3\). This only uses the lower gap bound. Each increment is at most \(10w_i\), and the increments at medium layers sum to \(o(S_B)=o(F)\). As there, choose a power \(D\in[F/4,F/2]\) and two short layers \(p,q\) whose coordinate intervals contain \(z,z+D\) respectively. Their subchain closes with reference \(D+O(r)\).

The increments from \(p\) through \(q\) sum to at least \(D\ge S_B/12000\). Thus the total price of short components in this subchain exceeds \(S_B/200000\) for all large \(W\). Their representatives all lie in \([a_p,b_q]\). By (2) this hull has at least \(R/300000\) sites. Its intersection with the run loses only \(o(R)\) sites. There is therefore at least one full grid cell there. The end overlaps altered in the restriction to this subchain lie in the two short boundary spans and use only \(O(r)=o(R)\) edges. Everywhere else within that hull the retained pair uses the same portions of \(P\) as before. It follows that \(\Omega(R)\) passages survive. Their actual radius is much larger than the \(O(r)\) error to \(D\). This gives the forbidden physical cycle.

This completes the proof. The statistics here control actual visit counts rather than assigning a fictitious subdivision site to a long gap. No shortness conclusion is drawn for an individual gap from its total bill.

[Finite checks](check_contact_translations.py) include the three-label variance bound and mass inequality. [Receipt](check_contact_translations.txt). The topology of the subchain closures is exercised separately by [the three-strand replay](check_large_diameter.py).
