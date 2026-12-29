# All seven short-cycle components with separated external triangle sockets

29 December 2026 UTC. Finite theorem by a written proof and local [arithmetic certificate](check_cover_seven.py). This includes the previously outstanding R2. It uses the [mixed proof](covered_mixed.md), its [two-hole extension](covered_mixed_holes.md), and [the R4 and R6 checks](covered_r46.md). No minimum-order argument is required.

**Theorem.** Take the seven physical site types T, P, X, R2, R4, R5, R6 of [the short-cycle classification](six_clusters.md#pieces-and-their-turns), vertex-disjoint. Use one real exterior seam per socket, except at most two missing incidences. Seams join different sites. Impose the following two restrictions.

1. No seam has two ends that both lie in triangles of their own sites.
2. No T sends two seams to a single P.

Then any nonempty such graph has a simple dyadic cycle. In particular this holds for every subcubic graph with at most two bivalent vertices, covered by triangles and pentagons, **if no edge joins disjoint triangles**. Indeed the seven-type argument partitions it by the components of its 3- and 5-cycle edges. Its first restriction follows, and a double from a T to one P would either give a square or make the T meet a pentagon. The abstract site version even allows the two adjacent triangles internal to an R4.

We assume throughout the verification that no dyadic occurs. Every indexed circuit is simple on its used sites. All local options within one visit are alternatives with the same outer contacts. Prices count one outgoing seam per visit.

## Added rows

Use [the previous turn tables](covered_r46.md#additional-price-rows) and let \(w_0\) denote the number of seams without a counted thick end. Counted thick means as in that note, including for the old groups. It suffices that only actual triangle sockets are counted, since no two such sockets are joined by a seam. At R2 only socket 2 is thick. Its physical drawing has triangle \(012\) and path \(0,5,4,3,1\). The rows are

| Pair | Row | Prices | \(c_0\) | Bonus |
|---|---|---|---|---|
| 23,25 | r | 3,4,5,6 | 0 | 0 |
| 34,45 | a | 2,5,6 | 1 | 1 |
| 24 | s | 4,5 | 0 | −3 |
| 35 | w | 3,4,5 | 1 | −2 |

Here \(c_0\) is one minus the counted thick ends, and bonus means maximum minus twice minimum minus \(c_0\). The total slack is \(w_0\) plus the sum of the bonuses. Outside groups all successive differences are at most three.

## Indexing the physical groups

The [checker](check_cover_seven.py) builds all the following drawings from the original sites. Use the displayed numbering in the cited notes. A group does not require that every internal edge be used by a turn. Its full menu is enumerated by simple paths between the specified distinct ports.

### Triangles first

Besides the original TPP triples, take the quotient triangles with one T and the other two turns p or a, at least one of the latter at R2. Here the actual row a is required, not a row reduced to a in a later price calculation. The other site can be P, X or R2. These selected triangles consist of disjoint triples or doubles sharing exactly the opposite seam.

For detail, T has no parallel pair to a site by the two-site test and the T–P restriction. No extra internal seam in a selected triangle is possible. For the added singles this follows by the physical price of the prospective seam and a path in the triangle between its ends. The checker tests all pairs in different constituent sites. A remaining exception from T to P is expressly forbidden. Hence two triangles sharing T would share a seam from T to one site, with different other sites. At the shared site's socket on that seam, two distinct possible adjacent partners require P or R2. At P the partners are diagonal and the original outer-square test works since a contains p. At R2 they are 3 and 5, giving w on the outer square, which hits against T and two p or a rows.

At a shared site other than T with no other common site, use [the original crossing at P](covered_mixed.md#prices-groupings-and-notation), since each outer excursion still admits 5 and 8. A shared R2 would need two disjoint a pairs, impossible. At X the two pairs are 34 and 56. Connect across them by the disjoint paths \(3,2,5\) and \(4,0,6\). Each outer excursion admits six, giving sixteen in one cycle. The only remaining overlap shares the two non-T sites and their connecting seam. It can have at most two T's, by the two possible adjacent partners at that seam. Both non-T sites must be P or R2. No other selected triangle can meet the double.

Keep the original names L,B on P-only partners. For an added triple the checker places the first site at offset zero, the second at ten and T at twenty. At each partner the ordered pair lists first the seam to T and then the seam to the other partner. The two R2 orientations are \(34,43\), up to reflection. At P use \(01\), at X use \(34\). The resulting triples with partners R2–P, R2–X and R2–R2 are respectively M1–M2, M3–M4, M5–M7, interchanging like partners when needed. A double adds a T at offset 23, with the two outer contacts and shared seam in order \(3,4,5\) at R2, \(0,1,2\) at P. The added doubles are N1 at R2–P and N2 at R2–R2. In N2 count no sockets as thick. In the other new groups count the remaining original triangle sockets.

### Doubles

Among the remaining single sites the pair-price test leaves only \(p,a,g\) against \(d,s,k\), since the T against t case is already excluded. There are no triples since the qualifying pairs at a site form a triangle-free socket graph. At R2 all qualifying pairs use socket 4. Two disjoint doubles cannot meet at X or R6 by [the old X](periodic_overlap.md#from-the-physical-graph-to-a-simple-quotient) and [R6 crossings](covered_r46.md#double-incidences). The cross lengths in X at two a's total four, and opposing s still offers augmented price five, giving sixteen. At R6 the crossed paths total five. The checker verifies the two exterior prices plus this and the other two seams can always give sixteen.

At P the crossed match costs three and the opposing menus are d,s,k. There is a choice giving sixteen unless both are s, as checked directly. Thus the initial doubles are isolated pairs or one P with exactly two R2 partners, using a pair of s's. These latter stars are disjoint because both s turns spend the unique R2 socket 4.

Make the initial fusions, allowing all the previous groups. Use J1 through J5 when s at R2 meets p, X-type a, g or either orientation of R2-type a respectively. Use J6,J7 when a at R2 meets d at X, and J8,J9 when it meets k at R6. The two orders at R2's a are retained in each of the latter pairings. Reflection gives the remaining drawings. Name the P with two R2 partners K1 through K4, using all orders at P pairs \(01,23\).

The two-site test, also with ungrouped sites, now has the following complete list of remaining possibilities as recorded in [the receipt](check_cover_seven.txt).

* The previous T cases at L,Q,Y are excluded by the original T–P test or the double-triangle grouping. At J1 the T against \(12,14\) is likewise a T–P double. At M1 the T against \(5,12\) gives N1 and was already included.
* The case at Y with t gives W. At Y with s use contacts \(4,13\) or \(5,13\), fusing one more R2 into O1a,O1b,O2a,O2b with both assignments. At J1 with s a second pair within its P would have given a K group. Otherwise use \(3,13\) or \(5,13\) to fuse R2 into A1a,A1b,A2a,A2b.
* At L with t retain the possible pair \(6,11\). This never gives a normal P turn or a high group turn.

For K the check also tests any extra internal seam between its two outer R2 partners and the other cross-site pairs. The secondary fusions can be made in any order. An additional double on the same group would need socket 13 again, and the newly absorbed R2 cannot participate elsewhere. A new triple would require every pair at its second site to be t or every pair to be s as appropriate, impossible. No later group has an unaccounted two-site case, even against a group formed later. Thus all physical sites have their sockets accounted for by the indicated groups and the remaining seams or holes.

## Path choices

Use [the two-hole path rule](covered_mixed_holes.md#orienting-the-permissions), with the following specifications. Retain T,p,a,b and the [H,V,u,e,g turns](covered_r46.md#path-rules-and-groups). At R2 allow r and a internally. Use these choices when testing both terminal exits there. In particular with arrival 2 use both r's, at 4 use both a's, and at 3 or 5 use r and a. At X on arrival 1 use the two b's to 3 and 4, which have **mutual turn a**. On an outer arrival retain the original two exits. As before at R6 on arrival 2 test both u's, and otherwise keep both choices on \(4,6,7\). At R4 and R5 test both exits.

Use the old high criterion \(c_0\ge0,\ S-c_0\ge3\), with the old W exclusions and also removing the price type of \(23,25\) at O1a. Here and in the code a type includes the count of thick ends. There is a high exit on every arrival, and a high pair surviving any one hole. There is one additional conditional turn
\[
               \alpha=J1(12,14)=\{3,4,8,9\},
\]
with bonus two. Permit it on the path if either neighbor is P. At a terminal permit it if the predecessor is P. This condition is reversible.

At a t allow the same long and X-short permissions as before. There is one new **R2 permission**, described in the left-looking direction. At index s for the t take \(i=s-5\), with R2 at i and four intervening good P's. Require the same two chords from s to i and \(i+1\) using the adjacent exits at s. The chord with the path edge to \(i+1\) must give row s at R2 (the letter, not the index). At \(i+1\) allow either backward P turn. Use the same tag order, all right-looking permissions before all left-looking ones, with the reversal of the new permission allowed when using both directions. As in the two-hole argument start with forward permissions only when a fixed prefix is needed.

### Prices of the new short section

In the old, first bypass and second bypass options of [the three-passage test](covered_mixed.md#the-price-of-a-complete-short-section) the R2 row on the first and third option is a or r. The second option has the other row, since the two sockets facing into the short section are 2 and 4, leaving the outside incidence at 3 or 5. If \(f\in\{a,r\}\) is first, \(f'\) the other, \(j\in\{p,t\}\) the backward row at its successor, the three sums are
\[
                        f p^4 t,\qquad f'v,\qquad f j v',
                       \qquad \{v,v'\}=\{p,t\}.
\]
The checker verifies all eight choices. Their union contains a full interval of width at least five and slack at least four. Both exterior sockets are nonthick, so the compressed section has bonus at least three. Two short sections cannot meet at the same R2 since both would require its pair \(2,4\). The earlier pair of X-short sections meeting at X is treated by [the joint check](covered_mixed_holes.md#short-sections-in-a-returning-suffix). A reversed R2 permission ending exactly at the tested R2 terminal uses its ordinary closing seam as the outside incidence there, since its pivot is strictly before the initial t when that t is being compressed.

## Suffixes with a group

Use a tested exit at v. Compress complete short sections as before. A remaining short t looks left with its sponsor at or before the pivot, and has a nonthick incoming seam. The gap argument is unchanged: between consecutive remaining t's a permission looking into the gap has to be long. Its seven seams survive, since the interior of a short section cannot overlap such a good P run except by meeting at a possible endpoint. Thus for r remaining old t's,
\[
        w_0\ge1\ (r=1),\qquad w_0\ge7(r-1)\ (r\ge2).
\]
A compressed section suffices for absorption and gives slack at least \(w_0+3-3r-3\ge-2\). Without compression two or more t's give the old interval hit from \(w_0-3r-3\ge-2\).

For at most one old t use the [original packet test](covered_mixed.md#a-finite-sum-check-with-no-cutoff-on-length). Keep every group row at the given level, every single-site pivot, and use p,a,b,u,r and T,V as the other basic letters. H,e,g at ordinary positions may be reduced to b,b,a respectively. All real prices in the reduced sums remain available, with the same counted thick ends. The checker confirms the following.

1. With at most one arbitrary pivot, no old t, all groups high or permitted \(\alpha\) except possibly the pivot, and at least one group, the only misses are two-site cases listed above or
\[
              y,t,p,p,p,\qquad
              y\in\big\{\{2,5,9,10,12\},\{2,5,9,10\}\big\}.
\]
The two price types occur only on \(12,13\) and \(13,14\) in Y and J1 respectively.

2. With one old t and a **nongroup** pivot, use \(w_0\ge1\) when all group turns are high, and \(w_0\ge2\) if \(\alpha\) is present. Indeed \(\alpha\) has its own nonthick seam to a P in the suffix. This is different from the incoming charge at a left-looking t since the latter is preceded by a P or X. For a right-looking long t seven seams suffice anyway. Besides the five-site exception, the only possible misses have three sites and prices \(s,t,\text{group}\). Such a circuit with an old internal t is impossible. Neither of the preceding sites s or group is a permitted immediate predecessor on a short or long left permission, and no right permission can end within the remaining single edge.
3. With one t and an arbitrary group pivot use the six intervening p's and \(w_0\ge7\). The t has a long permission since a group pivot cannot truncate a short one. This always hits.

For clarity the two packet lists for rule 2 differ by including \(\alpha\) or not. The list with \(\alpha\) at threshold two can test some extra words. An allowed nonnegative-\(c_0\) letter has nonnegative slack, and pairing any allowed positive-\(c_0\) letter with T or V also yields nonnegative slack. All these packets have successive gaps at most six. Thus every certified interval of width at least five and slack at least minus two covers every extension of that case as in the original proof.

No group can be terminal. The only remaining exception requires the indicated y and hence a P predecessor. In J1 with arrival through 12 or 14, the \(\alpha\) test is therefore permitted and gives a nonspecial turn. With arrival through 13 use both y exits. They cannot land at the same P by the \(12,14\) price test. This also covers the old Y case with its two high exits. An exceptional group pivot at an ordinary terminal would require an internal t in a short suffix with a group pivot, impossible by rule 3. An internal y with terminal P is excluded as in [the original comparison](covered_mixed.md#charging-old-diagonals): the middle test with y and two or three t's works for both types, as checked. The sole possible remaining double P–L cannot be a good-exit digon. Thus the two ordinary exit pivots are distinct and different from the predecessor, with no group in the longer suffix.

## The three-circuit calculation

Let \(i<j\) be the two pivots. The circuit from i is the longer suffix, from j the shorter, and the middle circuit uses the segment from i to j and both closing seams. The longer suffix has at least four sites. Its turns away from the pivot are ordinary except for at most one old t.

For the next two tests what matters is a **full sum interval**. In a nongroup circuit each of V,H,r,u,w already supplies one after adding the other rows since it has width at least two. Two unit increments on t or on t and T also suffice.

* With one old t at position q and a full interval, a miss requires t at i. In detail a normal pivot has nonnegative bonus and \(w_0\ge1\). A nonordinary X pivot has bonus at least minus two and sees at least three nonthick seams before the old t, or a long run after it. This applies to an X-short permission because that X may coincide with the pivot. A nonordinary R2 or R6 pivot similarly has a long run, unless a new short starts at R2 itself. That permission gives four consecutive nonthick seams even without the first one, sufficient for the s pivot's bonus minus three. When a short is truncated inside the good P run, its pivot is P. Thus a miss has t at i and \(w_0+\#a\le3\), counting also reduced g as a. Consequently \(q-i\) is one, two or three, with intervening good P's. Right-looking permissions are excluded by their full long runs in this case.
* With no old t but a full interval, a miss requires either t or s at i and \(w_0=0\) with every other bonus zero. Both sockets of t are nonthick. For s, allow either order of its two sockets, one thick and one nonthick.

The checker extends [the R4/R6 inventory](covered_r46.md#an-old-t-on-the-longer-suffix). Here are its conventions.

* At v keep the first and second exit turns and their mutual turn. At j keep the old, forward and backward turns. These are the actual ordered triples on the three distinct sockets, with the tested-exit restrictions above. There are 17 terminal profiles and 38 later profiles including the counted ends. For the closing chord at j remove combinations where both ends are known to be triangle sockets. In particular at R4 these true ends can be read from the triple \(H,H,V\), even when a turn H did not count the thick socket. A socket belonging to V is an actual triangle socket. At the first pivot the one-old ordering uses a t, and the no-old ordering enforces a single counted thick end on its closing seam.
* For an open segment between fixed sites with h inward thick ends counted in the longer suffix, let n count T,V together and m count positive \(c_0\) letters. Allow any number of the neutral r,u. As before the nonthick count and reduced slack are
\[
                   w'=1+m-n-h,\qquad S'=w'-1+h+\#a .
\]
For exact inventories use arbitrary orders of these internal rows in the sum only. Let other positive letters be p or b, using the containments already mentioned. For \(n<6\) and fewer than five u and six r, use the exact word unless its sum is full of width at least two and minimum at least sixteen. The code uses this latter relaxation only with a u or r or \(n\ge2\). All larger counts satisfy the same fullness and minimum bounds. On every relaxed row use all 16 residues for its lower sum with exact reduced slack, just as in [the original residue test](covered_mixed.md#the-two-ordinary-exits-with-a-triangle-in-the-longer-suffix). In every circuit that uses a relaxed row the sum is then full and has minimum at least sixteen. A miss requires \(2(1+((L-1)\bmod16))<-S\).

* Use precisely the earlier inventory cuts around i,j,q for one old t, keeping \(w_0\le3\) and at most two a's per inventory. In the no-old case it suffices to take the two segments between i,j and j,v, both with \(w'=0\), no bonus, and to use the forward t or s at i. Each of the two shorter circuit tests uses its own turn at j and at v. The inventory between j and v excludes j and v themselves. The earlier width and ordering constraints may be relaxed when a count is just an overestimate.

In the one-old test 4,209 longer-suffix candidates survive the first two misses and seam bounds. In the no-old test 636 survive. Among these, simultaneous misses require a shorter quotient triangle already absorbed: 6 and 3 cases of TPP, and 70 and 14 of T with an R2 respectively. For the latter the open segment is one actual T. The contacts at j and v give p or a and one of their two triples is \(r,a,s\) or \(a,a,w\), so **an actual R2** has the a turn. No conclusion about the type of a position reduced to a in an open inventory is used.

### The remaining words and one sparse exception

Without the full-interval cases, treat a nonwide e or g as b or a in the original arithmetic. A k pivot contains d. The nonordinary R2 pivot w already gives a full interval. A t together with any X row works by [the one-t test](pentagon_coverage.md#prices-on-quotient-circuits), and T with a b or k provides a full interval as well. T together with an X in the remaining one-T case is covered by [the T/X packet test](covered_mixed.md#a-finite-sum-check-with-no-cutoff-on-length). If all other sites are p, the original single-T proof applies. When a is an R2 or g is R6, its a row already suffices for those exclusions. With just a single e and all other p, the only possible length from the b test is five, which hits using 8 at e. With a single k the d test always works.

The new pivot not covered this way is s. With a b or e it already fills, and with T or a t it has the second unit. Thus here consider s and otherwise only p,a,g. For a circuit of length h with at least one a, keeping just one a and replacing any further a by p, the sums fill between \(2h+2\) and \(5h+1\) except for the increment two above the minimum. Indeed the initial increments from s and a are \(0,1,3,4,5\), and each further p adds either zero or three. Thus at \(h\ge7\) even when the omitted value \(2h+4\) is a power, the next power \(4h+8\) is available. The finite tests leave just \(h=6\) with one a. A g contains a, and an extra a or any g at six gives the missing upper endpoint 32. With six and one a, the checker enumerates its position, the two exit and later-pivot triples and both shorter circuits. It finds no simultaneous miss.

Suppose s and otherwise p's occur on the longer circuit. For \(h<6\) this hits. In the middle, s and t at v and the backward p or t at j work at every length at least four, by the finite checks through eight and the full interval slack thereafter. Hence \(j=i+1\). Length seven already works on the longer circuit, and at length eight the shorter circuit of length seven hits at either p or t forward. At \(h\ge9\) the last seven steps qualify for long permission. At \(h=6\) the chords are exactly the new R2 permission, regardless of which backward turn is available at j.

The old pure P and X cases are as in [the original endpoint proof](covered_mixed.md#without-t-or-groups-on-the-longer-suffix). The new R2 permission cannot prohibit the needed rotation: only the last old t is removed, and any earlier right-looking short permission would have to end at X or R2, not at the changed P. The condition on \(\alpha\) is also preserved. Its neighboring P can be s itself, whose type is unchanged. Its incident seam into s from the left is unchanged, and there are no groups after s.

## The final bad exits and the two holes

For a new bad exit whose pivot precedes i use [the same final test](covered_mixed_holes.md#the-charges-with-both-directions-allowed). A short permission is complete with its unchanged outside contacts, and even the new bonus three suffices. With a long permission the terminal seven seams pay separately. The group tests above apply, and all other new rows either give a full interval with t or contain one of the tested X rows. In particular s as the new pivot gives two units together with the terminal t.

Thus in the s-pivot exception both additional pivots are later than \(j=i+1\), on P, with p forward. Neither can repeat a good pivot or the predecessor, by the parallel grouping. Name the exits in order A,B,C,D from the incoming socket at v, taking A to i and D to j. On the diagonal B,D use the middle from j to the B pivot k. This has t at v and t backward at k since the latter was old-good and is forward-good. The only possible miss is the all-bad triangle, so \(k=j+1\). But the circuit \(x_i,x_j,x_k,v,x_i\) then gives \(s,p,t,p\), a hit. The case with X at i and the purely pentagonal ending are unchanged.

The [hole argument](covered_mixed_holes.md#keeping-the-holes-behind-the-endpoint) now applies. At each R2 there is a normal pair after any one hole, since r or a is permitted. The new groups meet the live-pair requirement as checked, and no high pair can be the exceptional double. The \(\alpha\) turn needed at a terminal has its P predecessor there. When a path is reversed, that P remains adjacent. When extended, a right-looking short ending at the current site acquires its required ordinary exterior turn. When rotating, no prior right-looking short uses the changed successor, and the earlier checks cover the long tags. Hence the finite conclusion follows.

Finally the [linear uncovered fraction](covered_mixed_holes.md#linear-uncovered-fraction) applies. R2 has just four sockets and its two nonsockets are adjacent, so a nonempty partial subset using no sockets cannot have deficit below three. All other original-site checks were already made. Only original sites, not fused groups, enter this last boundary calculation.

Run `python -B check_cover_seven.py` beside the earlier mixed checker. The [output](check_cover_seven.txt) is a local computation, not a graph census or a formal proof. This result still has the exterior incidence hypotheses in the statement.
