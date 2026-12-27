# A hexagon factor with arbitrary parallel connections

**Finite theorem, written proof with a local certificate.** Let a nonempty finite graph be partitioned into six-cycles. Add a matching using every vertex exactly once, with each matching edge running **between different six-cycles**. Then the resulting graph has a simple cycle of power-of-two length. There is no restriction on how many matching edges join the same two six-cycles. Neither bipartiteness nor minimality is required. Additional edges in an ambient graph may be ignored.

In particular the statement applies to every triangle-free cubic graph with a spanning factor of hexagons. A matching edge inside a hexagon would either be a duplicate, give a triangle, or give a square. For an arbitrary cubic graph the within-hexagon triangle is still an exception to this reduction.

We use [the two-return method](hexagon_fan.md), now allowing each consecutive **pair** of turns to be in either order. The new work is a finite classification at the end of a longest path, a restriction preserving long path lengths in this classification, and the reroutings that exclude all remaining rows. The earlier simple-quotient proof by itself cannot use this extra freedom.

## Terms and price calculation

Contract the hexagons just to index them. Denote the loopless multigraph by Q and the original matching edges by seams. At each site number its sockets \(0,\ldots,5\) around its hexagon. A turn uses two different seams. Its distance is the shorter cyclic distance between their sockets.

A simple circuit in Q, allowing a two-edge circuit on two sites, uses distinct hexagons. With h sites, a turns of distance two and b of distance three it realizes all lengths
\[
               2h+a+2b+2i+4j,\qquad
                   0\le i\le a,\quad 0\le j\le h-a-b.         \tag{1}
\]
Indeed each turn costs its internal arc and one seam, giving \(2,6\) or \(3,5\) or 4. A repeated edge cannot be used. In particular parallel seams cannot have the same turn distance at both ends, as those cases give four or eight.

Call a circuit odd when a is odd, and even otherwise. This parity is additive in symmetric differences of edge sets of circuits. Color each socket by its parity in its own hexagon, independently at each site. Put the bit one plus the sum of its two socket colors on a seam. The parity in (1) is the sum of these bits. Thus if the symmetric difference of two odd circuits gives one circuit, that circuit is even.

When a is positive even, (1) supplies the entire even interval
\[
                        [2h+a+2b,6h-a-2b].
\]
This interval contains a power as soon as its upper end is twice its lower end or more. Assume henceforth there is no physical dyadic cycle.

## The path rule

Use simple paths of sites with an odd number m of seams. Starting after the first seam, each successive pair of internal turns must be \(1,2\) or \(2,1\), independently. Take a longest such path. Whenever a last pair is present prefer \(2,1\) at that pair among longest paths. A path of one edge is allowed. The arguments before the tie-break work for **all** longest paths.

Number sites backwards as \(x_m,\ldots,x_1,x_0=v\). At v number the incoming socket zero. At \(x_i\) for \(1\le i<m\) number the socket toward \(x_{i-1}\) zero and orient so that the socket toward \(x_{i+1}\) is \(t_i\in\{1,2\}\). Thus \(t_{2r-1}+t_{2r}=3\). At \(x_m\) the value \(t_m\) may be arbitrary in that set, since its older seam is absent. The index i is the age of the site.

Call sockets \(1,2,4,5\) at v ordinary. An ordinary seam lands directly on some \(x_i\), or goes to a fresh site w outside the path. On arriving at w with turn d just made at v, both exits at distance \(3-d\) from this arrival at w lead back to the old path, including possibly v itself. Otherwise two seams would extend the path by a whole pair of turns. Several ordinary seams can reach the same w. Every required exit going back to v must use one of those ordinary seams there. Socket 3 at v is at distance \(3-d\) from the used ordinary socket, so a return through it would give a forbidden parallel pair of equal distances. Socket zero is already used toward \(x_1\).

The first test keeps precisely the four ordinary seams and these additional w exits. Each edge from v or w into the positive-age path is a landing, recorded at age i with socket f at that site. It cannot use the already occupied socket zero. If \(f=t_i\), the landing must be at the oldest site \(x_m\), of odd index. The second test, used only when all four ordinary sockets land directly, checks if the remaining socket 3 at v can also land directly.

