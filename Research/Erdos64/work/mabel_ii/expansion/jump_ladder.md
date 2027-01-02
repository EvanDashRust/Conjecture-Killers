# Short walks switching between two occupied rails

2 January 2027 UTC. Even when every individual rung has tiny price, a shortest route can alternate rails many times. A map between their limiting coordinates is not by itself a lower bound on physical distance. Here we sort the actual rungs of one shortcut, projecting onto a list with both coordinates ordered. Degenerate switches through just one site of a rail are included.

## 1. A finite bound with two lower paths

Let P be a simple path of length b with no allowed price in \((a,b)\), \(g=b-a>0\). Let A,B be two disjoint subpaths with summed lengths at most \(g/4\), A first. Read A forward and B **backward**, using local edge coordinates x and y. Take a simple path W of length \(w\le g/4\) starting and ending on A or B, meeting P only there. Its rungs are portions between consecutive P visits on different rails. Write \(x_i,y_i,p_i\) for their tips and positive lengths in W order. Their open parts are private and a tip may serve two consecutive rungs.

Use the following physical hypotheses.

* Substituting a W portion between successive visits on one rail is allowed. Reversing a P section via any two W rungs with strictly interleaved tips is allowed.
* There are two allowed paths of lengths between \(a-E\) and a. One uses the whole of A and misses B. The other uses B and misses A. The two paths need not coexist. Every rung has open part off both paths. Either lower path permits the simultaneous substitutions in §3 on its own rail.

For example take ordinary paths with the original ends, or paths reclosing with one fixed edge when all replacements avoid it. It is enough that the replacements be simple and satisfy the original endpoint and edge rules. The hypotheses do not require the lower paths to contain any further parts of P.
For each rail write its range for the span of W visits there in its own coordinates, zero if absent. Let
\[
       M=\max_{\substack{i,j:\\
             \min(|x_i-x_j|,|y_i-y_j|)\le4w}}
                     \max(|x_i-x_j|,|y_i-y_j|),
\]
using zero with no rungs. Then each range is at most
\[
                     \boxed{20w+70E+2M\,{\bf1}_{k<4}}          \tag{1}
\]
where k is the number of retained rungs in §2. Thus either short travel incurs a real metric cost or there is a very short list of rungs with two tips close on one side but far apart on the other. In particular no term M is needed with at least four retained rungs.

## 2. Ordering with a total error

For a W portion between consecutive P visits on the same rail, the price pays their coordinate displacement. Any shortening would be by at most \(g/4\) on P. This also proves (1) if there are no rungs.

For rungs i,j with \(x_i<x_j\), \(y_i>y_j\), actual P order is interleaved. Their open parts are disjoint. The reversal would save \(x_j-x_i+y_i-y_j-p_i-p_j\) on P. Since a positive saving would be below g,
\[
                 |x_j-x_i|+|y_i-y_j|\le p_i+p_j               \tag{2}
\]
on every such inversion.

Put \(t_i=x_i+y_i\). In nondecreasing order of \(p_i\), keep the closed interval \([t_i-p_i,t_i+p_i]\) if it is disjoint from those retained earlier, starting with the empty list. Associate a discarded i to one conflicting retained j. Thus \(|t_i-t_j|\le2p_i\). In fact the error in **each coordinate** is at most \(2p_i\), by this estimate on ordered pairs and by (2) on inversions.
Order the k retained rungs by increasing t and denote their coordinates by \(X_i,Y_i\). Both are nondecreasing, since an inversion would violate interval disjointness by (2). Each coordinate occurs at most twice by simplicity of W. Each step between consecutive original rungs in chronological order pays for displacement on their common intermediate rail, by the first paragraph. Project this chronological sequence onto the ordered list by the above associations, keeping retained rungs at themselves. The projected steps still pay that displacement up to the two coordinate errors. Every gap of the ordered list has to be traversed since every retained rung appears, and a traverse in either direction pays at least the smaller coordinate difference by monotonicity. Hence
\[
       \boxed{\sum_{i<k}\min(X_{i+1}-X_i,Y_{i+1}-Y_i)
                 \le w-\sum p_i+4\sum p_i\le4w.}                 \tag{3}
\]
The p sums here range over the chronological list. This handles very long alternating sequences without a loss for every possible pair of switches.

