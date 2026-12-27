# What a simultaneous mesh forces below a physical gap

Here P goes from s to t with length p. Its coordinates are physical lengths. Suppose no allowed simple s,t path has price strictly between \(p-g\) and p. An ear has two different ends on P and interior off P. Use ears of cost at most q and span greater than q, so in fact their span is at least g. Only ears available in the graph with the forbidden gap are used.

## Involutive rotations for a sparse set of targets

Let Y be a set of sites on P. Suppose every closed coordinate interval of length M has an ear source going to Y, with \(M>q\). We need the selected ears at different sources to have disjoint interiors. Repeated targets are allowed. Under
\[
                          20(|Y|+2)M<g,                         \tag{1}
\]
these conditions contradict the gap.

Group the sites of \(Y\cup\{s,t\}\) by joining consecutive sites at distance at most \(10M\). A center is the closed P interval between the extreme sites of a group. Their total width is at most \(10(|Y|+2)M\). There are at least two centers. On each exposed side except the outside of P, choose one stub site at distance between M and \(2M\) outward from the center, with an ear to Y. The target is in a different center by (1). The long intervals between stubs belonging to consecutive centers are disjoint and of positive length. Every stub at an end of a long interval can be connected to one of two centers. Its original connection is the P piece of length between M and \(2M\) back to its own center. Its other choice is the ear of cost at most q. These choices are private except at centers.

Contract each center abstractly to a vertex. In an actual traversal two contacts in one center will be joined by the P interval between them, trivial at equality. At an end center one contact is s or t. Add a formal directed edge from the last center to the first. It will be first and fixed throughout the following parity argument.

A state is a trace beginning with this edge and then alternating centers and oriented long intervals, visiting every center and every long interval exactly once, ending at the unmatched last stub. Record the matched choices. Long intervals retain their named ends and orientation. The unmatched stub has two possible choices.

* A choice of the last center closes the trace.
* At any other chosen center v release the outgoing stub and reverse the entire suffix, beginning from v via the formerly unmatched option. This is another state, with the released stub now unmatched. Choosing its old option recovers the previous state and choice. There is no fixed point. Even for a suffix with one interval its orientation reverses.

Nonclosing choices therefore pair off. The number of closing choices is even since there are twice as many total choices as states. With only original connections there is exactly one closure by the fixed first edge. Another closure uses an ear.

Remove the formal edge and expand each center as described. The resulting s,t path is simple. Every changed stub saves at least \(M-q>0\), and each traversal within a center costs at most its width on P. All long intervals are retained, so the saving is bounded by the total original cost outside them, at most \(14(|Y|+2)M<g\). This is the contradiction.


## Isolating a single remote bin

Consider a simultaneous mesh of ears oriented from their sources to their targets. A source can have several options. Ears at different sources must have disjoint interiors. Targets may be repeated and can themselves be other sources. Partition P in order into r coordinate bins of diameter at most \(g/100\). An ear joins different bins.

There are at most \(2r^2\) actual target sites Y and \(O(r^2)\) exceptional coordinate belts of width at most \(4q\), with the following property. After discarding the records ending in Y or starting in the belts, in each source bin the hulls of the sources going to different destination bins are pairwise disjoint. There are \(O(r^2)\) such hulls in all.

Indeed take two ears from A to B with sources at distance greater than \(2q\) and distinct targets. They must be reversed. Otherwise a two-ear reversal omits their two gaps, inserts the two ears and reverses the intermediate P segment, giving a positive saving less than g. Two such reversed pairs cannot interlace on four disjoint regions of P. In P order with tips numbered 1 through 8 the interlacing pattern is \(16,25,38,47\). The trace \(1,6,7,4,5,2,3,8\) omits four gaps of total length greater than \(4q\) and less than g, giving the same contradiction. The calculations need no bound on the long intervening P segments.

For an ordered pair A,B of bins, take the earliest source coordinate b up to which two records to B have distinct targets and source sites at distance greater than \(2q\). Set \(b=+\infty\) if there is no such pair. Among the records strictly before b either all the targets agree or the sources lie in an interval of width at most \(4q\). Indeed if the extreme sources are farther apart than \(4q\), their targets must agree and every other source is farther than \(2q\) from one extreme. In the first case put the common target in Y and in the second case discard this exceptional belt. Also remove the singleton source coordinate b when finite. Repeat from the opposite direction. Every surviving A-to-B record now has an original witness pair strictly before it and a pair strictly after it, each with separated sources and distinct targets. The witnesses need not survive the discard.