## Why ages through 57 suffice

The following checks concern the two tests above. They include any seam into a given fresh site when making a circuit using one of its landings. There is no phase condition on a circuit chosen to obtain a contradiction.

1. A single landing at age \(i\ge12\), closed via v and the old path to \(x_i\), must have odd sign. It uses \(k=i-1\) old turns consisting of complete pairs and at most one extra turn, and two or three arbitrary turns.
2. For two different ages with gap \(g>21\), use the old path **between** their sites and the connection through v or a shared w. When a w is shared, use just that w between the two sites. Otherwise use v and the one or two fresh sites, if present. The resulting circuit must be odd. It has \(k=g-1\) intervening old turns and three, four or five arbitrary turns.

For either assertion, among k successive old turns the number of twos is in \([\lfloor(k-1)/2\rfloor,\lfloor(k+2)/2\rfloor]\) since at most two end turns are unpaired. With l additional turns and \(k\ge46,\ l\le5\), one has
\[
        2(a+2b)\le k+2+4l,\qquad
        2(k+l)-3(a+2b)\ge k/2-3-4l\ge0 .
\]
Thus every even possibility hits by (1). The remaining integer ranges \(21\le k<46,\ 2\le l\le5\), and \(11\le k<21,\ 2\le l\le3\) with just one incomplete pair, are checked directly in the function ranges. The same test is used later on the circuit bypassing a short section at the end.

In particular **all landings at ages at least 12 are within 21 of each other**. For two farther apart, take their two odd single-landing circuits. Use the same v,w edge if both reach the same w. Their symmetric difference is the joint circuit in item 2 and is even, impossible. This is a statement about Q seams. It does not require lifting both single-landing circuits at once.

If the least such late age is at least 37, reduce all late ages by a common multiple of four, putting that least age in \([33,36]\). Keep all the earlier sites of ages at most 11. This can be viewed as shortening the unmarked interval between the two groups for the **record only**. The pair rule is unchanged, the oldest-site test is unchanged, and all compressed ages are at most 57. For each affected circuit in the two tests, the number of twos on the shortened portion changes by an even number. Single returns meeting this change and joint returns spanning the change still have odd sign, and therefore cannot be rejected by (1). The intervening gap is still at least 22. If the least late age is already below 37 the bound 57 holds directly. When recording a single test, only its own landing set is needed.

In particular a shortened path is never substituted into the physical graph. The last search **omits all gaps greater than 21** between successive recorded ages including age zero. Every surviving edge or interval used by that search has its actual original length. Later reroutings are lifted using only local offsets, consecutive ages and parity, all unchanged. If a row describes a run of four consecutive late ages, its initial age can increase by a multiple of four on lifting.

## The finite test

[check_hexagon_parallel.py](check_hexagon_parallel.py) performs the following enumeration. The [receipt](check_hexagon_parallel.txt) uses Python with assertions on.

* Partition the four ordinary sockets into singleton direct landings and groups leading to distinct fresh sites. For each fresh group enumerate injections into six sockets at its new site, fixing the first to zero and the second, if present, to 1, 2 or 3 by reflection. Exclude parallel pairs with equal turn distances. The union of the required exits there, excluding the arrival sockets of that group, gives its distinct landing edges. There are 111 shapes, including all-direct. In the separate five-direct test there is no fresh site.
* For each landing try every compatible triple \((i,f,t_i)\) through age 57. The number \(z_i\) of twos strictly after \(x_i\), excluding v, is
\[
         z_i=\lfloor(i-1)/2\rfloor+[i\text{ even and }t_i=1].
\]
  Apply (1) to each single-landing circuit. Compute pairwise compatibilities, enforcing consistent old turns, distinct landing sockets, and absence of conflicts with the older path edges. For ages \(0<i<j\) the intervening twos number \(z_j-z_i-[t_i=2]\). Use the turn between f and \(t_i\) at i, and the distance to zero at j. At a common site use the distance between the landing sockets. Apply (1) to every simple joint circuit through the shared w, or through v with each possible incident choice in the different groups. Recursively assign all landings using these lists. No requirement that recorded landings hit different old sites is imposed.
