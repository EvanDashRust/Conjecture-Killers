# Every uniform odd polygon factor with simple quotient

30 December 2026 UTC. Finite argument with explicit finite controls. There is no graph-order or girth threshold on the host. The low-length tests are computer-assisted. No formal verification is asserted.

## 1. Statement

Fix an odd \(k\ge5\). Take a nonempty finite set of vertex-disjoint physical k-cycles called polygons. Suppose a matching of edges pairs all their vertices, each edge going to a different polygon, with at most one matching edge between any two given polygons. Then some simple physical cycle has length \(4,8,16,\ldots\). Extra edges of the host are immaterial. The cases [five](pentagon_factor.md) and [seven](heptagon_path.md) are available separately. We give the argument for the other odd lengths below.

In particular, at a cubic minimum one cannot use such a factor for **any odd k** including three. For three, collapse the triangles to singleton sites. This gives a smaller simple cubic graph under the simple-quotient hypothesis. Any dyadic simple circuit in it has a physical realization at twice its length by taking one internal edge of each triangle. This last reduction uses the relevant cubic comparison, unlike the forcing statements for \(k\ge5\).

The quotient Q has vertices the polygons and edges the matching. It is simple k-regular. Write \(m=(k-1)/2\). At a turn through one polygon let d be the shorter cyclic distance between its sockets, so \(1\le d\le m\). Counting one outgoing seam, the choices are
\[
       d+1,\quad k-d+1,\qquad
       g_d=k-2d,\qquad \delta_d=k-1-3d .
\]
Here \(g_d\) is the gain from changing arcs and \(\delta_d\) is the upper price minus twice the lower price. Each simple quotient circuit realizes **every** independent choice at its visited sites. A path in Q always uses distinct polygons. The only repeated polygon needed in any extra circuit test below is handled by explicitly using two disjoint arcs.

## 2. A path test with two exits at each distance

Take a set \(D\subseteq\{1,\ldots,m\}\) of b allowed distances, and an integer \(2\le r\le b\). Grow a simple path in Q, always requiring that every sequence of at most r consecutive internal turns has distinct distances. Initially take any one edge. At a terminal polygon every allowed d missing from the last \(r-1\) distances is available. This is at least \(b-r+1\) choices, each giving **two exits**. Since Q is simple, these exits lead to different neighbors, none the predecessor.

If all those neighbors are already on the path, each exit closes a simple suffix circuit. Let q count the assigned distances in this circuit, including the chosen closing distance d at the terminal. The turn at the earlier endpoint, called the pivot, is still arbitrary. Necessarily \(q\ge2\). Distinct exits give **distinct values of q**. Thus at least \(2(b-r+1)\) different q's must pass the following test.

* Take a word of q allowed distances with the r-term distinctness rule, and one arbitrary pivot distance \(1\le e\le m\). All price choices on these \(q+1\) turns must avoid dyadics.

In fact the last r assigned letters whenever \(q\ge r\) are all different, and in a word of length \(q=ur+s,\ 0\le s<r\), each letter occurs at most \(u+1\) times and at most s letters occur \(u+1\) times. Split the word into u blocks of r and the final s letters. This weaker condition suffices in the tests for \(k\ge23\).

When fewer q's pass than the stated number of exits, the path can always be extended, impossible in a finite graph. Two useful settings below take \(b=r+\lfloor r/2\rfloor-1\). They only need that **every q at least r fails** since then there are at most \(r-2<2\lfloor r/2\rfloor\) possible q's.

### A sufficient interval in a word

For a word let L be the sum of the lower prices and W the sum of the gains. Write S for the subset sums of the gains. If S contains an integer interval \([A,W-A]\) with
\[
       W-2A\ge k-3,\qquad W-L-3A\ge m-1+c ,                 \tag{1}
\]
call the word sufficient with budget c. It can be extended by any additional turns of total \(\delta\) at least \(-c\) before adding the arbitrary pivot. Indeed every further gain is at most \(k-2\), so its translate overlaps the current interval or is adjacent. Each such extension changes the upper endpoint minus twice the lower by exactly its \(\delta\). The pivot costs at most m in this difference. The final integer price interval thus contains \([a,2a-1]\) for its lower endpoint a. This includes a dyadic, necessarily at least four.

