# Independent audit of the chorded hexagon-factor extension

**Verdict.** I found no blocking flaw in the written argument or local
certificate. The proof concerns a nonempty finite simple cubic graph with
a spanning factor of six-cycles. The graph may have matching chords.
The proof does not establish such a factor for an arbitrary minimum.

I would clarify one indexing sentence in the proof of the W table below.
The actual omitted cases are justified. The unbounded neutral-count
reduction works. The companion note chorded_ending.md gives a different
ending using only the four-exit classification and the phase-zero R
table. It removes the need for the fifth-seam search, preference
tie-break and suffix rotations.

The integrated text and code comments distinguish both age origins. Digests below refer to the reviewed inputs before this clarification, newline normalization and cross-links. The executable tests are unchanged.

~~~text
b7e517d4df8ff2323492e6ade889b38867ea11b795429b148d187b8c67b3bbb6  chorded_hexagons.md
01ac03b27063a555885368bb48ee695beb08d18afd4f1fee54b04a53df842f99  check_chorded_hexagons.py
26b64d040213b86c0ea07bbde0535db99ed9cee52a5a727d30776fd423467cbc  check_hexagon_parallel.py
~~~

## Phase and price coverage

An internal matching edge is a distance-two chord, since distance one
duplicates an edge and distance three gives a square. Two disjoint
chords give a square. Direct path enumeration on H and R recovers the
21 socket-pair menus. In particular every R arrival has two normal exits.
A nonempty segment of normal R turns followed by a single arbitrary pivot
has just the stated two-site exceptions. The only possible return then
uses a at the fresh end and the unique opposite 3 or s socket at the
predecessor. At least one of the normal exits therefore continues to
a new site. Finiteness first forces H and then an H-to-H base path.

The number being optimized is the count of H sites. Read the old turns
backward, omitting all R. State zero permits a choice of one or two
and then requires its complement. A pending state requires its named
turn and resets to zero. Thus the phase formula holds even if a
positive-age landing has several younger R sites and no younger H.
The oldest site has type H and must be at a free pair boundary.
For partial records, allowing the fictitious older incidence only
there is safe. Differencing two cumulative records subtracts the
younger site's through turn once. At equal sites it uses the angle
between the two different landing edges. The old path is simple, so
meeting a different landing at the same age means the same site.

The price interval for any r is full. For H turns of both distances,
their arc sums fill one parity. With many H turns, adding a single R
menu fills at least the interval from three above the combined minimum
to three below the maximum. All subsequent gaps are at most four.
Consequently slack seven suffices. Three a turns give increments
\(0,3,4,6,7,8,9,10,11,12\), so slack ten suffices for at least three
a turns. The lower bound \(k/2-15+2a\) proves the claimed box.
When one long pure return must be compared with a mixed fresh arm,
at most five H turns precede the latter's landing. At least 54 interior
H turns then remain, so even the four further possible losses of four
units leave slack at least eight. If the mixed contact instead records
an old R, a pure landing cannot lie farther along that path.

## A short proof of simultaneous neutral rescaling

At a position with at least one intervening r, write its single test as
\([3r+l,6r+h]\). A miss with preceding dyadic \(D\) is exactly
\[
 \left\lfloor\frac{D-l}{3}\right\rfloor+1
 \ \le r\le\
 \left\lfloor\frac{2D-1-h}{6}\right\rfloor,\qquad r\ge1.
\]
This is an independent enumeration formula avoiding the auxiliary
variable b in the source. All compared row sets agree. The bounds
give \(3r<D<3r+l\), with \(l\le256\). Returning to common coordinates
changes the count by at most one. With label zero for the small counts
and D for larger ones, the error \(3r-D\) lies in \([0,515]\) at
label zero and \([-259,3]\) at nonzero labels.

Each pair of different large labels admits a joint circuit. In the
switched pair tables both farther records omit the changed common
predecessor when joined. Before a double the direct alternative joins
either of the two F returns via the predecessor and F. In the fan
the two returns meet at their center or via the common root.
In the last physical tests the preassigned head is small and the
additional records are a single landing or the two already jointly
tested R exits. All these paths meet the old segment only at the
specified landings. The intervening neutral cost differs from the
difference of two nonzero labels by at most 270, including the one
subtracted turn. Two labels \(D_2\ge4D_1\), \(D_1\ge1024\), would
therefore give a positive number of neutral turns. The remaining
minimum is at most 256. The full interval contains \(D_2\) because
\[
 D_2-D_1+270+256<D_2,\qquad
 2(D_2-D_1-270)\ge D_2 .
\]
Thus only the maximum and possibly its half occur as positive labels.

If necessary divide all positive labels by the same power of four
so the maximum is 16384 or 32768. The decrease in each label is
divisible by three. Decrease its corresponding neutral count by one
third of that difference. All counts at a common level have identical
translations. Across levels the new label gap is at least 8192,
so the at most 72 nonneutral interior sites cannot reorder positions
or produce an immediate predecessor. The H phase does not depend on
the number of deleted R sites. Equal-age, immediate-neighbor and
through-socket restrictions survive.

For a single physical cycle put \(N\) equal to the sum of the positive
label jumps along its used old links. There is either one nonzero jump
available on the whole path, or two equal jumps. Each link can be
used at most once. Therefore a positive N is a power of two at least
8192 and scales uniformly on restoration. If N is zero, the tested
costs are unchanged.

