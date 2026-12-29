# Diagonal pentagon contacts to chains of triangles

29 December 2026 UTC. Finite proof with small [arithmetic checks](check_diagonal_chains.py). This treats a family with arbitrarily many triangles having just one pentagon contact. Its through prices differ from the [three-port theorem](three_port_links.md). No comparison with a smaller graph is needed.

**Theorem.** In a simple graph take a nonempty finite collection of disjoint pentagons. Label some sockets long, no two adjacent on any pentagon. Pair the other sockets by direct edges outside the pentagons. Cover the long sockets by disjoint parts of these two kinds.

1. A pair offering paths of lengths five, six and seven.
2. A cyclic list of at least three sockets with one private triangle for each socket. Its socket joins the triangle by a seam. Each triangle joins each of its two neighbors in the list by a seam, and its three seams use distinct vertices of the triangle.

The interiors of different parts avoid one another and all pentagons. Options for a single pair may overlap. Then some simple cycle has length \(4,8,16,\ldots\).

**Application.** In a cubic graph with a triangle and pentagon factor containing pentagons, suppose the seams from each pentagon to triangles are pairwise nonadjacent and every triangle meeting a pentagon has just one such seam. In the graph of mutual seams among those triangles, suppose each path component has even order. Then a dyadic is forced. Match alternate pairs on each such path, obtaining the first kind above. Cycle components can have either parity. Triangles with no pentagon seam impose no condition. Parallel projected connections between pentagons are allowed.

## 1. Long connections and ordinary sums

Suppose no dyadic occurs. The sites of our multigraph Q are the pentagons. Retain the direct links and a long link for each long pair or each adjacent pair in a cyclic list. Each long link uses its designated socket at either end. On a cyclic list, two consecutive links share the triangle at their common socket. We will never price them independently. The price of any one long link ranges from five through seven by choosing both triangle arcs independently along it.

Write
\[
                       A=\{2,5\},\quad D=\{3,4\},\quad T=\{2,3\}.
\]
For the two arcs at adjacent or diagonal sockets use A or D respectively, including one outgoing unit. Charge two extra T per long link, so that one unit plus two T gives the stated lengths. On a simple circuit of h distinct pentagons with q diagonal turns and x extra T the sum is
\[
       [0,x+q]+3[0,h-q]+L,\qquad
       L=2h+2x+q,\qquad R=5h+3x-q,\qquad R-2L=w-3q,\qquad w=h-x.
\]
Here R is the maximum. This uses distinct sockets at each site. The choices are simultaneous since different long links then involve different triangles. The sum is full when \(x+q\ge2\). When a full interval at minimum \(L\ge4\) misses, the power P strictly preceding L satisfies
\[
                         2(L-P)<2L-R .                         \tag{1}
\]

* There is no loop. A direct diagonal gives four. A long loop gives eight. Two direct parallel edges are impossible by summing at \(h=2\), as are two long ones with distinct sockets at both ends, giving 16. A direct and long pair is allowed for now.
* At \(x=0\) two D turns always hit, and three hit for \(h\ge4\). Every four-site circuit hits. One D hits at \(h=3,4,6,7\). At \(x=2,\ h\ge3,\ q\le3\) the only possible miss is \(h=5,\ q=3\). All follow by checking through eight and then using (1).
* Two direct all-D triangles cannot share a vertex. If they share an edge their outside square hits. Otherwise match the four sockets on the common pentagon by the two unit arcs available after deleting the fifth socket. These connect across the two diagonal pairs. Using both arcs, the six direct links and four length-two turns gives one simple cycle of length 16.

If a circuit uses the **same long socket** twice at one site u, its incoming and outgoing long links are distinct and use the two different neighbors of the same triangle in a cyclic list. Bypass the pentagon at u, joining the two neighbors via that triangle. Three consecutive triangles now have three independent choices of one or two internal edges. The connecting path has length one plus three T instead of two long links with a turn at u. Thus subtract one from both h and x, omit the turn at u, and keep w unchanged. We use this only with at most one such coincidence on a given circuit. Every other triangle used then belongs to a distinct socket. This operation is also valid when just two other pentagons remain.

## 2. The path rules

Choose a longest oriented simple path \(z_0,\ldots,z_m=v\) in Q, minimizing the number of D turns among ties. The path remembers the actual chosen links. Every A is allowed. A D at s requires one of the following permissions. A reference to a turn uses the actual sockets.

