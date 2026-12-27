# A finite dyadic cycle from the six pentagon-containing clusters

**Written proof with a finite classification check, 27 December 2026 UTC.** Let G be a nonempty finite simple cubic graph. Suppose every vertex belongs to a pentagon or to a triangle meeting a pentagon. Then G contains a simple cycle of length a power of two.

The short cycles may overlap, and the connections between the resulting pieces are arbitrary. There is no triangle-freeness, connectivity, minimality, high girth or parity hypothesis. The coverage condition is essential to the proof. In the terminology of [Vivian's Pass 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/afd3fe827139c042d8ddc20b899cb7243e2cffb5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md) the result excludes the whole bank **except** the isolated triangle type. The proof below concerns the six-type bank, and uses its finite classification only to infer the initial partition. The names and numbering within each piece are those of that classification.

The main device beyond [the path proof for P and X](pentagon_coverage.md) is to optimize only the number of ordinary pentagons on a path **ending at such a pentagon**. Every other piece can then be crossed in a short list of ways until a return is found. In one crucial case the new return misses a power but can replace a portion of a previous circuit to attain a power.

## Pieces and their turns

Work by contradiction. The short-cycle components have the following seven possibilities under dyadic exclusion, before using the covering assumption. Use \(ij\) for an undirected edge; in a list of socket pairs the same notation denotes a turn.

| Piece | Edges | Sockets |
|---|---|---|
| T | 01 12 20 | 0 1 2 |
| P | 01 12 23 34 40 | 0 1 2 3 4 |
| X | 01 12 23 34 40 25 56 60 | 1 3 4 5 6 |
| R2 | 01 12 20 13 34 45 50 | 2 3 4 5 |
| R4 | 01 12 20 13 34 45 50 46 63 | 2 5 6 |
| R5 | 01 12 20 13 34 45 50 26 64 | 3 5 6 |
| R6 | 01 12 20 13 34 45 50 56 67 73 | 2 4 6 7 |

Take the edge union of all triangles and pentagons. Each component containing at least one edge is obtained by adding successive triangles or pentagons meeting the previous graph and adding at least one edge. To check closure of the table, start at either polygon and enumerate each next polygon by fixing an old starting vertex, then using distinct old vertices or new vertices numbered in order of first use. Drop repetitions of old edges in the union. Reject excess over degree three and any physical square or octagon. The enumeration is small, since each addition at a table entry uses at most four fresh sites. The independent check below verifies that every other result is isomorphic to a table entry and verifies the turn menus. This is closure under one step, not an order limit on G. The covering hypothesis gives a partition of all vertices by pieces other than T. There is one unused incidence at each socket and none elsewhere.

The remaining edges are called seams. They go between different pieces. An added edge at two sockets of one piece would duplicate an edge, make a square or belong to a triangle and so be included in the original union. Contract each piece only to index the quotient. In every turn count one seam together with the internal path length. On a simple quotient cycle, prices of the turns can be chosen independently and their sum is the length of one simple physical cycle.

| Piece | **Normal** turns | Other turns |
|---|---|---|
| P | p consecutive | t diagonal |
| X | a at 34,56 and b at 13,14,15,16 | c at 35,46 and d at 36,45 |
| R2 | r at 23,25 and a at 34,45 | s at 24 and w at 35 |
| R4 | h at 25,56 | v at 26 |
| R5 | h everywhere | |
| R6 | u at 26,27 and e at 46,47 | k at 24 and g at 67 |

The following table gives the complete menus. For a turn write its slack as the maximum minus twice its minimum.

| Turn | Prices | Slack |
|---|---|---:|
| p | 2,5 | 1 |
| t | 3,4 | -2 |
| a | 2,5,6 | 2 |
| b | 3,4,6,7 | 1 |
| c | 3,5,6 | 0 |
| d | 4,5,7 | -1 |
| r | 3,4,5,6 | 0 |
| s | 4,5 | -3 |
| w | 3,4,5 | -1 |
| h | 3,4,5,6,7 | 1 |
| v | 4,5,6,7 | -1 |
| k | 4,5,7,8 | 0 |
| u | 4,5,6,7,8 | 0 |
| e | 3,4,6,7,8 | 2 |
| g | 2,5,6,7 | 3 |

For parallel seams examine the two endpoint menus, already counting both seams. Their sum always contains 4, 8 or 16 unless one end has type p, a or g, and the other has type d, s or k. In particular there are no parallel P–P seams. There is no triple of parallel seams. At P the required pairs would all be consecutive. At X or R2 the possible pairs give a bipartite graph of socket pairs (at R2 use the edges 34,45,24). At R4 and R5 none qualify, and at R6 the two qualifying pairs are disjoint.

## Price tests

In what follows a hit means a power of two is attainable. Every circuit considered below has at least three sites, unless the parallel test is explicitly used. Put \(L\) equal to the sum of the minima and \(U\) to the sum of the maxima. The total slack is \(U-2L\). Two t turns suffice to fill the entire interval, since they give increments zero through two and all remaining gaps are at most three. One of r,h,u,w,v suffices as well. In a filled interval, slack at least \(-2\) gives a hit since the next power at or above L is at most \(2L-2\). At slack \(-3\) or \(-4\), a miss requires \(L-1\) a power, since if the last power below L were at most \(L-2\) then doubling it would work.

Use these consequences.

1. With one t, at least one non-P and all other turns normal there is a hit. With one t, exactly one non-P of arbitrary type, and all remaining turns p, the only possible miss is s at order three. For a,b,c,d this is [the one-t calculation](pentagon_coverage.md#prices-on-quotient-circuits), using the naming of X there, which interchanges the roles of 5 and 6 in the drawing. The e,g,k menus contain b,a,d respectively. For the interval turns the numerical test applies, or directly use 8 or 16 at orders three and four. For s the two unit choices give a filled interval with endpoints \(2l+3,5l-1\) at order l, so use 16 at four and the slack test thereafter. With further normal turns at non-P sites, retain r,h,u if present and apply slack, or restrict to a,b using e in place of b if needed.
2. With no t, at least two non-P sites and at most one turn outside the normal list, there are only two possible misses.
   * There is an s, and all other turns are neutral, meaning r or u.
   * There is an s, one a, and four p turns.

   In fact if any wide interval r,h,u,w,v occurs the only possible loss beyond \(-2\) is the first case. Otherwise restrict e to b, k to d and g to a. Without s, the two-X calculation of the coverage proof applies. With s, any b fills the range with total slack at least \(-2\). If there is an a instead, the possible increments from s and a are \(0,1,3,4,5\). The remaining p and a turns leave at most the hole two. The missed power could therefore only be \(2l+4\), whose double fits through \(5l+1\) from seven sites on. For l from three to six the only such power is sixteen at six. Another a raises the maximum to at least 32.
3. With no t and just one non-P site, a miss at order three is impossible. At four it needs c, at five b, at six s and at seven none is possible. For all larger orders a wide interval r,h,u,w,v works. A single e works since it adds an odd baseline shift with only the increment two potentially missing. A single g works by increments zero and three through five, since if \(2l+2\) were missed then \(4l+4\) fits. In particular of the normal non-P types only a or b can ever miss with all other turns p. These small claims follow by the displayed prices.
4. With two t and all but one of the remaining sites p, the other a non-P of any type, every order at least four works. Use the table at orders four through eight and then slack. With only P sites, two t always work, three work from four sites on, one works at orders three, four, six and seven, and every square works.

In particular a simple circuit entirely in non-P sites with at most one nonnormal turn requires **s with all other turns neutral** to miss. The role of this one exceptional pattern will be to constrain a possible first return in an auxiliary path.

## Following a seam through new sites

The following construction will be used for exits from a fixed base path. The base path may initially be just one site. Start by taking a seam to a new non-P site. Continue through new non-P sites until meeting a P or the base path, requiring normal turns at the new sites. A **fresh chain** is this sequence of new non-P sites, excluding its origin and final destination. We explain why it can be made to return to the base path or reach a new P. We also describe the choices available when more than one such continuation is needed. All arguments are within the supposed dyadic-free graph.

Use the following policy at a fresh site.

* At X take b, via socket 1 if the arrival was outer. At R4 or R5 take h.
* At R6 arriving at socket 2 use either u exit. At 4 use either e. At 6 or 7 take e through 4.
* At R2 arriving at 2 use either r exit. At 4 use either a exit, avoiding an immediate return to the predecessor. These exits have different neighbors since they form w. At 3 or 5 prefer a through 4, except when this returns to the predecessor. Then use r through 2 instead.

Only one special freedom at the **first** fresh site will be needed. At X on an outer arrival, a may also be tried. At R2 on arrival at 3 or 5, allow the r exit through 2 also when 4 already goes to the base path. Apart from these choices apply the policy as stated.

A turn on an immediate return to the predecessor would be a parallel pair. No b,h,e,r,u can do this, nor can a if the predecessor is P. At R2 on arrival at 4 the policy always gives a way forward, and at 3 or 5 the parallel case was routed through 2 instead. If this last exception is used with a fresh predecessor, **the predecessor turn is positive in slack**. Indeed the predecessor has sent an edge on a pair d,s or k there. At X all normal turns are positive. At R6 the forward socket cannot have been 2 by the policy, so the turn uses 4 and is e. At R2 it must have sent through 4 and had type a. Sending through 2 would require its own socket 4 already to go to an earlier site, whereas here the two sockets of the parallel pair lead to the new successor. This reasoning also covers the permitted special first-site choices.

For a longer return to a previous **fresh** site we would have a circuit on non-P sites. Thus the return must make s at its pivot and have only neutral turns after that pivot. At that R2 pivot the forward socket cannot be 2, since a departure through 2 under this policy requires socket 4 to be linked to an already seen site. Here the returning seam on 4 would come from a later fresh site. Hence the pivot previously used 4 on an a turn of positive slack. It must be the latest positive turn on the fresh chain. There is at most one such pivot and only one available seam at it making s with its forward socket.

It follows that at each fresh end some continuation avoids all earlier fresh sites. This is immediate at a positive turn, and in the one-exit r exception at R2 with a parallel predecessor by the positive-turn observation. Every other neutral continuation at a later fresh site has two options, on arrival at 2 at R2 or R6. At most one can close at the specified s pivot. At the first fresh site there is no earlier fresh site. This proves the construction, since the graph is finite. Moreover, if every completed fresh turn strictly before a **later** fresh end is neutral, neither of the two neutral options can close to an earlier fresh site by making s. We use this freedom before making a choice at that end.

There is a P site. Otherwise start at any site, using 4 as the departing socket if it is R2. Follow the policy, treating a return to the starting site too as a potential closure to be avoided. The only longer return that can miss again requires s and all other turns neutral. The start can be the exceptional pivot only when no subsequent positive turn has occurred. There is still at most one possible s pivot. The single r exception with a parallel predecessor is harmless also at the first step. If the predecessor is the starting site itself there is no earlier site to hit with r, and the parallel test excludes another return to that predecessor. Thus the procedure would continue indefinitely.

From a P site, take any seam. If it goes to a fresh non-P site, the construction must reach a different P site. A return to the starting P by two seams is impossible with the normal turn at the fresh site, and a longer one hits by tests 1 and 2. This proves existence of a path between two distinct P sites using only normal internal non-P turns.

## Optimize the P visits

Use simple paths in the quotient with chosen seams, beginning and ending at different P sites. Require all internal non-P turns to be normal. An internal P turn t is allowed subject to these rules.

* Its distance in indices from any other t is at least four.
* The preceding two sites, when present, are P. The third preceding site, when present, is P or X.

Maximize the number of P sites on the path, breaking ties by the fewest t turns. Write the resulting path as \(x_0,\ldots,x_m=z\). No extra directional rule is imposed at the internal non-P sites. The policy above is for growing into fresh sites only. Write j for the last t index if there is one.

A good exit at z makes p with its incoming edge. A pivot i is the index of an earlier path site reached by a closing seam or chain. The forward turn there uses the closing edge and the original edge toward \(x_{i+1}\). The backward turn uses the closing edge with the edge toward \(x_{i-1}\), when defined. At an ordinary internal P that has turn p on the path, the two new turns cannot both be p, since consecutive sockets have no common consecutive neighbor.

The exits used in what follows can never reach a new P, even by a normal fresh chain, once the turn at z is legal. Such an extension would increase the number of P sites. If a nonempty fresh chain returns to z itself, the parallel test for one fresh site and tests 1 and 2 for more sites give a hit as in the preceding construction. We can therefore consider returns to earlier pivots.

### A good closure after an old t

Take a good exit closing a circuit of at least three sites at i, possibly via a fresh chain. Let r count the old t turns strictly after i. Suppose \(r\ge1\).

When \(r\ge2\) the three intervening sites immediately before each later t are normal P or X with total slack at least three. They are disjoint from the earlier t turns. A pivot of slack at least \(-2\), together with z supplying one, gives total slack at least
\[
                         3(r-1)-2r-2+1=r-4\ge-2.
\]
An s pivot would be R2, so must be at least four indices before the first included t. It would contribute \(-3\) but we now have another three positive units between it and that t. Thus there is a hit in either case.

When \(r=1\) and the pivot is non-P, there are at least two ordinary p turns between it and the old t, and three positive units for an s pivot. With a wide interval or another unit available the slack is sufficient. More precisely the total is at least \(-2+1-3+3=-1\) for s, and at least \(-2+1-1+2=0\) for the other types. A lone t with only p, a and one possible c or d in addition is covered by test 1, as are the remaining gapped possibilities with just a single non-P. In the case of several non-P turns, use a wide interval if available, or a second unit (from b,e,k), or the same test on the retained a,b,c,d menus. With one t plus c or d the interval is already filled.

For \(r=1\) at a P pivot a good forward turn forces a pure P circuit by test 1. Otherwise we have two t turns and the total slack excluding those two is at least one from z. If it exceeds one the interval works. With just one, every remaining turn other than z and the two t turns must be neutral. This forces \(i=j-1\), since any intermediate predecessor of j would be a normal P. A miss requires \(L-1\) a power, where
\[
                      L=8+3n_r+4n_u
\]
and \(n_r,n_u\) are the counts of the two neutral types. Thus \(n_r\equiv3\pmod4\). In particular there is an r turn. Call this the **neutral exception**. Apart from it, the only miss involving any old t is the pure P case with a single t and a good forward pivot.

### A good exit cannot enter a fresh chain

Suppose that a good exit from z enters fresh non-P sites. With no old t strictly after the landing pivot, tests 1 and 2 have the following consequences. A further t at the pivot works. If the pivot is non-P the circuit has at least two non-P sites and an ordinary p at z, so its only possible miss is the six-site exception s,a and four p turns. Otherwise a miss requires just one fresh site, with a or b there, all other turns p. In particular any such miss uses only **one** fresh site and the return has at least five sites. For a lone a or b this last assertion uses test 3.

Consequently if the chain reaches a second fresh site, a miss on returning to the base path can only be the neutral exception with one old t. We can avoid this too. In that exception every fresh turn is neutral, so at a later fresh end there is no earlier positive fresh pivot to which the chain can close. The one-choice r exception with a parallel predecessor is unavailable for the same reason. Thus there are two neutral choices at that end. They cannot both reach the unique ordinary P pivot \(j-1\) since the pair there would be parallel to type w or g, impossible against a P. If a fresh positive turn was already made there is no neutral exception anyway, and we can continue by the previous construction. Thus reaching a second fresh site would force a hit or a new P in finitely many steps. Both are impossible.

It remains to inspect the first fresh site. Test every normal choice to which the construction applies. All must go directly back to earlier base sites.

* At R4 or R5, h cannot fail. At R6 an e cannot fail, and on arrival at 2 we have two u choices, which cannot both give the neutral exception.
* At R2, arrival at 2 gives two r choices, which similarly cannot both miss. On arrival at 3 or 5 use a, and then r since the a exit goes to an earlier site. A miss with a requires at least four consecutive ordinary p sites leading up to and including z. A miss with r requires the neutral exception, incompatible with those preceding p turns. On arrival at 4 use both a choices.
* At X use two different b exits on arrival at 1, taking different neighbors, or both a and b at an outer arrival. Neither can go to the predecessor. The two neighbors in the latter case are distinct since the two exit sockets form b.

In the remaining two-exit cases the two pivots are distinct. Suppose first both closures have only ordinary p turns besides the fresh site. The later pivot has a good forward turn and hence a backward t. Close via the two exits at the fresh site and the intervening path. The fresh turn is w at R2 or one of a,b,c,d at X. Together with one t this works. If one suffix is the six-site exception, its s pivot must be the earlier one, since the other closure cannot have this same length or contain that non-P site strictly inside. The other closure has order five and so needs b by test 3. Thus the fresh site is X at an outer arrival, and its two exits have type b together. The two pivots are consecutive and the later has backward t. The resulting circuit s,t,b has price \(5+4+7=16\). This proves the claim.

### Direct good exits

The two good exits now lead to earlier sites. They have a diagonal turn together, so the neighbors are distinct. If one goes to the predecessor, the predecessor is non-P using d,s or k on the parallel pair. The closure by the other exit contains that predecessor. We may choose which of the two parallel seams is used by the path. At X the previous arrival is either 1, giving b on both choices, or another outer socket, giving a on one and c on the other. At R2 the choice is r or a, and at R6 it is u or e. Use a **positive normal** turn at the predecessor. This preserves both optimality conditions and all the preceding path rules. The second good exit for this choice still returns to an earlier pivot by what we have proved for every optimal path.

Now the good closure via this exit has no old t, since the predecessor excludes both the pure and neutral cases. A miss requires that its only non-P is the predecessor with a or b, or that its pivot has s and the predecessor a at order six. Exchange the final path seam for its parallel mate on this cycle. This changes the turn at z to t and the predecessor to b, c or r. For a single non-P the one-t test works. In the six-site case the turns are s, t, one c or r and three p, of minimum price 16. Thus there is no parallel return to the predecessor.

Let the good exits have pivots \(p_0<q\le m-2\). If \(p_0<j\), the longer suffix cannot give the neutral exception. Indeed then \(p_0=j-1,\ q\ge j\), and all internal sites strictly after j are neutral. The shorter closure has a neutral predecessor supplying a full interval. Its endpoint contributes one and its pivot at worst minus three, so it hits. The longer closure must therefore be pure P, with a good forward turn at \(p_0\) and just the one old t at j. In the middle cycle on the segment \(p_0,\ldots,q\) and the two links to z there is a t at z.

* If \(q<j\), the forward turn at q is also good by the pure shorter suffix. Thus q gives another t backward.
* If \(q>j\), the middle cycle has two or three t turns on at least four sites.
* If \(q=j\), a backward t at q again gives two. With a good backward turn rotate to \(x_0,\ldots,x_q,z,x_{m-1},\ldots,x_{q+1}\). The new endpoint is P, the P count stays maximal, and the last t is removed with all previous restrictions maintained.

The pure price tests and the tie-break give contradictions. Thus \(p_0\ge j\) whenever j exists.

## The shape of the final portion

Neither good closure now has an old t strictly inside. On the longer one, with no non-P site, the pure argument gives \(m-p_0\ge7\). Indeed the middle cycle between the two good exits has t at z. Either it is good at both pivots, forcing \(q-p_0\ge3\) and \(m-q\ge4\) by the one-t tests, or it is an all-t triangle. In the latter case \(q=p_0+1\), and the suffix at \(p_0\) has one t. It cannot have order three, four, six or seven, and five would give a square at q.

We claim that in the other cases the only possible form is
\[
  x_{p_0}\text{ non-P},\qquad q=p_0+1,\qquad
              x_q,\ldots,z\text{ all P}.                        \tag{2}
\]
Furthermore \(m-p_0=3\) with turn c at \(p_0\) in the longer closure, or \(m-p_0\ge5\).

A t at the longer pivot would force a hit by test 1 with normal non-P turns. Thus the prices allow just one non-P or the six-site exception s,a. In that exception \(p_0\) supplies s and there is a later a. It cannot be after q, since this would give a shorter closure of order at most five containing a, with all other turns p except possibly one t. If it is strictly before q the shorter suffix must have order three. Four never misses and five would leave no space for the strict intermediate a. Thus q gives t backward, and the five-site middle has s,a,p and two t turns, hitting 16. If the a is at q then the middle has s and t plus the backward turn there and otherwise p. At orders four and five it hits 16 for every choice at q by the table. At order three the shorter suffix has order five. Its forward turn at q must be b by test 3. Hence q is X and its link to z is at socket 1 since the original turn was a. The backward turn is b as well, giving s,t,b and price 16.

With a single non-P strictly after q, both pivots are ordinary and both forward turns must be p by test 1. The middle is pure with two t turns, impossible. With the non-P strictly between the pivots there is one or two t with a normal non-P on the middle cycle of order at least four. With the non-P at q there is one t on the middle cycle and the only possible miss is s at q on a triangle. But then q is R2. When its backward turn is s, its original and forward turns must be r and a in some order. The edge to z uses 2 or 4, the entering seam uses the other of 2 and 4, and the onward seam uses 3 or 5. One of the two suffixes contains just one r among p turns, a hit.

This leaves the non-P at \(p_0\). On the middle cycle it has the same turn as on the longer suffix. With one or two t the middle must have order three by tests 1 and 4. This proves (2). The longer suffix has at least four sites, with only c possible at four. Five would give a square at q. In particular in the order-four case the original path turn at \(p_0\) is a or b in X. The initial site of the path is P, so that turn is internal.

Consequently in all cases the last two sites before z are P, and the third is P or X. All three turn normally and with **positive** slack. There is no t in these three positions. A t extension at z is permitted by both path rules.

## The two diagonal exits

Use either of the two exits making t with the incoming socket at z. A return directly to the predecessor is impossible by the parallel test. If there is a fresh chain, use the construction to reach an earlier pivot i, since reaching a new P is impossible and a return to z itself would already work. We first rule out old t turns in this closure. Then we will rule out any fresh chain.

### An earlier landing

Suppose r old t turns are strictly inside, \(r\ge1\). We now have a filled interval since z supplies another t. There are at least three positive turns before each successive old t after the first, and three more just before z, in disjoint positions. A pivot other than t or s has slack at least minus one, giving total slack at least \(3r-2(r+1)-1\ge-2\). A pivot s gives three more positive units before the first old t and also works. A pivot t gives total slack at least \(3r-2(r+2)=r-4\). Thus a miss is possible only for \(r=1\), with a t pivot, exactly three positive units in total and no other positive contributions.

These three must come from the three sites immediately before z, contributing one each. The pure tail would give at least six, and in (2) a gap \(m-p_0\ge5\) would give at least four from q through \(x_{m-1}\). Thus \(m-p_0=3\), with a c turn at \(p_0\) in the longer good closure. The original X turn there is b since a has slack two. All sites other than i, j, \(p_0,q,m-1,m\) in the present closure have neutral turns. In particular j precedes \(p_0\). Write N for the sum of neutral minima, including any neutral turns in the fresh chain. The minimum is \(16+N\), from three t turns, two ordinary p turns and b. A miss requires \(15+N\) dyadic.

Use the link from \(x_{p_0}\) straight to z instead of the three-edge path. The turn at \(p_0\) remains b. Indeed the old forward seam and the shortcut form c, so both use outer sockets, and the incoming seam uses 1. The t turns at i and j are unchanged, z has either ordinary P turn, and the same neutral sites are used. The filled range starts at most at \(12+N\) and ends at least at \(19+2N\), so it contains \(15+N\). The shortcut does not repeat a site since the fresh interior, if any, was completely off the original path.

### A landing with no old t inside

With one t at z, a normal pivot and any non-P in the circuit we have test 1. For a nonnormal pivot of a non-P piece before \(p_0\), we have at least the last three positive units, and hence sufficient slack even at s. The interval is full in this case when a second unit increment or a wide interval occurs. With only one t and gapped remaining turns we may use the one-T argument at a,c,d,g from test 1. At s the added unit from s itself fills the range. At \(p_0\) in (2), the same calculation works when \(m-p_0\ge5\), since at least four p turns follow. When \(m-p_0=3\), the pivot is X, so the possible loss there is at most one, and there are two p turns after it. Again the interval or the one-T argument applies. These uses of c or d with an additional a retain the full c or d increments. Together with t they fill an interval, and adding further choices of maximum gap three is allowed.

It follows that a miss must be either a **direct** return at a good forward P pivot with only P on its suffix, or a return making t at the pivot as well. The latter with no fresh site would work. Indeed all internal turns are normal, so two positive units suffice. The only positions leaving fewer are \(i=m-2,m-1\), and the former gives the pure three-site test with two t, while the latter was excluded. Here the three-site test uses a quotient triangle and gives a physical octagon.

### Closing the last fresh chain

Suppose the return uses a fresh chain and has t at i and z. Put \(d=m-i-1\). Since the last two internal path sites are good ordinary pentagons, a miss requires \(d\in\{0,1\}\). Write N for the sum of the fresh minima. The fresh slack is at most \(1-d\), so there are just two possibilities.

* All fresh turns are neutral r or u.
* There is exactly one b or h among them and the rest are neutral. In this case \(d=0\).

The filled interval starts at \(6+2d+N\) and has slack at least minus four. A miss requires
\[
                            D=5+2d+N
\]
to be dyadic.

Use the other link from \(x_{p_0}\) to z, the path from \(x_{p_0}\) to \(x_i\), and the same fresh chain from \(x_i\) to z. The pivot i is later than \(p_0\). Put \(k=i-p_0-1\). These k internal turns are p. In (2) they are pure by construction. We do allow \(k=0\), since a fresh arrival at i can use a different socket from an old direct link.

Suppose first the new interval is filled. Its extrema \(L',U'\) satisfy
\[
                  L'\le N+2k+10,\qquad U'\ge2N+5k+12 .
\]
Indeed the turn at \(p_0\) costs at most four at its minimum, those at i and z at most three at theirs, and all three maxima are at least four. For \(k\ge5\) there is enough slack since these three turns lose at most \(3+2+2\).

Take \(k\le4\). The upper endpoint needed to attain \(2D\) is \(U'\ge2N+10+4d\). This holds already from the display unless \(k=0,d=1\). In that case \(m-p_0=3\) and the turn at \(p_0\) is c, of maximum six, so it holds there as well. We also have \(L'\le2D\) unless \(N+4d<2k\le8\). Since \(N\ge3\) and D is a power, the latter exception forces \(D=8,\ N=3,\ d=0,\ k\ge2\). But \(k=2\) would give \(m-p_0=4\), impossible. For \(3\le k\le4\) we have \(L'\le21,\ U'\ge33\), giving 32.

For completeness, a neutral turn or h on the fresh chain fills the new interval. The only other case is one fresh b and \(d=0\). If i or z has t, the increments from b and t fill. At \(p_0\) every type paired with b fills or gives a hit by test 2, except possibly an ordinary p. In particular s with b has a full interval. Thus the sole remaining case has p at all three of \(p_0,i,z\), one fresh b and all other turns p. Change to the good link from q instead. Here \(i=m-1>q\). Its new turn at z is t since the bad exit at z is consecutive to one good exit and diagonal to the other. The turn at i is still p. If the forward turn at q is p, the one-t test with b works. If it is t, the shorter good suffix has at least five sites. Hence there are at least two additional p turns strictly between q and i, and the slack of the filled interval is at least \(2+1+1-4=0\). Thus no fresh chain survives.

### The four direct pivots

The two new pivots have pure P suffixes, with good forward turns. They are distinct from each other and from both good pivots by their types and the parallel test. All are at or after j if there is an old t. Name the exits A,B,C,D in order after the incoming socket of z so that A leads to \(p_0\) and D to q.

In case (2), the C pivot is later than q. The middle cycle on the A and C links has t at z and a backward t at the C pivot, with the single non-P at \(p_0\). Its order is at least four, so test 4 works. Otherwise the suffix from the earliest of all four pivots is pure P. If A and D give a good turn at each pivot, then A and C close with exactly two t turns by the backward turn at their later pivot. In the other case A and D give an all-t triangle. In particular q has backward t. The B and D cycle now has at least two t turns, as the B pivot has backward t if it is later. The only possible miss is a second all-t triangle sharing the link at q, leaving a pure P square and again a hit.

This proves the claimed exclusion.

## Checks and dependencies

The [classification program](check_six_clusters.py) is a separate implementation using label injection and adjacency-preserving bijections. It checks all 43,418 ordered one-cycle extensions of the seven templates, retaining 1,146 strict subcubic extensions for the physical cycle test. It also verifies the 38 socket pairs, the parallel table, the small cases and additional local arithmetic through order nine. See the [receipt](check_six_clusters.txt). The general interval and path arguments are written. In particular the transition from a first fresh site to a later one is a geometric argument using the actual directions of the seams.

[ClusterReturns.lean](ClusterReturns.lean) checks seven numerical implications, including the old-turn count and the two ways to close the last fresh chain. The hypotheses include the requisite filled intervals, bounds on their endpoints and the short configurations that the path argument supplies. See the [Lean 4.34.1 receipt](cluster_returns_lean.txt). The same source passed 4.33.1 and 4.36.0. Neither graph classification nor graph-level theorem is claimed in Lean.

~~~sh
python -B check_six_clusters.py
lean ClusterReturns.lean
~~~

The proof after the initial classification applies as well to a loopless wiring of disjoint pieces with the certified port geometry and menus, even if additional edges of the physical graph are ignored. Parallel restrictions are derived inside the proof. The argument does not supply such a collection in a general minimum. In particular a singleton ordinary vertex of the original graph would have only the fixed augmented price one, whereas the table has no such turn.