For each used link the signed error of its neutral minimum relative
to its label jump is at most 800 in magnitude, and an error on a zero
jump cannot be negative. Hence the total error lies in
\([-1600,6400]\), since there are at most eight links. An affected
link has an r, so the interval is full, and the remaining price is
at most 1200. Thus the actual compressed interval \([L,U]\) satisfies
\[
             L\ge N-1600>N/2,\qquad U\le2N+14000<4N .
\]
A hit is necessarily \(N\) or \(2N\). If the larger original jump
sum is \(N+d\), restoring the old turns adds d to L and \(2d\) to U.
The corresponding \(N+d\) or \(2(N+d)\) therefore remains inside
the interval. This argument is per chosen physical cycle, even if it
visits a marked hexagon more than once.

## Switches and indexing

* For a parallel s at predecessor U, the two U sockets are 1 and 4
  and the earlier socket is a side socket. Exchanging the two U–F
  seams changes r to a or conversely and preserves normality. The far
  exits at F are distinct, 5 and 1 after reflection. Correct the old
  count for U before subtracting records. Their joint comparison
  does not pass through U.
* When W was reached via an R chain, a parallel return s at its
  predecessor changes the through turn and contradicts the r requirement.
  A w return leaves r unchanged. With W contacts 0 and 1 the other
  prescribed exits are 5 and 2. If one used code 2, its mandatory
  parallel return from F would put the other on that same F via socket
  4, hence code 1, which the table excludes.
* The other exit at the penultimate U before a double either gives
  an equally long R chain or lands directly. In the former case
  the H sequence is the same. The repeated H with exactly two younger
  H turns is uniquely determined. Its socket 3 forces the same F.
  Two possible arrivals then contradict the chorded parallel test or
  the forbidden arrival 4. In the latter case the old neutral count
  must be decreased by one to rebase at U. The remaining switches at
  its predecessor preserve the original phase or change the first H
  turn from two to one exactly as stated.
* **Index clarification for w_rows.** The row a here measures ages
  from W. In the preceding blocked-R table ages were measured from F.
  A far return of F-age two has W-age one. With R before W it cannot
  occur because its target must be H. With H before W it gives the
  forbidden ordinary connection from the preceding H to F. The other
  omitted case, W-age two when H precedes W, has F-age three. Its
  two intervening sites are W and that preceding H, so the no-intervening-R
  clause would require F-age two instead. This separately justifies both
  exclusions at line 441. The article's reference to an age-two omission
  should distinguish these two origins.
* Reflection at W exchanges its prescribed exits, and distinct arms
  cannot have identical landing records. They would need the same
  physical socket. Sharing one fresh R is also excluded by the
  distance-two turn at W. Thus the unordered comparison loop covers
  both assignments.
* In the preference replacement with the new end of type R, a further
  fresh H, including the discarded older endpoint, would give a maximum
  ending with an R predecessor. The immediate return at the new end is
  blocked by the old seam. In the other case the return to the old
  second H is consecutive to socket 3 and hence two away from the old
  zero socket. The displayed circuit really has prices \(4,3,3,6\).
* In a pure B row with \(\ell\ge5\), six or more pure sites would
  already suffice for the \(k\le5\) argument. The stated eight are
  present. For the fresh-R comparison the specified circuit has three
  twos, one one, one r or a, and the intervening whole H pairs. The
  H slack alone is \((\ell-3)/2-1\ge0\). An r fills the interval.
  With a the interval from two above the minimum is filled and slack
  gains two, which suffices directly.
* In the near cases the reflected age-one label maps back by
  \(f\mapsto2t_1-f\). Every later normalization is unchanged.
  Ignoring the mixed ordinary landing in A is a valid subgraph
  restriction. For the longer pure return, the two designated w–v
  seams have different bits and the even detour still has the required
  pure H length. No R is silently shortened in applying the old test.

## Independent verification and limits

Run in a directory containing the two supplied Python checkers.

~~~text
python -B check_chorded_audit.py
python -B check_chorded_end.py
lean NeutralScaling.lean
~~~

The audit program retains the source driver for the case split.
It generates the single rows independently by a backwards two-state
choice rule with a pending state, and the direct integer bounds above.
For joint prices it subtracts actual counts and tests literal sumsets
or the full neutral interval. For the physical diagrams it uses a
different method. Treat each 02 chord as a local loop on the site
index graph, enumerate the binary cycle space of all links, and
take either alternating matching of the occupied sockets in cyclic
order at each site. Keep only connected supports. A two-socket
site allows both of its rim arcs. This accounts for repeated visits
via disjoint arcs, and for the use or omission of each chord.

I also reproduced the release transcript with its own code unchanged.
The independent data agree on 25 single families with 6,775 rows in
all and reproduce the driver conclusions over 14,648,570 joint calls.
All 2,786 physical diagrams agree with the supplied DFS. The 334
diagrams at the top representative scales also retained their outcomes
under a simultaneous fourfold expansion of the positive levels.
That last experiment illustrates the general proof, not an extrapolation
to untested scales.

NeutralScaling.lean imports only Std. It checks the numerical box
implications, single gap, label and link errors, two-scale restriction,
integral shift, compressed spacing and lifting of a dyadic from the
scaled interval. It passed Lean 4.34.1, 4.33.1 and 4.36.0. The claims
that the appropriate physical graph, labels and paths meet its
hypotheses are written arguments. No full graph-level Lean verification
is claimed.