* **Long run.** The seven immediately preceding edges are direct and the six intermediate turns are A.
* **Three-site section.** For \(p=s-2\), the edge entering p is long, the next two edges along the path are direct, and both old turns at p and \(p+1\) are A. A direct link between p and s closes an all-A triangle with these two edges. At s use the D exit adjacent to the socket of that closing link.
* **Two-site section.** For \(p=s-1\), the edge entering p and the edge from p to s are direct with an A turn at p. There is another link between p and s, long, at a socket adjacent to the incoming socket of s. At s use the D exit adjacent to this long socket. That exit must be direct by the nonadjacency assumption.

A short section means one of the last two permissions. Choose a witnessing permission at each old D. Short sections are vertex-disjoint since their turns before the final D must be A. No internal turn can join two long links. There is at least one edge. At v each admissible exit meets some earlier site by maximality, giving a suffix circuit. The earlier site i is its pivot. Its forward turn uses the closure and the next path link. Its backward turn uses the closure and the preceding path link if present.

**Prices of a complete short section.** Use a section in a circuit when its entire block of two or three sites lies strictly after the pivot and before closure. This includes a section ending at v when testing the designated D extension there. Keep its external incoming and outgoing links fixed. In the three-site section, the alternative is the direct shortcut from p to s. Its backward turn at p is D, since the old and forward turns there are A, and the new turn at s is A by the exit condition. Thus the actual row of the section contains
\[
      U=(A+A+D)\cup(D+A)=\{5,6,7,8,9,10,11,13,14\}.
\]

In the two-site section the alternative takes the parallel long link, giving A at s. The backward turn at p can be A or D. In either case the union of \(A+D\) and this alternative contains
\[
                              V=\{5,6\}\cup[8,14],
\]
since the alternative adds two T. The triangles of this extra long link, if any, are private to its two sites. The links into and out of the two-site section are direct. Choices in different sections therefore combine independently. The T increments of this alternative are included in V, not added to x.

## 3. Suffix estimates

Consider a suffix closing by A, or by an exit completing a short section strictly after the pivot. Replace every complete short section by U or V as appropriate. Write \(f,g\) for their respective counts. Keep h as the original number of sites, reduced by one only in the case of a same-socket bypass at the pivot. Use x from the old external long links, likewise reduced by one in that bypass. Write r for the old D turns strictly inside the suffix remaining outside the complete sections, and q for r plus a possible D at the pivot. The closing A or section contributes no further D. The extrema of the available sum are
\[
 L=4h-2w+q-f+g,\qquad R-2L=w-3q+f+2g,\qquad w=h-x .            \tag{2}
\]
For \(x\ge2\) the sum is full since the two increments cover all gaps of size at most three. If \(x=0\), then \(f=0\). With \(g\ge1\) and \(q\ge1\) the sum is full by \(D+V=[8,18]\). With \(g\ge1\) and \(q=0\), one V alone supplies the interval \([8,14]\) of excess \(-2\), preserved or improved by all subsequent A or V. Here excess means maximum minus twice minimum.

For the estimate on w, first count on the original circuit, before any same-socket bypass. At each site put one minus the number of incident long links used. The sum is w. Only the pivot can have value minus one. Each complete three-site section contributes at least one since it has two direct internal edges. Each complete two-site section contributes two. Thus
\[
                    w\ge f+2g-1 \qquad (r=0).               \tag{3}
\]

For \(r\ge1\),
\[
                    w\ge f+2g+6(r-1).                       \tag{4}
\]
Indeed each remaining old D after the first must have long-run permission, since otherwise it would be in a complete section. The six intermediate A turns supply six additional units, disjoint from the sections and from the other runs. For the first remaining D, if it comes from an incomplete short section, the pivot lies within that section before its D and leaves by a direct link. Otherwise if the pivot leaves by a long link, all six intermediate A of the first D's run are strictly inside too, more than offsetting a possible minus one. In particular equality in (4) at \(r=1,\ f=g=w=0\) forces the pivot immediately before that D. Any greater distance would leave at least one direct-direct A inside its run or incomplete section.

Here are the consequences.

