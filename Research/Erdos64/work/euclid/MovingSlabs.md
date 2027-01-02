# A local obstruction in the low hull without any bound on its maximum

2 January 2027 UTC. This addresses the large low carrier of [Vivian 959](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a0b6845e9a1ccb61596906281cfb432df7d8d98/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-959.md) when the first low cluster has small slack. Use a moving pair of distance balls at the original poles. The proof needs neither a bound on the largest path inside the hull nor a size cutoff for it in terms of its radius.

## 1. Theorem

Let G be a finite connected simple dyadic-free graph of order at most the numerical one-defect cutoff N. Let z count **all its sites of degree below three**. Fix different terminals s,t and let d be their distance in G. Take integers \(k\ge0,\ W\ge1\). Suppose

* every site is on some simple s,t path of length at most \(d+k\),
* there is no simple s,t path of length in \([d+k+1,d+k+W]\).

Then
\[
                 \boxed{\ \min(d,W)<10^{14}\big((k+1)^2+z\big).\ }       \tag{1}
\]
The coefficient is loose. This version is finite, using [SpreadCount](SpreadCount.md) and elementary geometry. With the separately stated ordinary linear count of §7 it becomes \(\min(d,W)\ll1+k+z\).

These are hypotheses on one physical graph. In particular take G to be the whole induced low hull in the original two-pole receiver, at \(a=T-u-1\) of V959. Then \(k=a-d\) and the number of excluded prices is at least the exterior width plus one. The old ordinary sites now bivalent in this hull count toward z. No assumption \(P_F\le Rd\) is needed. Even in a superpolynomial low carrier, small initial slack forces actual degree losses at the hull.

## 2. Every short band has a transverse price cap

Fix a shortest route \(P_0,\ldots,P_d\), and write
\[
       h(v)=d_G(s,v),\qquad f(v)=d-d_G(v,t).
\]
Both functions change by at most one per edge, equal the index on P and satisfy \(f\le h\le f+k\) everywhere. For integers \(0\le i<j\le d\), use the two disjoint closed sides
\[
                    A_i=\{h\le i\},\qquad B_j=\{f\ge j\}.
\]
Their complement is the open band. A proper crossing joins them with nonempty interior in this band. It has a true exterior extension to s,t of total added length \(i+d-j\): both endpoints are on their side boundaries and the two shortest tails stay in those disjoint sides. Thus, with \(l=j-i\), every crossing has length at most \(l+k\) or at least \(l+k+W+1\).

Put \(L=\lfloor\min(d,W)/16\rfloor\). In the proof by contradiction suppose
\[
                         L\ge 10^{12}((k+1)^2+z).               \tag{2}
\]
Whenever \(2\le l\le L+2\), **all** proper crossings cost at most \(l+k\). To see this set \(a=l+k\). Each open site can reach the union of the two sides at cost at most \(\lfloor a/2\rfloor\): use the smaller of the distances \(h-i,j-f\) and stop at the first side. A least high crossing would have length \(p\ge a+W+1>3a+2\). Take its middle site and such a short approach, orienting the crossing so the approach goes toward the second color. Until the first approach segment between consecutive crossing hits that strictly shortens its span, all hit coordinates stay within \(\lfloor a/2\rfloor\) of the middle. That first shortening could therefore skip at most \(\lceil p/2\rceil+\lfloor a/2\rfloor<p-a\) edges. It would give a smaller high crossing, impossible. If no shortening occurs the endpoint label is new to the crossing, since both old ends are too far in coordinates. Use the crossing prefix to the last hit and the remaining approach. Its price is strictly between a and p, again impossible. The proof needs no through-site coverage assumption **inside** the band.

## 3. Many disjoint exits in every long enough band

For \(L/100\le l=j-i\le L\), there are at least \(l/10\) pairwise vertex-disjoint paths from different \(P_x,\ i<x<j\), to the two sides together, otherwise in the open band and avoiding P internally. Ends on the sides are included in disjointness. Call paths to \(A_i\) left exits and paths to \(B_j\) right exits.

Otherwise Menger gives a set S of fewer than \(l/10\) sites meeting all paths from the indicated P sites to \(A_i\cup B_j\). Indeed one may trim any such disjoint paths at the first side and then at the last P hit before that exit. Allow cuts also at starts or final sites. In \(G-S\) keep every component containing any remaining indicated P site. These components lie in the open band. Restore their actual incident edges to S and the entire \(P[i,j]\). Use the connected component containing that segment, say U. Every retained site except possibly S and the two segment ends keeps its full G star. Thus at most \(z+|S|+2\) sites have degree below three in U.

All U sites satisfy \(h\ge i,\ f\le j\). This uses the unit change bound for the restored cut sites and holds also for the segment ends. Every simple \(P_i,P_j\) path in U extends by the original P steps to a proper crossing of the band with boundaries \(\max(0,i-1)\) and \(\min(d,j+1)\). When a boundary stays at 0 or d its only site is the corresponding pole, a true path endpoint. Thus all p,q prices in U, for \(p=P_i,q=P_j\), are between l and \(l+k\) by §2 and geodesicity. The connected test is a genuine subgraph of G. SpreadCount gives
\[
                         l\le128(k+1)^2+5(z+|S|+2),
\]
contradicting (2). This proves the exit count. In particular the estimate counts no lost incidences separately at a high-degree member of S.

