# A hexagon factor with arbitrary matching edges

**Finite theorem with a local certificate.** In a nonempty finite simple cubic graph with a spanning factor of six-cycles, there is a simple cycle of power-of-two length. The remaining perfect matching may include chords within a six-cycle and arbitrary parallel connections between different six-cycles. A larger graph containing this subgraph has the same conclusion.

This extends [the loopless quotient theorem](hexagon_parallel.md). The new ingredient is a rule for crossing chorded sites while retaining both choices of order for pairs at the other sites. There can be arbitrarily many intervening turns of zero slack. We keep the needed joint price tests by rescaling at most two large powers in a record. The rescaling below is a proof of finite coverage, with no assumption on the order of the graph.

The [certificate](check_chorded_hexagons.py) uses [the previous certificate](check_hexagon_parallel.py) as a module. Both use only standard Python. Run both with assertions on. See the [new receipt](check_chorded_hexagons.txt). The final section identifies exactly which earlier arguments are used.

## Sites and prices

Suppose there is no dyadic cycle of length at least four. Contract the hexagons just to index them. Number each rim modulo six. An internal matching edge has distance two, since distance one duplicates an edge and distance three makes a square. No second chord is possible since two disjoint chords give a square. Call a plain hexagon H and a hexagon with the chord 02 an R. All remaining matching edges, called seams, go between different sites. Call each remaining vertex available to the matching a socket. Each socket has exactly one seam. The R sockets are 1,4,3,5, with 3 and 5 interchangeable by reflection. For example 13 denotes the pair of sockets 1 and 3. A turn uses two different seams. Its prices count an internal simple path and one seam.

| Site | Turn | Sockets | Prices | Slack |
|---|---|---|---|---|
| H | 1 | Distance one | 2,6 | 2 |
| H | 2 | Distance two | 3,5 | −1 |
| H | 3 | Distance three | 4 | −4 |
| R | r | 13,15 | 3,4,5,6 | 0 |
| R | a | 43,45 | 2,5,6 | 2 |
| R | s | 14 | 4,5 | −3 |
| R | w | 35 | 3,4,5 | −1 |

The R turns r and a are **normal**. Every arrival at R has two normal exits. At H the ordinary exits have distance one or two. In a simple circuit of sites, including a two-edge circuit on distinct sites, choose any price independently at each site. The resulting cycle is physically simple. Slack means maximum minus twice minimum. The checker verifies all the menus by walking the pieces. In particular two parallel seams cannot give a 2 at H against any R turn.

## Path convention and return records

Use simple paths of sites with chosen seams. Require internal R turns to be normal. Read the sequence of internal H turns with all R turns omitted. On a complete path it consists of pairs 12 or 21, independently. We will optimize the **number of H sites** of a complete path with both ends H. We also use incomplete extensions with one more H turn \(p=1\) or 2, called pending. Put \(p=0\) at a complete boundary. Neither the number nor the positions of the R sites need be preserved in a change of path.

Number sites backwards from the end, of age zero. A landing is a seam from a tested end or branch to a site of positive age. The record of its site is
\[
              (k,z,a,r,\mathrm{site},u,t,f,w,j).
\]
Strictly between that site and the end are k H turns, z of them twos. The counts of the two normal R turns there are a and r, using the same letters for the turns and their counts. The age is \(1+k+a+r\). The younger and older path sockets are \(u,t\), the landing uses f, and \(w,j\) are the turns from u to t and to f. At H use \(u=0\) and \(t=1,2\) by reflection. At R use \(u=1,4,3\) up to reflection and list its normal choices t.

For the k H turns, if \(k=0\) then \(z=0\). Otherwise put \(n=k-[p\ne0]\). Then
\[
                    z\in\{\lfloor n/2\rfloor,\lceil n/2\rceil\}+[p=2].
\]
Also check this rule after including the turn at an H landing site. The oldest site of the original path is H and has no older seam. There one may choose a fictitious \(t=1,2\). Its k is even for a complete boundary and odd for a pending turn. Only there may \(f=t\) occur. The checker uses these necessary conditions, allowing extra rows when the entire earlier path is unspecified.

