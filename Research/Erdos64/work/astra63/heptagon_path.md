# Heptagon factors, also with two missing sockets

**Theorem.** Take a nonempty finite collection of disjoint seven-cycles. Join them by unit edges at different sockets, one at every vertex with at most two exceptions in total. Assume these seams go between different cycles and there is at most one seam between each two cycles. The resulting graph contains a simple cycle of length a power of two.

In particular, a subcubic graph of girth at least seven with a spanning seven-cycle factor and at most two bivalent vertices, all others cubic, has a dyadic cycle. An internal seam would close an arc of length at most three. Two parallel seams have turns of distances d and e on their two cycles. With \(d+e\le4\) they make a cycle of length at most six, while \(d+e=5\) or 6 has a price eight by the table below. Thus in the absence of a dyadic the hypotheses hold.

The proof has no threshold and uses no order minimum. The turns here differ from the [mixed triangle and pentagon argument](mixed_factor.md). In particular a prescribed periodic choice of the next turn will suffice, with one change if there is a missing socket.

## Arithmetic on a circuit

Use the heptagons as sites and the seams as edges in a simple quotient. A simple quotient circuit lifts by independently choosing an arc at every site between the entering and leaving sockets. No site is used twice. With one outgoing seam counted on each turn, the prices for socket distances one, two and three are
\[
                   1:\{2,7\},\qquad 2:\{3,6\},\qquad 3:\{4,5\}.
\]
For a circuit of h sites let q be the number of turns at distance three minus the number at distance one. The extreme prices are
\[
                        L=3h+q,\qquad U=6h-q .
\]
Two turns at distance three and one at distance two suffice to fill this interval. The first two allow increases of zero through two, the third extends through five, and each other increase is at most five.

If this full interval misses a dyadic and \(q\le2\), necessarily
\[
                   q=2,\qquad 3h+1=D=4^k .                        \tag{1}
\]
Indeed for the power D just below L, \(U<2D\) gives \(2(L-D)<3q\). For \(q=1\) this gives \(D=3h\), impossible. For \(q=2\) the possibilities are \(3h\) and \(3h+1\), the latter requiring an even exponent. The argument concerns circuits with at least three sites.

## Continuing a path

Suppose there is no dyadic. Start at a site with a missing socket if one exists, otherwise anywhere, and take any seam. Extend a simple directed path one site at a time. At the terminal site with a given incoming socket, try the two sockets at prescribed distance d, giving two exits when neither is missing. The prescription for successive turns, starting at the second site, is the repeating word 123.

There is at most one missing socket off the starting site. If it blocks an indicated exit, take the other one when it goes to an unvisited site. If it returns to the path, try the two exits at distance t instead. On using this alternative, continue thereafter with a new repeating word starting at the next site.

| Original d | Substitute t | New repeating word |
|---:|---:|---:|
| 1 | 2 | 132 |
| 2 | 3 | 213 |
| 3 | 2 | 312 |

The following two claims prove that a path can be extended indefinitely, a contradiction.

* When both exits at the prescribed distance are present, they cannot both return to earlier sites.
* At the possible change, the one remaining prescribed exit and both substitutes cannot all return to earlier sites.

Here a return by an unused seam reaches a **pivot** r steps back on the path, where \(r\ge2\). Different exits have different pivots. At a pivot use the term forward turn for the distance from the returning seam to the original departing seam there. Write e for this distance. A return tests a simple suffix circuit whose turns are e followed by the last r prescribed turns including the one now tried. For an alternative exit, include the substitution in this word.

For two returns at distances \(r>s\), the middle circuit uses the earlier pivot's forward turn, the \(r-s-1\) old turns strictly between the pivots, the later pivot's **backward** turn g to its original entering seam and the distance between the two exit sockets at the terminal. The backward turn is constrained. Normalize the original outgoing site of that pivot to position 0 and the incoming to the old distance b around its heptagon by reflection. If its forward distance is f, then its returning socket is \(f\) or \(7-f\), excluding b. The distance from that socket to b gives g.

