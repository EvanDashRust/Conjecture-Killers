# A short-power count without a complete crossing component

30 December 2026 UTC. This gives a local threshold for the [signed half-density test](station_reflections.md#1-many-signed-residues) on a prescribed crossing. It allows incomplete attachments and arbitrary odd period in its small-price alternative. It uses both signed coordinates, including a count near the two ends.

## 1. A counting lemma

Let \(p\ge2\) be an integer, and let T be a subset of the internal positions \(1,\ldots,p-1\) of a p-edge path. At position i in T take one off-path arm of power price \(c_i\), meeting the path only at its start. Suppose the arms are mutually disjoint except at their ends, and joining all ends to a common apex, meaning identifying them if necessary, preserves simplicity and excludes dyadic cycles. The following calculation also works just assuming
\[
                  c_i+c_j+|j-i|\ \text{is never a power}
                    \qquad (i,j\in T,\ i\ne j).
\]
In particular do not use both arms of an unresolved conflicting pair.

In \(\mathbb Z/(2p)\) put \(S=\{c_i+i,c_i-i:i\in T\}\). Write \(n=|T|\). Let A be any integer with \(1\le A\le p/2\) and \(\max c_i\le A\). Then
\[
                   |S|\ \ge\ n+
           |\{i\in T:A/2\le i\le p-A/2\}|
                      \ \ge\ 2n-2\lfloor(A-1)/2\rfloor .         \tag{1}
\]

Indeed within either sign the images are different as integers. An equality at different positions would close to twice the larger power. They remain different modulo \(2p\) by their range. At two positions in the middle interval, even the opposite signs do not collide. That would require
\[
                     i+j\equiv c_j-c_i\bmod 2p
\]
while \(A\le i+j\le2p-A\) and \(|c_j-c_i|<A\). This also handles two signs at the same middle position.

For \(i<A/2\) keep the image \(c_i-i\) if \(c_i\le A/2\), and \(c_i+i\) otherwise. None collides with the opposite sign of a middle position j. In the first case \(i+j>A/2\) but \(c_i-c_j<A/2\), and in the second \(c_j-c_i<A/2\) as well. An equality after wrap is impossible since \(i+j<p\) while the negative differences reduce to values above p. The two kinds of retained images are separated by \(A/2\), and each kind has no ties by single-sign injectivity. Together they lie strictly in \((-A/2,3A/2)\).

For the other end reflect the positions by \(i\mapsto p-i\), exchanging the signs and translating their images by p modulo \(2p\). This gives the same count and disjointness against the middle. The two end intervals are disjoint modulo \(2p\) as \(2A\le p\). Thus at least one image is counted at each end position in addition to both images at every middle position. This proves (1).

## 2. Consequence at the sparse labels

Take the [station projection setting](station_projection.md#1-statement) and actual disjoint records with a prescribed crossing of length p and arms as in §1 to real H labels, available jointly as specified there, with \(p+c_i\le F\). Enforce (1)'s pair exclusion on each record separately, for example by one successful fold retaining just the indicated material. No full internal degrees are needed in this local test. On either side of the crossing the proper route to the arm and the arm itself are available at the actual label. These give exactly the two signed prices above, because \(p+(p-i)+c_i\equiv c_i-i\bmod 2p\).

Hence the records having a choice of T and A as in §1 with
\[
                      2n-2\lfloor(A-1)/2\rfloor\ge p
\]
cost \(O(m/F)\), by the half-density theorem at modulus \(2p\), using just this crossing. More generally its smaller thresholds apply directly to (1). One sufficient condition is \(n\ge\lceil3p/4\rceil\) with all prices at most \(p/2\), regardless of the odd part.

Here is a version without the \(p/2\) price cap. Put \(r=2^{\nu_2(p)}\) and assume
\[
                 \operatorname{ord}_{p/r}(2)\le(\log_2 B)^{.1}
\]
with period one for the trivial modulus. In particular every fixed p meets this condition eventually. If any \(c_i\ge r\), the two opposite signs sum to the power \(2c_i\), divisible by \(2r\). It gives the [compatible short station test](station_price_gcd.md#1-statement) on that record. If \(r=1\), this handles even one assigned position. Otherwise all remaining \(c_i\le r/2\), so the bound just proved applies at \(A=r/2\). Consequently, up to \(O(m/F)\) records in this range with even p, every such selection of T must satisfy
\[
                  2|T|-2\left\lfloor\frac{r-2}{4}\right\rfloor<p .
                                                                    \tag{2}
\]
For example every fixed \(p\ge3\) is excluded when all but at most one of the internal positions have such short power arms. For \(p\ge8\) two omitted positions still suffice, since \(2(p-3)-(p/2-2)\ge p\) for \(p\ge8\), and the corner count is no larger than \(p/2-2\).

The comparison uses the two terminal approaches from different records in the rail argument. It does not require an actual terminal pair of distinct arms in one record having the same label. An inactive position on a long branch cannot be charged merely by an abstract power choice that intersects another chosen arm before its real endpoint. The bound does not cover large arbitrary prices through the short-station hypothesis.

The [finite controls](check_mixed_station_sweeps.py) and [receipt](check_mixed_station_sweeps.txt) verify the placement inequality on all qualifying subsets with powers up to each admissible A for p through eleven. They also check the [mixed station sweeps](mixed_station_sweeps.md) separately.