For a single return the price word is \(1^{k-z}2^z a^a r^r\) together with j and the turns of the closing branch. In a pair of returns to distinct ages, keep the old segment between them and the connection between their landing seams through the branch. Subtract the younger record's counts and its through turn w from the older counts. Use the turn from f to t at the younger landing and j at the older. At equal age the path data must agree and the two landing sockets must be different. Use the turn between them. All these are simple circuits of sites. For a shared branch use the branch site alone to join its two exits. Repeated-site arguments later use explicit physical checks.

## Why the arithmetic tests are finite

Here are the bounds for the new tests. The old H-only four-exit and five-exit checks keep their original proof of coverage.

### Few H or positive R turns in a mixed miss

Let \(L,U\) be the total minimum and maximum. With an r present the entire interval is filled, since that turn has width three and all price gaps are at most four. A filled interval hits when \(U\ge2L-2\), since the next power at or above L is at most \(2L-2\) for the lengths here.

With many H turns in a paired segment and at least one R of any kind, one obtains at least \([L+3,U-3]\). The H turns in the segment give their entire interval of one parity since there is a two. For one R choose either parity within three of its bottom or its top, and combine with the H interval, whose width here is greater than eight. This gives the indicated interval before adding other turns. All other price gaps are at most four, so the conclusion persists. Slack at least seven suffices. Also, three or more a turns fill the range from six above their minimum through their maximum, since their increments are \(0,3,4\). Check three directly and then add further turns. In this case slack ten suffices.

For k consecutive H turns in the pairing their total slack is at least \(k/2-3\) even with two partial pairs. Every new single test has at most three further turns, counting the landing pivot. Its slack is at least \(k/2-15+2a\). Thus **a mixed single miss has \(k\le59,\ a\le12\)**. Mixed means at least one R on the circuit. The functions `rows` and `failures` test that range, and below we use the smaller maxima they give for particular branches.

The only extra use of a pure H single with a potentially unbounded k in a mixed fan would have a second, shorter return using a fresh R. A pure single cannot cross an old R. If the mixed landing uses an old R, the pure landing must be younger. For a fresh R the short mixed record in these comparisons has \(k\le5\), verified by the single tests. If the pure record had \(k\ge60\), the joint circuit would have at least 54 intervening H turns, with at most five extra turns, including a normal R from the fresh branch. Its slack is at least \(54/2-3-16=8\), a hit. This argument also covers the two exits at a fresh H when one uses a further fresh R. Pure single tests at the very end of the proof with longer k are covered there separately.

### Arbitrarily many neutral r turns

If \(r>0\), write \(L=3r+l,\ U=6r+h\). If the single circuit missed, the preceding power D below L would satisfy \(2D>U\). In particular
\[
              3r<D<3r+l,\qquad L=D+b,\qquad 2\le 2b<2l-h .
\]
Here \(l\le256\) by the counts above. The search takes all indicated b and powers \(4\le D\le 2^{15}\), solving for the positive integer r. For \(r=0\) the price lists themselves are used, including any r in the closing branch.

We justify that power limit for the whole local configuration, including all joint and physical checks. Consider the landing positions tested together, using one single test per position as its reference. The r counts are cumulative along one old path. At a few switches a common reference path is used by subtracting one r or exchanging r with a at an immediately preceding site. These corrections to r have magnitude at most one. In particular each large position with \(D>512\) has \(3r-D\) between \(-259\) and 3 on this path. A small position, with \(D\le512\) or no intervening r, has \(0\le3r\le515\). Give these small positions label zero, and the large positions label D.

