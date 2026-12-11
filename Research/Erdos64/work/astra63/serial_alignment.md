# A bound on the block chain by matching both dyadic scales

**Written theorem, 11 December 2026.** Use the
[minimum one-defect comparison](terminal_comparison.md), with a
genuine bivalent vertex \(q\), its neighbors \(s,t\), and \(B=H-q\).
Write \(k\) for the number of nonbridge blocks of \(B\). In each
such block take the two ports on the chain from \(s\) to \(t\).
Let \(M\) be one plus the maximum length of a simple path between
the two ports of any one block. Then
\[
                   k < 256\,2^{\lfloor M/2\rfloor} M^3 .
\]
There is a sharper version. Let \(a_i,b_i\) be the shortest and
longest lengths in a block, respectively, each increased by one.
Call it critical if \(b_i=2a_i\). Among the critical \(a_i\) occurring
at least \(M\) times take the gcd \(g_0\), or use \(1\) if there are
none. Write \(g_0=2^v u\) with \(u\) odd and put \(\tau=\mathrm{ord}_u(2)\)
when \(u>1\), otherwise \(\tau=1\). Then
\[
                  k < 256\,2^\tau M^3 .
\]
In particular \(k<512M^3\) when \(g_0\) is a power of two.
The first bound follows since \(\tau\le\lfloor M/2\rfloor\).

The argument assumes no upper bound on degrees or on individual
block orders. The parameter \(M\) can also be replaced by a function of
just the largest **number of distinct lengths** at any one block,
as shown below. The proof does not bound \(M\) independently.

This uses a smaller ring of **actual blocks**. A dyadic cycle in
that ring can be lifted whether it lies at the lower or the upper
end of its possible range. Compare the earlier
[critical rings](../shore_push/CriticalUpperRings.md), which test
necessary increments by constructing arbitrarily large graphs.
Here the new ring must be smaller in order than \(H\).

## The independent choices

Since \(H\) is 2-connected, \(B\) is exactly the chain of blocks
from \(s\) to \(t\). An off-chain component would be cut off in
\(H\) by its unique attachment, including if that vertex were
\(s\) or \(t\). Both ends are in nonbridge blocks since they have
degree two in \(B\), and two consecutive bridges would have a
bivalent junction other than \(s,t\). Thus interfaces between
successive nonbridge blocks are single edges or identifications
of the exit and entrance. Let \(f\) count identifications.

Within block \(i\) both ports have degree at least two. All other
vertices have degree at least three and keep all their neighbors.
Write \(S_i\) for its port-path lengths **plus one** and let
\(a_i,b_i\) be their minimum and maximum. Let \(e=1-f\). The
cycle lengths through \(q\) are exactly
\[
      e+S_1+\cdots+S_k,\qquad
      P=e+\sum_i a_i,\quad Q=e+\sum_i b_i
\]
with extrema \(P,Q\). The \(k-1-f\) bridges and the two edges
through \(q\) account for the shift. Each selection of one path
per block is compatible. A path cannot leave a block and return
through the same separating vertex.

