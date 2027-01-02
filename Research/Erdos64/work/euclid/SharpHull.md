# A sharp low-hull threshold and its equality geometry

2 January 2027 UTC. The one-excursion argument in [Vivian 950](https://github.com/EvanDashRust/Conjecture-Killers/blob/c14cf5ef0bcd943751ece9aa009ff6938730ecf7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-950.md) independently removes the quadratic threshold of V948. Here the closure constant of V915 improves from \(3a+2\) to **\(3a-4\)**, with forced contacts at equality. An actual positive-surplus exterior shows sharpness in the graph-only setting.

## 1. Exact theorem

Take two nonempty disjoint sets A,B of actual labels and ordinary vertices U. A crossing means a simple path between A and B, having nonempty open part entirely in U. Use no label-label edges. Prices count edges. Let \(F_a\) be the old labels and every ordinary vertex on some crossing of price at most a, with all edges of the test induced there. For \(a\ge3\), if there is any crossing of price greater than a in \(F_a\), its least such price satisfies
\[
                                 p\le3a-4.                     \tag{1}
\]
At \(a=2\) use \(p\le3\), with equality possible using different labels at the two positions of an ordinary edge.

If \(a\ge4\) and equality holds in (1), take any such p-path P, oriented from A. There must be an actual edge from some A label to position \(2a-3\) of P, and an actual edge from position \(a-1\) to some B label. In fact **every** low crossing through the left middle site starts and finishes with such edges, and between them runs from the later P coordinate toward the earlier one without losing any price against its coordinate change. It need not use the identical physical edges of P. The two new labels need not agree with the old ends.

## 2. The two jumps

Work inside the hull. Take P as above and any low witness Q through \(i=\lfloor p/2\rfloor\) on P. Write \(q\le a\) for the price of Q from A to B. Record the P coordinates of all the ordinary hits in Q order. Put coordinate zero at Q's A label and p at its B label even if these labels differ from P's own.

For consecutive records of absolute difference d and intervening Q cost l there are two possibilities:
\[
                   d\le l\qquad\text{or}\qquad d\ge p-a+l .   \tag{2}
\]
Indeed substitution between the P hits gives a simple crossing of price \(p-d+l\). The open segment misses all P sites. At the first or last segment it simply changes a label, still of the required color. The new crossing lies inside the hull. A strictly shorter one has price at most a. This is also why a reversed record step is tested with its absolute difference.

Call the second type a jump. Put \(u=\lfloor p/2\rfloor\). If \(u<a\), then \(p\le2a-1\), enough at \(a\ge3\); this also gives the small exception at a two. Otherwise both approaches on Q to the middle hit, from its two ends, need a jump, since each costs at most \(a-1\). For each take its **last** jump toward the middle hit. If it costs l and the prefix before it costs h, its landing is within \(a-l\) of one P end by (2). The remaining records on the approach pay every coordinate displacement. Thus the charge of this approach is at least
\[
             h+2l-a+\text{distance along P from that end to i}.
\]
If both land near the same end, the two landing positions are different (they are before the middle hit since \(u\ge a\)). If their two l values are both one, at least one landing is within \(a-2\) of that end. Also at least one of the two prefixes h is positive: a first jump from a P end must land near the opposite end. Thus
\[
                              q\ge 2u-2a+6 .
\]
When one l exceeds one, the two extra units are supplied even by \(2l\) alone. This gives \(p\le3a-5\).

If they land at different ends, the two endpoint distances sum to p. Hence \(a\ge q\ge p-2a+4\), proving (1). Equality requires \(q=a\), both prefixes empty, both jumps of length one, each landing at distance \(a-1\) from its opposite end, and all intervening displacements exact without reversal of direction between the two landings. These are precisely the edges and orientation in §1. For \(a=2,\ u\ge2\) either jump would already require more than a one-edge approach to the middle, impossible.

## 3. One high transfer with all ordinary incidences

Now suppose there are low crossings, and b is the least actual crossing price above a. If \(b>\max(2a,3a-4)\), the induced hull contains no high crossing. In this statement it suffices to take \(a\ge2\). The following consequences use the disjoint opposite-color approaches of [Vivian 915 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b85c89beca724b959cfb1fbdb4caa4ca0dfaf370/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-915.md), with only cross-pair banks as in V950.

Any excursion of a true crossing outside the hull has two different hull ends. If they are both old labels they are opposite colors. Against one old label take the trivial route and the other start's opposite tail. For two ordinary sites, use the outer tails if one low witness contains both, otherwise send half a unit down each witness in each direction. Every vertex has capacity one, and each of the two color sinks receives one. Integral minimum-cost flow after splitting vertices gives disjoint tails to opposite colors of summed price at most a. Old labels can be entered only at the last step of each approach. Therefore the excursion costs at least \(b-a\), since its lift uses a site outside the hull. At price b exactly one excursion occurs, with all other portions totaling at most a.

Retain the component of that excursion with **all** its contacts in the old hull. Keep old colors on old labels and color the remaining contacts so the indicated two ends are opposite. Every new crossing has minimum at least \(b-a\), the new minimum is at most b, and each new pair can use its chosen old cross bank translated by the true combined approach cost through a. No additional degree damage occurs. The number of ordinary sites decreases when U is connected, since at least one low path had nonempty open part. No two approaches for different tests are required on the same path.

For the translated bank \([l+e_{xy},u+e_{xy}]\), with reference shift zero at the shortest price t, \(|e_{xy}|\le\sigma\), \(W=u-l\), \(T\) the first dyadic at or above \(t+l\), \(g=T-t-u\), use
\[
                        a=t+g+\sigma-1,\qquad
                        b_0=t+g+W-\sigma+1 .
\]
Assume the original physical disjointness and exclusion of all these cycle powers. For integer shifts all crossing prices strictly between a and \(b_0\) are excluded. It suffices that \(b_0>\max(2a,3a-4)\). In particular the large-a condition at \(a\ge4\) is
\[
                           W>2t+2g+4\sigma-8 .
\]
When there is a high path the actual child minimum is at least \(W+2-2\sigma\), with shifts in \([-\sigma,a+\sigma]\). When all prices are low the maximum is at most a. This does not permit arbitrary changes of colors at two old same-color labels.

## 4. Attainment with a real wide bank

Choose \(T=2^{4j+1}\) for \(j\ge2\), \(a=(T+13)/5\). Use a path from x to y made of successive pieces of lengths \(a-1,a-2,a-1\). Call the two intervening joins c,d in that order. Add unit edges \(x d,c y\). The simple x,y prices are \(a,3a-4\). The path using both shortcuts reverses the middle piece. Every site is on a price-a route. The internal cycle prices are \(2a-2,2a\), neither dyadic, since \(T/4<2a-2<2a<T/2\).

Off this graph join x to y by a separate series of \(l=2a-8\) blocks, one pentagon and \(l-1\) triangles, with the two specified contacts adjacent on each. This gives the entire interval \([l,2l+2]\), since the triangle slack absorbs the three-step gap in the pentagon. Its surplus is two. Internal cycles here are odd. The two crossing intervals are contained respectively in \((T/2,T)\) and \((T,2T)\), with the low one ending at \(T-1\) and the high one starting at \(T+1\). Thus one simple dyadic-free graph with a genuine positive-surplus exterior attains the equality obstruction. Its many internal bivalents prevent any promotion to a true minimum.