1. No suffix can contain a complete short section. At \(r=0\), (3) gives excess at least \(2f+4g-4\ge-2\). At \(r\ge1\), (4) gives at least \(2f+4g+3r-9\). This suffices except possibly \(r=1,f=1,g=0,q=2\). Here \(w\ge1\), \(L=4h-2w+1\) and excess \(w-5\). At \(w=1\) the minimum is three modulo four, giving a hit by (1). At \(w=2\) a miss requires \(4h-4\) a power, impossible since h is even by even x, and \(h>2\). Indeed the sole three-site section plus the two D turns remain, so even a pivot bypass cannot occur here. Larger w suffices directly.
2. With no sections left, \(r\ge2\) gives excess at least \(3r-9\). Its only possible failure has \(r=2,q=3,w=6\), when L is three modulo four, again a hit.
3. A same-socket bypass at the pivot cannot miss. The earlier arguments still apply by invariance of w. At \(r\le1\) without complete sections, \(x\ge3\) and \(q=r\). With \(r=0\) use \(w\ge-1\), and with \(r=1\) use the six extra A from the pivot's outgoing long link in (4).

4. For \(x>0\) a missed suffix must have
\[
        w=0,\qquad x=h,\qquad h\text{ a power of two},\qquad q=1\text{ or }2.      \tag{5}
\]
Indeed \(x\ge2\). With \(r=0\) the only extra possibility to check is \(q=1,w=-1\), when L is three modulo four and (1) excludes a miss. With \(r=1\) and positive w, one or two D always hit. For two D at \(w=1,2,3\), use \(L=4h-2w+2\), which is even and divisible by four at \(w=1\). Finally at \(w=0\) the range is \([4h+q,8h-q]\). A miss needs positive q and h a power of two, possibly two.
5. For \(x=0\) only direct turns remain. If \(r=1\) the forward pivot is A, since two D hit.

## 4. The two A exits

Take the two adjacent exits to the incoming socket at v. With a cyclic-list exit there are two possible neighbors for its triangle. Avoid a choice that would use the same socket as the incoming link at the **immediate predecessor** of v if the exit closes to that predecessor. This removes at most one choice over both exits, since the triangle at the forbidden socket already has its other neighbor in the preceding link. A paired long exit never has this conflict. The path is maximal for all remaining choices.

Choose distinct pivots for the two closures. The justification is as follows.

* Two direct closures to one site are impossible. If both exits are long, they can be taken to end at different sockets. A paired long socket has its own exclusive partner, and with two cyclic-list exits at least one still has two choices. Ending at different sockets of the same site would give the two-long digon hitting 16.
* If a direct and a long closure go to one pivot, their x counts differ by two, since a pivot bypass was already excluded. If both are positive they cannot both have (5). Otherwise the direct closure makes a wholly direct suffix, so the pivot is not the immediate predecessor. The long closure would then need \(h=x=2\) by (5), impossible.

Write \(i<p\) for the pivots and \(h_i,h_p\) for their suffix sizes. The middle circuit uses the segment from i through p and both closures. Its terminal v has D and its forward turn at i is unchanged.

### Both suffixes use long links

By (5), \(h_i>h_p\ge2\) are powers of two. Write c for 1 if the p closure is long and 0 otherwise. Before a possible bypass at p the middle circuit has
\[
       h'=h_i-h_p+2,\qquad x'=h_i-h_p+4c,\qquad w'=2-4c .
\]
The factor four comes from subtracting the p closure once in the suffix difference and using it once in the middle circuit. At least one and at most four D occur, allowing a forward D at i, an old D, a backward D at p and the terminal D. No short section needs compression for this circuit, which can use the original turns. The sum is full.

