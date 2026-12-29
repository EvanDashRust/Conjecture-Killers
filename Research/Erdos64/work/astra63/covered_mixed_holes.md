# Independent triangles and overlapping pentagons with two missing incidences

29 December 2026 UTC. This extends [the mixed coverage theorem](covered_mixed.md) by allowing two missing seams. It uses its actual socket menus and finite arithmetic certificate. The extra [calculation](check_covered_mixed_holes.py) concerns two short permissions meeting at one X.

## Statement

Let a nonempty finite subcubic graph be a disjoint union of the sites T, P and X of [the mixed theorem](covered_mixed.md#prices-groupings-and-notation), and optionally R5 of [the short-cluster table](six_clusters.md#pieces-and-their-turns), together with seams between different sites. Each socket has one seam or one missing incidence, called a hole. Require no seam between two T sites and no double seam from a T to one P. If there are at most two holes, there is a simple dyadic cycle. Thus the same conclusion holds in a subcubic graph covered by triangles and pentagons with no triangle meeting a pentagon, no edge between disjoint triangles and at most two bivalent vertices. The original partition argument applies unchanged at degrees at most three.

Suppose the contrary. Use the same TPP and double-seam groupings. Every grouping or exclusion uses only present seams on actual circuits. Keep the notation \(p,t,a,b,c,d\) for the ordinary-site price rows and \(Y,Z,W,L,B\) for the groups. The residual quotient is loopless. Its only possible parallelism is a pair between P and L, with diagonal \(t\) at P and the pair \(6,11\) at L. A site of the quotient is defective if it has any hole. We work within one connected component. No component has just one site, since each site has at least three sockets.

### The additional R5 site

R5 has the triangle on 0,1,2 and three two-step arms from these sites to 4 via sockets 5,3,6 respectively. Its augmented menu at **every** pair is \([3,7]\), containing both X rows b and c. None of its sockets is thick. Against any ordinary site turn or group turn it gives a hit in a two-site return, as checked directly below. It therefore creates no new grouping or digon. Treat it as X for the occurrences of P or X at the start of a long permission. Its internal path turn is always permitted and is priced as b.

For all ordinary arithmetic tests one may take b at R5. When the three socket prices at a terminal or later pivot are needed together, take b,b,c, in the order of the corresponding test. These three rows are included in the three prices on the actual socket pairs, and b,b,c occurs at an X, using its central socket as the middle of the ordered triple. Thus all three-socket arithmetic remains valid. The R5 terminal has both these b exits. No distinct turns at a given site need to be used simultaneously. R5 cannot serve as the X in a short permission or its exceptional suffix. Against any positive number of intervening p's on that particular closed circuit, its **whole** menu plus the p's has a full interval of positive slack, giving a hit. In particular no short section needs a nonexistent fourth socket at R5.

## Orienting the permissions

Use paths of distinct quotient sites with the internal normal and high restrictions of [the path rule](covered_mixed.md#path-rule). Each internal t must carry one of its permissions, long or short. Say the permission **looks left** if it uses the preceding part of the path, with exactly the conditions of that rule. It **looks right** if the reversed path gives such a permission. In particular the two seams in a right-looking short permission use the sockets adjacent to the **outgoing** socket of that t.

Use either all left-looking permissions, called the forward rule, or the following reversible rule. In the list of t's in path order, all right-looking permissions precede all left-looking ones. Either list can be empty. Reversing a path swaps the two directions of the tags and reverses their order, preserving this rule. A new t at the current last site, when permitted on extension, is always given a left-looking permission.

There is no restriction on the first site, even if it is X. A short section may have its X at a path endpoint. It does not require an incoming or outgoing seam missing from the path at that endpoint. The requirement on the forward turn made at X by the two seams **towards** the short section still holds by the same three- or four-step physical circuit test.

## Short sections in a returning suffix

Take a tested ordinary or high terminal exit leading to a pivot i. It gives the suffix circuit to be tested. Its path goes from i to the terminal v and it closes by that one seam. Consider the old t's strictly between i and v. Compress every one of their short sections whose X is strictly after i, including one with X **at v**. The [three local passages](covered_mixed.md#the-price-of-a-complete-short-section) are valid in reverse as well. If the X is v, its computed normal turn uses the actual tested closing seam to i. This seam goes outside the section, since the t at the other end is strictly after i. Thus the two bypasses still have the required three distinct X sockets. If a section is truncated at or before i, do not use a bypass or assume anything about the old X turn there.

The same compression will be used to test a newly permitted bad exit at a P terminal when its pivot is strictly earlier than the start of the permission. A new short permission ending at this terminal uses the closing seam for its t departure, exactly as in the forward proof.

Distinct complete short sections cannot overlap except at their X ends. Indeed every other interior site must be good P. End-to-end overlap at a t is impossible since there is just one tag per t. A shared X can occur only with a right-looking t on the left and a left-looking t on the right. Each of its two chords, and each of its two ordinary path incidences, has a distinct other end.

For this last case use the four ordered X sockets \(a,b,c,d\), here naming sockets only, for the left path edge, left chord, right path edge and right chord. Write \(X(i,j)\) for the turn row at two sockets. Require \(X(a,c)\) ordinary. If the left span in edges is s, \(X(a,b)\) is row c for \(s=3\) or row b for \(s=4\), by the single-X circuit. The right wing has the analogous rule. Omitting the central X turn, the possible left rows with their arriving sockets are
\[
        (a,p^{s-1}t),\qquad (b,g),\qquad (a,tg'),
             \qquad \{g,g'\}=\{p,t\}.
\]
Read the right rows in the reverse direction with sockets c,d and the right span. Here juxtaposition denotes independent sums of augmented prices. The order of g and \(g'\) on each wing is fixed by the two bypasses and the unchanged exterior seam at its last P. For every pair of wing options include **one** central turn between the two actual X sockets. These nine passage choices on one physical section are alternatives. The wings are disjoint outside their common X, and the selected pair uses X just once. With the convention of one seam per site the two exterior seam prices are handled as in the original circuit.

The [additional check](check_covered_mixed_holes.py) uses the real theta paths on X. Among the \(5\cdot4\cdot3\cdot2\) ordered socket lists, test those meeting the old and chord restrictions and both orders of the two bypass types on each side. There are 112 tests. In each the union of actual sums has an interval \([l,u]\) with \(l\ge4,\ u-l\ge5,\ u-2l\ge10\). This pays more than the original single short section. Thus one compressed section, single or joined, can always be counted as a visit with two nonthick sockets and bonus at least four.

## The charges with both directions allowed

Recalculate w on the compressed circuit using only the retained seams, and let r count remaining old t turns strictly inside the suffix. A remaining short one necessarily looks left to or past i. Among consecutive remaining old t's, either the first looks right or the second looks left. A permission looking into the separating gap must be long, because a short one looking into this gap would have been compressed. Its seven nonthick seams are in the gap, since the six intervening sites are good P.

The interior of a compressed short section cannot erase any of these seven seams. That would put an X or a t among the six intervening good P sites, or reuse the t endpoint of the long permission. Meeting the remote endpoint only is harmless. For one remaining old t, its incoming seam is nonthick if the permission looks left, and the full seven following seams remain if it looks right. Therefore
\[
              w\ge1\quad(r=1),\qquad w\ge7(r-1)\quad(r\ge2).
\]
No extra one in the second bound is needed.

With a compressed section the slack is at least \(w+4-3r-3\), and there is a full interval by absorption starting at that section. This always hits. With \(r\ge2\) the two t's and an intervening p initiate a full interval and \(w-3r-3\ge-2\). Thus no short compression occurs and at most one old t remains. If this t looks right it has its whole long run on the suffix. In particular \(w\ge7\), and there are at least six ordinary p's. A group pivot is covered by rule 3 of [the packet test](covered_mixed.md#a-finite-sum-check-with-no-cutoff-on-length), a high group elsewhere by rule 2. With a T or a second t, the same full interval hits. Without any of these use the usual pure and X tests. For a left-looking old t the truncated-section and old-turn checks are unchanged. Thus the longer-suffix tests and determination of the two ordinary exit pivots in [the mixed proof](covered_mixed.md#charging-old-diagonals) still hold. In the \(y,t,p,p,p\) group exception an old t could not look right because even the full suffix is too short for that permission. If only X sites occur in the quotient, the two-X price test already contradicts a longer suffix, without needing any cubic conclusion at an earlier stage.

At a new bad exit whose pivot is before the old good tail, a short permission at v gives the compressed-section estimate, including the shared X case. With a long permission at v the final seven edges are available. In addition to the \(r-1\) earlier disjoint gaps we get
\[
                    w\ge7\quad(r=0),\qquad w\ge7r\quad(r\ge1).
\]
Here two long permissions can use the same seven-edge gap in opposite directions. It is counted only once. The slack is at least \(w-3r-6\), at least minus two. A compressed section or a second t gives the full interval. The remaining one-t arithmetic of [the two other exits](covered_mixed.md#the-two-other-exits) applies without change. At a pivot within the good tail the original local tests already suffice.

## Legal operations at the endpoint

Use the longest permitted positive-length oriented path in the specified class, minimizing t count at ties.

1. Testing an ordinary or high exit at v is legal for extension to a fresh neighbor. A right-looking short permission already ending at \(v=X\) gains a genuine ordinary X turn. All its witness chords and the incoming seam at X are unchanged.
2. Testing a new t exit is required only when the old suffix tests give its left-looking permission. This appends a left tag. All prior right-looking tags still fit, including a long permission whose last site was v. No right-looking short one can end there because v is P. A new short section can share an X with an earlier one as checked above.
3. The sole rotation needed is at the last old t, with index s, on the pure P suffix. It replaces the order from s by
\[
                         x_s,v,x_{m-1},\ldots,x_{s+1}.
\]
The new turns at s and v are p. The remaining path in reverse has no t. Every earlier left permission is unchanged. Any earlier right permission ends at or before s, since it cannot have the old t strictly inside its good P run. If it ends exactly at s, it is long (a short one ends at X). The required seventh seam into s and its P type are unchanged. No earlier right-looking permission requires the **successor** of s. The short permissions lying wholly before s retain both chords and every turn used to authorize them. Thus deleting the last tag preserves the ordered rule.

Thus when extension and this rotation preserve the specified path class, the [endpoint contradiction](covered_mixed.md#without-t-or-groups-on-the-longer-suffix) still requires a hole at a tested exit. One may put a fresh pentagon at such a hole by a single seam and extend to that pentagon. The new seam is a bridge, and no grouping or old path restriction changes.

## Keeping the holes behind the endpoint

We now use [the two-hole strategy](mixed_factor_holes.md#getting-all-holes-behind-the-endpoint). If all holes are at one site, start there under the forward rule. With none, start anywhere. There is a positive-length path by connectedness. Neither extension nor rotation changes the initial site. The last site must be full, impossible.

If the two holes are at different sites \(D_1,D_2\), each of these has a live ordinary or high turn using seams to two different neighbors. Indeed on T the two surviving sockets work. P has three live adjacent pairs and X has at least two live ordinary pairs. In a group the at-least-two high exits per arrival suffice. The only parallel pair cannot spoil these choices because it is t at P and the pair \(6,11\) at L is not high. This is checked also on the physical group data in [the control](check_covered_mixed_holes.py).

Begin with the corresponding path \(u,D_1,w\). If \(D_2\) is u or w orient the path starting at \(D_2\), for the final optimization. Otherwise optimize under the forward rule with these initial two seams fixed. Extensions and rotations preserve this condition. Even a short permission begins at distance at least three from its t, so the rotation can occur only at index at least three. A required hole must be at \(D_2\). Attach the new pendant pentagon at that hole, extend to it, then reverse the resulting path.

In either case a reversible path exists with its start fixed and every other designated site (\(D_1,D_2\) and the new pentagon if used) strictly internal. No t immediately precedes any internal designated site. Indeed after reversal the old \(D_2\) is second and \(D_1\)'s predecessor was at index two in the forward path, too early for any t. Optimize under these restrictions and the reversible rule, keeping the designated list even if the added seam has filled an old hole.

The endpoint is full. All extensions under test to fresh sites preserve the restrictions. The rotation at s would end at \(x_{s+1}\), which is not designated since it was immediately preceded by t. No earlier t changes its immediate successor and none is created. The permission checks above cover the changed successor at s itself. Thus the rotation is admissible too. This gives the endpoint contradiction, proving the finite theorem.

## Linear uncovered fraction

For a subcubic graph F in the same site family with arbitrary holes and no dyadic, every nonempty induced subset has total deficit at least three, where deficit counts the sum of three minus degree. A union of whole sites has this property by the finite theorem. Each partially occupied site costs at least two internal boundary edges since the original sites are 2-connected. Thus a violation with a partial site spends the entire allowance on just one partial site. Every occupied socket there must have its seam to the remaining union Z of whole sites. Z is nonempty, since otherwise the partial induced subgraph could have no occupied socket. In X the two nonsocket vertices are nonadjacent, while in R5 the nonsockets induce a triangle and an isolated vertex. Every nonempty induced subset of either graph has deficit at least three. In each of T and P all vertices are sockets. The number of seams from Z to the partial site is its entire deficit and is at least three. Adjoining the full partial site to Z now leaves at most \(5-3=2\) missing incidences since each original site has at most five sockets. This contradicts the whole-site assertion.

Consequently [the boundary-three argument](mixed_factor_holes.md#every-subgraph-and-the-linear-consequence) applies verbatim. The number of sites of physical degree two controls \(|V(F)|\) up to the absolute constant of [linear loss](linear_loss.md). Thus in a dyadic-free subcubic graph the number of vertices outside such a packing, plus its original total deficit, is at least a fixed positive fraction of its order. Take the induced union of the packed sites for this application, requiring all their mutual edges to obey the seam and triangle restrictions.

This is a written computer-assisted extension. The [receipt](check_covered_mixed_holes.txt) includes the joint short rows and finite tests of the indexing and reversal rules. It is not a formal verification of the graph argument.