In particular with every \(\delta_d\ge0\), it suffices that any subword meets (1) for \(c=0\). If the r smallest allowed deltas have nonnegative sum, one may take c to be the absolute sum of the negative ones among those r. This covers any additional contiguous word by splitting into blocks of r plus a final partial block. Only one side of a sufficient suffix needs this allowance. The \(\delta\) of a subword or a multiset is always counted with multiplicity.

## 3. An integer argument for \(k\ge241\)

We prove sufficiency of every set of r different distances in \(D=[1,b]\) for selected r with \(b=r+\lfloor r/2\rfloor-1\le(k-1)/3\). The allowed deltas are nonnegative. We use no enumeration of graphs or subsets of size r.

### Reserving a short list of pair differences

Start with the r chosen distances in \([1,b]\). After selecting i disjoint pairs let the known attainable sums of their positive differences include \([0,w]\). Initially \(i=w=0\). Given \(v\le w+1\) and \(1\le u\le v\), another pair with difference between u and v raises the guaranteed width to \(w+u\).

Such a pair exists among the remaining distances whenever
\[
 r-2i>
 u\lfloor b/(u+v)\rfloor+\min(u,b\bmod(u+v)).                \tag{2}
\]
In any interval of \(u+v\) consecutive positions, a set A missing all those differences has at most u elements. Reduce this interval modulo \(u+v\). There A and \(A+[u,v]\) are disjoint since the forbidden range is unchanged by cyclic negation. If A is nonempty the latter has at least \(\min(u+v,|A|+v-u)\) elements, since adding a consecutive interval grows a set by at least one per further step until the whole group is reached. This proves the bound, and a shorter final interval also has at most its own size. Partition \([1,b]\) accordingly.

Stop with s such pairs when \(w\ge b-r+2s\). Let the actual sum of their differences be y. In fact all numbers from zero through y occur as subset sums of those differences, since the next difference was always at most one plus the guaranteed previous width. Choose exactly one gain per pair. These choices then give
\[
                            [P,P+2y]_2
\]
for a certain P, where the subscript denotes step two. This use of a pair is a joint choice between two distinct polygons, separate for every pair.

### Using the remaining gains

There remain \(a=r-2s\) distinct odd gains, in increasing order \(g_1,\ldots,g_a\), with
\[
                     g_1\ge l=k-2b,\qquad g_{i+1}-g_i\ge2.
\]
Their successive differences are also at most \(2(b-a+1)\le2(w+1)\) since the corresponding distances occupy a positions in \([1,b]\). Write \(\sigma_j,\tau_j\) for sums of the j smallest and largest, including zero at \(j=0\). For every j the choices of j gains together with the paired choices give the full progression
\[
                         [P+\sigma_j,P+2y+\tau_j]_2 .          \tag{3}
\]
Indeed move from the j smallest indices to the j largest by increasing one index by one at a time, keeping all indices different. The translates of the reserved progression touch or overlap on their parity class.

Choose an integer \(0\le h<a/2\) with
\[
                 k-2a+\frac{(h+2)(h+1)}2-\frac{h(2a-h-1)}2
                     \le w+1.                               \tag{4}
\]
Then \(\sigma_{h+2}-\tau_h\le 2(y+1)\). Indeed the maximum possible left side is bounded by using \(g_i=k-2a+2(i-1)\) for every i. These are the largest possible gains in sorted order. The list of their differences from the actual gains is nonnegative and nonincreasing. Hence its sum in the first \(h+2\) places is at least its sum in the last h. Substituting this upper list gives twice the left side of (4).

The function \(\sigma_{j+2}-\tau_j\) is convex in j since its successive increments are \(g_{j+3}-g_{a-j}\). It has equal values at j and \(a-2-j\), by complementing subsets. Thus when \(2(h+1)\le a\), (3) joins without gaps within each parity for all \(h\le j\le a-h\). Put \(J=h+1\). The two parities together cover every integer in
\[
                         [P+\sigma_J,\ P+2y+\tau_{a-J}] .
\]
This is symmetric in the full subset-sum hull since \(2P+2y\) is the sum of all the paired gains. Its width is
\[
             2y+\sum_{i=1}^a g_i-2\sigma_J
                 \ \ge\ 2w+(a-2J)l+a(a-1)-2J(J-1)=C.         \tag{5}
\]
Here the actual gains minus the lower list \(l+2(i-1)\) are nonnegative and nondecreasing. Since \(a\ge2J\), their sum on the last \(a-J\) terms covers that on the first J.