* In the last search retain all six real vertices in each marked hexagon and every indicated seam. The marks are v, the fresh sites, and the positive-age landing sites. Between successive marked old sites at gap \(g\le21\), use one link, with \(k=g-1\) unmarked interior hexagons and a twos among their through turns. It costs
\[
              g+k+a+2i+4j,\qquad 0\le i\le a,\quad 0\le j\le k-a .
\]
  This includes the g seam edges. The starting socket on the younger site is its older socket, zero at v. The final socket at the older site is zero. Interior hexagons are private. This also explains why knowing just the intervening count suffices, without enumerating their order. Search simple circuits on the retained physical vertices by depth first search, starting on each indicated seam or link. On a fixed simple path a bit set of lengths takes all the attainable additions. Every link used on a successful circuit can be realized at its chosen cost. The search permits repeated **quotient** sites using disjoint physical vertices.

The two tests give the following counts after the single and joint tests.

| Landings | Configurations | No physical witness yet |
|---|---:|---:|
| At least one fresh site | 6424 | 0 |
| Four direct ordinary landings | 22086 | 888 |
| Five direct landings | 16446 | 0 |

Consequently every longest complete path has four ordinary direct landings and its opposite socket 3 leads outside the path. Also each surviving four-direct row has at least one odd single return with landing age at least two, checked on the 888 rows before any tie-break. This last test uses \(z_i\), the root turn and the turn to socket zero at i. Its parity is invariant under the age shift.

## End changes on the original path

Now apply the last-pair tie-break. A landing at socket u of v has row \((i,f,t_i)\).

* If \(i=2,\ t_2=1,\ f=3\) and u has distance two from zero, change the final route from \(x_2,x_1,v\) to \(x_2,v,y\), using the new site y at socket 3 of v. The new pair of turns is \(2,1\), replacing \(1,2\). This is impossible by the tie-break.
* At even i, if the distance from f to \(t_i\) plus the distance from u to zero equals three, we may reverse the suffix to obtain
\[
                  \ldots,x_i,v,x_1,\ldots,x_{i-1}.
\]
  The turns at \(x_i,v\) make one pair, and all intervening old pairs are reversed intact. If a landing at age \(i-1\) uses socket 3 there, the new endpoint's opposite seam leads to the already used v. The new path still has maximum length, so this is impossible by the five-direct test. At \(i=2\) the new endpoint is \(x_1\) and its incoming seam is the old seam from v.
* Suppose \(i=2,\ t_2=2\) and f is consecutive to \(t_2\). If a seam from a socket two away from u at v reaches \(x_1\) at its socket 4, use \(x_2,v,x_1\) via those two seams. The pair is \(1,2\). Opposite socket 4 at the new endpoint lies socket 1, leading back to \(x_2\), again impossible.

The function filtered tests these changes. They remove 796, 55 and 5 rows respectively, assigned in the order used by the script. Up to reflection at v the remaining rows are as follows, with columns indexed by sockets \(1,2,4,5\) at v.

| Type | 1 | 2 | 4 | 5 |
|---|---|---|---|---|
| A | \((1,4,1)\) | \((5,3,t_5)\) | \((1,3,1)\) | \((2,5,2)\) |
| B(l) | \((l+2,3,1)\) | \((l+1,4,1)\) | \((l,5,2)\) | \((l+3,3,2)\) |

Here \(t_5=1,2\), and \(l\equiv1\bmod4,\ l\ge1\). There are fourteen B parameters through the cap. The description includes their unbounded original ages. We treat B(1) and A last.

## A different exit from the preceding site

Put \(w=x_1\). Besides socket zero to v, the other exit at w making the specified turn from \(x_2\) is socket \(2t_1\) modulo six.

### Four distant consecutive landings

In B(l) with \(l\ge5\) all four single circuits through v are odd. In fact their four values of z, in increasing age order for \(l=4k+1\), are \(2k,2k+1,2k+1,2k+1\). Adding the two endpoint contributions from the table gives odd parity in each case. There is no second edge between w and v since the four ordinary sockets at v lead elsewhere and the opposite goes to a fresh site.

