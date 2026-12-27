# Two shifts exclude saturated length-three chains

This is a finite obstruction for the [route overhead gap](strip_frontier.md). It does not establish that all the required arms have bounded power costs or settle the other possible moduli.

Index a simple bare path by coordinates 0 through n. Choose k positions i, all **nonzero modulo three**, with one power cost \(p_i\le H\) each. Require
\[
                j-i+p_i+p_j\ \text{is not a power}\qquad(i<j).
\]
For example take private power arms to the common apex missing the path except at their individual bases, with the actual pair exclusions. Choose a power \(D>2H\). Then
\[
                  k\le 4(n+2D)/9+4/3.
\]

Indeed write \(P_a,M_a\) for the counts of \(i+p_i,i-p_i\) respectively in residue a modulo three. Within one sign there are no collisions by doubling the larger cost. For each \(s=D,2D\) the plus images and minus images shifted by s are disjoint. An equality would force a positive distance \(s-p_i-p_j\) and a forbidden power. Both sets are in \([0,n+2D]\), hence each residue holds at most \(B=(n+2D)/3+1\) of the combined images. The two shifts have opposite nonzero residues. Testing residue zero and the shifted residue zero gives all four inequalities
\[
              P_0+M_i\le B,\qquad M_0+P_i\le B\qquad(i=1,2).
\]
Every power and every marked position is nonzero modulo three. Exactly one sign is therefore zero at each mark. Thus \(P_0+M_0=k\), and the four inequalities sum to \(3k\le4B\).

In a chain of r three-edge links let the poles have coordinates divisible by three. If each link supplies at least one bounded mark, and all but a matching of links supply both, then \(n=3r\) and \(k\ge2r-\lceil r/2\rceil\). Consequently \(r\le(16D+33)/3\) is a safe bound. Indeed \(3r/2-1/2\le4r/3+8D/9+4/3\). The test needs no stationarity or period assumption. It works in a larger argument only after proving the required compatible marks and a uniform H. In particular two-edge links do not fit the residue hypothesis.

This argument was developed jointly with the adversarial review of the untagged case. It is a written counting lemma, not an exclusion at a finite minimum.