Every \(S_i\) contains both parities by the
[smaller-graph parity argument](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths).
It also contains two numbers differing by exactly two by the
[two-terminal corollary](general_steps.md#arbitrary-terminal-degrees).
In particular \(M\ge4\).

Suppose \(k\ge256\,2^\tau M^3\), and write \(C=M^2\). Then every
integer in
\[
                         [P+C,Q-C]
\]
is realized. Indeed in \(M-1\) blocks use the two options differing
by two. Their sums give a progression of width \(2(M-1)\) and
step two. In one further block choose two options of opposite
parities at odd distance \(g\le M\). After translation the sums
include all integers from \(g-1\) through \(2(M-1)+1\), an
interval of width at least \(M\). The two extreme losses in these
\(M\) blocks are each at most \(C\), by summing their widths.
In each further block the extreme options alone suffice to extend
the interval to the sum of the lower and of the upper endpoints,
because their separation is at most \(M\). This proves coverage.

## Most blocks have maximum charge twice the minimum

Call a block critical if \(b_i=2a_i\). Fewer than \(4M\) blocks
have \(b_i<2a_i\). Otherwise take a smallest-order such block of
order \(n_0\), with charged endpoints \(a,b\). Choose a power
\(D_0\) in \([2a^2,4a^2)\) and put \(r=\lfloor D_0/a\rfloor+1\).
Join \(r\) disjoint copies cyclically by one edge per interface.
There are at least three copies and \(r\le4a\le4M\). All degrees
are at least three. A simple cycle using an interface must go
all the way around, taking one path in each copy. Its length lies
strictly between \(D_0\) and \(2D_0\), since
\[
 ra>D_0,\qquad rb\le 2ra-r\le 2D_0+2a-r<2D_0.
\]
Internal cycles are already safe. To compare orders without
overcounting fused ports, use
\[
             |H|=1+\sum_i n_i-f\ \ge\ 2+\sum_i(n_i-1)
\]
where \(n_i\) is the order of block \(i\). Even \(4M\) of the
blocks of order at least \(n_0\) together with the remaining
\(k-4M\) blocks give \(|H|>4Mn_0\), since \(k>8M\).
The ring contradicts minimality.

Let \(D\) be the largest power strictly below \(P+C\). It exists
since \(P\ge k+2\). Then \(Q-C<2D\), or the covered interval would
contain \(2D\). In particular
\[
  -8C-1\ \le\ Q-2P=\sum_i(b_i-2a_i)+f-1\ <3C.
\]
The lower bound uses the fewer than \(4M\) negative terms, each
at least \(-2M\). Thus \(f\le16C\), and at most \(16C\) blocks
are noncritical, counting both signs. Also
\[
                 |P-D|\le  10C,\qquad |Q-2D|\le  20C .
\]
Indeed \(P>D-C,\ Q<2D+C,\ Q\ge 2P-8C-1\).

## Deleting a sum of critical blocks

Let \(R\) be the set of critical values \(a_i\) occurring at
least \(M\) times. It is nonempty by the preceding count and the
at most \(M\) possible charges. Let \(D'=D/2^\tau\). This is an
integer power of two at least \(64M^3\), since \(D\ge(P+C)/2\)
and \(P\ge k+2\). Consequently \(g_0\mid D-D'\), including the
factor \(2^v\).

We can remove critical blocks of total charge exactly \(D-D'\).
Choose \(a\in R\) and set aside \(M\) copies of charge \(a\).
First choose a sum \(F\) of at most \(a-1\) other frequent charges
with \(F\equiv D-D'\pmod a\). Indeed nonnegative sums of \(R\)
modulo \(a\) form a subgroup, hence precisely the multiples of
\(g_0\). A shortest representation never repeats a partial-sum
residue, including the initial zero, and never uses the zero step
\(a\). Each required term is therefore available. Remove these
blocks first. Since \(F\le M^2\) and \(D-D'\ge D'\), this does
not overshoot the target.

Among all remaining critical blocks apart from the set-aside ones,
group each charge value into bundles of exactly \(a\) blocks, ignoring
the last incomplete bundle of each value. Each bundle has charge
divisible by \(a\) and at most \(aM\). The total charges outside
the bundles are at most
\[
                 16CM+2M^2+M(a-1)M\le19M^3 ,
\]
including noncritical blocks, the set-aside blocks and \(F\).
The available bundle sum is at least \(P-e-19M^3>D-D'\).
Take a prefix of these bundles up to but not exceeding the residual
target \(D-D'-F\). The remaining gap is a nonnegative multiple of
\(a\) less than \(aM\), so the set-aside blocks fill it exactly.

## Lifting at either scale

Keep the remaining blocks, whose total charge is
\(P-e-D+D'\ge D'-10C-1\). As each charge is at most \(M\), there
are more than \(f+2\) blocks left. Take disjoint copies and join
them in a ring, identifying ports at \(f\) interfaces, using a
two-edge path with one new vertex at one further interface, and
a single edge at every other interface. This simple graph has
one bivalent vertex and otherwise minimum degree at least three.
It has order \(1-f+\sum_{\rm kept} n_i < |H|\). Distinct ports
in each block and at least three blocks prevent identifications
within a block or two shared vertices between blocks.

A dyadic cycle is forced by minimality. It cannot lie within a
block. At each identified vertex a cycle traversing the interface
uses one edge from each of the neighboring blocks. Splitting these
vertices and inserting a temporary edge at each actual crossing
shows that a simple cycle not confined to one block must go around
the ring once, through every block. Its length uses the same offset
\(e\) as in \(H\), so its range is
\[
            [P-(D-D'),\ Q-2(D-D')] .
\]
This is inside \((D'/2,4D')\) by the endpoint estimates.
If the length is \(D'\), use the same paths in the retained
blocks of \(H\) and shortest paths in the removed ones. Their
charges restore \(D-D'\). If it is \(2D'\), use longest paths in
the removed blocks to restore \(2(D-D')\). Thus the original
cycle through \(q\) has length \(D\) or \(2D\), a contradiction.
The comparison changes the order or kind of the interfaces
without trying to project a walk through them. Only the individual
port paths and the sum of the interface lengths are used.

## A cardinality parameter

Let \(K\) be the largest cardinality of an \(S_i\). One may use
\[
                     M\le 2+27(K+1)(K-1)^2 .
\]
Here are the details transferring the repository's
[growing-spectrum argument](../shore_push/GrowingTerminalSpectrum.md)
to this different minimum. Fix a longest port path of length \(b\)
in a block. For any component \(A\) off it, all edges leaving \(A\)
go to this path. The two ports themselves are on it. If a site
in \(A\) sees two path sites there is a length-two ear. Otherwise
each boundary vertex in \(A\) loses just one incidence on restriction
to \(A\). One such vertex alone is impossible by the minimum
one-defect choice. With two or more, add a single new vertex
adjacent to all these boundary vertices. This is a smaller
one-defect comparison (the path omits at least its two ports from
\(A\)). A forced dyadic uses this vertex and opens to an ear of
the same length after restoring the two physical attachment edges.
The two feet must be distinct, since otherwise that same dyadic
closes at their common foot.

Select one such ear per component and all unit chords. By
[ArbitraryEarSpectrum](../shore_push/ArbitraryEarSpectrum.md)
there are at most \(27(K-1)^2\) such ears with disjoint interiors.
A component with \(m\) feet has \(m\le K+1\). Choose one adjacent
site in the component per foot. The shortest routes through those
chosen sites and the component between feet \(i<j\) in path order
give nonnegative savings \(\lambda_{ij}\). The triangle inequality
inside the component gives
\(\lambda_{ik}\ge\lambda_{ij}+\lambda_{jk}+2\) for \(i<j<k\),
so the \(m-1\) savings from the first foot are distinct.
Every internal path site needs a third incidence, covered by one
of the components or chords. Hence \(b-1\le27(K+1)(K-1)^2\),
proving the asserted bound. This last substitution uses the linked
written ear lemma at revision becce34, with no finite census.
