# Exact shortening from localization at the path scale

Use N as in [terminal comparison](terminal_comparison.md).
Every graph X here is finite simple dyadic-free of order
at most N. Lengths count edges of simple paths.

**Theorem.** There is an absolute \(\gamma>0\) with the
following property. Consider a sequence of systems of
pairwise vertex-disjoint paths of total length
\(m\to\infty\) with \(o(m)\) members. Assume

* X has \(o(m)\) sites of degree below three.
* The system is locally longest. One may forbid \(o(m)\)
  sites. A section on any path cannot be replaced by a
  longer path with the same endpoints avoiding every other
  part of the system, when the old and new sections avoid
  the forbidden sites.
* For every fixed \(\alpha>0\) there is a constant \(B_\alpha\)
  such that for all large indices there is a set U satisfying
  \[
     |P\setminus U|+|N_X(U)\setminus U|\le\alpha m,\qquad
                 |U|\le B_\alpha m,                           \tag{L}
  \]
  where P denotes all sites in the system.

Eventually **every integer** in
\[
               [(1/2-\gamma)m,\ (1-\gamma)m]                \tag{1}
\]
is realized as total length of disjoint paths with the
same individual endpoint pairs. The upper endpoint can
instead be \((1-\eta)m\) for any fixed \(\eta>0\).
One can retain any prescribed \(o(m)\) original edges
and sites on their original paths, in order, and avoid
any \(o(m)\) additional off-system sites. There is no
host or maximum degree hypothesis. There is no assumption
that the paths cover a positive fraction of X.

For a single path, every long enough instance along such a
sequence therefore realizes a length \(D-r\), D dyadic,
for **any** integer \(r=o(m)\), including r=2. Indeed the
interval shifted by r starts above four and its right end
exceeds twice its left end eventually. A single path at
the exact reduction need not have a parity prescribed in
advance.

## Proof

