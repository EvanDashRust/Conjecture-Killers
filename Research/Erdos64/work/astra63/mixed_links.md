# Pentagons paired by direct edges or independent suspended paths

29 December 2026 UTC. Computer-assisted finite proof. This extends [suspended pentagons](suspended_pentagons.md) and allows a class of triangle adjacencies outside the hypotheses of the [triangle-independent theorem](mixed_factor.md).

**Theorem.** In a simple graph take a nonempty finite collection of vertex-disjoint pentagons. Pair their vertices (sockets) by links. A direct link is an edge outside these pentagons. A suspended link offers a path of length three and a path of length four between the same two sockets. All interiors avoid all pentagons, and interiors for different links are disjoint. The alternatives at a single link may overlap. Then the graph has a simple cycle of length \(4,8,16,\ldots\).

**Factor application.** In a cubic graph with a spanning triangle and pentagon factor, assume pentagons occur, and every triangle meeting a pentagon by a seam has exactly two seams to pentagons. Direct pentagon pairs are arbitrary. Each triangle with two such seams supplies a suspended link, using its two arcs. Ignore the other seams to triangles. Thus a dyadic is forced even with triangle adjacencies, including the case when each triangle has exactly one triangle neighbor.

Suppose there is no dyadic. The multigraph \(Q\) on the original pentagons retains every socket and every link. We will group certain sites and work with actual passage choices, using arithmetic sums solely where the choices are simultaneous.

## 1. Ordinary circuit tests

Charge one unit per link in the turn at its initial pentagon and add \(T=\{2,3\}\) for each suspension. Adjacent and diagonal sockets give rows
\[
                     A=\{2,5\},\qquad D=\{3,4\}.
\]
Addition of rows means all sums of independent choices. On a circuit with \(h\ge2\) ordinary turns, \(q\) of type D, \(x\) suspended links and \(w=h-x\) direct ones, the sum is
\[
       L+[0,x+q]+3[0,h-q],\qquad
       L=2h+2x+q,\qquad R=5h+3x-q,\qquad R-2L=w-3q.
\]
Intervals are integral and R is the maximum. For \(x+q\ge2\) this is a full interval. Any interval \([L,R]\) with \(L\ge4,\ R-2L\ge-2\) hits a dyadic. More generally, when the interval misses, the power P preceding L satisfies \(2(L-P)<2L-R\).

* Pure direct circuits always hit with two D turns, or with three when \(h\ge4\). Every \(h=2,4\) hits. One D hits for \(h=3,4,6,7\). These follow directly from the sum, checking \(h\le7\) separately.
* With both link types, \(q=1,2\) always hit. For two D and \(w=1,2,3\), use \(L=4h-2w+2\), so L is even, divisible by four at \(w=1\). For \(q=0,\ x\ge2\) we always hit. When \(x=1,\ q=3\), the only possible misses have \(h=3,6\), checking through seven and using the full interval thereafter.
* With all links suspended, \(q=0\) hits. With \(1\le q\le3\), a miss needs h itself a power of two. Indeed any power strictly between \(4h\) and \(8h\) stays in \([4h+q,8h-q]\).
* On a triangle of \(Q\), two or three suspensions force 16. With exactly one suspension a miss requires all three turns D.

## 2. Determining the groups

Direct loops give four using a diagonal and the opposite arc. A suspended loop requires diagonal sockets, and there is at most one loop per pentagon. Indeed two disjoint diagonal pairs can be connected across the pairs by two disjoint unit arcs, using the matching of the path left after removing the fifth socket. This gives eight with both links at length three.

Between different pentagons, two direct links are impossible. A direct and a suspended link require adjacency at both ends, by the mixed test at \(h=2\). Two suspensions cannot be adjacent at both ends, by eight. At most three suspensions can join a pair. Otherwise take four and connect their contacts by two disjoint unit arcs on each pentagon. These two matchings of the four links differ since a common pair is forbidden. The resulting single cycle has length 16 with all four links at length three.

At a pentagon with a loop at \(0,2\), using cyclic numbers \(0,1,2,3,4\), the complete rows between its three free sockets are
\[
         F=\{3,4,6,7,8\}\quad (1,3\text{ or }1,4),\qquad
         G=\{2,5,6,7\}\quad (3,4).
\]
Here we still add one unit for the outgoing link and leave any external suspension separate. The rows follow by listing simple paths through the pentagon with its loop. Either row with A or D and two external suspensions gives a power. Thus no pentagon having a loop can meet a parallel pair of suspensions.