Any two large positions of different labels have a joint circuit. In the single-site terminal tests it joins the two exits. In the comparisons after a switch it joins the two *other* exits, with the common predecessor omitted when it is younger than both landings. In the test one step before a terminal it goes through that predecessor and the terminal. In the fan the two arms are joined at their shared site or through the root. The remaining physical tests have at most one new large position, or two returns from one terminal. If coincident positions have two single tests the large D is necessarily the same, by the displayed bounds.

Suppose two such labels satisfy \(D_2\ge4D_1,\ D_1\ge1024\). For the intervening number \(r'\) of r turns, the quantity \(3r'\) differs from \(D_2-D_1\) by at most 270, allowing the younger through turn. The other minima on the joint circuit sum to at most \(3(59)+2(13)+4(7)<256\), allowing an extra a under a switch and up to seven additional turns. Thus the full interval has minimum at most \(D_2\) and maximum at least \(2(D_2-D_1-270)\ge D_2\). This is impossible. Consequently there are at most two large labels, a maximum and possibly half of it.

If the maximum exceeds \(2^{15}\), divide both large labels by a common power of four to put the maximum at \(2^{14}\) or \(2^{15}\). At a large position lower r by one third of the decrease in its label. This is integral. Preserve all other data. The order of the landings, equalities of positions, differences within each label and all immediate-predecessor tests are unchanged. The old path itself is never replaced.

For clarity, consider any tested circuit on such a shortened record. Between consecutive marked old positions, also marking age zero, three times the intervening r count is the increase of the labels plus an error of absolute value at most 800. This follows from the bounds \([-259,3]\) and \([0,515]\) and allowance for a through turn. Affected links have strictly positive label increase, at least \(8192\). At most two such links exist. The sum N of the positive increases used on a circuit is zero or a power of two, since if there are two increases they are equal. On lifting, positive N scales by the same factor as the large labels.

Every circuit used by the physical search uses each old link at most once. There are at most eight links, since each of four ordinary sockets generates at most two landings. The other tests use fewer. With \(N>0\) the price interval is full. Its endpoints have the form \(N+c,2N+d\) with c and d unchanged by lifting. Its minimum is at least \(N-1600>N/2\) since only two affected links can lose from N. Its maximum is at most \(2N+8(1600)+1200<4N\). The allowance 1200 covers all costs outside the intervening r turns. There are at most 59 unmarked H, 13 unmarked a, 13 marked or branch sites of six vertices and eight additional link seams. These estimates also cover single and joint circuits, which can be split at any intermediate marks along their old segment. A hit on the shortened record must therefore be N or \(2N\). In either case the corresponding power still lies in the interval on lifting. A circuit with \(N=0\) is unchanged. This proves the finite reduction even for the physical tests. The scale changes are used only for eliminating or classifying records. No shortened path is used as a new path in the graph.

### Physical checks

The function `physical` retains the actual six vertices in every marked site, the chord if present, and all indicated seams. Between successive marked ages use a link whose private interior has the counts from subtraction. Its cost is the sum of those turn prices plus one for the remaining seam. The search starts on an indicated seam or link and uses distinct physical vertices until a return to the start. It allows two disjoint visits to a site. With an r inside a link a whole interval is retained. Otherwise a bit set records all sums. Unmarked interiors are disjoint and the chosen prices are realized by independent simple paths. Thus every positive check is a physical dyadic cycle, with the lifting above if needed.

## Existence of a base path

A simple circuit with at least one normal R turn, all turns normal R apart from one arbitrary pivot, can miss only on two sites with a at the R and 3 or s at the pivot. This is the \(k=0\) single test in `run`. It also follows for arbitrarily many intervening r since the slack with such a turn can fail only with all r and a pivot 3 or s. Then the minimum minus one would have to be a power divisible by three.

Starting at any site, follow a seam to a new site and continue at R by a normal turn avoiding a return. A return can only be to the immediate predecessor at its unique opposite socket of type 3 or s. Thus at least one normal exit always avoids it. This proves there is H, by finiteness, and starting at H gives a path to another H with only normal R internally. One may start on any seam at H.