## 4. One right exit blocks almost every later left exit

Take an actual right exit R at \(P_x\) in band \((i,j)\). Its length is at most \(j-x+k\) by prefixing \(P[i,x]\). For any earlier and later sites u,v of R, in its direction from P, the intervening length n satisfies
\[
                               n\le f(v)-f(u)+k .              \tag{3}
\]
This follows since the total length in excess of f displacement is at most k, with all individual edge excesses nonnegative. In particular the whole exit has \(h\ge f\ge x-k\). A left exit starting at \(P_y\) in a band \((i,J)\), \(J\ge j,\ J-i\le L\), similarly has length at most \(y-i+k\) and lies in \(h\le y+k\), using the other P flank and the h displacement.

In any vertex-disjoint family of those left exits in the larger band, at most **k** can start in
\[
                           x+k+1\ \le y\le\ j-k-1 .            \tag{4}
\]
Indeed each such exit misses \(B_j\), by its h bound. If disjoint from R, concatenate from the left side up to \(P_y\), back along P to \(P_x\), then out on R. Its length is at least \(j-i+2(y-x)>j-i+k\), contradicting §2 in the smaller band. Thus each such left exit must meet R. It cannot meet either end.

Take its **first hit u in the order from \(P_x\) on R**. Use the left exit from its low side just up to u, then follow R backwards to \(P_x\), then go forward along P to \(P_j\). This is a simple crossing of the smaller band. The reversed portion misses the left path except at u by the first-hit choice, and the left path has not yet visited \(P_y\). Its total excess over f displacement is at most k since its initial value is at most i and its last value is j. With n the reversed length, that portion alone contributes \(n+f(u)-x\ge2n-k\) by (3). Hence \(n\le k\).

Thus the first k sites of R after \(P_x\) form a transversal for **all** these exits, which bounds the disjoint list. This uses even a repeated intersection correctly. In §5 we allow the looser cost \(k+1\).

## 5. Propagation with a fixed left boundary

Set \(b=\lfloor L/10^5\rfloor\). Keep a band \((i,j)\) of length in \([L/100,L]\), together with right exits for bands with this same i and upper ends through j. Require that the intervals (4) for those exits cover all integer positions in
\[
                                  [i+2b,j-k-1] .               \tag{5}
\]
Keep at most \(2\cdot10^5\) such exits. They need not be disjoint. They will be tested individually against **one** proposed disjoint family at a time.

As long as \(j<i+L\) and \(j<d\), put \(J=\min(j+b,i+L,d)\). By §§3–4 a disjoint exit list in \((i,J)\) of at least \((J-i)/10\) members contains at most
\[
                         3b+k+2+2\cdot10^5(k+1)
\]
left exits. Indeed at most \(2b\) positions precede (5) and at most \(b+k+2\) follow it, and every one of the previously retained right exits pays at most \(k+1\) disjoint left exits in its interval. By (2) this charge is below \((J-i)/20\), since \(J-i\ge L/100\). Thus there are at least \((J-i)/20\) disjoint right exits.

If \(J=d\) this is impossible: \(B_d=\{t\}\). Otherwise one can choose such an exit with \(x\le j-2b\): at most \(3b+1\) starts are farther right. Its interval begins at \(x+k+1\le j-k\) and continues to \(J-k-1\), so (5) holds at J. There are at most \(\lceil L/b\rceil\) extensions before the full length L, within the list bound even counting the initial right exit. This proves propagation while i stays fixed.

## 6. Starting and moving the left boundary

Begin at \((0,L)\). At most one exit in a disjoint list goes left since \(A_0=\{s\}\), so at least \(L/20\) go right. The same lower bound holds whenever §5 reaches a full-length band, in its final list from §3. In any such band one of these right exits starts at
\[
                               i+L/100\le x\le j-L/100 .
\]
Take it alone and set \(i'=x-k-1\). By (3) this exit misses \(A_{i'}\), so it is still a right exit for \((i',j)\). The retained length is at least \(L/100\), the new left endpoint is strictly higher than i, and (5) holds with this one exit since \(2k+2\le2b\).

Repeat §5 from this new band. The right end increases at every extension; the change of left end upon reaching full length leaves room for another extension. Thus some step must end at d, already proved impossible. This disproves (2), giving (1).

## 7. Stronger input and remaining regime

With [Astra's ordinary linear count](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_terminal_unbounded.md) in place of SpreadCount, §3 gives \(l\le C_*(k+z+|S|+3)\). Choose the exit fraction smaller than \(1/(2C_*)\), the full-band interior margins a small fixed fraction of that, and the extension size a sufficiently small fixed fraction of their product. The number of extensions per fixed left end is bounded in those constants. Taking L sufficiently large compared with \(1+k+z\) absorbs all the \(k+1\) losses in §4. This proves the stated linear version. The guarded connected signed test also suffices here since the maximum in U is at most \(l+k\). Neither additional input is used for (1).

The argument does not bound d by a constant when k or z are large. In particular a giant low carrier can pay by having substantial actual spread in its initial price cluster, or by many sites losing degree on restriction. The method does not assert that the original true minimum has small diameter after deleting an arbitrary hub.
