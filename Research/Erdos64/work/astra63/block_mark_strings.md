# The rooted block charge on strings and on small suppressed graphs

31 December 2026 UTC. We use the symbols, masks and three charges of [marked block payment](marked_block_payment.md#2-the-profile-of-one-nonbridge-block). The string bound is a finite-state calculation with a complete closure check. The theta and three-site cases further use the finite rooted search described below. No minimum-order comparison enters.

## 1. A string of arbitrary length

Let n consecutive sites of a simple path carry the symbols in the table, subject just to the pair exclusions on the intervening path segments. Write w for their total score, and l,r each zero or one according as the first and last symbol, respectively, have positive score. Use both counts even for a single site. Then
\[
                           n+2w\le4+l+r .                      \tag{1}
\]
In particular if \(w>0\), the string has at most three sites, and w can be charged at one unit per **distinct** positively marked end site. Indeed at length four, (1) permits one only with both ends positive. The middle sites adjacent to positive symbols cannot have any score-zero symbol, since each such mask contains a value one below a member of \(\mathcal D\). Nor can either be positive by the direct distance-two test. So both are negative. At three sites one needs at least one positive end by (1); a score of two is impossible. The two-site case with just one positive site and a zero is prohibited by the same adjacency rule. A positive three-site string needs two adjacent positive symbols and one of score minus one, since an isolated positive symbol is incompatible with a neighboring zero.

Here is a finite certificate for (1). A state has a mask U of forbidden values for the next symbol and an upper bound p for the accumulated value \(n+2w-l\). For a symbol of mask D and score v define
\[
       R(D)=\{q-1-d:q\in\mathcal D,\ d\in D,\ d<q\}.
\]
Begin with \((R(D),1+2v-[v=1])\). A symbol may be added if \(D\cap U=\varnothing\), whereupon the new state is
\[
       \big(\{x-1:x\in U,\ x>0\}\cup R(D),\ p+1+2v\big).
\]
For each initial value and each extension require that subtracting \([v=1]\) gives at most four. It is enough to cover a state by one with smaller forbidden set and at least as large an upper bound. The [table checker](check_mark_word.py) exhibits and verifies a closed list of 24 states. The masks in hexadecimal and all totals are in [the receipt](check_mark_word.txt). There are 14 initial symbols and 74 allowed extensions of listed states; each initial and successor state is checked for the terminal inequality and for coverage by the list. This proves (1) by induction. The procedure does not test a length bound as a substitute for closure.

## 2. Few high sites or long subdivisions

For a finite simple 2-connected block K write h for its number of sites of degree at least three and b for its bivalents. If \(h>0\), suppress all its bivalents, producing e links. The graph has no loop, since its attachment would be a cut vertex, and \(h\ge2\). Multiple links are retained individually. Their interiors are the strings in §1. In a test first cut each string at roots in its interior, omitting those roots. Ignore any empty strings. Directly marked sites are those with the symbol of score one.

At an ordinary high site at most one string incidence can have a direct mark next to it. Two give a prohibited distance two. With a single exceptional root, no direct site may be adjacent to the root by \(\mathcal H\), and the same estimate holds at all other high sites. In the ordinary test a bivalent root that cut a string can have at most one such neighbor by the distance-two rule. Thus in both single-root tests the total w over the sites bearing symbols is at most \(h+1\). In the test with possibly many exceptional roots R, a direct end charged to an exceptional high or a cutting root contributes to c, so
\[
                            w\le h+c .
\]
Here we use the distinct-end charge in §1, choosing one of its two incidences for a one-site positive string. Hence \(\xi_*(K)=0\) whenever \(h\le16\).

For a bivalent root of the ordinary test one may instead insert an unmarked symbol of score minus two there and use the uncut strings. With the other root choices in the ordinary test no insertion is needed. Summing (1) gives
\[
                   b+2(w-2)\le4e+h
\]
since the two incidences of a one-site string at different high sites are permitted in the endpoint sum. If \(\xi_0(K)>0\), this requires \(b\le4e+h+6\). At a single exceptional root, splitting off its position as needed gives \(b-1+2w\le4(e+1)+h\). At multiple roots, \(b-|R|+2w\le4(e+|R|)+h+2c\). This last estimate counts each end at an exceptional site, at most twice per site in c. In particular
\[
          \xi(K)\le\min\{b+2,h+3\},\qquad
          \xi(K)>0\ \Longrightarrow\
                   |K|\le 4e+2h+6\le16\,{\rm rank}(K)-10,     \tag{2}
\]
since \(e=h+{\rm rank}(K)-1\) and \(h\le2\,{\rm rank}(K)-2\) at minimum suppressed degree three. The rank here is the binary cycle rank.

When \(h=0\) the block is a cycle. In a single-root test use the remaining path in (1), obtaining \(w\le-2\) once the cycle has order at least 11. At any positive number of roots the remaining strings charge their positive score only to direct neighbors of roots, counted in c. Thus the multi-root test is automatic. The small cycles are covered by the finite check in [the block note](marked_block_payment.md).

## 3. Any number of parallel branches on at most three high sites

We claim **every** such block has zero charge if \(h\le3\), with no restriction on the order or degree of its high sites. This uses the finite check below. There is no block with \(h=1\), and §2 already covers cycles. The many-root test is automatic. For the single-root tests fix a failing assignment, if one exists.

Within any parallel class of high-to-high paths, **at most one** strand avoiding the root internally can have positive score. Indeed a positive string either has a direct mark at both ends, including the one-site case, or has exactly one direct marked end and three interior sites as in §1. If a high endpoint itself is exceptional it cannot see any direct mark. Otherwise the occupancy there is at most one. So two positive strands would have to be of the latter form and have lengths four each. This gives an octagon, impossible.

If \(h=2\), retain three paths. While the class size exceeds three, discard a strand with no internal root and nonpositive score. This preserves both high degrees above two, and preserves 2-connectivity. A single strand with no internal positions costs zero and may likewise be removed. In an ordinary failure the score cannot decrease and the root mask cannot grow, so the failure persists. In the exceptional test the excluded distances still remain absent. The reduced graph has order at most 22 by (2).

If \(h=3\), the underlying simple graph on the high sites is a triangle by 2-connectivity. Similarly reduce every parallel class to size at most two. For any class of size at least three the deletion keeps degrees at least three since both endpoints have a further neighbor. The same exclusions persist. At most one class is a singleton by minimum high degree three. Thus e is five or six, and order is at most \(4e+12\le36\).

In fact in all these reduced tests each length is at most 17. In the ordinary case insert an unmarked negative symbol at any internal bivalent root. The resulting score is at least minus three. If a string of n sites has a of its end incidences directly marked, the other strings have total score at most \(h-a\) by the end charges and occupancy. Thus (1) gives \(n\le4+a+6+2(h-a)\le16\). In the exceptional case a string split at the root has no directly marked neighbor at either new end. Its score is at least \(1-(h-a)\), so \(n-1\le8+a-2+2(h-a)\). For any other string the same \(h-a\) estimate still bounds the complementary score, since the split string charges only its high ends. This proves the length restriction also in the exceptional case.

The [enumeration](check_mark_skeletons.py) uses all lengths one through 17 satisfying these size bounds. Within each class the multiset of lengths suffices, by interchange of the paths. Every pair in a class must have nondyadic sum, also excluding two unit links. In the triangle case every choice of one path on each of the three sides must have nondyadic total. These are all the simple cycle types. The classes themselves can be ordered by symmetry of the triangle. Supply their literal subdivisions, with no further simplification, to the [same rooted checker](block_mark_transfer.c). For example:

~~~sh
cc -O3 -DLARGE block_mark_transfer.c -o block_large
python -B check_mark_skeletons.py ./block_large
~~~

The [receipt](check_mark_skeletons.txt) counts 194 two-site blocks and 34,450 three-site blocks. It includes 6,768 and 2,057,346 rooted tests, respectively, all passing. These are finite calculations using the same low-site and exceptional-root conventions as the ordinary block search.

Consequently (1) of [the transfer](marked_block_payment.md) can count only blocks with at least four sites of degree at least three. In particular a sparse family of exceptional high sites cannot support unbounded incidence pressure by hanging an arbitrary number of theta graphs at them.