Choose a complete simple path between two H sites maximizing the number of H sites, writing its end as v. Later we will prefer the final H pair 21 among paths with that maximum. Until then all arguments hold for every maximum. After one ordinary turn at v, followed by any fresh normal R chain and a fresh H named W, both exits at W of complementary distance complete the pair. From either such exit there can be no continuation via fresh normal R sites to another fresh H. That would increase the H count. Fresh always means outside the path so far. When an endpoint is changed, freshness is measured on the changed path.

## Blocking two exits at R

Suppose a fresh normal R chain is being grown after a path with phase \(p=0,1,2\) and no continuation can reach a fresh H. Take a longest such chain. The first seam into the chain is fixed, and all subsequent normal choices are allowed. Its last site F has two normal exits back to the path. We call this a blocked R. Arrivals and ordered pairs of normal exits, up to reflection, are
\[
                    (1,3,5),\quad(4,3,5),\quad(3,1,4).
\]
For each fixed arrival, the function `closed` tests all pairs of landing records for these exits, including their joint circuit. Here and below the numerical assertions are part of the local certificate.

### A predecessor of type R

Suppose U, immediately before F, is also a fresh R. The checks in `r_terminals` give two possibilities.

* An immediate return has a at F and s at U. Interchange the two U,F seams used to enter F. This keeps the chain longest and both choices at U normal. Use reflection so the sockets at F are 4 and 3. Entering 4 requires the through turn r at U. Entering 3 then uses a at U. The other two exits at F, from 5 and 1, must both go back to older positions. Count both in the coordinate system with r at U, subtracting one a and adding one r to the other record. Their joint circuit has r at F and always hits. The checker compares these two whole tables, including agreement of the sockets at U.
* With no immediate return, \(p=2\). Both exits land at the **same** older H, say Y. It has \(k=z=2,\ a=0,\ r\ge7,\ t=1\). The two sockets are 3 and one of 2,4 on Y. The arrival at F is 1 or 3. If it is 3, its r exit goes to the socket at distance two. Call this a double.

In particular a blocked chain in phase zero or one cannot have two fresh R sites. We will use the phase-two conclusion below only after excluding every route from an ordinary exit at v to a fresh H through a nonempty normal R chain.

### A predecessor of type H at phase zero

Here call the predecessor W. The same tests give an arrival at F of 4 or 3 and a nearer exit of type a. There are precisely the following necessary alternatives for that nearer exit.

* It returns to W at the socket opposite the one from W to F. If the arrival at F is 4, the turn at W is 2.
* The arrival at F is 3. The nearer exit goes to the H immediately before W, with turn 1 at that H towards W and turn 1 at W on the path.

The farther landing has \(k\le5\). If there is no intervening R on the farther return, it must be the first alternative with turn 2 at W, and the farther exit goes to the H immediately before W at distance three from the socket towards W. These statements concern the two exits together, without prescribing the order of their landing ages in advance.

## A fresh H cannot be reached through fresh R

Suppose v takes an ordinary exit of distance p and a nonempty fresh normal R chain reaches a fresh H named W. Each of the two exits at W of distance \(3-p\) returns directly to the path or reaches a fresh R. In the latter case the phase-zero blocking result applies since another fresh H is impossible. There can be only one further fresh R on that arm. Indeed a longest continuation through fresh R has just one. Its two normal exits are blocked. The predecessor of W was R, so only the immediate alternative at W in the phase-zero table is possible. The two prescribed W exits have distance two from each other, so they cannot both go to the same R by the parallel price test.

For clarity the code uses the following arm types. Each records one landing on the path before W, using both choices to reach it via a parallel pair if present.