## Why only short returns need inspection

In each of the four allowed histories (no change or one of three changes), erasing all twos leaves alternating ones and threes. Thus every segment has absolute imbalance at most one. Every eight consecutive letters contain at least two of **each** letter. For the latter, the only nonperiodic windows to check are the eight possible positions of the substitution within a window, for each of the three changes.

For \(r\ge8\), the suffix therefore has a full interval with \(q\le2\). A missed power forces \(D=3r+4\) as in (1), hence \(D\ge64,\ r\ge20\). If a second exit returns at \(s<r\), then either \(s\le7\) or \(S=3s+4\) is another power of four and \(S\le D/4\). In either case the middle circuit has at least eight old internal turns. Its interval is full and its absolute imbalance at most four. For \(h'=r-s+2\) the value \(3h'\) is \(D+2-3s\), between \(D-19\) and \(D-4\) in the short case, and \(D-S+6\) in the other. Consequently
\[
                    3h'+4\le D,\qquad 6h'-4\ge D .
\]
The middle circuit hits D, even when one exit was a substitute and the other was not. Thus two different returns with the larger distance at least eight are impossible.

## The short returns

These small tables use only the three two-element price sets. Extend a history periodically **backwards** if it starts too late to supply all seven letters of the table. A nonexistent pivot is simply unavailable. When d is the prescribed turn, the possible short returns are as follows. An entry in the last columns gives the allowed forward turns e, not the backward turns.

| Last seven letters ending with d | \(r=2\) | \(r=4\) |
|---|---|---|
| 1231231, 2231231 | 2 | 2 |
| 2312312, 3122312 | 1,3 | 1 |
| 3123123, 1223123 | 1 | 3 |
| 2312321 | 1,3 | 1 |
| 3123213, 3213213, 2313213 | 2 | 3 |
| 1232132, 2132132, 3132132 | 1 | 1 |
| 2321321, 1321321, 1231321 | 1,3 | 2 |
| 3123132 | 1 | 3 |
| 1231223 | 1 | 1 |
| 2312231 | 2 | 1 |

No other distance from two through seven works. To obtain the table, test the corresponding last r letters plus e for each of the three e values. For a row with two returns, take the entries at \(r=4\) for e and \(r=2\) for f. The middle circuit has four letters, namely e, the fourth letter from the end of the word, the backward distance g computed with b the third letter from the end, and the mutual distance of the prescribed exits. Sorting these four letters, the possibilities are
\[
        1111,\ 1113,\ 1122,\ 1123,\ 1222,\ 1223,\ 1233,\ 1333,\ 2333.
\]
All hit eight or sixteen. This proves the first claim.

When a change is tried, use the original repeating 123 history up to the preceding turn, and append t for the substitute return.

| Original d | t | Substitute short returns \((r,e)\) |
|---:|---:|---|
| 1 | 2 | \((2,1),(4,1)\) |
| 2 | 3 | \((2,2),(3,1),(4,3)\) |
| 3 | 2 | \((2,2),(4,1)\) |

For d equal to one or three the three supposed returns have only two possible distances. For d equal to two the two substitute exits can miss their middle test only at distances three and two, with forward turns one and two respectively. Indeed take any two rows of the list of three options for that t, and apply the backward-turn rule and the mutual terminal distance one. For distances three and two the middle turns are \(1,g,1\), forcing \(g=2\) since the old distance at that nearer pivot was three. The remaining original exit must return at distance four, with forward turn one. Its middle circuit with the substitute at distance two has turns \(1,2,2,j\), where \(j=1\) or 2. Both hit sixteen. This proves the second claim and finishes the argument.

The [finite control](check_heptagon_path.py) and [receipt](check_heptagon_path.txt) check the short tables, including all socket orientations at the nearer pivot, the periodic window statements and the elementary girth reduction. The proof of the long-return step is written, and no result here has a Lean replay. The theorem does not assume that all seven-cycles of the host are disjoint. It needs the designated disjoint factor and the seam condition or the stated girth.