Suppose the assertion fails along a sequence, keeping
prescriptions witnessing failure. Then \(N=\infty\).
Use the line limit of [the chain argument](chain_density.md#the-limit-must-be-a-chain)
under (L), including in Y all low sites, forbidden sites,
prescriptions, endpoints of prescribed edges and additional
off-system sites. **Do not** include all cutvertices. No
bound on their count is needed. The sequence has
\(m+o(m)\) path sites. The proof there, with
[the check for general localization](line_chain_review.md#audit-of-the-proposed-longer-route-if-finite-total-intensity-is-unavailable),
uses (L), the comparisons and local longestness. Thus
the designated system in the limit is one line crossing
successive finite blocks and possibly single intervening
bridges. Its price on each is maximal.

For a nonbridge block with extrema d,b we have both
\(b\ge2d+3\) and \(b\ge(2+e)d\) for a fixed \(e>0\) by
[the full margin](ordinary_margin.md). Choose
\(0<\delta\le\min(e/3,1/4)\). A convex combination gives
\(b\ge(2+\delta)d+2\). Hence, on any finite chain with
u nonbridge blocks and at most \(u+1\) bridges, writing
\(D,B\) for the two extrema,
\[
         B-(2+\delta)D\ \ge\ 2u-(1+\delta)(u+1)\ge -2.        \tag{2}
\]
Put \(\gamma=(1/2-1/(2+\delta))/4\). This choice is
independent of the line law or the localization constants.

Apply the forward-window argument of [chain density](chain_density.md#many-private-intervals-in-a-window).
In k sites almost surely there are \(rk+o(k)\) nonbridge
starts, r positive but possibly random. The longest gap is
\(o(k)\) and a positive fraction of the nonbridges have
bounded maxima on the realization. Use two consecutive
options in each of a sublinear number of those blocks
to cover the jumps. Since the whole chain between the
first and last cutvertices has maximum \(k-o(k)\), (2)
gives an exact interval containing
\[
       [\,\lceil(1/2-3\gamma)k\rceil,\ \lfloor(1-\xi)k\rfloor\,]
                                                               \tag{3}
\]
for every fixed sufficiently small \(\xi>0\), eventually
on the realization.

Use the finite-window transfer there, now requiring (3)
and \(k-o(k)\) covered sites in every passing window.
Choose \(\xi\downarrow0\) slowly on the diagonal. Partition
in path order at a good offset so that there are
\(q=(1+o(1))m/k\) successful disjoint windows, k growing
sufficiently slowly. Every window used lies in \(X-Y\).
The witnesses are disjoint even off the system by the
first-hit argument there. The actual passage of the old
path in each witness covers \(k-o(k)\) sites, with error
uniform by the diagonal thresholds. No marked or forbidden
site needs to be touched in making the substitutions.

Use the integer intervals (3) independently and leave the
remaining edges fixed. Their count is \(o(m)\), including
window seams, discarded ends and breaks. Minkowski addition
of integer intervals gives every integer between a lower
endpoint at most \((1/2-3\gamma)m+o(m)\) and an upper
endpoint at least \(m-o(m)\). This proves the claim. There
is no issue of different choices interfering because each
piece meets other portions of the original system only at
its terminals. The external-return requirement used for
[cycle counting](chain_circulation.md) is not used here.

## Exact remaining implication

For a least one-defect obstruction H of order N remove the
specified q and maximize ordinary length between any two
of its neighbors in \(X=H-q\). The three or fewer bivalents
and longestness meet the nonlocalization hypotheses whenever
the maximum tends to infinity. An interval (1) closes to
a forbidden physical dyadic by restoring the two edges at q.
This forces failure of (L) in an unbounded comparison along
which no such closing is possible. The statement is uniform
for sequences of eligible graphs. It does not give a sequence
of different finite minima. Proving (L) in the missing cases
would still leave the matter of an effective finite threshold
and all exceptions below it.

The positive-density special case for 2-connected graphs
in [chain density](chain_density.md) was already known by a
different argument in [no lines](no_lines.md). The new use
here is the exact integer interval from a single localized
packing, even without global density or T3. This proof
uses computer-assisted detour inputs and written arguments.

## Chosen parity and a sublinear optimality allowance

One may replace local longestness by this weaker requirement.
For each member prescribe its current parity, and allow
simultaneous substitutions on pairwise disjoint sections,
retaining that parity **on each path** and keeping all paths
simple and mutually disjoint. As before require changes
away from the forbidden sites. Suppose even the largest
total gain of this kind is \(o(m)\). The same conclusion
holds, also at every length in (1) without a parity filter
on the **output**.

Indeed, any strict local lengthening in the line limit with
positive probability has a witness of bounded support in a
fixed-radius ball with positive probability. Bound also
the doubled ball order by a fixed constant, keeping positive
probability. This is a countable exhaustion in a locally
finite graph. Transfer to \(\Omega(m)\) centers in the
residual graphs. A greedy disjoint family still has
\(\Omega(m)\) members since a chosen center excludes at most
the order of its doubled ball. Both old and new passages
of each witness are in its ball. The new passage misses
all other designated sites. The simultaneous substitutions
are therefore compatible. On each original path discard
one odd-gain witness if needed to make the sum of gains
even. This loses at most \(o(m)\) witnesses and leaves
positive linear total gain with all the required parities.
Thus the limiting lines are locally longest without any
parity restriction, and the proof proceeds unchanged.

There is also a simultaneous version. Partition the oriented
paths into consecutive sections using a total of \(o(m)\)
additional breaks. For each section of length s, all but
a collection of sections of **total length** \(o(m)\) have
the full interval
\[
                    [(1/2-\gamma)s,(1-\eta)s]
\]
for any fixed \(0<\eta<1/2\), independently and with all
breaks retained. To specify the quantifiers, along any
sequence of such partitions the least possible exceptional
total length is \(o(m)\).

Include the break sites in Y. No chosen window crosses a
break. Charge each section with its untouched edges. The
total charge is \(o(m)\). In each successful window the
interval of prices has lower endpoint at most
\((1/2-2\gamma)\) times its covered length and upper endpoint
at least \(1-o(1)\) times that length for late indices.
Discard sections whose untouched fraction exceeds \(\gamma\),
costing \(o(m)\) edges. The remaining sections satisfy the
bounds by summation. Their choices are independent by the
same privacy proof. Trivial sections cost nothing.

## Bounded loss at the top

For the total length conclusion, the upper endpoint
can in fact be \(m-C\), for a constant C along the sequence.
Here no absolute C is asserted. The same holds for a single
path. Use the idea of [the fixed-window argument](line_chain_review.md#exact-sums-and-the-cycle-application).

Otherwise choose a failing subsequence with the allowable
top loss tending to infinity, and pass to its line law.
Take one sufficiently large **fixed** k. On a forward
window require a chain covering all but a \(\gamma/8\)
fraction of its k sites, with its original traversal and
also an interval of prices as in (3), taking \(\xi=\gamma\).
With k large the fraction of failing starts in the limit
is below \(\gamma/8\). Restrict the order of the witnesses
to a sufficiently large fixed bound, then transfer, still
with fewer than \(\gamma/4\) failing starts. The prescribed
items are protected as before. Grid averaging gives a
tiling in which at most a \(\gamma/2\) fraction of sites
are lost to failures and ends, and the additional relative
loss for uncovered edges and rounding is below \(\gamma/2\)
for large k. In particular switching every successful
passage to its cheapest price in (3) gives total cost
at most \((1/2- 3\gamma)m+ 2\gamma m\), with room for
a fixed additive error by making the above tolerances
smaller if needed.

Reserve k such passages with two consecutive prices.
At all others switch from that cheapest price to the
original one, with jumps at most k. The reserve sum varies
through k consecutive unit changes. This fills the interval
to within \(k^2\) of the original total m, losing at most
\(k^2\) at the low end. The strict slack at the latter end
absorbs this fixed loss. This contradicts the choice of
subsequence.