## 3. Differences of successive gaps

Write \(D_i=X_{i+1}-X_i-(Y_{i+1}-Y_i)\). For \(j=2,3\) pair retained rungs i and \(i+j\). Both rail separations are strictly positive since no coordinate occurs three times.

If the A separation exceeds the B separation, install the two rungs and the intervening A segment in place of that portion of B on the lower path retaining B. Its gain is at least the absolute difference of the separations. If B is longer use the other lower path. For each j, sign and residue of i modulo five these changes are simultaneous. Indeed successive pairs in the class are separated by at least two indices on both rails, hence have disjoint closed spans on each, and all rung interiors are private and miss the retained path. The added lengths together cost at most \(w+g/4<g\).
No such lower path can gain more than E. Otherwise it would have length strictly between a and b. Thus
\[
             Z_j=\sum_{i=1}^{k-j}|D_i+\cdots+D_{i+j-1}|
                                                  \le10E .
\]
For \(k\ge4\), express the first and last differences by a length-three sum minus a length-two sum on the same end. Each interior difference is the two length-two sums sharing it minus the length-three sum on their union. This gives
\[
                 \sum_{i<k}|D_i|\le3Z_3+4Z_2\le70E .
\]
Consequently the total t span on the retained list is at most \(8w+70E\) by (3). With \(k<4\), each of at most two gaps has smaller coordinate difference below or equal to \(4w\) and larger difference at most M. Each coordinate span then costs at most \(2M\).

Finally every original rung lies within \(2w\) of its representative on each rail. Any further W visit on a rail is within w of a rung tip on that rail since all successive same-rail costs pay their displacements. Thus the entire range increases by at most \(6w\). This proves (1).

## 4. Consequence at a paired part of a limit set

