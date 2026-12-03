# Forty vertices are necessary for the local replacement

Consider a finite simple graph H with twenty distinct labeled ports 20 through 39. Every port has internal degree at least two and every auxiliary vertex has degree at least three. Assume H contains no C4. Suppose that for each pair of distinct ports, every simple path of length at most four in H has a length attainable between the corresponding ports in T40. Then H has at least forty vertices. The named graph T40 attains the bound and itself contains no dyadic cycle.

The short path data needed in the proof consist of six possible direct port edges, forming a matching, and ten possible length-two port pairs, forming a perfect matching. Two pairs, (21,22) and (31,32), play a special role. The terminals reachable by a simple path of length exactly three are

| port | other terminals at length three |
| --- | --- |
| 21 | 23, 39 |
| 22 | 20, 25 |
| 31 | 29, 33 |
| 32 | 30, 35 |

There is no length-four path from 21 to 31. The short standalone check `verify_emulator_data.py` verifies these facts from the actual edges of T40, without using the terminal-menu table.

Call an auxiliary vertex *double* if it touches two ports and *bare* if it touches none. No auxiliary can touch more than two, since otherwise three ports are pairwise at length two and the allowed pairs form a matching. No two doubles touch the same pair: that gives a C4. Thus at most eight doubles represent nonspecial pairs.

Suppose a double v touches a special pair p,p'. It needs an auxiliary neighbor w to have degree at least three. This neighbor must be bare. Indeed, if w touches a port z outside the pair, the simple paths p–v–w–z and p'–v–w–z require a common entry in the two length-three rows, whereas their intersection is empty. If z equals one of p,p', the path from the other would have length three between the two members of the special pair, also excluded by the displayed rows. Moreover, a double for (21,22) and one for (31,32) cannot have a common bare neighbor: it would give a simple path 21–double–bare–double–31 of length four. Each special double consequently requires a distinct bare auxiliary.

Let A be the number of auxiliaries, y the number of doubles, h the number of bare auxiliaries, and m the number of direct port edges. We have y≤8+h and m≤6. The port degree sum is

```
2m + 2y + (A−y−h) = 2m+A+y−h ≤ A+20.
```

The same sum is at least forty, so A≥20. At equality all ports have degree two, all six direct edges occur, all eight ordinary pairs are represented, and the number of bare auxiliaries equals the number of special doubles.

For a replacement required to preserve existence of a dyadic in every exterior graph context, the path constraint follows by adding a sufficiently long private ear. Given a forbidden port length l in H, an exterior path of length 2^j−l produces a dyadic. Taking 2^(j−1) larger than the old orders and l excludes any other power as the length of a cycle using that ear. The corresponding cycle using the ear in T40 would have to use the missing internal length l. This reasoning tests arbitrary external contexts; the ear alone has internal degree-two vertices. The lower bound on H itself assumes only the stated short path inclusions and the absence of a C4.

## A genuine cubic context in which the exact new length is missing

For every smaller simple H satisfying the degree conditions, the following context shows that substituting H cannot preserve the length of every dyadic witness, even when the original graph is connected, cubic, and has a maximum cut with dyadic-free crossing subgraph.

If H contains a C4, use P=T40. Otherwise the short-path theorem supplies distinct ports a,b and l in {1,2,3,4} for which H has a simple a–b path of length l and T40 does not. Take P to be T40 plus a private a–b path of length 128−l. Its order is 167−l≤166. Every simple cycle using this ear follows it in full and has total length strictly between 64 and 256. Length 128 would require precisely the missing return length l. Since T40 itself is dyadic-free, P is dyadic-free. Keep its T40 bipartition and alternate along the added path with at most one monochromatic edge. This is an optimum: when a defect is needed, the ear together with a T40 a–b path forms an odd cycle.

Apply the two-copy construction in `UniversalCubicExtension.md` to this P with D=256 and c=40. It gives a global maximum cut with dyadic-free crossing subgraph because D>n+c and P is dyadic-free. The original *physical* graph also omits both C4 and C128, independently of coloring. Neither core has either cycle. No single gadget on 42 vertices has a C128. Its cap is a subgraph of the girth-five cubic base, and any local cycle using both joins must also use uv and an x–y path inside the cap. The cap terminals are nonadjacent after removing their original joining edge, ruling out a local C4. A mixed cycle visits both cores along at least two full long wires, possibly lengthened by excursions, and already exceeds 128.

The original host is 2-vertex-connected and hence bridgeless. Every vertex deletion from T40 leaves it connected, as checked by `verify_emulator_data.py`. An added open ear preserves this property. The cap contains the same spanning T40, so it too is 2-connected. There are at least two wires with distinct endpoints in each copy. Two such wires join the two 2-connected cores into a 2-connected subgraph. Each other wire is an open ear. Attaching a 2-connected cap by two independent edges to distinct sites again preserves 2-connectivity.

Replace only T40 in the first core by H with the same port labels. Each port retains precisely one external incidence. In the ear case, a,b retain their ear edges and the other ports retain their wire edges. The exterior neighbors are distinct and outside H. The modified graph is simple, has minimum degree at least three, and loses 40−|H| vertices. In the first case the modified graph contains its internal C4. In the second, the forbidden H path plus the untouched ear is a simple C128. In each case the indicated exact length is absent everywhere in the original cubic graph. This does not rule out a descent that changes lengths, since gadgets in the original graph already contain other physical dyadic cycles. The assertion of 2-connectivity concerns the original host.
