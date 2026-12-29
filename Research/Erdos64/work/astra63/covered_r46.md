# Two more actual short-cycle components with missing seams

29 December 2026 UTC. This extends [the two-hole coverage proof](covered_mixed_holes.md) using [the original mixed arithmetic](covered_mixed.md) and the new [finite calculation](check_covered_r46.py). There is no hypothesis on comparison orders.

Take the disjoint sites T, P, X, R4, R5, R6 of [the seven-piece classification](six_clusters.md#pieces-and-their-turns), with exactly the physical drawings there. Join sockets by seams between distinct sites, using each socket once except for at most two holes. No T sends two seams to one P. Impose no seam between two sockets belonging to physical triangles, including the triangle sockets in the new sites. Then there is a simple cycle of length a power of two at least four. The restriction applies to exterior seams only. In particular the internal edges of R4 are kept.

## Additional price rows

Use the original notation T,p,t,a,b,c,d and Y,Z,W,L,B. The new rows include an outgoing seam. The column for thick sockets defines their **accounting on that particular turn**. At any site, a counted thick socket belongs to an actual triangle, but some actual triangle sockets can be left uncounted. This never produces a seam with two counted thick ends.

| Site | Sockets | Row | Price menu | Counted thick sockets |
|---|---|---|---|---|
| R4 | 25,56 | H | 3,4,5,6,7 | None |
| R4 | 26 | V | 4,5,6,7 | Both |
| R5 | Any | H | 3,4,5,6,7 | None |
| R6 | 26,27 | u | 4,5,6,7,8 | 2 |
| R6 | 46,47 | e | 3,4,6,7,8 | None |
| R6 | 67 | g | 2,5,6,7 | None |
| R6 | 24 | k | 4,5,7,8 | 2 |

As before \(c_0\) is one minus the number of counted thick ends. The slack S is maximum minus twice minimum. Bonuses \(S-c_0\) are zero at H,V,u,k, one at e and two at g. Thus V behaves as an extra negative letter and u as a neutral one. In estimates, e,g contain b,a respectively, with the same minima and no change of thick count.

## Double incidences

Group the TPP triangles first as before. No new site participates in that grouping. On the remaining singletons P,X,R6 the possible two-site misses pair \(d\) or \(k\) against \(p,a,g\), with no others. There are no triple seams since the qualifying pairs at a site form a triangle-free graph of sockets. Two such doubles cannot meet at P or X by [the crossing tests](periodic_overlap.md#from-the-physical-graph-to-a-simple-quotient), since k contains d and g contains a. At R6 two doubles would use \(24,67\). Cross them internally by disjoint paths \(2,0,5,6\) and \(4,3,7\), of total length five. The exterior visits can contribute augmented prices two and seven, one at each of the two different exterior sites. Counting the other two seams gives sixteen.

Thus these initial doubles are disjoint and one may fuse them all, with Y and Z as before. Here are the additional group names, using a shift of ten on the second constituent. The order at g can be reversed by symmetry of R6. The earlier P and X symmetries handle the other interchangeable orders.

| Group | Sites | Added seams | Counted thick sockets |
|---|---|---|---|
| Q | R6,P | (2,10),(4,11) | None |
| U | R6,X | (2,13),(4,14) | None |
| I | X,R6 | (3,16),(6,17) | 12 |
| D | R6,R6 | (2,16),(4,17) | 12 |

The table test includes all entrance pairs at every group. At Q,U,I,D the only possible double after these fusions is Q, sockets \(12,14\), facing T, impossible by the original no-double condition on T and P. No ungrouped R4, R5 or R6 has an additional double to an old group. Therefore the remaining W grouping and original exceptional P–L double are exactly as before.

## Path rules and groups

Use both permitted orientations and the ordering of tags in [the two-hole proof](covered_mixed_holes.md#orienting-the-permissions). The long permission still requires P or X at the remote end, with six good P turns strictly inside. Do not use R4,R5,R6 as the remote end. The short one still uses an X. Every additional group uses the same high criterion as L or B. We only need **one** high exit per arrival at these four groups. Each has one by the finite check. A group can be terminal only if **every** tested exit gives the exceptional circuit with row \(y=\{2,5,9,10,12\}\) there, and that row does not occur at the new groups. Each also has a high turn surviving any single hole for the initial protected path.

Allow every internal turn at R4 and R5, and \(u,e,g\) at R6. On a full terminal test both exits at R4 or R5. At R6 on arrival through 2, test both u's. On arrival at any of \(4,6,7\), test the two exits staying within these three sockets. These are ordinary exits. A live ordinary pair survives any one hole. These rules preserve the previous long and short permission charges exactly. In particular a compressed short still has two nonthick ends. A short or long permission can be read in reverse since its internal and remote letters are unchanged.

In a grouped suffix use the three [packet tests](covered_mixed.md#a-finite-sum-check-with-no-cutoff-on-length). The ordinary list now has H,V,u,e,g as well. Replace an interior H or e by b and an interior g by a if desired. Keep the actual row at a designated pivot. For the rest, use single packets of nonnegative \(c_0\) or pair a positive one with T or V. Absorption, the negative balances and the gap bound work unchanged. The checker gives exactly the earlier exceptions, and none at the new groups. Thus the endpoint tests reduce to **two distinct ordinary pivots** \(i<j\) and a longer suffix without groups, with at most one old t strictly inside it and none compressed.

## An old t on the longer suffix

Let its position be s. If the suffix contains T,V,u or H, then the prices fill the interval. One T with t suffices, as do any of the other three rows alone. At a P pivot with p, or at any normal or new pivot, the slack is at least \(w-3\), with \(w\ge1\). A nonordinary X pivot has bonus at least minus two and \(w\ge3\), by the short or long permission before s, or by seven subsequent seams for a right-looking long permission. The same preceding reasoning as in the earlier proof applies even at a truncated short permission. Thus only t at i remains. These conclusions also hold if the suffix already has two t turns, giving the interval without any extra letter.

For t at i, a miss requires \(w+\#a\le3\). This follows from \(S\ge w-6+\#a\). A right-looking long permission is impossible. The remaining case has \(d=s-i\in\{1,2,3\}\) with all intervening turns p. We extend [the three-circuit test](covered_mixed.md#the-two-ordinary-exits-with-a-triangle-in-the-longer-suffix) as follows.

* Use actual turns at the later pivot j in the order old, forward, backward, and at v in the order first tested, second tested, mutual. In addition to the old triples try the permutations of \(H,H,V\) and the actual ordered distinct R6 sockets with the above restrictions. At R5 one may again use \(b,b,c\). For counting w in the longer suffix use the thickness of the old turn at j and the first tested turn at v. For the chord from v to j, the test discards a pair of ends only if both are known to be physical triangle sockets. In particular an R4 unused socket is counted thick there if the new turn uses V.
* For an open segment whose two inward boundary sockets have h counted thick ends in total, use n internal negative letters (T or V), m positive letters and any number of u letters. The segment's w contribution is \(w'=1+m-n-h\). Other than at the prescribed sites the positive letters can be taken as \(p,a,b\) by the containments above. Thus its slack in the reduced list is \(w'-1+h+\#a\). No reduction changes the lower price. At most two a's need be tried.

* Enumerate exact short rows for \(n<6\) and fewer than five u's. If a segment has at least one u or at least two negative letters, then its contribution fills an interval of width at least two. It fills every circuit using the entire segment since all remaining gaps are at most three. Whenever in addition its lower price is at least sixteen allow all sixteen residues instead, with the same slack, using the earlier strict preceding-power test. This covers all longer rows, since \(n\ge6\) forces \(m\ge n-1\) or larger. All three circuits use the corresponding open segments either in full or not at all.
* Keep \(d+\sum w'+1-\eta\le3\), where \(\eta\) indicates that the outgoing socket of the closing turn at v towards i is counted thick. Indeed i is P. The other seam endpoints in the fixed section are nonthick. As before if \(j\le s\) only the open segment from s to v needs the inventory. Otherwise use s to j and j to v.

The count gives 1,365 candidates from the middle and shorter-suffix misses. All five that also allow a miss on the longer suffix require the shorter suffix to be a TPP triangle. The grouping excludes it.

## No old t, with an additional wide row

Suppose the longer suffix contains V, u or H. There is a full interval. To miss requires a t pivot, \(w=0\), and no positive bonus. The closing seam at this P pivot needs a counted thick socket at v. In particular v is T or its first exit has turn V. The u exits being tested at R6 **leave on nonthick sockets**. The first minimum is one above a power.

With V at v the second exit has H. Then even a t pivot on the shorter suffix contributes slack at least minus two in total, since the closing seam would be nonthick at both ends. Without a t that suffix also hits by its H interval. Thus v must be T.

With T at v, suppose first the shorter suffix has no t. If it has V, u or H too, or a k pivot, it fills and hits. In the k case the additional unit switch at T fills the gaps of k. With two T's it also fills and hits. Otherwise it is a single T and positive turns, with a possible nonordinary X pivot. On the longer circuit each seam had exactly one thick end. Therefore the shorter suffix cannot have an interior positive site right after an unchanged positive pivot j, unless a thick end intervenes.

Here is the check for the changed pivot. If the old j turn was positive, its outgoing socket on the path was nonthick, so the next site must present a thick incoming socket. This would give a further T, V or u strictly inside the shorter suffix. If the old j turn was negative, T cannot have the chord to v, and V becomes H. If j was u, the only way the next site can be positive with both sockets nonthick is for the old outgoing socket at j to be 2. Its forward turn then uses 2, hence u or k. The remaining possibility of a thick outgoing socket at a site being followed immediately by v would be a digon, already excluded. This proves that the shorter suffix needs a t pivot as well.

Let \(D_i,D_j\) be the powers just below the two minima. The shorter suffix with t has a full interval from its T and t. To miss it must likewise have its minimum one above the power. The two pivots are P. In the longer suffix the old turn at j is p. Thus \(D_i>D_j\) by the positive extra portion and the one-unit change at j, and \(D_j\ge8\) because the shorter suffix starts with t and has at least three sites. The middle lower price is \(D_i-D_j+5\) or \(D_i-D_j+6\), just as in the original proof. With T and t its interval is full and the slack is at least minus six. Its minimum is at least thirteen and is five or six modulo eight. The next power is attained.

## Return to the old pure tail

When none of V, u, H occurs, e and g can be read as b and a on the longer circuit. A k pivot can be read as d for the pure P,X tests. In particular two t's fill the interval, and one t plus one of these X rows also works by the cited tests. With T and a k pivot there is a full interval by T and k, with nonnegative bonus at k. With T but no other new row, use the old argument, with the changed-pivot check just given when a t pivot forces \(w=0\). The alternative of one T and otherwise p's needs no R6 turn. Thus there is no surviving T terminal.

Without T, the lone-X exceptional suffix with a single b and the other turns p could have length five. This cannot be due to e. At length five take 8 there and 2 at all four p's. Row a never gives a lone-X miss at the tested lengths and the same holds for d. Consequently none of the three additional site types is present on a surviving longer suffix. In particular, neither permission needed on a new bad exit has a new-type site at its remote end. For an earlier bad-exit pivot outside the good tail, the previous charge and group tests apply, using the full interval if V, u or H occurs. In the one-t case with no group or negative row and no u or H one again uses e,g,k as b,a,d respectively. All possible extra pivots are therefore removed, and the [final pure-tail contradiction](covered_mixed.md#the-two-other-exits) is unchanged.

The [reversal and hole argument](covered_mixed_holes.md#keeping-the-holes-behind-the-endpoint) now applies. All new sites and groups have a legal pair to distinct neighbors after any one hole. For the linear uncovered consequence the only new partial sites are R4 and R6. In either one the nonsockets induce a path on four vertices, so every nonempty subset containing no socket has deficit at least three. Both sites are 2-connected and have at most five sockets, as required.

The [checker](check_covered_r46.py) uses the preceding mixed checker in the same directory. The [receipt](check_covered_r46.txt) records the packet and three-circuit counts. This is an extension under the stated exterior incidence conditions. It leaves out R2 and arbitrary triangle-to-triangle seams.