| Code | From W | Near return | Other exit |
|---|---|---|---|
| 0 | Direct landing | | |
| 1 | To F at socket 4 | 3 to W | 5 |
| 2 | To F at socket 3 | 4 to W | 1 |
| 3 | To F at socket 3 | 4 to the H before W | 1 |

Code 3 will be used only when W immediately follows v. In `w_rows` and `w_pairs` all single and joint circuits are tested, including both ways through parallel seams between W and F. The old counts are taken from W with pending p. Reflect W to exchange its two prescribed exits, so unordered pairs suffice. The through turn of its immediate predecessor must be among those counted when the landing is older.

With an R predecessor U, `after_r` gives only \(p=2\). One prescribed exit of W returns directly to U, making s or w there, and the through turn at U is r. The second arm has code 0 or 2 and reaches an older position. Exchange the two U,W seams. With s at U this changes the through turn to a, contradicting the same table. With w at U it remains r. Number W so the two U contacts are 0 and 1. The remaining prescribed exits in the two arrangements are 5 and 2, opposite each other. If one had code 2, the other would require an arrival at the same F via 4 and return via 3, hence code 1. This is excluded. Both are direct. Their joint circuit through W with distance three hits in every case, checked on the remaining records. There is no such W.

## A fresh R after v has both normal exits back

Take any ordinary exit from v to a fresh R. We now know a fresh normal R chain starting there cannot reach a fresh H. For phase one the longest chain has length one by the blocking result. For phase two suppose that a longest chain has at least two sites, ending \(U,F\). There must be a double. The whole portion from Y onwards uses only r among its through turns at R. In particular U makes r.

Consider the other normal exit of U. If it reaches a new R relative to the prefix through U, the resulting chain is again longest. It must give another double at the same Y, since Y is the unique H with two intervening H sites. Both doubles use socket 3 there, so their terminal R is the same F. This would require two arrivals at F using the two sockets left after the double. When arriving at 1 the only other arrival would be 4, excluded. For an arrival at a side socket the two arrivals together make w. The split between exits of U is w or s. Both give an immediate hit against w.

Consequently the alternative returns directly. In `before_double` compare it separately with each of the two returns through F. Subtract one r for U from the double records and use the turn between the exits at U, followed by the relevant normal turn at F. The only survivors return to the immediate predecessor of U, with a at U and 3 or s at that predecessor.

* If this predecessor is v, enter U by the other ordinary socket of v. Its phase is now one, since the socket is opposite the phase-two socket. The arrival at U is 4. Its two normal exits must return, by the phase-one conclusion. But an immediate return is impossible on the phase-one arrival-4 table.
* For a fresh R predecessor, switch the parallel pair entering U. This changes r at the predecessor to a and makes the arrival at U equal to 4. Any further fresh R would again give a longest chain ending in a double, impossible with that a between Y and the end. No fresh H is available. Both normal exits at U therefore return. Its immediate return with arrival 4 would require r at its predecessor, again impossible.

Thus the chain always has just one fresh R and both its normal exits return. Multiple ordinary contacts from v to the same fresh R are checked by `multiple_r`. Try each injection of a subset of at least two ordinary sockets into R, reject parallel hits and take the union of the required normal exits, excluding the arrival sockets. A normal exit back to v itself would use an ordinary socket there. Indeed only a against 3 could work, and the opposite of an ordinary socket is ordinary. For all remaining exits test single returns using every arrival seam and joint returns through the R. None of the 16 shapes after the parallel tests survives.

## A fresh H immediately after v has both prescribed exits back

There remains the case of a direct ordinary seam from v to W. Suppose a prescribed exit there reaches a fresh R. Again a phase-zero continuation stops at that R. This time all three R codes in the arm table are initially possible. A farther branch landing at age two from F would reach v at distance three from the socket to W, hence at an ordinary socket of v. It would give a route from v through a fresh R to W using a normal turn, already excluded. To relate the two tables, age two measured from F is age one measured from W. With an R before W it is impossible because the required landing would have to be an H. With an H before W it is excluded by the route just described. The code in `w_rows` also excludes age two **measured from W** when the preceding site is H. This is age three from F with no intervening R, so the blocked-R table would require the earlier age two from F, a contradiction. For code 3 the near branch to v must likewise avoid every ordinary socket, so must use socket 3 of v. Socket zero was already used on the base path.

