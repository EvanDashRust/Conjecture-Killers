# A return must shadow almost all of the geodesic

Use the class, notation and inputs of [the polynomial interval theorem](polynomial_interval.md). Let
\[
  e=\min(10^{-8},\delta/100),\qquad 0<\eta\le e/10,\qquad \gamma=e/4.
\]
Suppose \(d\to\infty,\ b\le d^{1+\eta}\). Allow a dyadic-free intermediate graph \(G\subseteq X\subseteq H\). Take any s,t geodesic P of G and any internally disjoint simple s,t path Z in X with \(|E(Z)|=O(d)\).

**Claim.** In the physical graph X,
\[
              |\{x\in P:\operatorname{dist}_X(x,Z)> d^{1-\gamma}\}|=o(d).
\]
The argument applies to a genuine isometric cycle by taking its two halves. It uses the order and damage conditions, but no upper degree bound. When P stays geodesic in X, the next argument [removes the terminal maximum hypothesis in favor of a circumference bound](metric_circumference.md).

## Every selected interval is short

Use the actual root selection in [one interval per hub](polynomial_interval.md#A-single-interval-per-off-spine-label). Write \(H_0=d^{1-e/2}\). In every selected ear, whether with one arm or two, the total price using the shortest inner routes is \(O(H_0)\). To prove this, the lead costs are uniformly \(o(H_0)\), since
\[
               D^{1.005}=O_k(b^{1.005/1.02})
\]
by the lower bound for the arm maximum at scale D. In the ear take the inner W pair with larger minimum p. If \(p\ge H_0\), its maximum q satisfies
\[
                    q\le b\le d^{1+\eta}\le p^{1+e}
\]
for large d. It has at most three losses. A physical return for this pair consists of the leads, the interval of P between the ear ends and, if needed, the other arm at its minimum. The span is at most the sum of the shortest arm prices by isometry. The return is simple, internally outside this W and of length \(O(p)\). A zero entry lead means an endpoint itself is on P. The other arm's interior is private. This contradicts the return conclusion of the polynomial interval theorem applied to W, since the augmentation is a subgraph of G. In particular the estimates use the minimum of the other route, never an assumed comparison of two maxima. This proves the asserted uniform bound by subselection. It bounds every selected span as well.

## Restrict the root of the construction

Suppose the indicated distant sites occupy at least \(\alpha d\) positions, for fixed \(\alpha>0\). Partition P into successive blocks of length \(\lfloor d^{1-\gamma}/10\rfloor\), with a possible last remainder. Select whole blocks meeting distant sites. If necessary use disjoint vertex intervals rather than common endpoints, at one edge loss per boundary. Denote their total length by D'. Thus \(D'\ge\alpha d-o(d)\), and every selected position has distance at least \(0.8d^{1-\gamma}\) from Z. Only operate inside these blocks. At the root take just selected subcover intervals wholly inside them, leaving all other positions of P fixed. Also use the surviving gap sections wholly inside these blocks. Lost coverage at boundaries is
\[
              O_k\big((1+d^\gamma)(H_0+M^3)\big)=o(d),
              \qquad M=d^{.05}.
\]
Indeed only a bounded number of intervals straddle any one boundary. Reserve \(M^3\) at each block end for the second assembly's extensions. These costs can be included in (3) of that proof. The retained subchains use reversed P on overlaps as before. Coverage at the root is measured for D', with the rest fixed, so (4) of that proof gives \(Q\ge D'+\sum O-o(d)=\Omega(d)\) and the total cost at minima is at most \(d-D'+2Q+o(d)=O(Q)\). All the polynomial losses remain \(o(Q)\) with this normalization. The descendants are not restricted further. Thus the rest of that proof, including the backup assembly, produces an interval \([a,c]\) with \(d+a=o(c)\) using only these root changes.

## Why all the choices avoid Z

Each root ear's shortest traversal is disjoint from Z since its price is \(O(H_0)=o(d^{1-\gamma})\). In particular the entry x and used label of every W in that traversal miss Z. Consider the corresponding hanging body U. Its sites retain all host incidences in the root graph. In X too it has no outside neighbors except x and the two labels, with just one edge to the unused label. Neither endpoint of Z is inside U because it misses P. If Z visits U, it has to enter and leave, but can only use the edge to the unused label. This contradicts simplicity. Thus **the entire W** misses Z, including all its descendant choices. The fixed leads and the shared hub, if used, were on the shortest traversal. At the root the other operations, including the parity change and the secondary pool, stay inside or use extensions from the selected spine blocks at distance \(O_k(M^{2.04})\) from them. Their actual paths are this short locally, so all also miss Z. No assumption is made about the diameter of W outside the chosen shortest traversal.

Adding Z to any constructed path gives a simple cycle since the unmodified portion of P also avoids Z internally. The prices \([a+|E(Z)|,c+|E(Z)|]\) include a dyadic, proving the claim.