We use two price checks for these comparisons. In a single return of h sites with \(h-1\) prescribed turns starting with full pairs and possibly one extra 1 or 2, parity must be odd from \(h=3\) on. This is the same count as [the alternating calculation](hexagon_fan.md#prices-signs-and-the-two-kinds-of-circuits) since only the number of twos matters. In the two-return calculation used next, the g-edge segment between landings may start inside a pair. The k additional arm middles, \(k=1,2\), still use distance one or two, and the branching turn at w has distance two. At positive gap, an even miss requires \(g\in\{3,9\}\) for \(k=1\), and \(g\in\{2,8\}\) for \(k=2\). The check joint_gaps tests the relaxed counts through 21. Larger gaps were excluded above.

If the alternative at w goes to \(x_j,\ j\ge2\), and its single circuit is odd, compare it to each of the four odd returns via v. With distinct landings the symmetric difference is the even joint circuit through w. Its extra arm middle is v. Hence each of the four consecutive ages has difference 0, 3 or 9 in absolute value from j. This is impossible modulo three. The alternative circuit is necessarily odd for \(j\ge3\) since it has \(j-1\) prescribed turns, including the unchanged turn distance at w.

If it goes to a new site y, the path ending at y instead of v is longest. Thus at y there is an odd return to age \(j\ge2\), by the four-direct test before the tie-break. This circuit uses w and y. Compare it to the four via v. For distinct landings we have two arm middles, v and y, each turning at an ordinary socket. All gaps must now be 0, 2 or 8, impossible by parity on four consecutive ages.

The sole remaining possibility is an even two-seam return from w to \(x_2\). Since \(t_1\le2\), the parallel price test gives \(t_1=1\) and the new seam at \(x_2\) uses socket 3. Use this seam **instead of** the old \(x_2,w\) edge on the path to v. It changes the last pair \(2,1\) into \(1,2\), so the new path is still longest. All four distant landing circuits through v remain odd, since the total number of twos on the last pair is unchanged. We may repeat the two comparisons at w on this path. Neither used the tie-break for the new path. An even two-seam return is now impossible as the turn at w is two. This excludes all distant rows.

### The two near patterns

In A and B(1) the alternative socket \(2t_1\) is free of all recorded incidences. If it reaches a new y, the path ending there even preserves the tie-break. It must have one of the two near patterns, with the same \(t_1\), so the same type. In A its landings to w require the sockets 3 and 4 in the new numbering of w. In B(1) they require socket 5. The new numbering maps a socket f back to \(2t_1-f\bmod6\) in the old numbering. In A this requires old socket 4, and in B(1) old socket 5. Each is already used for a seam to v. A second seam to v from the alternative socket is also impossible since all returning seams from v have been recorded.

Finally, if this alternative socket reaches \(x_j\) for \(j\ge24\), compare the circuits from w through v and \(x_2\), along the path to \(x_j\) and back to w. The two ways of going between w and v with different seam bits give opposite parities. Such two edges exist since the w,v contacts in either pattern include a pair of different distance parity on the two sides. The even choice hits by the long-gap calculation with \(g=j-2>21\) and four additional turns. For \(2\le j\le23\), test all choices of the old site, socket and compatible turn. Use the physical search above, now adding the proposed seam from w. The 543 checks in terminal_checks all give a physical dyadic. No alternative exit survives, a contradiction.

## Independent replay

The [independent audit](hexagon_audit.md) and [row comparison](compare_hexagon_checkers.txt) matched the 44,956 configurations by a second algorithm. The second physical search uses the cycle space of the seam graph and compatible socket arcs. The audit also gives an alternative ending, with separate [Lean arithmetic](HexagonAges.lean). The graph theorem remains a written proof with a finite calculation.

## Reproduction and limits

~~~sh
python -B check_hexagon_parallel.py
~~~

Run with assertions. This check enumerates local incidences, price choices and terminal rows independent of total order. Its finite ranges rely on the compression, parity and rerouting proofs. It is a computer-assisted proof, with no new Lean claim. Neither the existence of a hexagon factor nor the absence of internal matching edges is established at a general minimum. The earlier boundary estimate in the bipartite case still allows missing sockets.