Join pentagons by a **bundle** when there are at least two links between them. This simple bundle graph has maximum degree two.

* A bundle containing a direct edge is isolated. Otherwise use the direct edge and one suspension in this bundle, and two links of the neighboring bundle. At the middle pentagon take a pairing by two disjoint consecutive arcs, each crossing between the bundles. One of the two alternating pairings in cyclic order works, and its total length is two or three. If the other pair also includes a direct link, the end pentagons can independently use lengths one and four. The links contribute \([8,10]\), forcing 16. For two suspensions on the other side, the links give \([10,13]\) and the end pentagons can use one and either one or two, again forcing 16. The crossings ensure one simple cycle.
* Three successive bundles on four distinct pentagons are impossible. Each is pure suspended, so keep two links in each. Use the same crossing construction at both middle pentagons. The links give \([18,24]\), the crossings contribute between four and six, and the outer arcs have combined minimum at most four and maximum at least six. The total range is full since the arc gaps are at most three. Hence it includes 32.
* A triangle of pure suspended bundles, or even a link joining the ends of two successive such bundles, gives a triangle with at least two suspensions, already excluded.

Group each connected component of the bundle graph as a single site, retaining any loop inside its site. A pentagon on its own without a loop is ordinary. The other sites are called grouped and are of the following types.

| Group | Contents |
|---|---|
| L | Single pentagon with loop |
| B | Two pentagons with a direct link and one or two suspensions, possibly a loop when there is one suspension |
| C | Two pentagons with two or three suspensions |
| E | Three pentagons in a bundle path with two suspensions on one side and two or three on the other |

In B every suspension of the bundle joins neighbors of the direct sockets. With just one suspension, only one end can also have a loop, since two loops would give \(G+G+T\), containing 16. With two suspensions no loop is possible. Every site has free sockets. Write J for the resulting loopless multigraph on the sites, keeping all external links distinct. A circuit of J uses distinct sites except at closure. Digons are allowed. Every choice of one simple internal passage per visited site and one realization of each external link is simultaneously physical. Even a passage through a group that uses several of its pentagons has no interference with another site.

## 3. The finite local calculations

For each pair of distinct free sockets of a group form its row V, all simple passage lengths inside the group plus one. Call \(\max V-2\min V\) its excess. A grouped turn is **strong** if its excess is at least three or it has the loop row F. Other grouped turns are weak. The permitted turns are A and all strong turns.

Here and below the finite verifications use [the Python checker](check_mixed_links.py) and its [receipt](check_mixed_links.txt). The following details specify the searches.

* For B normalize the direct link to \(0,5\) and one suspension to \(1,6\), labeling successive pentagons by consecutive blocks of five numbers. The only additions are a second suspension \(4,9\) or a loop \(2,4\) up to exchange of ends. For C rotate the first link to \(0,5\), sort the remaining sockets on the first side, and test each assignment of distinct sockets on the second side. By reflection ensure the first remaining socket on the first side is 1 or 2, then its mate 6 or 7.
* For E put the center first. Make the first socket toward the double-bundle leaf 0, try each possible second socket, and choose the remaining two or three sockets toward the other leaf from the unused ones. Normalize the double leaf's ordered pair to \(5,6\) or \(5,7\). Sort the center sockets toward the last leaf, rotate the first mate to 10 and reflect the second mate to 11 or 12. Try any remaining mate. Reject two suspensions adjacent at both ends.
* Traverse simple paths from each socket, charging one per pentagon edge or direct link and independently three or four per suspension. A return using at least three distinct sockets that attains a power rejects the group. Record rows between all free sockets in surviving groups. This gives 50 normalized surviving patterns with some isomorphic repetitions, namely 1 L, 3 B, 14 C, 32 E.

There are 52 distinct strong rows and 10 distinct weak rows. The checks give these facts.

1. At **every** entrance to a group there are at least two strong exits. A turn within one original pentagon is strong, as is a turn between the center and a leaf in E. Every grouped row has excess at least \(-2\) and successive gaps at most seven. Strong rows of excess three have even minimum. F occurs only on L.
2. A weak C row contains \(A+A+T\) or \(A+D+T\). A weak E row contains \(A+A+D+T+T\). Thus for arithmetic purposes one may expand such a row using one or two extra sites and just as many extra suspensions. The inclusion uses actual single passages in that group.

For a circuit of J write h for its number of sites, x for the number of external suspensions, \(w=h-x\). A test below allows all link choices unless specified.

**Circuit tests.**