In cyclic bin order A,B,C suppose a surviving A-to-B source is weakly earlier on A than a surviving A-to-C source. Take the prefix pair for the former and the suffix pair for the latter. Their four regions interlace, contradicting the four-ear test. This works at any linear position of A because interlacing is unchanged by the cyclic shift. All surviving A-to-C sources must therefore strictly precede all surviving A-to-B sources. This proves the hull assertion.

Choose M satisfying (1). By the rotations there is an interval of width M with no source going to Y. Removing the belts and cutting at bin and hull boundaries, if \(r^2q=o(M)\), gives a subinterval of width \(\gtrsim M/r^2\) on which **every** recorded source sends **all** its options to the same remote bin, unless the subinterval has no recorded source. If the mesh meets every interval of width \(o(M/r^2)\), the latter case is impossible. On a separated sublist with mutual spacings greater than \(2q\) the target sets are weakly decreasing. In particular k such sources with at least two distinct targets each require at least \(k+1\) distinct actual targets in the same bin.

For \(g=B^{1-o(1)}, p\le B\), take \(r=B^{o(1)}\) and \(M=B^{1-\alpha/2}\) for mesh spacing \(O(B^{1-\alpha})\) with \(q=o(B^{1-\alpha})\). The conclusion applies to an interval of physical width \(B^{1-\alpha/2-o(1)}\) or more. In particular a mesh with two different destination bins available everywhere is impossible. These statements concern the simultaneous family. Unselected contacts are not automatically covered.


## A dyadic-free obstruction to eliminating the last bin by order alone

Take D a sufficiently large dyadic. Use two disjoint unit rails of length \(L=5D/4\), indexed by depth \(0,\ldots,L\). Join their depth-L ends by a path of length \(W=D/8\) to form P, from the depth-zero end s of the first rail to the depth-zero end t of the other. Add unit rungs at depths \(0,16,32,\ldots,L\). The depth-zero rung is the outside return, omitted in the terminal price graph. Write \(y=D/8\) also for the corresponding site of the first rail. Add edges from y to every strict interior site of the W path at a multiple of 16 measured from its first end.

There is an absolute-spacing mesh of simultaneous short ears, using only edges in the terminal price graph. Orient the positive-depth rungs alternately, omitting the one at y. Orient the middle edges to y. All sources are distinct and different from all targets. Spans are at least W, prices one and interiors empty.

The whole graph including the outside return is dyadic-free.

* Without hub edges any cycle uses two rungs, or one rung and the W path. It has length 2 modulo four or odd, respectively. Indeed on an intervening rail cut a cycle has zero or two longitudinal edges and an intermediate rung cannot meet a through pair.
* With two hub edges the rest is a simple path between two interior sites of the W path, avoiding y. It is either their direct interval or goes out to opposite ends and returns through a single rung. The first gives length 2 modulo four. The second gives an odd cycle since the middle length and the two positions are even. The one-rung assertion follows by the same cut parity between visits to the two rail ends.
* With just one hub edge remove it. The remaining path from y to the middle must use exactly one longitudinal edge at each depth greater than y, and at most two at each depth up to y. The cycle length lies between \(L-y>D\) and \(L+y+W+L/16+2<2D\). This upper bound allows all rungs, including the outside return, and charges the full W path.

Consider a simple s,t path in the terminal price graph. With no hub edges and traversing the middle, every longitudinal cut must have exactly two edges. Both rails and the middle are forced. Avoiding the middle uses just one rung, losing at least \(W-1\). With any hub use all cuts up to y must still have both longitudinal edges, as the path reaches y and has both terminals outside. Thus y has one incidence already used and can use at most one hub edge. With exactly one, each deeper cut has exactly one longitudinal edge by parity. The path then costs at most \(L+y+W+L/16+2\). All prices besides \(p=2L+W\) are at most \(p-D/16\).

The example has many bivalents. It is **not** a counterexample to the marked logical estimates or to the minimum-degree conjecture. It shows that even the combination of a simultaneous fine mesh, reversed order, actual cycle exclusion and a real outside return does not eliminate a dense aligned part. The host-incidence or mobility information is essential.


## Finite controls

Run `python -B check_rotation.py`. The script directly counts oriented connected closures for every assignment of one other center to every stub at two, three and four centers. In all 746 systems the count is positive and even. It also checks the metric margins of the obstruction at 25 scales. This tests the finite parity mechanism and the arithmetic only.
