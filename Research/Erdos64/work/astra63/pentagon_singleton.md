# Pentagon coverage with one uncovered vertex

**Theorem.** Let H be a nonempty finite simple triangle-free cubic graph. If all but at most one vertex lie on pentagons, then H has a simple cycle whose length is a power of two.

Use [pentagon coverage](pentagon_coverage.md), including its notation and price tests. Suppose a counterexample exists. There is exactly one uncovered vertex U. The same maximal disjoint family construction partitions the other vertices into P and X. Indeed neither additional site of an ear can be U, since that ear belongs to a pentagon. Keep U as a singleton with three seams. Use the component containing U. Nothing else requires connectivity of the original graph.

No two seams from U reach the same piece. At the other end a G or A would make a triangle, a T, B or C gives a square, and a D gives an octagon. Thus U has three distinct neighbors. The previous parallel and loop restrictions still apply at all other pieces.

## Additional cost tests

A quotient circuit through U has the same interpretation as before, with a zero internal turn at U. A physical cycle uses the two seams at U and visits U only once. If \(h\) counts **all** sites of the circuit, including U, and \(t,a,b,c,d\) count T,A,B,C,D turns as before, then the minimum and maximum are
\[
          l=2h-1+t+b+c+2d,\qquad
          u=5h-4-t+a+2b+c+2d.
\]
All choices at different nonsingleton pieces are independent. Call a circuit a hit if one choice gives a dyadic.

We need the following tests when every X turn is A or B.

1. At \(t\ge2,\ h\ge3t\) the circuit is a hit. Two unit increments fill the interval, and \(u-2l=h-2-3t+a\ge-2\).
2. At \(t=1\), orders four, five and six are hits. With a B the circuit is always a hit. With any X, the only possible misses are a single A and \(h=3\) or \(7\).
3. At \(t=0\) with at least two X's, the only possible misses are \(h=3\) with one A and one B, or \(h=6\) with no B.
4. At \(t=2\) with at most one X, or at \(t=2,\ h\le5\) with any number of X's, a miss requires \(h=4\). At \(t=3\) with no X or with just one A, a miss likewise requires \(h=4\). For \(h=5,6\) and \(t=2\), even a single X of **any** type gives a hit. We also use the specific words
\[
              U T T C G G G,\qquad U B C,\qquad U B G G G G,
              \qquad U T T T G G,\qquad U T T T T G,
\]
all of which hit.

Here is the arithmetic. The one-T case with a B has a full interval and margin \(h-5+a\). With a single A after suppressing other A's to G, its only possible hole is \(2h+2\). If that is a power then its double is at most \(5h-4\) from \(h=8\) on. For zero T with two or more X's, two B's give a full interval with margin \(h-2+a\). Otherwise retain AA or AB, using G at any further A. The potential missing even prices for AA are \(2h\) and \(2h+4\), and for AB just \(2h+2\), by the increment lists in the coverage proof. Doubling a missed power fits through the retained maximum for \(h\ge10\). Test 1 covers the large orders of test 4. For the remaining small orders use the exact sums of the displayed menus of the coverage proof, adding one for each seam. The [checker](check_pentagon_singleton.py) replays these finite cases, including all counts of A and B through order ten for the stated tests. The exceptions in test 4 have been restricted deliberately. For example \(UTTTBGG\) does miss, but this word is not one of the required hits.

## Start at U on a specified edge

Prescribe **any** seam leaving U. Among simple quotient paths \(x_0=U,x_1,\ldots,x_m=v\) beginning with that seam, take a longest one subject to the same internal rules as before. Each internal X turn is A or B, and the indices of any two internal T turns differ by at least four. Among ties minimize the number of T turns. Let \(s\) be the last such index when it exists. Every good exit goes back to the path, and \(m\ge2\), since immediately after U at least one good exit avoids U.

