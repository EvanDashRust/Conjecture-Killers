# Two missing sockets in a hexagon factor, at every order

**Finite theorem.** Let a nonempty finite simple graph of maximum degree at most three have a spanning factor of six-cycles. If at most two vertices are bivalent, then the graph contains a simple cycle of length \(4,8,16,\ldots\). The remaining edges may include chords inside the six-cycles, and any number of edges between a pair of six-cycles is allowed.

Equivalently a dyadic-free subcubic graph with such a factor needs at least four missing sockets. Four is possible on one hexagon with one distance-two chord. The theorem also applies to any ambient graph containing the specified subgraph. In particular a cubic graph with a hexagon factor has a dyadic after deleting **any one prescribed edge off the factor**.

The deduction uses the [chorded four-exit argument](chorded_hexagons.md) and specifically its [alternative ending](chorded_ending.md), which does not reverse suffixes or need a fifth exit. The new point is to keep the defective sites on a prescribed initial part of the path. If a second defect is reached, at most two pendant hexagons let us reverse the path without changing the turn rule. Only the parity of one outgoing socket may need protection. This extends the [finite two-defect check of Vivian’s Pass 268](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c98f00e034d71b37bd707dd85471c47cc79bfa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-268.md) to arbitrary order. The argument uses the earlier local certificates, with no new search by graph order.

## Notation and the local input

Assume there is no dyadic cycle. Index the factor hexagons as sites. Number the rim vertices modulo six. By simplicity and square exclusion a chord has distance two, and two disjoint chords would make a square. A plain site H has six sockets, some of which may be unused. At a chorded site R with chord 02 the sockets are \(1,4,3,5\). Edges between sites are seams. A socket lacking its seam is a hole. Each hole is a bivalent vertex.

Use simple paths of **distinct sites** with specified seams. At H allow ordinary turns of distance 1 or 2. At R allow the normal turns 13,15, called r, and 43,45, called a. The normal socket graph at R is \(K_{2,2}\) with parts \(\{1,4\},\{3,5\}\). A complete path has distinct H ends and has normal turns at all internal R sites. Ignoring R, its internal H turns in order form pairs 12 or 21 independently. A partial path from H may end at either type and have one additional ordinary H turn, called pending. Denote the phase by 0 for complete pairing and p for a pending \(p\in\{1,2\}\). A departure at a hole means using that socket as a last, open end. Count its turn as well, with the same permission rules. In particular the allowed H departures in phase 0 are all ordinary ones, and in phase p they have distance \(3-p\). Every normal R departure leaves the phase unchanged.

We use two features of the earlier proof.

1. **Returns through R.** A circuit of distinct sites, allowing two parallel seams between two sites, with all turns normal R except one arbitrary pivot and with at least one such normal turn, must hit a dyadic except possibly on two sites. The exception has a at the normal site against opposite sockets at H or the pair 14 at R. In particular a growing path whose interior is normal R can return only to the immediately preceding site, and at most one normal exit can do this.

   For completeness a turn costs the internal path plus one seam. At H the menus are \(\{2,6\},\{3,5\},\{4\}\). At R the r and a menus are \([3,6]\) and \(\{2,5,6\}\), and 14 and 35 give \([4,5]\) and \([3,5]\). These are integer intervals when brackets are used. On a simple circuit of sites one can choose the prices independently, since each site uses its own rim and possible chord. A turn r fills the whole price interval because all other gaps are at most four. A miss then requires slack (maximum minus twice minimum) below \(-2\), hence only r turns apart from a pivot 3 or 14. The minimum minus one would have to be a power divisible by three. With n turns a, the increments fill from 6 to \(4n\) for \(n\ge3\), by addition of \(0,3,4\). From seven a turns on, slack at least ten suffices even with the loss of six at the bottom. The small cases are checked literally in [the local control](check_hexagon_defects.py).