The tests in `after_h` require that the other prescribed exit at W goes directly back to v, and only codes 2 and 3 remain for the R branch. The direct return uses an ordinary socket of v by the parallel test. For code 3 there is a physical witness on the three sites alone. With v using socket 2 to W, the other direct socket is 4 or 5. The checker tests both.

For code 2 the prescribed exit at W goes to F at 3 and its opposite to F at 4. Apply the same results for **each** ordinary seam from v to W as the arrival. If it requires the latter exit, that would be code 1, already excluded. If it requires the former, its other prescribed exit must go to v. The checker tries all injections from two to four ordinary sockets at v to W, without symmetry reductions, retaining the mandatory return condition for each arrival. None works. Thus every prescribed exit at a fresh W lands directly on the base path, possibly at v.

## The four ordinary sockets

For every maximum path there is now a finite fan at v. Partition its four ordinary sockets into direct landings, groups reaching a common fresh H, and singleton arrivals at fresh R. For the H groups use the exact set of shapes in the loopless proof. For each arrival its two complementary exits are required. Any such exit back to v is already an arrival of the group, since socket 3 at v would make equal distances on the parallel seams. For a fresh R use the three possible arrival types and their two normal exits. Each remaining exit is a landing at a positive age. In making single and joint circuits allow any route through a group's arrival sockets.

When there is a fresh R or at least one landing with an R at or younger than its pivot, use the mixed checks `prepare` through `mixed_fan`. For a direct landing the single branch word is 1 or 2. For a fresh H one route has word 12 or 21 by construction. For a fresh R use 1 or 2 followed by a normal turn. This generates the candidate pool before testing all other routes. Every mixed single in the pool has \(k\le5\), as asserted in `prepare`. The arithmetic bounds above cover the pool and any joint test. Intersect the compatible record lists and finally run the physical test. The result is as follows.

| Mixed fan | After single and joint tests | Left after physical tests |
|---|---:|---|
| Some fresh R | 0 | 0 |
| Some fresh H and no fresh R | 0 | 0 |
| All direct | 972 | 113 up to reflection |

In each of the remaining rows, after reflecting v if needed, just one landing is mixed. Write \(x_i\) for the site of age i and give a landing on H by \((i,f,t)\). The three other details are fixed.

| Socket of v | 1 | 2 | 4 | 5 |
|---|---|---|---|---|
| A head | \((1,4,1)\) | mixed, \(k\le5\) | \((1,3,1)\) | \((2,5,2)\) |