If \(h_p\ge4\), then \(h'\equiv2\pmod4,\ h'\ge6\). For \(c=0\) the minimum \(4h'-4+q\) is \(4+q\) modulo 16. For \(c=1\) the minimum \(4h'+4+q\) is \(12+q\) modulo 16, with 16 meaning zero. Both hit by (1), with excess \(2-4c-3q\). A same-socket bypass at p is possible only for \(c=1\). It reduces both counts by one and leaves at most three D turns. Now the minimum is \(4h'+q\), congruent to \(8+q\) modulo 16, again sufficient.

If \(h_p=2\) there is no such bypass by our choice of exit. Now \(h'=h_i\) is a power of two. For \(c=0\) the sum includes \(4h'\), and for \(c=1\) its minimum exceeds that power by \(4+q\), sufficient by (1).

### Only the longer suffix uses long links

It has \(w=0\). All sites except i use at most one long link, by the path rules. The shorter suffix is direct so \(h_p\ge3\), forcing at least one site strictly inside it with two direct links. There is exactly one such site in the whole longer circuit, and the pivot i uses two long links. Thus \(h_p=3\) and there is no old D inside the longer suffix, since (4) would force a direct edge leaving i. The shorter circuit has A at every site by the direct one-D test. The edge entering p must be long since p is not the site with two direct links.

This is exactly a three-site permission at v. Test its specified D exit. It cannot close to p or the intervening site. A second direct edge there is impossible, and a long one would give a triangle with \(x=2\) by replacing a direct edge of the original triangle. Every other closure includes the complete short section, impossible by Section 3. Thus this case is excluded.

### Only the shorter suffix uses a long link

Here \(x_p=2\), so by (5) p is the immediate predecessor. The longer suffix is direct. If its size were at least six, replacing the last direct link by the long closure to p would give \(x=2\) and at most four D turns. More precisely there are at most three, since the old total inside the direct suffix including i is at most one, and only p and v have changed. The same test works for smaller sizes except five.

At size five the edge into p is direct. The old turn at p is A. Indeed if it were D, all other turns would be A, so the edge replacement would give at most two D turns and hit. Thus the parallel long closure supplies a two-site permission at v. Its specified D exit is direct, so cannot reach p as a parallel edge. Any earlier pivot gives a complete short section, impossible.

## 5. Direct tails and the last two exits

Both suffixes are now direct and \(p\le m-2\). If an old D at s lies strictly inside the longer suffix, i has a good forward turn. For \(p<s\), p likewise has a good forward turn, so its old A forces a D backward turn, giving a two-D middle circuit. For \(p>s\) the middle circuit has at least four sites and two or three D, also a hit. For \(p=s\) its backward turn must be A to avoid two D. Rotate to
\[
                z_0,\ldots,z_p,v,z_{m-1},\ldots,z_{p+1}.
\]
The turns at p and v become A and the reversed tail has no D. Each earlier D permission retains all its original preceding edges and its outgoing link, including any shortcut witness. This contradicts the tie-break.

No D is strictly inside the longer suffix. Its middle circuit has only the D at v or is an all-D triangle. In the first case \(p-i\ge3\) by the one-D test. At p the good backward and old turns give a forward D, hence \(m-p\ge4\). In the second case \(p=i+1\), the longer suffix has one D, and its size cannot be four, six or seven. Size five would give a four-site shorter suffix. Hence
\[
                                  m-i\ge7 .
\]

Both D exits are now legal by the long-run permission. Each closes to a pivot. At an earlier pivot than i use the Section 3 estimates, treating the terminal D as one further remaining D. This is valid since the final seven direct edges give the identical run bound and the six interior A cannot intersect a complete short section. More explicitly, if r counts the earlier remaining D's, we have
\[
                           w\ge f+2g+6(r+1)-1,\qquad q\le r+2 .
\]
The minus one allows the pivot to use two long links. If any long connection or complete section occurs, the interval is full and its excess at least \(3r+2f+4g-1\), a hit. With only direct links and any earlier D there are two or three D on at least eight sites, also a hit.

At a pivot at or after i all path links are direct. A long closure could miss only at the immediate predecessor, since \(x=2\) and at most two D are present. But then replace just that last link in the longer direct suffix by the long one. There are at most three D on at least eight sites, forcing a hit. Therefore both D exits close on direct suffixes with A forward turns. Taken together, all four pivots are distinct with a wholly direct tail and no D strictly inside it.

Name the four exits in cyclic order after the incoming socket \(a,b,c,d\), reflecting so a goes to i and d to p. Each diagonal pair gives a middle circuit with only its terminal D or else an all-D triangle. If a and d give just one D, then a and c have A forward turns, and the later of these has an old A and thus a D backward turn. This gives two D, impossible. Otherwise d has D backward. Now b and d also give D at their later pivot, whichever it is, so must give another all-D triangle at v. This was excluded in Section 1.

This proves the theorem. The proof uses only written arithmetic and the indicated finite row sums. The [replay](check_diagonal_chains.txt) supplements it by small checks of the ordinary sums, both section menus, the estimates and the middle calculation. It is not a formal proof. The result imposes nonadjacency of the long sockets. It does not cover every possible interaction of triangles with pentagons.
