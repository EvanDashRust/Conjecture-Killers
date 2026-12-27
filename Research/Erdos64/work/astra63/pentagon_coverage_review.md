# Independent reading of the pentagon coverage reduction

I find the [proposed proof](pentagon_coverage.md) valid in the stated finite triangle-free cubic setting. This is a written audit with small independent computations, not a formalization.

## Physical pieces and parallel edges

A bivalent use at a common vertex by each pentagon consumes a common incidence since the physical degree is three. This also rules out extra isolated common vertices after locating the shared edges. For exactly one or two common edges the symmetric difference has size eight or six respectively and is nonempty and even. With girth at least five it must be a single cycle. Two separate common edges would have both endpoints on the six-cycle at each end, giving forbidden chords. For three or more common edges the difference is too small. These facts force the two-edge overlap used in the proof.

A nonselected pentagon has only two remaining sites after meeting a selected one, so neither can be part of another selected pentagon. The checks for two ears with disjoint feet and one common foot are correct. In the disjoint case no internal site can occur in both ears, since two neighbors on a pentagon would give a triangle or square. With one common foot and the indicated numbering the displayed octagon uses distinct sites and real edges.

The X menus agree with a direct path search on the seven-site graph. For a seam returning to its own X, a path of length two or three on the same pair suffices to exclude it unless the edge already exists. For parallel seams the only surviving type pairs are \(G,D\) and \(A,D\). At a P site a triple would require three pairwise consecutive sockets, impossible. At X the A and D pairs form a four-cycle on the outer sockets, with socket 1 isolated. In particular a B or T turn excludes repeated neighbors. No alternate routes from the same tile are used simultaneously.

## Interval and endpoint arithmetic

With one seam per visited piece, the minimum and maximum in the proof are exact. The maximum minus twice the minimum is \(h-3t+a-c-2d\). Two unit increments give the three consecutive offsets needed to fill a step of three. For a single T an additional B,C,D gives a full interval immediately. In the single A reduction the only potential gap is the odd price \(2h+3\). The reductions at AA,AB,AC,AD are legitimate even when some extra A choices are suppressed, since the A menu includes all G choices. The AD issue at \(h=3,4\) would require \(2h+4\) to be a power and both values fail that test. At \(h\ge5\) doubling it suffices. The grammar of the tests matters. They are being used with at most one C or D in total.

The gap-four path bound with \(r\) old bad turns is \(4r-1\) on a good suffix. For \(t=r+1\) and no C or D the numerical margin is at least \(r-4\), which covers \(r=2\) at equality. For \(t=r\) and a possible C or D the margin is at least \(r-3\). On the later bad suffix the corresponding minima are \(r-3\) at \(t=r+1\) and \(r-4\) at \(t=r+2\), since the last old bad index is now at least four steps back. The exceptional three-bad six-site suffix has at most one X. Indeed the strict interior contains s and the sites after s, all of which are in the good suffix from p except possibly s itself. The A or B alternative gives 16.

A three-site suffix with two T's and one X can fail, so this is an essential exception. When v is X and the good exit is parallel to the predecessor, that predecessor is X too. In the two-pivot X case the longer suffix has at least four sites. At a P endpoint with a parallel return to an X predecessor the three-site case cannot use the predecessor as a T. The switched final seam really does change the terminal turn to T because the two good exits are diagonal to each other.

## Rotations and the last triangle

When \(p<s\), the longer good suffix has exactly one old T and consists entirely of P sites. In the \(q=s\) rotation the first edge is preserved even at \(q=1\), the old T disappears, and all earlier T positions are unchanged. In the case with an X at a good pivot, the new X turn can indeed be C or D. At \(h=4,5\) the four single-X menus with two T's each hit a power. At \(h=3\) the surviving X must be at p, so \(s<p\) when s exists and \(m-p\ge3\), giving the required clearance.

Both subsequent bad pivots have pure P suffixes when the earlier bad landing before s has been excluded. In the exception, the new pivot j of \(B'\) is later than q. The possible all-T triangle on \(q,j,v\) forces consecutiveness. In the resulting four-site circuit the turn at q is the old good path turn rather than the backward T, and the turn at v between \(A',B'\) is G. Thus the X at p and the sole T at j give the hit.

Finally, the two all-T triangles in the last pure P case have a common edge \(x_qv\). All other vertices involved are distinct because the four pivots are distinct. Their other edges give an actual simple square. No stronger assertion about triangles meeting only at a vertex is needed.

## Checks and extension

The [local checker](check_pentagon_singleton.py) enumerates all physical P and X socket pairs, compares every pair of parallel types, and checks the small turn lists used here and in [the singleton extension](pentagon_singleton.md). The [receipt](check_pentagon_singleton.txt) records the counts. The coverage proof requires the presence of a pentagon at every site for the initial decomposition only. In particular the path proof following that decomposition is also an abstract proof for the P,X menus subject to the stated parallel restrictions.