2. **The four ordinary exits and the alternative.** On a complete path write \(v,x_1,x_2,\ldots\) in reverse order, with age zero at v. For a maximum in H count the four-exit proof, when its required exits are present, gives all four ordinary landings directly on older sites. In each surviving row there are at least two internal H turns, and \(w=x_1\) and \(x_2\) are H. The [four classes before any preference](chorded_ending.md#four-classes-before-any-path-optimization-tie-break) and their alternative-exit proof exclude these rows. At w number the socket to v as zero and the one to \(x_2\) as \(t_1\in\{1,2\}\) by reflection. The alternative is the socket \(2t_1\). In particular it has the **same parity** as the current socket to v.

We need the local arguments of the earlier proof. The following details specify the conditions under which they still apply.

## Which sites must be full?

Suppose complete paths are restricted by a condition on their initial part. Consider a maximum in H count among those paths. Here is a list of all requested exits and all path changes needed in the proof.

| Stage | Exits needed | Changes to the old path |
|---|---|---|
| Ordinary fan at v | Four ordinary exits at v | None |
| First fresh chain | Both normal exits on fresh R sites | Extend at v, allowing either order for the new H pair |
| Fresh H reached directly or via R | Both exits at complementary distance there | Extend beyond v |
| Further R after the fresh H | Both normal exits on fresh R sites | Extend beyond v |
| Switching arrivals in these tests | The same exits for the changed arrivals | Use other already present seams at v or beyond |
| Alternative at w | Socket \(2t_1\) there | Discard v and depart from w with the old turn distance |
| Alternative through fresh R | Normal exits after that departure | Continue normally from w, possibly to the discarded v |
| Exceptional even digon in Far | Already present parallel seam \(x_2,w\), then the same alternative test | Change the seam between \(x_2\) and w and keep the same sites |

In the first five rows, a continuation through two more H turns to a fresh H would give a larger complete path. During the intermediate tests one takes longest chains of fresh R, just as in [blocking two exits](chorded_hexagons.md#blocking-two-exits-at-r). The switches at a fresh R predecessor and the changes of arrival at a fresh H use only already present seams and test the same allowed departures. In particular the change from a phase-two to a phase-one arrival out of v uses another ordinary socket of v. Each required departure up to this point is reached by a simple partial path respecting the rule. Other routes used just to price circuits, including nonnormal turns, use seams already supplied by these tests. An old landing uses the actual socket where the seam ends. No additional socket at the old landing site must possess a seam.

This is enough for the [four-exit classification](chorded_hexagons.md#the-four-ordinary-sockets). All incidence, order and price tests there stay necessary with holes on older sites. The earlier power-of-four price rescaling and the H-only age compression are unaltered. Extra restrictions from holes may only delete candidates. A path with **zero internal H turns** already fails this classification, even if many R sites intervene. One need not use an alternative exit on such a path.

In the last three rows use [the alternative ending](chorded_ending.md) in full. Here are the closure conditions on the family of maxima.

* Replacing the last H by another fresh H via the alternative, possibly through fresh R, must give an allowed path. It has the same H count. A new end preceded by R has already been excluded by the four-exit classification. Consequently all the phase-zero R tests after this alternative are valid. For the direct H alternative only the same classification and the exclusions previously proved for **all** maxima are used. This is why there is no preference condition in this argument.
* In the exceptional even digon, \(t_1=1,t_2=2\). The alternative goes to socket 3 of \(x_2\). Use it instead of the former seam between w and \(x_2\), keeping the seam from w to v. In the old numbering the angles at \(x_2,w\) change from \(2,1\) to \(1,2\). Require this changed maximum also to be allowed. At w the next alternative has socket 4 in its old numbering, again of the same parity as zero. The turn at w is now 2, so the exceptional switch cannot recur.
* The branch may reach v itself from w. The earlier proof tests this possibility if the seam exists. It never requires socket 3 at v to have a seam. The short physical menus for A and B and the comparisons of Far and Z only use the recorded edges. In particular no reversal of a suffix leading back into the restricted prefix is required.

It follows that the earlier contradiction holds for any nonempty family closed under the stated complete extensions and endpoint changes, provided all the listed departures exist. Freshness is always relative to the path currently being tested. For example, when using the alternative at w the discarded v can be visited again as a fresh site. The shortened path has already lost its occurrence of v.

## Two forms of the anchored argument

Fix an initial sequence of distinct sites through a marked site X. The number of H sites in this sequence is fixed. The number of H sites **strictly after** X in a complete path therefore has fixed parity, since the total H count is even.

### Entering X

Begin from an H site U with one of the following initial paths, whose seams are fixed.

* The path ends at \(X\ne U\) of type H, with only normal R internally. All ordinary sockets at X relative to its incoming seam have seams. In particular this holds when its only hole is opposite the incoming seam.
* The path ends at X of type R, with only normal R internally. There is at least one continuation, using a normal turn at X and only normal R thereafter, to a fresh H.
* The path consists of \(X=U\) alone. There is a path from it through zero or more normal R to a different H.

In the last two cases require complete paths to continue to an H beyond X. In the first case the initial path itself is complete and included.

**Escape assertion.** There is a simple partial path beginning with the fixed initial path which makes an allowed open departure at a hole **on a site outside the fixed initial sequence**.

Suppose otherwise. Maximize the H count of complete paths beginning as prescribed. Every exit in the first five rows of the table is available. If v is X, it is the initial path itself, and the ordinary exits are present by assumption. If v is outside the fixed sequence or an exit is queried at a fresh site, a missing required seam would be the asserted escape. Larger complete paths would preserve the initial path.

Apply the four-exit classification. In the first case, if no H followed X then there would be zero internal H turns. Thus at least two H sites now follow X. In the second case X is R, whereas both w and \(x_2\) have to be H. In the last case X is the oldest site, with at least two internal H turns following it. Therefore w is always outside the fixed sequence. Its alternative must exist, else truncate at w and use the alternative as the open departure. Changing the last endpoint leaves the prescribed initial path intact. Even in the digon switch, if \(X=x_2\) only the **outgoing** seam of X changes. It is outside the fixed path. All later required departures on the changed paths exist by the same no-escape assumption. The last three rows apply, a contradiction.

### Departing from X

Now fix the initial **sites** through X, allowing any choices of seams on this sequence which respect the turn rule. Suppose every hole is on a site in the sequence. Require at least one H after X. If X is H and exactly one H follows X, require the outgoing socket of X to be in a specified parity class all three of whose sockets have seams. This restriction is imposed only for a one-H suffix. Number the marked rim once and keep the chosen parity fixed. Reflections and rotations preserve whether two sockets have equal parity. If no class is specified when X is H, exclude one-H suffixes. No parity restriction is needed when X is R.

**No-exit assertion.** There is no complete path under these conditions.

Indeed, if there were one, take a maximum under the conditions. All terminal and fresh-site departures in the first five rows are at full sites, and adding two H turns with a new H endpoint preserves the conditions. After the classification, w either lies beyond the prescribed sites or equals X. In the latter case X is H and there is exactly one H after it. The alternative exists by parity and the prescribed outgoing parity is preserved if the final H is replaced, including by way of fresh R. If X is R and just one H follows, the final predecessor must already be R, impossible. If two or more H follow then w is beyond the fixed sequence and the alternative leaves the restrictions intact.

For the even digon switch the **site sequence is unchanged**. When \(X=w\) the outgoing socket to v stays fixed and the incoming seam from \(x_2\) may legally change. Its next alternative again has the protected parity. When \(X=x_2\), at least two H follow X so its own outgoing seam is unrestricted. These observations verify the final rows of the table and give the contradiction.

In both assertions there is no hypothesis of fullness at an arbitrarily old site. Even a pendant initial site with a single seam is allowed.

## Finding the initial path

We prove a little more about any connected dyadic-free graph in this setting, with an unrestricted number of holes.

* If it has more than one site, holes must occur on at least two sites.
* If holes occur on exactly two sites, **each** must have at least two holes. Furthermore, any R among the two sites has no live normal pair leading to distinct neighboring sites.

A live socket is one with its seam. Two simple rules suffice.

1. While growing a path with only normal R internally, continue at its terminal R using a normal exit. At most one of the two possible exits can be occupied by a return to the path, by item 1 of the local input. The other exit either leads to a new site or is a hole. The return test applies to the **entire** current path, so a new step cannot accidentally use the opposite endpoint or an earlier internal site. Stop when an H site is reached.
2. At a hole used for a departure, we may join a new pendant H there by one seam and stop at that H. Its five unused sockets are new holes. The seam is a bridge and the only new cycle is its rim of length six. In this first use all internal turns are normal R, so no phase correction is needed.

The zero-hole case is the full theorem. A single site has at most one chord under dyadic exclusion, so at least four holes. Assume henceforth that the graph is connected with more than one site. Every site has at least one live seam.

### All holes on one site

If their common site X is H, start on any live seam at X and follow normal R, avoiding returns. All R sites are full. Finiteness gives a different H. Use the third case of the escape assertion with initial site X. There is no outside hole to reach.

If X is R, choose a live socket and a hole forming a normal pair. Such a pair exists for any nontrivial partition of the sockets since the normal graph is connected. Join a new pendant H at the chosen hole. Start at this H, pass through X by the chosen pair, and continue via full R sites to an H as before. All holes are now on the fixed initial sequence through X. The second case of the escape assertion gives a contradiction. If there was no other H to reach, the initial growth itself was impossible by finiteness.

### Two defective sites, with one hole at an H site X

Call the other site Y, with any positive number of holes. Start along the seam opposite the hole of X. Continue via normal R until reaching H, using a pendant H as in rule 2 if a hole is reached before any H. In this last situation it must be Y where the pendant H is attached.

Reverse this segment, naming the new starting H site U. The segment from U to X is in the first case of the escape assertion. All ordinary exits of X are live. If Y already lies on the segment there is no outside hole and we have a contradiction. This includes the case of using the pendant H, whose new holes all lie at U. Otherwise we have produced the desired initial path in the original graph, with Y still outside it.

### Two defective sites, with a live normal pair to different neighbors at an R site X

Again denote the other defective site by Y. Take the two seams through X as a simple path with X internal. Grow the ends, one at a time, until reaching H at each end. Use rules 1 and 2. Only Y could require a pendant site, and only once since a second visit is impossible. Either we have reached two distinct H ends or the initial growth already contradicts finiteness. This covers graphs with no H at the outset as well.

If Y lies on the path, orient it from the end on Y's side of X. Then Y and any new H carrying holes are on the initial sequence through X. The second case of the escape assertion, fixing just this initial sequence with its seams, gives a contradiction. If Y is absent, use either orientation, with starting H site U, and fix the portion from U through X. The rest of the path witnesses the required continuation to H.

In particular this argument applies whenever X is R with exactly one hole. Its three live sockets have two normal pairs, sharing their central socket. If neither pair led to distinct neighboring sites, all three seams would go to the same neighbor. Each pair would need the exceptional parallel return there. This would require two different opposites of the same socket, impossible.

## Reaching the second hole and reversing

In either remaining two-site case, the initial path uses one of the following arrangements.

* X is H and is entered opposite its hole, with no other H strictly between U and X.
* X is R and the fixed portion from U to X has no H after U.

The escape assertion produces a simple partial path beginning with the fixed portion from U to X and making an open departure at Y, the only defective site outside it. In particular Y does not occur earlier on the path, and X occurs only on the fixed part. The path ending with the open departure still follows the paired rule, possibly with one pending turn.

Use one fresh H attached by its socket zero to the open departure. If the phase is zero, stop there. If the phase is p, attach a second fresh H to socket \(3-p\) of the first one and stop at the second. The original departure at Y is unchanged. The first new turn, when required, closes the pending pair. Both added seams, or the single one, are bridges. Any new simple cycle is therefore a single fresh rim of length six. All new holes lie on the new sites. There is no requirement that this auxiliary graph have just two holes.

The resulting path between H ends is complete. Reverse it. Reversal preserves normal R turns and reverses whole pairs in reversed order, each still permitted. In the enlarged graph prescribe its initial site sequence through X. This contains **every** hole, including all dummy sites. Beyond X there is exactly one H, the original U. If X is H its outgoing socket is the original one opposite its hole. All three sockets of this outgoing parity have seams since the missing opposite has the other parity. Thus the reversed path satisfies every hypothesis of the no-exit assertion. This final contradiction proves the two structural claims. In a disconnected graph each component inherits a hexagon factor. The claims and the one-site case require at least four holes per component, proving the theorem.

## Cuts and sharpness

In any dyadic-free graph as above, choose a nonempty subfamily consisting of h plain and r chorded sites. Let e count the seams internal to the subfamily and c its number of connected components. Keep all their rims, chords and internal seams. The theorem on each component gives
\[
                        6h+4r-2e\ \ge\ 4c .
\]
The left side counts original holes there and seams leaving the subfamily. In particular a two-seam cut between two collections of whole sites of a cubic graph with this factor gives **a dyadic on each side**, hence two vertex-disjoint dyadics.

Four holes can occur even on a connected two-site graph. Take two R sites, connecting 4 and 3 of the first to 1 and 4 of the second respectively. The pair of turns is a against 14. The complete list of physical cycle lengths is \(3,5,6,7,9,10,11\), also checked by a direct walk.

## Verification

~~~sh
python -B check_hexagon_parallel.py
python -B check_chorded_hexagons.py
python -B check_chorded_end.py
python -B check_hexagon_defects.py
~~~

The first three certificates are the existing pure and mixed four-exit tests and the alternative endpoint checks. The last [local checker](check_hexagon_defects.py) and [receipt](check_hexagon_defects.txt) cover the R start and return rules, the phase transition and reversal, all 288 oriented final H pairs and the 144 orientations allowing the special digon exchange. It also walks the sharp two-site example. The transfer of the endpoint proof to the two restricted families is the written argument above. This is a computer-assisted proof with no new Lean claim. It assumes the hexagon factor and gives no linear bound for an arbitrary number of missing sockets.