For a pivot at positive index all suffix tests in [the coverage proof](pentagon_coverage.md#the-path-and-good-exits) apply unchanged. A middle cycle between positive pivots also avoids U. The rotation at a positive pivot preserves the prescribed first seam, including when that pivot has index one. In particular, if the terminal has no seam to U the coverage proof already gives a contradiction. In the case analysis below a return to U always closes the full rooted path with \(h=m+1\).

We show that a surviving path forces a specific square:
\[
                     U,\ x_1,\ x_2,\ v,\ U.                         \tag{1}
\]
Its turn at \(x_1\) is good and its two turns at \(x_2\) and \(v\) are T. In particular \(x_2\) and \(v\) are P sites. The square is an intermediate obstruction, not by itself a price contradiction.

## The terminal cannot be X

If there are two different positive good pivots other than the predecessor, the original argument for an X terminal applies. Arrival at socket 1 provides these, since there are four B exits, none can return to the predecessor, at most one goes to U, and multiplicity is at most two. At an outer arrival there are two good exits, A and B, with distinct neighbors. The B cannot go to the predecessor. If the A does, the predecessor is X. Unless the B goes to U the old proof closes the B suffix with two X's. Thus we need only handle a good exit to U.

If at least two old T turns occur, their count r gives \(h\ge4r-1\), enough for test 1. With just one old T and a B at v on the full circuit, test 2 applies.

If the other good exit is the parallel return to the predecessor, the return to U has type B. We are reduced to zero T and at least two X's. By test 3 the only possible miss is \(h=3\) with A at the predecessor. The two seams to the predecessor use a D pair there. Switching the last path seam to the other one changes the predecessor turn from A to C, by the X table. At v both choices pair with socket 1, leaving type B, and \(UBC\) hits.

In the remaining case denote the other good pivot by q, \(1\le q\le m-2\). With no old T, the suffix at q must have just v as its X and the forward turn at q must be G, by the old price tests. Its backward turn is then T. The middle cycle from U to q and v has one T and a B at v, since the two outer-arrival exits at v have type B together. This is a hit.

With one old T, test 2 and \(h\ge4\) require \(h=7\) with just the one A at v. Thus the exit to q is B and all intermediate sites are P. If \(q<s\), the old suffix test with an X leaves only \(q=4,\ s=5\), the three-site two-T exception. The middle cycle with U then has six sites with B at v and zero or one T, a hit. If \(q>s\), its forward turn is G by the one-T-with-X test on its suffix. Its backward turn is T, so the middle circuit has U, B at v, and two T's including s. Orders four, five and six all hit here, including \(UTTB\) at four. If \(q=s\), a backward T gives one T with U and B. A good backward turn permits the rotation at q with good turns there and at v, removing s and violating the tie-break. This eliminates X.

## A P terminal with a good return to U

Name the exit sockets \(A',B',C',D'\) in cyclic order after the incoming socket, reversing if necessary so \(A'\) goes to U. Thus \(A',D'\) are good exits and \(B',C'\) are bad.

Here is a useful observation whenever both bad exits are known to lead to positive pivots with no old T strictly inside their suffixes. Neither can lead to the predecessor by the T parallel restriction. They cannot share a pivot either. Such a pivot would be X by the parallel test for \(B',C'\), hence give a single T with X on either suffix. So one pivot is at most \(m-3\). Its forward turn cannot be T, since two T turns work from four sites on when all X turns are A or B. With just one T an X is impossible on this suffix, so it is pure P with a good forward turn. Thus the other suffix is pure P as well and its forward turn is also good by the two-T test. In particular the predecessor is P and the remaining exit \(D'\) cannot be a parallel return to it or to either bad pivot.

Suppose first there is no old T. The two bad extensions are legal at a new site, so the observation applies. Let j be the pivot of \(C'\). Its backward turn is T, since its forward and original turns are good. The middle cycle on \(U,\ldots,x_j,v\) has two T turns including that at v. If the full return circuit has order at least seven, it has at most one X by test 3. Otherwise the middle cycle has at most five sites. In either case test 4 gives \(j=2\), proving (1).

Suppose there are old T turns. The full circuit again has at most one by test 1, and thus exactly one at s. The terminal cannot have \(m=2\), because the positive predecessor in that case would be a P with its T at s and could not receive the second good exit in parallel. By test 2 now \(h\ge7\). All intermediate sites are P except possibly one X of type A and then \(h=7\). The \(D'\) exit cannot return to the predecessor. That would require this X at the predecessor. Switching the last seam would make T at v and C at that X, giving the hit \(UTTCGGG\).

Let \(1\le q\le m-2\) be the pivot of \(D'\). We show \(q=2\).

* If \(q<s\), the positive suffix at q has only P sites and its forward turn is good. Indeed a second T would work, and a single T with an X would work. Thus q has a backward T. The middle cycle with U has two T's and at most one A, giving \(q=2\) by test 4.
* If \(q=s\), a good backward turn violates the tie-break by rotation at q. The backward T gives the same two-T test and \(q=2\).
* If \(q>s\), the middle cycle has T at s and v and possibly a third at q. With three T's any X on it is an internal A. With two T's an X at q could have any new turn, but in that event the middle cycle has at most six sites. Test 4 therefore gives \(q=2\) again.

Only \(s=1,\ q=2\) could fail to provide (1) here. In this case the bad extensions are legal and their pivots are positive, so the initial observation applies. Let j be the \(C'\) pivot. If \(j>2\), its backward T gives the middle cycle \(U,\ldots,x_j,v\) three T's including s and v, with at most one internal A. Its order is at least five, a hit. Thus \(j=1\), since the \(D'\) pivot at two is different from the two bad pivots. The \(B'\) pivot k is greater than two and has a backward T. On the pure P cycle from q to k and v, there are two or three T turns, including those at k and v. Its order \(k-q+2=k\) must be three. But the cycle from \(j=1\) to \(k=3\) and v is now a pure P square. Thus \(s=1\) is impossible, and (1) follows.

## A P terminal with a bad return to U

Both good exits now go to positive pivots, so [the good-exit analysis](pentagon_coverage.md#the-two-good-exits-at-a-p-terminal) applies, including the exclusion of a parallel return to the predecessor. Write the pivots \(1\le p<q\le m-2\), naming their exits \(A',D'\) respectively. We have \(p\ge s\) and \(m-s\ge4\) when s exists. The predecessor is P. Either everything from p to v is P with \(m-p\ge7\), or
\[
         q=p+1,\quad x_p\text{ is X},\quad
         x_q,\ldots,v\text{ are P},\quad
         \text{the backward turn at q is T}.                       \tag{2}
\]
All comparisons and any rotation leading to these facts occur at positive pivots.

In fact no old T can occur. With \(r\ge1\) of them the return to U has \(t=r+1\), \(h\ge4r+2\), and every X turn on it is still good. Thus \(h\ge3t\) and test 1 applies. The other bad exit must go to a positive pivot j. It cannot go to the predecessor. The positive suffix there is pure P with good forward turn, by the two-T test with a P predecessor and the one-T test with an X. This makes j distinct from both good pivots and gives T at j backward.

In case (2), \(j>q\). The full return to U has one T and an X, so test 2 forces order seven and only one X, of type A. If \(B'\) leads to j the last exception argument in the coverage proof applies without U. Namely \(q,\ldots,j,v\) gives an all-T triangle and then \(x_p,x_q,x_j,v\) hits. Thus \(B'\) leads to U. The cycle \(U,\ldots,x_q,v\) has two T's at q and v, and one A. Test 4 forces \(q=2\), giving (1).

In the pure P suffix case the whole path after U is pure P, since the return to U has just one T and at least nine sites. The \(A',D'\) middle cycle is either good at both pivots or an all-T triangle. In the former case, if \(C'\) has the positive pivot j, the \(A',C'\) middle cycle has two T's as in the coverage proof. Thus \(C'\) leads to U. The backward turn at p is T since its forward and original turns are good. So \(U,\ldots,x_p,v\) has two T's and forces \(p=2\). In the all-T triangle case the \(B'\) pivot cannot be the positive j, since the \(B',D'\) middle cycle would be a second all-T triangle sharing the seam at q, yielding a pure P square. Hence \(B'\) leads to U. The backward T at q now gives two T's on \(U,\ldots,x_q,v\), forcing \(q=2\). This proves (1) in all cases.

## The three starting seams

For each of the three neighbors of U choose one path as above. Put an arrow \(a\to c\) on these three neighbors if the chosen path starting with \(x_1=a\) supplies (1) with \(v=c\). Record \(b=x_2\) as its middle site. The target c and the middle b are both P sites. Every source is good at the turn from U to its middle, while each target has type T from that middle to U.

There cannot be two opposite arrows. Both endpoints would be P and a common middle would require a turn at an endpoint to be both G and T, since parallel P seams are excluded. Different middles would give a pure P square through both endpoints. Thus the arrows form a directed three-cycle, and in particular all three neighbors of U are P sites.

If two arrows have their middle sites outside these three neighbors, take them consecutively in directed order, say \(a\to c\to d\) with middle sites \(b,b'\). They are distinct since otherwise the shared neighbor c uses the same incidence toward a middle both as G and as T with U. Now
\[
                      U,a,b,c,b',d,U
\]
is a simple quotient circuit. At \(b,b',d\) it has T, at a it has G, and at c it has either turn. The six-site tests give 16 in either case.

Otherwise at least two arrows use a middle among the three neighbors, necessarily the third neighbor not on that arrow. The three neighbors then span a triangle. Fix an arrow \(a\to c\) with middle b in the triangle. Return to its original path. It starts \(U,a,b\), ends at c and has \(m\ge4\) because b is an earlier pivot other than the predecessor. The turns of its square at \(a,b,c\) are \(G,T,T\).

The pure P triangle \(a,b,c\) has a T at b. With one or two T turns it would be a hit, so all three are T. At c label the socket to U by 0 and the socket to b by 3, choosing the orientation. The socket to a must be 1, the only other diagonal to 3. The incoming socket at c is neither of these three, since the path has distinct sites and \(m\ge4\).

* If the incoming socket is 4, the return to U is good and the return to a is bad. Close just the positive suffix from \(a=x_1\) to c. Both end turns are T. There is at most one old T on the whole path by the good-return argument, and none at a. With no old T the two-T test works at \(m\ge4\), all X turns being original good ones. With one old T we have \(m\ge6\) and at most one internal X of type A. The three-T interval hits for \(m\ge7\) by the ordinary margin, and at six sites 16 is available with or without the A.
* If the incoming socket is 2, the return to U is bad. Both good exits go to positive pivots \(p=1,q=2\). We are in the pure P suffix case above, with no old T. In order after 2 the four exits are \(1,0,4,3\), so \(B'\) leads to U and \(C'\) to some \(j>2\). The \(A',C'\) middle cycle has T at a by the triangle, T at c by diagonality, and T at j by its good original and forward turns. It has \(j+1\ge4\) sites, all P. This is a hit.

Both choices are impossible. This proves the theorem.

## Controls

Run [check_pentagon_singleton.py](check_pentagon_singleton.py) with Python 3.10 or later and assertions enabled.

~~~sh
python -B check_pentagon_singleton.py
~~~

The [receipt](check_pentagon_singleton.txt) gives the physical pair checks, allowed parallel types, small-order menu verification and the three-arrow incidence checks. Only five sites and seven sites are needed for the internal path enumerations. The arrow check labels up to three possible exterior middle sites and tests every coincidence once the turn restrictions have been imposed. The decomposition, anchored optimization, suffix comparisons and last triangle are written arguments. No finite graph census or formal verification is invoked.