1. At \(h\ge3\), a strong turn, one arbitrary turn and otherwise permitted turns give a hit. On a digon a miss with a strong turn must use two sockets of the same original pentagon for that strong turn. The other site cannot be ordinary since that would give a bundle between sites. The only remaining misses use the strong turn on C, the weak row \([6,11]\) on B and two direct links.
2. A grouped turn, a D turn, at least six A turns and otherwise permitted turns give a hit if at least seven links are direct. A weak B with all other turns A also gives a hit.
3. With two D turns, at least one strong turn, all others permitted and \(w\ge1\), the only possible misses are
   * \(h=3,\ x\le1\), with the strong turn on the same original pentagon of C,
   * \(h\) a power of two, \(w=1\), the unique strong turn F, all remaining turns A apart from the two D.

**Verification.** For the digons and the third test at \(h=3,4\), try all specified rows and all indicated suspension counts. For the longer sums a finite calculation suffices. Each additional permitted turn, augmented by T or not, has nonnegative excess and gaps at most seven. Once a sum contains an interval of width at least six and excess at least \(-2\), all further additions of these kinds preserve such an interval and it hits. Until then, keep the exact set of obtainable sums, merging equal sets. Within a row class discard strict supersets, since the reachability test only asks for a hit.

The following table gives the initial rows, further additions, and first size at which no unpruned states remain. Each row allows an optional T except where fixed direct. The link charge can be assigned arbitrarily among the rows of a sum. Start pruning only after the entire initial list has been included. Test every required size for a hit, including the intermediate unpruned states.

| Initial rows | Further rows | Required sizes | First empty |
|---|---|---|---:|
| Strong, arbitrary | Permitted | \(h\ge3\) | 10 |
| Grouped, then D and six A fixed direct | Permitted | \(h\ge8\) | 10 |
| Weak B | A | \(h\ge2\) | 4 |
| D fixed direct, D, strong | Permitted, remembering \(x\le3\) throughout | \(h\ge5\) | 6 |

In the third test with \(x\ge4\), two D and four T already give a width-six interval. The whole sum is full. Its excess is
\[
        w-6+\sum_{\text{strong }V}\bigl(\max V-2\min V-1\bigr).
\]
The correction is at least one. At three or more it suffices. At two the minimum L is even, since there are two F or a single excess-three row, so excess at least \(-3\) suffices. At one there is a single F and \(L=4h-2w+3\). For \(w=2\), L is three modulo four and excess is \(-3\), so a miss would require \(L-1\) a power, impossible. For \(w\ge3\) there is a hit directly. At \(w=1\), a miss requires \(L-1=4h\) a power, as claimed.

## 4. Choosing a path

Take a longest oriented simple path \(z_0,\ldots,z_m=v\) of J with these internal turn rules, minimizing the number of D turns among ties.

* Grouped turns must be strong.
* A D requires seven immediately preceding direct links between ordinary pentagons. Also, between consecutive D turns their connecting path segment contains at least seven direct links between ordinary pentagons.

There is at least one edge. Each permitted exit at v, besides the incoming edge, reaches a previous site by maximality. Such an exit gives a suffix circuit with pivot i, going from \(z_i\) along the path to v and back by that exit. The pivot's forward turn uses the closing link and the next path edge. Its backward turn uses the closing link and the preceding path edge where present.

Let r count old D strictly inside such a suffix. For \(r\ge2\), the suffix has \(w\ge7(r-1)\). Two D and the six A immediately before the later D already give a full interval of width at least six. All rows have gaps at most seven, and even allowing the pivot to have excess \(-2\) the complete excess is at least
\[
                         w-3(r+1)\ge4r-10\ge-2.
\]
This gives a hit. With \(r=1\), at least one direct link is present. A grouped pivot puts all seven required direct links before the old D inside the suffix, so circuit test 2 applies. With a strong turn anywhere, an ordinary A pivot would give test 1, and an ordinary D pivot gives test 3.

**The terminal is ordinary.** Otherwise take two strong exits there. If one closes a digon, its predecessor is grouped and the terminal uses same-pentagon sockets of C, by test 1. Both cannot close digons. Indeed both would join the same original pentagon of C to the same original pentagon of B, because the weak B turn always crosses to the other pentagon from its outgoing socket. This would already be a bundle. Every longer suffix using another strong exit now has at least two strong turns, impossible by the tests and the preceding r analysis.

