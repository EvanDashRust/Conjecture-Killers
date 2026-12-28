# Cross-check of [growing labels no ratio](growing_labels_no_ratio.md)

I found no blocking flaw under the stated six-rung hypotheses and the earlier written inputs. In particular no global monochromatic fraction is needed. The matching and the three subsequent disjointness arguments are important.

## Scale and costs

Open the cycle once at a bin boundary, or make the opening one further break. For the preliminary scale test only, bin in logical order and do not split at every label. The order comparisons use ears and preserve an actual simple logical cycle. A dense pair gives at least \(D/(hL^3)\) records of one actual low-price label. If this one label is on a rail, restricting to one side keeps at least half of these records. The other rail cannot also contain that site. Unused labels can occur on the rail turns, since this test only compares the length of one simple cycle. Its two accesses avoid all rail sites except their tips and the common endpoint, and all other used rungs avoid the endpoint. The bound \(D^2/(hL^3)\) exceeds M by a diverging factor when \(D>M^{.501}\), since \(1.002-.0005-1=.0015>0\) and \(D\le M\).

After this one test return to the full original family. Cutting at the exceptional steps, H and the opening adds \(O(h+1)\) bins, absorbed by \(M/D\). The remaining choices of menu, side and three bits cost only fixed factors. With \(Z=h\log_2(2M)\) and \(L=\log_2D\), the four-window loss divided by \(M/L^2\) is
\[
 O\left(L^2 D^{-1/2}+L^2 M^{-.4985}
                 +L^2 M^{-.248}\log(2M)\right)=o(1).
\]
The two \(O(Z)\) ladder losses divided by \(M/(DL^6)\) are \(O(M^{-.4985}L^6\log(2M))\). The complete unary-node loss at the same normalization is \(O(M^{-.4985}L^{11}\log(2M)+L^{12}/D)=o(1)\). These remain uniform for slowly growing D.

## Actual openings

At each use choose one dyadic realization per failed object and read the actual labels of those two accesses. Coincidence gives the forbidden simple cycle. Otherwise the path has two distinct labels, no internal H site, and at least two logical edges. The polynomial bound on all actual prices and the \(M^2\) logical path bound give only \(O(\log(2M))\) possible powers. Fixed-power projection on the h labels therefore costs \(O(Z)\), including paths sharing one endpoint. No application needs a common label before solving its numerical inclusion.

* In disjoint windows the rail turns and the selected open access supports are disjoint.
* In the matched ladders each weave uses only its own two bins and its private off-rail resources, even if its hull contains another hull. For dispersion choose just one failure over the entire range of h-values in that ladder.
* For a complete unary group, the used y-bins belong strictly between the first and last nodes of the group. A later nested group lies inside the last hull and strictly beyond the last x representative, while those y-bins are outside the last hull. Incomparable hulls are disjoint. All exceptional x-spans can therefore be discarded at the stated cost.
* In the final Q-bins each test is wholly supported on its own bin and the private supports of the retained leaf records. Discarding crossing hulls is essential. A selected arm can use one endpoint label already used in a different bin without spoiling interior disjointness.

The various stages use the projection bound separately. They need not give disjoint support across stages or across different dyadic scales.

## Final selection and summation

There are \(O(M/Q+h+1)=O(M/Q)\) final bins. A surviving hull occupies at least D logical edges and therefore at least D lower-price units. The boundary loss and the poor-bin loss are \(o(M/(DL^{12}))\). Hence \(\Omega(M/(QL^{12}))\) productive bins, exceeding Z since \(.002-.0005=.0015>0\). The signed midpoint update still permits an interval of size \(O(Q)\). The relative discard and subdivision counts are \(O((1+(\log L)^3)/L^3)\) and \(O(L^{-15})\), respectively, against the candidate minimum.

The exponent difference is exactly
\[
   998/1000-(1+79/80)(501/1000)=181/80000.
\]
Thus \(r/D^{79/80}\to\infty\) after all polylogarithmic and \(2^{(\log_2 L)^3}\) losses. The original grid absorbs the small toggles, whose cumulative width dominates D. The error divided by \(rD/L^{12}\) is \(O(L^{-2}+L^{12}/r+D^{1/2}L^{12}/r+L^{-12})=o(1)\). In the last term use \(r\ge U/(2DL^{16})\) eventually. The weaker r estimate therefore suffices. The contradiction gives a uniform per-scale bound for all sufficiently large D, so summing \(M/L^2\) over the divergent dyadic tail loses \(o(M)\) with no factor h.

In the application, \(O(Z\log^2(2M))\) flags and \(O(h+1)\) breaks are negligible. Bounded neighborhoods must be counted in the residual bounded-degree graph, as stated. Reinserting exceptional cycle sites restores only the old cycle directions at those sites. I found no further need for fixed h in the fixed-label argument.