Use [the jump setting](jump_prices.md#2-a-normalized-set-of-short-jumps) at \(g\to\infty\) with the two lower paths of §1 and \(E=o(g)\). Suppose the two rails converge after scaling by g to fixed disjoint intervals and that, on the product of their closed intervals, the limiting jumps have **no repeated tip on either side**. For \(w=o(g)\) every pair in the definition of M has tips agreeing asymptotically on one side. Every rung is a jump eventually by positive separation of the rails. Compactness and absence of repeated tips imply \(M=o(g)\). Thus each rail range of W is \(o(g)\) by (1). No differentiability or lower slope of the limiting correspondence is needed.

## 5. A separated window on the lower path

Here is a complementary fact for any physical path Z of cost \(a-o(g)\) through a, with all integer prices in \((a,b)\) forbidden, \(b=O(g)\). Assume the [arbitrary-multiple protected price input](radial_arbitrary_slope.md#1-statement) in X at every fixed positive fraction of g. Suppose an internal position u of Z has a fixed open coordinate neighborhood I after scaling by g, far from both ends. Require that

1. every X path of length \(o(g)\) starting at Z sites of scaled position tending to u can reach Z only at positions tending to u, even along subsequences,
2. this property holds at all points of I,
3. in a cycle test with a fixed edge, or a proper test with forbidden exterior sites, no such short path can touch the forbidden part.

Then Z is impossible.

Indeed restrict to a small closed interval J about u inside I, of length below \(1/8\). The central half of J on Z has X distance at least \(\kappa g\) from all Z sites outside J, and from any forbidden part, for some fixed \(\kappa>0\). Otherwise take a convergent sequence of starting coordinates and contradict the requirements. Split J into the portions on either side of a central open interval of length \(0<\xi<\min(\kappa/10,|J|/10)\). The X distance d between the two remaining closed portions is at most \(\xi g+2\) using Z and is bounded below by a positive multiple of g by the same compactness argument.

Use a shortest path between the two portions. To ensure the needed exterior clearance, one can choose \(\xi\) still smaller at the outset. The closed left outer quarter and the entire right half have positive separation after scaling, and likewise for the other outer quarter versus the left half. This follows again from requirement 2. Take \(\xi\) smaller than one tenth of both bounds. Thus the attaining ends lie in the central half.
A path between those ends with its open sites in both open d-balls misses both closed portions internally by distance minimization. It misses all other fixed exterior sites and the forbidden part by the bound involving \(\kappa\). The omitted Z subarc has length j at most \(g/8+2\) and at least d. Substitute the integer price \(j+\lfloor g/3\rfloor\). It lies between \((1+1/20)d\) and a fixed multiple of d, and gives a genuine forbidden price. In a proper test the retained exterior is nonempty at the interior window. The substitutions also miss a direct edge between labels by the label clearance.

## 6. Ruling out one entire limiting arrangement

In particular at \(b/g\to3\) the following limiting set from [the jump proof](jump_prices.md) cannot occur for an ordinary pair or a cycle through a prescribed edge:
\[
            S=\{(0,y):1\le y\le2\}
                  \ \cup\ \{(x,3-x):0\le x\le1\}.             \tag{4}
\]
It satisfies the projection and two-ear rules and covers the whole path. Use rails A at coordinates \([.49,.51]\) and B at \([2.49,2.51]\), after scaling by g and rounding inwards. In order to select two lower paths take actual \(o(g)\)-price jumps tending to
\[
                      (0,1),\quad (.3,2.7),\quad (.7,2.3).
\]
Their open sets are disjoint. Any open meeting connects the two left tips at cost \(o(g)\) off P, impossible by their strict separation between zero and one and [the shortening rule](jump_prices.md#2-a-normalized-set-of-short-jumps).
Use the first jump by itself to omit A, retaining B. For the other route take the first jump, go forward to the right tip of the last jump, use it backwards, go backwards to the left tip of the middle jump, traverse it forward and resume P. This omits B, retaining A. Both paths have cost \(2g+o(g)=a+o(g)\) and thus at most a. They are simple by the order of the tips and the disjointness just checked. They never use the forbidden edge. Set E to the larger deficit.

Consider any simple X path of cost \(o(g)\) beginning at P positions tending after scaling to a point \(u\in(.495,.505)\). Look at its visits to P. First restrict it through the last visit before any first visit off \(A\cup B\), or through its final visit if there is no exit. Every rung in this restriction misses the three installed jumps on open sites by the same left-tip argument. A forbidden edge cannot occur between successive visits on the two rails. Thus §§1–4 apply to the restriction. Its A visits all limit to u. Any B visits have limit \(3-u\) by (4), using the first rung and the bound on their range.

A first exit to any P site outside the two rails is now impossible. Its leg since the preceding visit is a jump of price \(o(g)\), since both limiting positions are strictly inside their rails. Its tip pair would contradict (4). It cannot be the forbidden edge since the preceding position is interior. A first visit to an open site of a fixed jump would itself give a route to a P tip outside the rails at cost \(o(g)\), by continuing to one of its ends and erasing loops. This has also been excluded.

On the lower path retaining A, a short route can therefore return only to A at positions limiting to u. This is the entire content of the clearance requirements of §5 on the smaller open middle of A, with the affine coordinate change for its reversed traversal. That section gives the contradiction. The reflected arrangement is ruled out by reversing P.

## 7. Controls

Run [the finite tests](jump_switch_check.py). [The receipt](jump_switch_check.txt) exercises shared-tip staircases, small inversions, the coordinate projection and the absolute-difference charges, as well as [circle lifts](jump_circle.md) and [path parity](jump_parity.md). It also exercises chronological orders other than coordinate order. The inputs of the numerical ladder test are the coordinate inequalities and per-step payments. For actual six-tip physical lifts, see [the equality controls](shared_jump_check.txt). The limiting argument does not use a finite sampling premise.