Without digons both exits must use test 3 exceptions, hence \(r=1\) with ordinary D pivots. For the three-site exception the terminal is C, while for the other it is L. If both are of the first kind, both closures join the same original pentagon of C to the same ordinary pivot, impossible. If both are of the second kind, each pivot immediately precedes the unique old D on its suffix, since \(w=1\) and the old D requires the preceding seven direct links. Both see the last old D and thus the same ordinary pivot, again giving a bundle with the loop pentagon.

The two A exits of the ordinary terminal have distinct pivots. To see this, a shared pivot could only be grouped and we must have \(r=0\). A strong forward turn at that pivot is impossible by test 1, including the digon geometry. The two exits must reach different original pentagons, else there is a bundle to v. In a two-pentagon group one is on the same pentagon as the pivot's outgoing socket, giving a strong turn.

For a three-pentagon group the exits cannot go to adjacent members of the bundle path. Otherwise each of two parallel suspended links between those members gives a triangle with v. Avoiding a hit requires both links to v direct and all turns diagonal in both triangles. The two parallel suspensions would then have adjacent sockets at both ends, impossible. Thus the exits from v go to the two leaves. The pivot's outgoing socket is on a leaf or at the center. In either case there is a strong forward turn, proving distinctness.

Write the pivots \(i<p\). Their middle circuit is the segment from \(z_i\) to \(z_p\) followed by both closing links via v. At i it uses the forward turn, at p the backward turn, and at v a D. Use the fact that if the old turn at an ordinary p and its forward turn both use A, the backward turn is D, since the two neighbors of a socket on a pentagon are diagonal. The same implication holds with forward and backward exchanged.

## 5. Excluding an old D in the longer suffix

If there is one, say at s, then i is ordinary. First suppose a strong turn occurs. The three-site exception is impossible since i, s and v are all ordinary. Hence by test 3 the forward turn at i is D, the unique strong turn F lies strictly between s and v, and the suffix size \(h_i=m-i+1\) is a power of two. The only direct link goes from \(i=s-1\) to s. If p is before the F site then its shorter suffix contains a strong turn and no old D, impossible. If p is that site its forward turn is F or G, likewise impossible. Thus p occurs after the F site and is ordinary. There is no parallel link between ordinary pentagons, so \(h_p=m-p+1\ge3\).