Because \(2L+W=r(k+2)\), condition (1) with zero budget follows as soon as
\[
                      C\ge k-3,\qquad
                      3C\ge r(k+2)+k-3.                       \tag{6}
\]

### Constants

For \(241\le k<1200\), the checker verifies (2), (4), (5), (6) by short integer calculations. It tries \(6\le r<\lfloor k/4\rfloor\) with \(3b\le k-1\), taking \(v=\min(w+1,b-1)\) and the largest u allowed by (2) at each step, then trying h in order subject to \(2(h+1)\le a\).

For \(k\ge1200\) take \(r=\lfloor k/5\rfloor\ge240\), so \(b\le 3r/2\), \(3b\le k-1\), and \(l\ge2r\). Up to \(i<\lfloor r/12\rfloor\), if the stopping condition is not met, take
\[
                     v=w+1\le b-r+2i\le 2r/3,\qquad
                     u=\lceil v/3\rceil .
\]
The right side of (2) is at most \(b/2+1\) at \(v=1\), and at most \(b/3+v/3+1\) otherwise since \(u/(u+v)\le1/3\) then. Both are below \(5r/6\). The value \(w+1\) increases by a factor at least \(4/3\) each step. Hence stopping occurs by \(s=\lfloor r/12\rfloor\) steps, since \((4/3)^{\lfloor r/12\rfloor}>2r/3+1\). The last inequality holds from r of 240 through 251 and persists on increasing r by twelve.

Now \(a\ge5r/6\). Take \(h=5\). The left side of (4) is \(k-7a+36\le 5r+40-35r/6<0\). With \(J=6\), (5) gives
\[
                    C\ge (5r/6-12)2r+(5r/6)(5r/6-1)-60
                           \ge 2r^2.
\]
This suffices for (6) since \(k\le5r+4\).

## 4. Finite lengths from 23 through 239

Use the [finite distance table](odd_factor_distances.txt). In the range 71 through 239 every r-element subset of the given D meets (1) with zero budget. Every allowed delta is nonnegative. This is a direct enumeration of subsets, with no peeling of an incidence system needed. Section 2 applies.

For 23 through 69 use the same path strategy and test the allowable multiplicities for each \(q\ge2\) as in §2. Record q as possibly spoiled if **any** allowed multiset, with any one pivot, can avoid the powers. The number of recorded q's is strictly below \(2(b-r+1)\) in every row. Stop a row when every multiset at some q meets (1) with the budget from the r smallest deltas. A longer return contains such a suffix followed, in reverse reading order, by a contiguous extra word. It therefore always succeeds.

The checker starts each subset-sum set at zero. To append distance d, take the union with its translate by \(k-2d\) and add \(d+1\) to L. In the finite multiplicity test, branches may be pruned by (1) before the multiset is complete. If p positions remain to be filled, compute the least possible total further delta by filling from largest d downward, respecting the remaining count caps. This is valid by sorting since the most negative contributions come first. In (1) subtract that least delta from the required budget. This proves sufficiency for every completion by the same interval extension argument, even if the adjusted budget becomes negative. A single failed pivot is enough to record q. Thus the finite check only needs to prove the upper bound on the spoiled list.

## 5. Extra compatibility at lengths 9 through 21

For these cases take
\[
\begin{array}{c|rrrrrrr}
       k&9&11&13&15&17&19&21\\
       b&3&4&4&5&6&7&8\\
       r&2&2&2&3&4&4&6
\end{array}
\qquad D=[1,b].
\]
Use the r-term distinctness rule. At 11 also require each triple of consecutive turns to have distance sum at most ten and to contain a 2 or 3. This allows an extension at either end of every permitted word. In fact, for a proposed next turn different from the preceding one, the only extra prohibitions are alternating \(1,4,1\), \(4,1,4\) and \(4,3,4\). Every allowed triple has nonnegative total delta, and any partial block of length at most two has delta at least minus two. Thus use budget two at 11. For all the other cases the §2 budget suffices.

