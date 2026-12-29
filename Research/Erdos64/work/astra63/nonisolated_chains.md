# Nonisolated chains of singly attached triangles

29 December 2026 UTC. Computer-assisted finite extension of [diagonal chains](diagonal_chains.md). Even-order conditions on paths of singly attached triangles are unnecessary.

**Theorem.** Take the same direct pentagon links and nonadjacent long sockets as in the diagonal chains theorem. Allow private pairs of prices five, six and seven as there. For every remaining long socket take a private triangle and a seam to it. On those triangles take a simple graph of seams of degrees one or two. The seams at any triangle, including the pentagon seam, use different corners. All supports of different pairs, different triangles and all pentagons are mutually disjoint except at the specified contacts. Then some simple cycle is dyadic.

In particular this holds in a finite simple cubic graph with a spanning triangle and pentagon factor containing pentagons, when each triangle meeting a pentagon has exactly one such seam, these attachments on each pentagon are nonadjacent, and each attached triangle has **at least one** neighbor among the attached triangles. Arbitrary additional triangle adjacencies can be ignored. In the subcase where every triangle has exactly one pentagon seam the last condition is automatic.

We suppose there is no dyadic. Follow [Section 1 of the previous proof](diagonal_chains.md#1-long-connections-and-ordinary-sums), including the price letters \(A=\{2,5\}\), \(D=\{3,4\}\), \(T=\{2,3\}\), the same-socket bypass and the small ordinary circuit tests. Each seam between attached triangles gives a long link between their pentagons, as does each private pair. Its price is one unit plus two T. Thus every socket has at least one option. A turn marked D uses diagonal sockets, A uses adjacent ones. There are no loops, no parallel direct links, and no two long links between the same pentagons with distinct sockets on both sides. These facts come from four, eight or sixteen, including a simultaneous choice of two independent long links for the last test. Direct and long links between the same two sites are allowed.

The new issue is that a triangle with just one triangle neighbor may leave no choice of a different closing link. We use the resulting collisions as extra path permissions.

## 1. Paths and short sections

Take a longest oriented simple path of pentagons, minimizing the number of D turns among ties. Record its actual links. Every A turn is allowed. A D turn must have one of the permissions below. They refer to the actual path even when a different passage will be used for arithmetic.

* A long run consists of eight immediately preceding direct edges with seven intermediate A turns.
* The three-site section of [the earlier path rules](diagonal_chains.md#2-the-path-rules) is now called E. At its end s, the preceding two links are direct. With a direct shortcut from \(p=s-2\) to s they close an all-A triangle. The old turn at p is A, entered by a long link. Use the D exit at s adjacent to the shortcut there. Its section row, retaining the external links, is \(U=\{5,6,7,8,9,10,11,13,14\}\).
* The earlier two-site section uses two direct edges into \(p=s-1\) and then s with old A at p. A parallel long link from p to s is adjacent to the incoming socket at s. Use the D exit at s adjacent to that long socket, necessarily direct. Call this section V with row \(\{5,6\}\cup[8,14]\).

Here are the additional permissions.

**C, a collision at the preceding site.** The link entering \(p=s-1\) is long, using a triangle at its previous site and a triangle at p. The turn at p is A and the next link to s is direct. A parallel long link from p to s uses the **same** triangle at p as that entering long link. Its socket at s is adjacent to the incoming socket of s. Use the D exit at s adjacent to this long socket, necessarily direct.

We may either use \(A+D\) on p and s, or skip p, using the incoming chain of two triangles with the additional triangle at s, then an A turn at s. Thus in addition to the two T already charged on the incoming link we have
\[
                           C=(A+D)\cup(T+A)=[4,9].
\]
Even with a same-socket bypass at the site preceding p this is the same calculation. The added triangle at s extends the chain of already used triangles at its end.

**Four-site extension of C.** Suppose C ends at \(p=s-2\). The two direct links from p to s, together with a direct shortcut from p to s, close an all-A triangle. Again use the D exit at s adjacent to this shortcut. At p the backward shortcut turn is D. Indeed label the incoming socket 0, the return long socket 4 and the outgoing socket 3 as in C. The new shortcut must use 2 since 4 is already long. Thus the four sites starting one before p offer
\[
                         (C+A+D)\cup(A+D+A)=[7,18].
\]
The second option uses the old A at the first site, the ordinary D at p and the shortcut, without the earlier triangle bypass. If a suffix pivot is the **first** of these four sites, use just the last three as the truncated section
\[
                         M=(D+A+D)\cup(D+A)=\{5,6\}\cup[8,13].
\]
The outgoing link of that pivot is direct. In all other uses of this permission the first two sites retain a valid C witness should the extension be undone.

**H, two long sockets with a common neighbor.** Suppose the two sockets adjacent to the incoming one at s are long and their triangles have a common neighboring triangle. Use either D exit. Both are direct. The marked site itself gives
\[
                              H=\{3,4\}\cup[10,14].
\]
Indeed the three triangles give a chain of length seven through ten between those long sockets. In pentagon order \(0,1,2,3,4\) take these sockets to be 0 and 2 with incoming 1. The chain can be joined from 1 to 3 or 4 with either two or three pentagon edges. Add the outgoing unit. The middle triangle of the chain cannot be needed elsewhere on the circuit since its two triangle neighbors both belong to this same pentagon and the latter uses direct links on both sides.

Fix witnessing sections in the path, disjoint, treating a four-site section as replacing its initial C. This is part of the choice of path. Each of the extensions tested below has its required old A turns available or explicitly extends an existing C. Every old D has a direct incoming edge. Every A uses at most one long link, by nonadjacency of long sockets. In particular all actual internal path turns use distinct sockets.

## 2. Prices of a closing suffix

At the terminal v of the maximal path every tested legal exit reaches an earlier pivot i. Take its suffix circuit. Include any section used to justify the tested exit. Price the complete sections strictly after i, including a section ending at v itself, using the preceding rows. Use M if appropriate. Otherwise use the original turns where the pivot cuts a section. The two old D turns of a cut four-site section never both remain unpriced, by the M rule. The alternatives inside complete sections keep each external link or extend its private triangle chain by one triangle in C. They skip only sites in the same section. Their choices are independent, also of any same-socket bypass at the pivot. Thus every sum used is the length of a simple physical cycle.

Let h count the original sites, x count two per original long link, and put \(w=h-x,\ n=h+x\). An original link means before taking the alternatives inside sections. For a same-socket bypass at i reduce h and x by one each and omit the turn at i. Let

* \(j,g,b\) count complete C, V and H sections,
* f count the three-site E sections, four-site sections and M combined, with \(f_3\) counting only E,
* r count remaining old D turns strictly inside the suffix, q count those and any D at the forward pivot.

With an A exit or a test completing one of the sections strictly after i, \(r\le q\le r+1\). Formulae for the minimum L and maximum R are
\[
 \begin{split}
      W&=w-j+2g+7b+f_3,\\
      L&=2n+q-f+g+b,\qquad R-2L=W-3q.                     \tag{1}
 \end{split}
\]
For the lower bounds on W use one minus the number of incident long links at each site before any bypass. These sum to w. Each C contributes at least zero after its correction, V at least four, H at least eight, each E or four-site section at least two and M at least two. Each other turn contributes at least zero except possibly the pivot, which contributes at least minus one. Hence
\[
                W\ge 2f+4g+8b+
     \begin{cases}-1&r=0,\\7(r-1)&r\ge1.\end{cases}       \tag{2}
\]

For the second line, each remaining D after the first has a long run giving seven additional units. These seven intermediate A turns cannot meet another complete section since each section ends with D. The first remaining D either comes from a cut permission with direct pivot departure, or from a long run. In the latter case a pivot leaving by a long link gives all seven additional units already before this first D. This also proves (2) after a bypass.

### Interval checks

If \(b=0\), the sum is full when \(x\ge2\), since all remaining rows have gaps at most three. The other possibility is \(x=0\) since a bypass leaves at least three increments. With \(x=0\) there is no complete C, E or four-site section. If V or M occurs and \(q\ge1\), a D with that row gives a full interval preserving contiguity. If \(q=0\), a V can use \([8,14]\) with excess \(-2\), or M can use \([8,13]\) with excess \(-3\) and at least one further A at the pivot. Further A, V or M additions preserve a hit.

If \(b\ge1\), the sum always hits. Here are details including a small finite check. At \(x+q\ge5\) these increments span the largest gap six and (1)–(2) suffice. At \(x+q\le4\), \(j\le(x+1)/2\) since each C has a distinct long incoming edge before any pivot bypass. For \(h\ge24\) the excess is at least \(h-4-2+7-12=h-11\). Restrict one H to its high interval \([10,14]\), losing 14 in excess. Adding any non-H row or increment now gives width at least five and full coverage, allowing further H as well. If all rows are H, adding two more H to that interval already gives a full interval. Thus the resulting excess of at least \(-1\) suffices.

For \(3\le h\le23\) and \(x+q\le4\), try \(x=0,2,3,4\), every feasible q, at least one H, at most one M and at most \(\lfloor(x+1)/2\rfloor\) C. Allow E and four-site rows only when \(x>0\). Complete the site count with A and V, charging each row its number of sites.
 The [integer-set check](check_nonisolated_chains.py) records 99,136 such sums, all hitting. At \(h=2\) an H would require parallel direct edges, or in the case of a bypass a long link incident to H. Both are impossible.

### Consequences

In particular a completed V or H never survives. A same-socket bypass at an initial pivot always hits. Indeed it has \(x\ge3\), and with r zero use \(q=0\) and \(W\ge-1\). With r positive use \(q=r\) and the extra seven in (2). Also \(r\ge2\) always hits by \(W-3q\ge7(r-1)-3(r+1)\ge-2\). A truncated M cannot survive. At \(x=0\) use the preceding interval checks and (1)–(2), since M must be first after the pivot and any remaining old D then has a complete long run. At positive x use the same run observation or \(r=0,\ W\ge1\).

For \(x=0\) a missed suffix therefore has only ordinary direct turns with \(q\le1\). For \(x>0\), a missed suffix necessarily has n a power of two at least four and one of these rows.
\[
\begin{array}{c|c|c}
 q & f & W\\ \hline
 1&0&-1,0\\
 2&0&0,1\\
 2&1&2,3
\end{array}                                                   \tag{3}
\]
Indeed a missed full interval with preceding power P requires \(2(L-P)<3q-W\). Use (2). For \(q=1\) this forces \(f=0,\ L-P=1\). For \(q=2\) one has \(r=1\), and at \(f=0\) even L forces \(L-P=2\), while at \(f=1\) it forces \(L-P=1\). In each case \(P=2n\). In the last row the remaining old D must precede the complete section counted by f, since otherwise its entire long run is available. No other active sections except C are possible in (3).

## 3. Comparing two positive suffixes

We give the arithmetic once for two exits diagonal to each other at v. Initially both are A exits relative to the path. Later we will compare an A exit to an extra D exit at v tested with C, E or a four-site extension. In these later comparisons both pivots are strictly before the new terminal section. The exit tested by C changes the correction in (1) at the tail by \(-1\), since it introduces C instead of two A. E changes it by \(+1\). A four-site extension replaces C and two A by that extension, again a change \(+1\). Denote this correction by \(\eta\), zero for an A exit.

Suppose the distinct pivots \(i<p\) both give missed suffixes with positive x. By (3) both \(n_i,n_p\) are powers at least four. For a long p closure put \(c=1\), else \(c=0\). Then
\[
          n_i-n_p=p-i+2(\ell+c_i-c),
\]
where \(\ell\) counts long path links between the pivots and \(c_i\) indicates a long i closure. A negative difference would be minus one, impossible. Equality requires \(p-i=2,\ \ell=c_i=0,\ c=1\). The middle circuit via both closures then has four sites and two T, giving a hit even with four D turns.

For the rest of the comparison assume \(n_i>n_p\). Use all complete sections strictly inside the middle segment, including a complete initial C if the end of a four-site section is now cut away. Write \(f',q',W'\) for its circuit counts, including the D at v in \(q'\). Initially the middle circuit uses
\[
                      n'=n_i-n_p+2+4c .
\]
A same-socket bypass at p, possible only for \(c=1\), decreases this by two. It also deletes the turn at p. The forward turn at i is unchanged from its suffix, so there is no bypass there. The middle circuit always has a long link. Otherwise the two closures and entire intervening segment are direct, with at least four edges on the segment. The sites from i up to but excluding p would contribute at least four units to \(W_i\), impossible by (3). No C or E section could begin there since it needs a long incoming edge, and the initial pivot itself is not inside a section.

Here \(f'\le f_i\le1,\ 1\le q'\le4\). These D turns include v and possibly the forward turn at i, one remaining old D before p and the backward turn at p. A cut section needs no other D since its final turn is at p or later, and any earlier C within it has been retained if complete. Moreover
\[
               W'=W_i-W_p+2-4c-\eta_i+\eta_p+\delta,
                    \qquad \delta\ge-1.                      \tag{4}
\]
The raw \(w=h-x\) changes by the displayed \(2-4c\) relative to the difference, even with a bypass. After accounting for the new terminal section, only the one possible old section meeting p needs adjustment. A C contributes correction \(-1\) to W and an E contributes \(+1\). Deleting one of these at a cut costs at most one unit. A four-site section contributes zero and retaining only its initial C costs one. There is no M in either missed suffix. This proves (4).

When \(n_p\ge8\), (3) and (4) give
\[
                  W'\ge -4-4c+3f'.
\]
The sum is full with \(L'=2n'+q'-f'\), excess \(W'-3q'\). Without a bypass \(2n'\equiv 4+8c\bmod16\), and with one it is eight modulo 16. Thus in the first case the minimum lies \(4+8c+q'-f'\) above a multiple of 16, in the second \(8+q'-f'\) above one. These quantities are between four and sixteen. The preceding power is at least 16 since \(n_i-n_p\ge8\). Unless there is a hit already, twice that distance is at least \(3q'-W'\) in all cases. This forces a hit.

When \(n_p=4\) this comparison is used only on the original two A exits. The shorter suffix then has two sites, \(x_p=2\), \(W_p=0\). Thus \(W'\ge-4c+3f'\). With \(c=0\) the sum contains \(2n_i\), since \(n'=n_i-2\), \(q'\le4,\ f'\le1\) and \(n_i\ge8\). With \(c=1\) and no bypass, use \(2n'=2n_i+4\) and the same distance estimate as before.

The sole outstanding comparison has \(n_p=4,\ c=1\) and the same-socket bypass at p, the immediate predecessor of v.

## 4. The two A exits force a direct tail

Take the two A exits at v. They can be chosen with distinct pivots. Two direct closures cannot go to one pivot. With a direct and a long closure there, if both x are positive their two n values differ by two, impossible by (3). If the direct suffix is wholly direct, its size is at least three and the other has \(x=2\). Its pivot plus at most one old D give a hit by the ordinary tests. The latter calculation can use the original direct turns of the first suffix, since there is no active section on a missed wholly direct suffix.

Two long closures to one pivot require a common neighboring triangle, since otherwise two independent long links give 16. This makes the two D exits at v legal with H. Either has to close to some earlier site, but includes a complete H, impossible. In this case both D exits and the incoming edge are direct. No two of these can form a parallel pair.

Write \(i<p\) for the distinct pivots.

### Both x positive

The sole remaining case of Section 3 gives precisely the C permission at v. Indeed p is entered by a long link and then uses the direct link to v, so its old turn was A. The returning long link from v uses the very same triangle at p. Test the D exit adjacent to this return socket at v. It is direct, reaches a pivot strictly before p, and its circuit contains a complete C with the long incoming link, hence positive x. This tested exit and the A exit to i are diagonal to each other. They have distinct pivots by the direct-parallel exclusion or the difference of two in n for closures to the same pivot. Both suffixes have n at least eight since their sizes are at least three and both miss with positive x. Section 3 applies to this pair without the exceptional case.

### Only the shorter x is positive

As above, \(x_p=2\) and \(p=m-1\). Replacing the last direct edge of the longer suffix by this long link leaves at most three D turns. The ordinary tests force length five, with three D turns after the replacement. In particular the old turn at p must be A, since at most one old D occurred in the longer direct suffix. Thus V is available. Its specified D exit is direct and cannot close to p, so its suffix includes a complete V and hits.

### Only the longer x is positive

The shorter suffix is direct of size at least three. The accounting for \(W_i\) in (3) leaves only a single unit for ordinary sites with two direct links, apart from the pivot itself. More explicitly, each C contributes zero, each section counted by \(f_i\) contributes at least two, all other sites contribute zero or one except i. If \(r_i=0\) the total is at most zero and i contributes at least minus one. If \(r_i=1\), i contributes nonnegatively by the long-run observation after (2), and the total is at most \(1+2f_i\). An E or four-site section with a direct outgoing link after its final D contributes three, spending the extra unit.

No complete C, E or four-site section of the longer suffix can extend **strictly past** p. Indeed it would have to start at p or earlier, by the long entrance. It would leave a D inside the shorter suffix, whose direct one-D test requires at least five sites. A C could extend just one site after p, leaving at least two more sites strictly before v with two direct links each. An E or four-site section has a direct departure, so already consumes the extra unit. It can extend at most two sites past p, since a four-site section beginning exactly at p would give M in the shorter suffix. At least one further interior site would need an extra unit. These are contradictions.

Thus the direct tail from p to v has size exactly three, since each interior site costs one. It is an all-A triangle. The site p itself cannot cost one more unit. It therefore either

* is entered by a long link with old turn A, or
* ends a C section.

It cannot end an E or four-site section since the direct departure would consume the extra unit. The two possibilities give exactly E and the four-site extension of C respectively. Test the designated D exit at v. It cannot go to p or the intervening site, since another direct edge is impossible and a long one gives a hit by replacing the corresponding edge on the direct triangle.

If the new pivot is the first site of a four-site extension, its suffix would include M and hit. Otherwise the tested exit has a pivot strictly before the new section and its suffix has positive x. The old pivot i is also strictly before the new section. For the four-site extension its first two sites are a complete C in the longer suffix, as just shown.

The tested D exit and the earlier A exit to i are diagonal at v. If both reached i, the only case left by the same-pivot arguments above would use two long links sharing a triangle. But then their sockets at v can be linked by the three-triangle chain. Relative to incoming socket 0 let the A exit to i be 1, the new D exit 3, and the direct triangle closure 4. On this last direct triangle, the turn between 0 and 4 can instead use \(0,1\), the chain from 1 to 3, and \(3,4\). Its augmented price ranges from 10 through 13, so 12 with two A minima gives 16. The three triangles are independent of the direct passages at the other two pentagons. Thus the two pivots are distinct. Both n values are at least eight and Section 3 gives the contradiction.

## 5. The direct ending

Both A suffixes are wholly direct and have no complete sections. Apply the direct rotation of [Section 5 of diagonal chains](diagonal_chains.md#5-direct-tails-and-the-last-two-exits). It uses only these suffixes and the direct circuit tests. Earlier permissions keep their earlier edges and outgoing link. If a rotation deletes the final D of a four-site permission, its initial C remains valid. Thus no old D is strictly inside the longer suffix. The argument there gives \(m-i\ge7\). In fact \(m-i\ge8\), since an eight-site direct suffix with zero or one D already hits.

Both D exits at v can now be tested under the long-run permission. With an earlier pivot than i the terminal D has its own extra seven units. In (2) this gives \(W\ge 2f+4g+8b-1+7(r+1)\) with r counting only earlier remaining D turns and \(q\le r+2\). So every positive-x or active-section case hits, by the same interval checks. With earlier D turns the direct alternative also hits. For a pivot at i or later a long closing link is excluded exactly as in the paired argument, by the two-T test or replacing the last direct link on the longer A suffix.

We have exactly the same four distinct direct pivots, both D exits with A forward turns, and no old D strictly after the earliest pivot. The final diagonal-pair contradiction there finishes the proof.

## Checks and limitations

The [replay](check_nonisolated_chains.txt) verifies the local menus, finite H check and small instances of the suffix and middle inequalities. It uses [the prior checker](check_diagonal_chains.py) in the same directory. The path argument is written mathematics, without proof-assistant verification. The theorem still requires nonadjacent long sockets and an available neighboring triangle at each such socket outside the privately paired set.