The shorter suffix now has at least two suspensions, and at most one D. Hence it is all suspended with a D pivot and \(h_p\ge4\) a power of two. The middle circuit has
\[
        h'=h_i-h_p+2\ge6,\quad h'\equiv2\pmod4,\quad
        w=1,\quad q=3\text{ or }4,
\]
with D at i, s and v and possibly p. It has one F. The sum is full, with \(L=4h'-1+q\) congruent to 10 or 11 modulo 16 and excess \(2-3q\ge-10\). As \(L>16\), its distance above the preceding power is at least ten. This forces a hit.

There remains the case of an old D at s and no strong turn. The longer suffix is ordinary with \(w\ge1\) and one or two D turns. Hence it must be entirely direct with a good forward turn at i.

* If \(p<s\), the same holds on the shorter suffix. The old turn at p was A so the backward turn there is D. The middle circuit has exactly two D turns and hits.
* If \(p=s\), the middle circuit has one or two D turns. A suspension at the p closure or a D backward turn at p forces a hit. Otherwise rotate the path to \(z_0,\ldots,z_p,v,z_{m-1},\ldots,z_{p+1}\). Both p and v now have A turns and the reversed tail has no D. All earlier D retain their preceding edges and separations, contradicting the tie-break.
* If \(p>s\), the middle circuit has at least four sites and two or three D turns. It hits unless the p closure is suspended, the D count three and its size six. Then \(p-i=4\). The shorter suffix has exactly one suspension, so its forward turn at p must be A. Write \(h=h_i\ge7\), so \(h_p=h-4\). The longer and shorter price ranges are now \([2h+1,5h-1]\) and \([2h-6,5h-17]\). Each has only the residue of its own minimum plus two modulo three missing. Those residues differ. For \(h\ge17\) the intersection contains a power and one suffix realizes it. For \(7\le h\le16\) the only possible miss on the longer suffix is \(h=10\), where the shorter hits.

Thus no old D lies strictly inside the longer suffix.

## 6. Forcing a direct tail

Test 1 excludes any strong turn on the longer suffix. Consequently every internal site there is ordinary, including p, and \(p\le m-2\). A weak B pivot is excluded by test 2. If i is a weak C or E pivot, expand its row as in Section 3. Use that same expansion for the unchanged forward turn at i on the middle circuit. Write \(h_i,x_i\) for the resulting counts, \(h_p,x_p\) for the shorter suffix. The first two counts both increase by one or both by two on expansion. Each suffix now uses only ordinary rows with at most one D, and \(h_i>h_p\ge3\).

If \(x_i\ge2\), a miss requires all links suspended, a D in the expansion or at the pivot, and \(h_i\) a power of two. The shorter suffix has at least two suspensions, so it too requires all links suspended, a D pivot and \(h_p\ge4\) a power of two. The expanded middle circuit has two or three D turns, all links suspended, and \(h_i-h_p+2\ge6\) sites, two modulo four. It hits.

If \(x_i=1\), all turns on the expanded longer suffix are A. If this suspension occurs in the expansion or before p or at the i closure, the middle circuit has one or two suspended links, at least one direct link, and one or two D turns. This gives a hit. Otherwise the suspension is in the shared tail beginning at p. A suspension at the p closure then forces a hit on the shorter suffix. Hence the p closure is direct and the p forward turn is A. This gives a D backward turn there. The middle circuit has just two D turns on direct links, also impossible.

We conclude \(x_i=0\). Thus the longer suffix is wholly ordinary and direct, since either expansion adds a suspension. We next prove
\[
                              m-i\ge7 .
\]

If the p closure is direct, the middle circuit must either have only the D at v or be an all-D triangle. In the first case \(p-i\ge3\) by the single-D test, and p with an old A and backward A has a forward D. On that shorter suffix \(m-p\ge4\) by the same test. In the second case \(p=i+1\) and the longer suffix has one D. Its size is at least four, cannot be four, six or seven, and cannot be five because that gives a four-site shorter suffix.

If the p closure is suspended, its forward turn is A so its backward turn is D. Now the middle circuit has one suspension and at least two D turns. A miss requires three D turns and size three or six. The longer suffix therefore has one D. At middle size six we have \(h_i\ge7\) and seven is excluded. At size three we have \(p=i+1\) and the same exclusions as above, since the four-site shorter suffix with exactly one suspension and all A also hits. This proves the inequality.

## 7. The remaining two exits

Each D exit at v could now extend the path to an unvisited site. The last seven direct links between ordinary sites are after the last old D if present, allowing equality at the initial vertex of these seven links. Thus both D exits have pivots as well.

An old D strictly inside either such suffix gives \(r\ge1\), \(w\ge7r\), since the final seven direct links are additional to those between old D turns. The sum is full by the terminal D, an old D and six A. Its excess is at least \(w-3(r+2)\ge-2\), a hit. If the pivot is grouped it must be before i. Then it has the terminal D, six A and seven direct links available for test 2. If a strong turn occurs internally, the pivot is again earlier than i. Test 1 with an A pivot, or test 3 with a D pivot and seven direct links, yields a hit. These cases are exhausted. The remaining D-exit suffixes use ordinary sites with one or two D turns. They cannot contain any suspension, since each has at least one direct link along the tail. Both D-exit pivots must therefore have A forward turns.

All four pivots are distinct since they are ordinary, with no parallel links to v. Every pivot later than another has an old A turn. A suspended p closure is now impossible. Pair it with the D exit diagonal to it at v. Both pivots have A forward turns, so the later one has a D backward turn. Their middle circuit has exactly two D turns and one suspension with at least one direct link, a hit.

It remains to apply the direct pentagon diagonal argument. Name the four exits in cyclic order after the incoming socket \(a,b,c,d\), choosing reflection so a leads to i and d to p. The A exits are a and d. Every diagonal pair gives a middle circuit with just the terminal D or else an all-D triangle. If a and d are in the first case, both a and c have A forward turns, so their later pivot has a D backward turn. Their diagonal middle circuit has two D turns, impossible. In the second case the pivot of d has a D backward turn. The diagonal pair b and d must also give an all-D triangle, since its later pivot has a D backward turn, whether it is d or b.

Two all-D direct triangles cannot share v. If they share an edge, their four outer links form a direct square, a hit. If they share only v, match the four contacts of v with disjoint unit arcs, using the path remaining after deleting its fifth socket. Because the original pairs are diagonal, each unit arc goes across the two pairs. This makes one simple cycle using the six direct links, two unit arcs and four length-two turns on the other pentagons, giving 16. This contradiction proves the theorem.

## Scope

The finite calculations above are independently replayable with Python 3.10 or newer. No proof-assistant certification is claimed. The result permits any mixture of direct and suspended links but needs a full pairing. Triangles with one or three pentagon seams in a more general factor need separate treatment. No such factor or linking structure is assumed to exist in an unrestricted minimum.