For a pure fan there are only H sites between v and the oldest recorded landing inclusive. Thus the [loopless four-exit test](hexagon_parallel.md#the-finite-test) applies literally to this part. The H turn pairing holds on that suffix, and an oldest site using the fictitious socket can still occur only at an odd age. Its age-compression proof uses only the H suffix. This leaves the 888 direct rows before its end changes. Every maximum path consequently has four direct ordinary landings and its immediate predecessor is H. If there is no last H pair the rows already give a contradiction.

The opposite socket 3 of v must lead outside the path as well. For a pure five-direct row this is the earlier five-exit test. For a pure ordinary row and mixed fifth landing the single test gives \(k\le13\) on that fifth record. All pure landing ages must be at most k, since they are younger than the first R. Thus the old age compression is unnecessary here. The function `fifth` finds no row surviving the joint tests. For a mixed A head, ignore its fourth ordinary seam and retain only the three displayed pure ones. Every candidate fifth landing through \(k=59\) compatible with them gives a physical witness, 1,089 checks. A longer fifth with a mixed single was excluded arithmetically. A longer pure one would itself have to be odd by the long single calculation of the loopless proof, and one may switch the edge between \(x_1\) and v to obtain the opposite sign. Indeed the seam at socket 1 of v goes to socket 4 of \(x_1\), of opposite socket parity difference to the original seam at zeros. In the altered circuit only the endpoint turns at v and \(x_1\) change and there are still at least 58 intervening H turns in pairs with at most two partial pairs. The even choice hits by the same H price bound.

## Closing the maximum path

We explain how to use the [end changes and last comparison](hexagon_parallel.md#end-changes-on-the-original-path). They concern actual paths. Their pure rows use the earlier compression only to identify the families of possibilities, retaining all original consecutive ages and the parity modulo four of any shifted age.

We will repeatedly use a consequence of the classification before the preference. Suppose an altered path reaches a fresh R at a complete boundary, with one H fewer than the maximum and with its last H immediately preceding that R. A continuation via fresh normal R turns to a fresh H would be a maximum with an R predecessor at its H endpoint. The classification excludes this. The phase-zero result then forces both normal exits of that R back to the altered path.

### Last-pair preference and the opposite socket

Now prefer the order 21 at the final H pair. The reversal and two-seam swap of the earlier proof apply to pure rows unchanged. All their altered sites are H, the pairing is preserved, and the new end has its opposite seam going to an already used site, which is impossible by the five-direct conclusion just proved.

For the third change, called `prefer` in the old code, a pure row has \(x_2\) with \(t_2=1\) and a landing from distance two at v to its socket 3. Replace \(x_2,x_1,v\) by \(x_2,v,y\), where y is the new site reached through socket 3 of v. This gives the desired pair 21. There is one point to check if y is R, since the optimized path must end at H.

In this event y would be a single blocked R in phase zero. Its predecessor v made turn 1 and the skipped H \(x_1\) is fresh.

An immediate parallel return would require the opposite socket of v to the one used for y. That is socket zero, already connected to \(x_1\). The non-immediate alternative instead has y using a to \(x_2\), reaching a socket consecutive to socket 3 there. Thus the old four-site circuit \(v,x_1,x_2,y,v\) has turns \(3,2,2,a\), giving \(4+3+3+6=16\). So y of either type gives the required exclusion.

It follows from the earlier `filtered` test that the remaining pure rows, up to reflection at v, are precisely its possibilities A and \(B(l)\), with \(l\equiv1\bmod4\). Together with the new rows we have the following list.

| Type | 1 | 2 | 4 | 5 |
|---|---|---|---|---|
| A | \((1,4,1)\) | \((5,3,t_5)\) or the mixed landing above | \((1,3,1)\) | \((2,5,2)\) |
| \(B(l)\) | \((l+2,3,1)\) | \((l+1,4,1)\) | \((l,5,2)\) | \((l+3,3,2)\) |

### The other exit at the penultimate H

Put \(w=x_1\), writing w for the site only here. The other exit making the prescribed turn from \(x_2\) uses socket \(2t_1\) modulo six. As in the earlier proof, first handle \(B(l)\) for \(l\ge5\). At least the first eight sites back from v are H. A direct alternative to an old site gives a single return in which the through turn at w is counted among the k H turns. The function `penultimate` checks that a mixed miss of this kind has \(k\le5\), impossible. Likewise if the alternative goes to a fresh H, the resulting maximum path still has its first eight older sites H. It has a pure ordinary row, as every mixed A would have \(k\le5\) at its mixed landing. Thus it has an odd return to age at least two, by the pure four-direct test before any preference. All these comparisons use the unchanged H suffix.

For explicitness the [distant comparison](hexagon_parallel.md#four-distant-consecutive-landings) now applies for both alternative types. The four odd returns through v have consecutive landing ages. An odd direct alternative forces their distances to its landing to lie in \(\{0,3,9\}\). For the odd return via another fresh H the distances lie in \(\{0,2,8\}\). These come from the even joint circuits, respectively with one and two arm middles, on an H-only segment. Neither set permits four consecutive ages. An even direct alternative must return to \(x_2\) on socket 3 and have \(t_1=1\). Interchange those parallel seams on the path to v. The pair is now 12 and the four distant returns remain odd. The comparison repeats without the preference and an even direct alternative is no longer possible.

For either last-pair order there is one new case. The alternative at w could go to a fresh R, say F. Any fresh H reached by normal continuation from F, including the discarded v, would make a maximum path with an R predecessor at its H endpoint. Hence F is blocked in phase zero. Since \(k\le5\) in that table and the first eight old sites are H, the only possible landing pair is the immediate one to w on the opposite socket and the other to \(x_2\) on socket 3. In particular \(t_1=2,\ t_2=1\). Use the circuit from v via w, F and \(x_2\) up the old path to \(x_l\) and back to v at socket 4. The turns at \(v,w,F,x_2,x_l\) are \(2,2,d,2,1\) where d is r or a. There are \(g=l-3\) further H turns with exactly \(g/2\) twos. These hit for \(g=2,6,\ldots,58\) by `penultimate`, and thereafter by the mixed slack bound. This finishes the distant rows.

### A and \(B(1)\)

The alternative socket at w is free of all recorded incidences in these two cases. The opposite of v has already been shown to lead outside the path. A fresh H reached instead of v preserves the preference, and must now have the same near type since \(t_1\) is unchanged. Renumbering w sends f back to \(2t_1-f\bmod6\) in the original numbering. The new A needs socket 4 already used at w, and the new \(B(1)\) needs socket 5 already used there. This applies to every A head independently of its remaining landing.

For a direct return to age at least two, use the physical test of `penultimate`. In A it keeps just the three fixed contacts, so it applies equally to the mixed variants. For \(B(1)\) it keeps the four stated contacts. A longer pure return with \(k\ge60\) can be closed along either of two different routes from w through v to \(x_2\) and then along the path to its landing. The seam from v to \(x_2\) is present in both patterns. Between w and v the parallel choices include a pair of different seam bits in both patterns. In A use the seam at socket 1 of v and the original one. In \(B(1)\) use socket 4 of v and the original one. Thus one circuit has even price parity. It has a pure H segment of at least 57 intervening H turns and four extra turns, so the earlier long-gap bound hits.

Finally a fresh R at the alternative would again be blocked in phase zero. Test the two normal returns from its table jointly with the retained contacts. For a landing at w, the numbering in the blocked-R table has zero at the alternative seam. Convert its socket f back to \(2t_1-f\bmod6\) before checking occupancy or searching the physical graph. The physical checks leave no case. This eliminates every row and proves the theorem.

## Checking and scope

The [independent audit](chorded_audit.md) gives separate rescaling and physical controls. Its [shorter ending](chorded_ending.md) is an alternative to the last-pair preference and fifth exit checks. [Lean arithmetic](NeutralScaling.lean) covers the scaling bounds, with the [three-version receipt](neutral_scaling_lean.txt). The classification of physical sites and the exhaustiveness argument remain separate.

~~~sh
python -B check_hexagon_parallel.py
python -B check_chorded_hexagons.py
~~~

The earlier proof supplies the pure shape enumeration, pure age compression, pure four-direct and five-direct classification, the pure row filter and the odd-return gap comparison. All their path changes used here take place on H sites, with the additional possibility of R after a change treated above. The new checks use exact small configurations and arithmetic bounds on the records. As a separate control, the certificate compares 52,416 small price calculations and the corresponding miss lists with literal sumsets. The count of 113 mixed A variants is a count of finite representatives, without a claim that they occur in a graph.

This is a computer-assisted finite proof for the stated factor hypothesis. No Lean verification is claimed. The argument does not establish the existence of the factor at an arbitrary minimum counterexample.