Read the path's existing internal turns backwards from its terminal as \(w_1,w_2,\ldots\). Write F for the set of permitted next distances, determined by the first \(r-1\) letters or the first two at 11. A prospective blocked exit at signed socket \(z\in\{\pm d:d\in F\}\) has a positive integer index H. It closes with the first H old internal turns \(w_1,\ldots,w_H\) and a pivot just before them on the original path. Here \(q=H+1\). Different exits use different H.

A finite short history can be prolonged arbitrarily towards its earlier end subject to the rules, using fictitious turns. This only restricts F further if the original history was too short to determine F. Each actual blocker of an exit still in F keeps its index and all of its turns. A fictitious predecessor at a pivot equal to the start of the original path causes no loss in the tests below, since its backward angle is then never needed. In particular the availability test may always use an arbitrarily prolonged history.

### The simultaneous tests

At a pivot choose its forward path socket as zero. The preceding socket is at distance \(w_{H+1}\) from it, with sign fixed by reflecting this polygon if needed. For the closing edge form its forward and backward distances f and a at the pivot. If f is specified, the possible values of a are
\[
             \operatorname{dist}_k(f-w_{H+1}),\qquad
             \operatorname{dist}_k(-f-w_{H+1}),
\]
discarding zero. Here \(\operatorname{dist}_k\) is circular distance to zero modulo k. At a first pivot every f still has at least one option since \(k\) is odd. The checker asks if it is possible to give each z a different H with such a pair \((f,a)\), satisfying these necessary tests.

1. The single exit circuit has turn distances \(d,w_1,\ldots,w_H,f\) with \(d=\operatorname{dist}_k z\). No dyadic may occur.
2. For any two exits at indices \(H>I\) take the path between their pivots and the two seams through the terminal polygon. Its turns are \(f_H,w_{I+2},\ldots,w_H,a_I\) and the distance between their terminal sockets. Both cyclic arcs at every visited polygon are independent. Again no dyadic may occur.
3. For any four exits order the pivots along the original path. Take the segment between the first and second and that between the third and fourth. Each has the turns from test 2 excluding the terminal. At the terminal the four contacts have two pairings by disjoint arcs between cyclically consecutive contacts. For each such pairing joining the two segments to a **single circuit**, take the actual two intervening arc lengths and add two outgoing seam charges. Include both segment price sums, with either arc available on each of their visited polygons. No dyadic may occur. The arc pair is used as one joint fixed price. The two arcs cannot be varied independently. The two pivot intervals are disjoint by construction.

### Bounding the histories

For each candidate d and current reverse prefix, compute an upper set of possible H's at or beyond the current depth by the following recursion. The word being priced consists of d and the prefix so far. Stop with an empty set if (1) holds. Otherwise include its current index H if any pivot price makes test 1 pass, then take the union with the results of every allowed one-letter extension towards the past. This recursion uses just the multiset and the last few letters to test extensions. It terminates in the displayed finite cases as recorded in the computation. No assumption about arbitrarily long histories is needed.

Now enumerate reverse prefixes, retaining all candidate sets of indices including those already passed. For every subset of F, the union of its sets of possible indices must have at least twice the subset's size. If this fails, some signed exit has to be fresh. Otherwise continue until no future index is possible for any candidate. All remaining indices H have \(H+1\) already specified, so one can use tests 1–3 directly. The finite check finds **no simultaneous assignment**. Hence all exits cannot be blocked. This makes the simple path extend indefinitely in a finite graph, the required contradiction.

## 6. Reproduction

The [integer and history checker](check_odd_factors.py), [larger finite arithmetic checker](odd_factor_lengths.c), [distance table](odd_factor_distances.txt) and [receipt](check_odd_factors.txt) provide the computations. Use Python with assertions, and an optimizing C compiler as in the checker header. The finite tables cover possible histories and price sets, without enumerating ambient graphs. The path construction and disjointness arguments are written.

These results require the stated factor and the simple quotient. They do not show that an arbitrary minimum has such a factor. They leave mixed lengths, repeated neighbors and factors with internal chords as separate issues.
