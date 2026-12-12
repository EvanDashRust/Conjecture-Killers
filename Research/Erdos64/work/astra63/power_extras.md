# Sharper power counts and overlapping arms on exact routes

Use the [power columns](power_columns.md) conventions.
Powers include 1 and 2, and dyadics are powers at least
four. Paths and cycles are simple. All statements about
orders count vertices.

## Tail recursion

Take \(n\) positions \(0,\ldots,n-1\), with finitely many
distinct powers at each, possibly none. Count \(p\) entries
including multiplicities between positions. Assume that for
entries \(a,b\) at \(i<j\), respectively,
\[
                          j-i+a+b                            \tag{1}
\]
is not a power, **except possibly for a matching of pairs
of entries**. Let \(r\) be the size of that matching.
If \(L\) is a power and all entries are at least \(L\),
put \(s=2p-r-n+2L\). Then
\[
                \sum a\ \ge\ (s_+)^2/8-L^2/2 .              \tag{2}
\]

Use a power \(K\ge L\) and the two images
\(i+a,i-a+2K\) for \(a\le K\). As in the original
count, entries equal to \(K\) supply only one point.
All images lie in \([L,n-1+2K-L]\). Without exceptions
all the points counted this way are distinct. For each
exceptional pair with both entries present in this test,
at most one further point is lost. Indeed collisions
of like signs require \(j-i=|a-b|\), hence can occur
for only one sign. A cross collision requires
\(j-i=2K-a-b\) and can occur in only one direction.
If both kinds occur, \(K=\max(a,b)\), so the larger
entry contributed only one point in the first place.
The matching condition ensures no other collision at
either entry.

Thus, writing \(p_K,p_{>K}\) for counts at and above
the threshold, respectively,
\[
                     2p_{>K}+p_K\ge s-2K .                  \tag{3}
\]
In fact (2) follows from (3) alone for any integer \(s\).
Induct on \(s\), the case \(s\le2L\) being trivial. For
\(s>2L\) let \(K\) be the largest power strictly below \(s/2\).
Put \(A=2p_{>K}+p_K\). The entries at least \(K\) pay
at least \(KA\). The smaller entries still satisfy (3)
with parameter \(s-2A\), since the removed entries
accounted for at most \(2A\) at any lower threshold.
At thresholds at least \(K\) this follows from
\(s-2A\le4K-s\le2K\). We have
\(s/4\le K<s/2\) and \(A>0\).
By induction it remains to bound
\[
              KA+(s-2A)_+^2/8 \ \ge\ s^2/8 .
\]
The left side is nondecreasing on \(A\ge s-2K\), since
its right derivative there is at least \(s/2-K\).
At the left endpoint it equals \(s^2/8\).

## Aligned crossings

With one entry everywhere and no exceptions, (2) gives
\[
                   \sum_i a_i\ge n^2/8+nL/2 .
\]
If \(a_i\le i+B\), the distinct images \(i-a_i\)
give \(\sum_i a_i\le nB\) as before, so \(n\le8B-4L\).
In particular the [aligned trees without bare levels](power_columns.md#two-copies-of-an-arbitrary-branching-tree)
satisfy \(h\le4b\) when \(b\) bounds all leaf insertion
maxima, by \(L=2\) and \(B=1+b/2\). The same depth
bound using just its own \(b\) holds for a leaf maximizing
twice its depth plus its maximum.

In the [canopy with bare levels](canopy.md#bare-levels-in-both-parity-classes)
apply (2) to the divided costs in one parity, with \(p\)
of the first \(n\) positions nonbare, \(L=1\), no
exceptions and \(2p\ge n\). In its notation,
\[
      (2p-n)^2/8+(2p-n)/2\le\sum a_i\le p(n-p+C).
\]
For any limiting fraction \(u\le1/2\) of bare positions
we obtain \((1-2u)^2\le8u(1-u)\). Thus in **each**
parity the limiting inferior fraction of bare positions
is at least
\[
                        (1-\sqrt{2/3})/2 .
\]

There is an order consequence for a graph of finite order
\(N\) attaining the [one-defect minimum](vertex_rank.md).
On two disjoint unit rails with \(n\) corresponding positions,
suppose each position has a connected off-rail graph of
order at most \(N-2\), with two specified distinct terminals
of degree at least two and all others of degree at least
three there. Suppose each of the two rail sites has an
edge to its assigned terminal. If the off-rail graphs are
pairwise vertex-disjoint, then
\[
                            N\ge n^2/4+3n .
\]
Indeed adding a fresh bivalent at the terminals forces a
dyadic, giving an actual crossing of length \(2a_i\)
with \(a_i\ge2\) a power. The interior costs \(2a_i-1\)
vertices and the two rails cost \(2n\) more. Even if the
off-rail graphs are allowed to intersect inside matched
pairs, the same argument gives
\[
           N\ge 2n+\tfrac12\big((n-r+4)^2/4-4-n\big)
\]
with \(r\) matched pairs, by (2) and multiplicity at most
two. No condition on degree outside these pieces is needed.

## Both ends of unused branches in a marked exact expansion

Use the [marked one-ended setting](one_end_marks.md) with
its private groups and apex, and the additional finite
comparisons of [the parallel-parts argument](exact_line.md#parallel-parts-and-the-unused-branch).
Take any exact link in the series and equal-parallel reduction
of the infinite block \(B\). Equivalently one can use any finite
two-pole expansion built by those operations, with no exterior
incidences within \(B\) at internal vertices, and with each
internal bivalent having a power arm in its own group. Write
\(d\) for the common through length. Let \(V\) count all
physical sites of this expansion together with the private
groups of its internal vertices, excluding the apex.

**Every** through route of length \(d\ge2\) carries
power arms at all \(n=d-1\) internal positions, private
except possibly within matched pairs. All these arms are
in the counted region up to their final apex edge. In
particular, with \(r\le\lfloor n/2\rfloor\) the number
of exceptional pairs,
\[
             V\ \ge\ 2+\frac{(n-r+2)^2}{16}-\frac14
                \ \ge\ 2+\frac{n^2}{64}+\frac n8.             \tag{4}
\]
The counted region must also contain at least
\(n/4-2K+1\) selected positions with arm cost greater
than \(K\), for every power \(K\).

Here is the verification. Flatten consecutive series
operations and consecutive parallel operations. Each
parallel part has equal-length alternatives of length at
least three, since lengths one and two would respectively
duplicate an edge or give a square. Each alternative
has at least two internal bivalents, either directly in
a path or by descent into a parallel subpart. The two
finite comparisons in the cited argument therefore apply.
They force two alternatives each of degree one at each
pole, and the unused alternative can supply an arm from
**either** pole avoiding the other. Such an arm is
private from the chosen route. We use both possibilities
without assuming they can be used together.

An internal site of the chosen route is either bivalent
or a pole of some parallel part traversed by the route.
Indeed a junction of two series edges without any such
parallel part is bivalent. At bivalents use the private
group. At every remaining site choose just one incident
traversed parallel part and take the arm from its unused
alternative. The interiors of the unused alternatives
of distinct traversed parts are disjoint and miss all
selected bivalents on the route. This remains true for
nested parts, since the smaller one is in the used
alternative of the larger. Thus only two sites choosing
the same part can have conflicting arms. These pairs
form a matching.

On all other pairs the two arms and the intervening
segment would give a physical cycle through the apex,
so (1) cannot be a power. Apply (2) with \(p=n,L=1\).
A cost \(a\) uses \(a\) vertices before the apex,
including the base. These vertices have multiplicity
at most two and avoid the two outer poles. This gives
(4). For the final count use (3) at threshold \(2K\),
since its left side is at most twice the number of
entries greater than \(K\).

In particular, for the \(g=0\) exhaustion in the marked
one-ended setting, the physical orders with groups must
grow at least quadratically in the through lengths.
The conclusion counts the supports of the arms, not
just the private groups where they finish. A long arm
can traverse part of the block in its unused alternative.

## Banks with bare positions

Use two disjoint unit rails with positions \(0,\ldots,2m-1\).
Assume a dyadic-free graph with private crossings between the
corresponding sites. Allow multiple options at the same
position, requiring disjoint interiors between distinct
positions and avoidance of the rails except at the two ends.
Each position either has a direct edge (bare) or is active
and has a crossing of length \(2c_i\) for some power
\(c_i\ge2\). The bare positions may be arbitrary.

Label pair \(j\) of sites \(2j,2j+1\) by \(U\) if the first
is bare, \(V\) if the second is bare and \(H\) otherwise.
Write \(h\) for the number of \(H\)'s. Indeed two bare
sites at distance \(D-1\) with \(D\ge2\) a power close
to a dyadic, so these labels are well defined. In particular
for every power \(P\ge1\)
\[
     U_i,V_j\quad\Longrightarrow\quad
            j-i\ne P-1,\qquad i-j\ne P .                    \tag{5}
\]
Adjacent \(U,V\) labels in either order are impossible.

Suppose \(C\ge2\) is a power bounding the chosen \(c_i\).
Then
\[
 h\le 2C-2,\qquad
 m< 8C+\tfrac{64}{3}(2h+1)\sqrt{\log_2(8C)} .               \tag{6}
\]
Thus even with arbitrary bare levels there are only
\(O(C\sqrt{\log C})\) positions. No comparison hypotheses
beyond the stated crossings are needed here.

For the first bound, apply (3) at \(2C\) to the \(m+h\)
active entries, with \(L=2,n=2m,r=0\). Also in any
consecutive \(W=8C\) pairs there are at least \(3C\)
labels of **each** of types \(U,V\). Apply (3) separately
in each parity with the costs divided by two, threshold
\(C\), \(L=1,n=W,r=0\). The number of active positions
in each parity there is at most \(W/2+C-1\).

Discard \(H\), and discard each \(U\) not followed by
another \(U\), counting a final \(U\) as discarded. At
most \(2h+1\) labels are discarded in all. No retained
\(U_i,V_j\) have \(|i-j|\) a power. Indeed \(i-j=P\)
is excluded by (5), and \(j-i=P\) is excluded by applying
(5) at the original \(U_{i+1}\). Within each consecutive
window of \(W\) pairs the retained fractions of \(U,V\)
are at least \(1/8,3/8\), since at most \(h+1\) labels
of type \(U\) were discarded globally.

For clarity, if two disjoint sets of fractions \(u,v\)
in a binary cube of dimension \(d\) have no edge between
them, their complement of fraction \(r\) satisfies
\(uv\le r\sqrt d\). Induct from dimension zero. Split
into halves along a coordinate and use subscripts \(0,1\)
for the respective fractions. Matching the halves and
using nonadjacency gives
\(|u_0-u_1|,|v_0-v_1|\le 2r\), so
\[
 uv\le (u_0v_0+u_1v_1)/2+r^2\le r\sqrt{d-1}+r^2 .
\]
If \(r\le 1/(4\sqrt d)\) this suffices, and otherwise
\(uv\le1/4\) suffices. Now number each window in binary,
starting at zero. Every cube edge has power difference.
The discarded fraction in each full window is therefore
at least \(3/(64\sqrt{\log_2 W})\). Sum over disjoint
windows, dropping a remainder shorter than \(W\), to
obtain (6).

### A linear bound from the odd comparison

The next estimate does **not** assume bounded \(c_i\).
Count the active positions \(i\) admitting any private
odd crossing of length
\[
             4p+1,\qquad p\text{ a power},\qquad
                       p\le\lfloor i/2\rfloor+K
\]
for a fixed positive integer \(K\). Their number is at
most
\[
                            7h+2K+1 .                       \tag{7}
\]
In particular if all active positions have this option
then \(m\le6h+2K+1\). If also \(c_i\le C\) and
\(K=C/2\), then \(m\le13C-11\).

To prove (7), select one such cost per counted site.
For \(V_i\) the active site is \(2i\). Ignore \(V_i\)
without a preceding \(V\), at most \(h+1\) exceptions
by (5). Send the others to \(j=i-p\). A nonnegative
\(j\) cannot have \(V_j\), since the crossing at \(2i\)
and the bare edge at \(2j+1\) would give a cycle of
length \(8p\). If \(U_j\) holds, \(U_{j+1}\) contradicts
(5) with \(V_i\), so \(j\) is followed by \(H\).
Images are distinct. Otherwise \(i-p=k-q\), \(i<k\),
and the crossing at \(2i\) with the bare edge at
\(2k-1\) gives a cycle of length \(4q\).
Counting also at most \(K\) negative images bounds the
number of counted \(V\)'s by \(3h+1+K\).

For \(U_i\) the active site is \(2i+1\). Again use
\(j=i-p\). If \(j\ge0\) then \(V_j\) contradicts (5).
Also \(U_{j+1}\) would close the crossing at \(2i+1\)
to a cycle of length \(8p\) by the bare edge at
\(2j+2\). So again \(H_j\) holds or \(U_j\) is followed
by \(H\). A repetition \(i-p=k-q\), \(i<k\), gives
a cycle of length \(4q\) using the crossing at \(2i+1\)
and the bare edge at \(2k\). Thus there are at most
\(2h+K\) counted \(U\)'s. Allowing both sites at each
\(H\) proves (7).

### Application to the three local comparisons

At each active site take two unit joins to distinct
terminals \(s,t\) of a connected private graph \(X\)
as in the order argument above. Assume \(X\) has order
at most \(N-2\), terminal degrees at least two and all
other degrees at least three. The three comparisons
give terminal paths of lengths
\[
                   D_2-2,\qquad D_1-1,\qquad D_0
\]
where the targets are powers and may all be different.
Here \(D_2\ge4\), \(D_1=2\) is allowed for a direct edge
and \(D_0=2\) is allowed for a common neighbor. Indeed
use a new bivalent at the two terminals for the first,
add \(st\) if absent for the second, and identify
\(s,t\) in the absence of a common neighbor for the
third. In the identification drop a possible loop.
The merged degree is at least two, and a forced
dyadic must use one incidence of each preimage since
\(X\) was already dyadic-free. These arguments also
work with the three specific local comparisons in
place of the order bound.

The actual crossings at the rails have lengths
\(D_2,D_1+1,D_0+2\). Thus \(c_i=D_2/2\) supplies the
power count, and whenever \(st\) is absent the second
test supplies \(p=D_1/4\) in (7) subject to the stated
size bound. For example if the longest terminal paths
in these graphs have length at most \(2C-2\), (6)
holds, and all but at most \(15C-13\) active sites must
have adjacent terminals by (7) with \(K=C/2\).
If no terminals are adjacent the linear bound above
applies. The third length does not in general supply
a second power entry, since \(D_0+2\) need not be a
power. Neither (6) nor (7) aligns the targets at
different offsets.

On the [canopy](canopy.md) the same odd test is available
by adding an edge across nonadjacent child roots via
family 3. The deepest-leaf bound gives
\(4p+1\le2(i+1)+B\) at level \(i\), so one may take
\(K=\lceil (B+3)/4\rceil\) in (7). This controls the number
of nonadjacent unused child pairs even when the maximum
length in the unused branches grows with the level.
The argument below uses the even tests instead.

## Excluding unbounded aligned trees with bounded insertions

**Theorem.** Take two disjoint copies of a finite rooted
tree with unit edges. At each internal vertex allow
either two children or one child with a bare edge between
the corresponding vertices. Between corresponding leaves
use finite connected private insertions with degrees at least
two at the two terminals and at least three elsewhere.
Let \(B\ge1\) bound the maximum terminal lengths in all
insertions. The ambient graph is simple and dyadic-free.
Assume either that the whole configuration has order at
most the one-defect minimum \(N\), or that the ambient
graph admits no [family 3 witness](vertex_rank.md) of
any finite size. Then its tree height satisfies
\[
               t=O\!\left((B+1)\log^{3/2}(B+2)\right) .       \tag{8}
\]
In particular the aligned-tree alternative of
[the canopy argument](canopy.md) cannot occur.
No equality of the targets \(D_2,D_0\) is needed.

### The two even tests in every unused branch

Follow a deepest leaf in both copies, indexing the
ancestors by \(0,\ldots,t-1\) from its parent upwards.
At an active ancestor take the unused child and let
\(X\) consist of the two copies of its whole descendant
tree, with its bare edges and leaf insertions. The two
child roots are its terminals \(s,t_0\). Their degrees
there are at least two and all other degrees there are
at least three. Each terminal has a neighbor outside
\(X\), and \(X\) omits at least the two ancestor sites.
Adding a fresh bivalent adjacent to both terminals
gives the \(D_2-2\) test above.

In this setting we can always obtain \(D_0\ge4\),
even for a common neighbor. Both terminals have degree
two in \(X\), since otherwise \(X\) itself gives a
smaller witness or a family 3 witness. Also \(X-s\)
is connected. Otherwise a component missing \(t_0\)
uses just one edge to \(s\), and has minimum degree
two with at most one bivalent. This too is impossible.

Adjacent terminals cannot have a common neighbor \(w\).
Indeed they would form a triangle attached only at
\(w\), of degree at least three there. Delete the
terminals. If \(w\) now has degree one, delete it too,
leaving its other neighbor of degree at least two.
In either case a nonempty connected witness remains.
For nonadjacent terminals there is at most one common
neighbor by square exclusion.

Identify the two terminals, dropping a loop or duplicate.
If there is a common neighbor, the merged degree is
three and only that common neighbor can be bivalent.
Otherwise the merged degree is two or four and all
other degrees are at least three. This is a smaller
comparison or a family 3 operation on \(X-s\), adding
edges to \(t_0\) from the former neighbors of \(s\)
other than \(t_0\) which are not already adjacent to
\(t_0\). Each has the outside neighbor \(s\). A forced
dyadic opens to a terminal path of its full length in
\(X\). Indeed it must use the merged vertex and its
two used incidences cannot both be available from a
single preimage, as that would be a cycle in \(X\).

Consequently each active position \(i\) supplies
crossings with half lengths
\[
                c_i,\qquad v_i+1 ,
           \qquad c_i,v_i\text{ powers at least two}.
\]
Both half lengths are at most \(i+1+B/2\). Within
\(X\) a root passage uses one leaf insertion or
stops at a bare edge, by the single-branch argument
in [power columns](power_columns.md). Its deepest
leaf has depth at most \(i\) from the child root.
All these facts apply within each descendant subtree.

### Many large unused branches

Take \(m=\lfloor t/2\rfloor\) and use \(2m\)
levels beginning at the parent of a deepest leaf. For
sufficiently large \(m\) take the largest power
\(C\le m/(1024\sqrt{\log_2 m})\). At least \(C\) active
sites have \(c_i>C\). Otherwise count only the entries
at most \(C\), missing fewer than \(C\) active sites.
The proof of (6) gives \(h\le3C-2\), and in any
\(W=16C\) pairs at most \(W/2+2C-1\) sites of either
parity are active, adding back the missed entries.
Thus both labels occur at least \(6C\) times and the
retained fractions still exceed \(1/8,3/8\). The
same cube bound gives
\[
          m<16C+\tfrac{64}{3}(2h+1)\sqrt{\log_2(16C)}
              \le144C\sqrt{\log_2 m},
\]
a contradiction.

Each of these \(C\) sites has a separate unused subtree.
If its height is \(t'\), the actual crossing length
is at most \(2(t'+1)+B\). Hence if \(B\le C/2\) there are at least
\(a t/\sqrt{\log t}\) distinct unused subtrees each of
height at least \(a t/\sqrt{\log t}\), for some absolute
\(a>0\) and all sufficiently large \(t\).

### More than half coverage by even root paths

For any of the trees, now of height \(T\), let \(E\)
be the set of **half lengths of even paths** between the
two roots in this tree with its insertions. These are
positive integers at most \(T+B/2\). Again use the first
\(2m\) levels where \(m=\lfloor T/2\rfloor\), with the
labels and \(h\) of (5). Put
\[
       L=\lceil\log_2(T+B+2)\rceil,\qquad b=B+2 .
\]
Then
\[
                      |E|\ge m+(m/L-b)/9 .                  \tag{9}
\]

Indeed, project each active \(i\) in the two ways
\[
                 x_i=i-c_i,\qquad z_i=i-v_i-1 .
\]
Write \(A,Z\) for the respective image sets, and \(Y\)
for the bare indices among the \(2m\) levels. Both
\(T-1-x_i\) and \(T-1-z_i\) belong to \(E\), by adding
the segments from the roots to level \(i\). The \(x_i\)
are distinct by the power count, so \(|A|=m+h\).
For fixed \(z_i\) there is at most one \(i\) per value
of \(v_i\), hence \(|Z|\ge m/L\). Both projections are
at least \(-1-B/2\) by deepest descent.

We claim
\[
                 |A\cap Y|\le3h,\qquad
                 |Z\setminus Y|\le6h+b .                   \tag{10}
\]
For each claim allow \(2h\) exceptions from active sites
in \(H\) pairs. Only the second claim requires a further
allowance of at most \(b\) distinct negative images.

* For the first claim write \(c_i=2p\). In a \(U_j\)
  pair the active site is \(2j+1\). A bare image would
  mean \(V_{j-p}\), excluded by (5). In a \(V_j\) pair
  the active site is \(2j\). A bare image requires
  \(U_{j-p}\). Then \(U_{j-p+1}\) is impossible by
  (5), so \(j-p+1\) has label \(H\), since \(U,V\)
  cannot be consecutive. This accounts for at most
  \(h\) distinct bare images.
* For the second claim write \(v_i=2p\). In a \(U_j\)
  pair the projected site is \(2(j-p)\). If nonnegative
  and not bare then \(j-p\) has label \(H\), since
  \(V_{j-p}\) is impossible. In a \(V_j\) pair the
  projected site is \(2w+1\) with \(w=j-p-1\). If
  nonnegative and not bare, \(w\) has label \(H\) or
  \(U\). In the latter case \(U_{w+2}\) contradicts
  (5) with \(V_j\), so at least one of \(w+1,w+2\)
  has label \(H\) by the adjacent-label rule. Thus
  these two cases give at most \(h+3h\) distinct
  nonnegative images outside \(Y\).

This proves (10). Consequently
\[
 |E|\ge |A\cup Z|\ge m+h+\max(0,m/L-9h-b)
                \ge m+(m/L-b)/9 ,
\]
proving (9). The extra term uses the even test at offset
zero. Its shifted value need not itself be a power.

### Closing between two large branches

For every integer \(R\ge1\) there is a permutation
\(\pi\) of \(\{1,\ldots,R\}\) such that every
\(x+\pi(x)\) is a power. Take the least power \(P>R\),
reflect the interval \([P-R,R]\) by \(x\mapsto P-x\),
and recurse on the remaining prefix. Thus for sets
\(A,F\) in this range with no power in \(A+F\) we have
\(|A|+|F|\le R\), since \(A\) misses \(\pi(F)\).

Take two unused child subtrees at distinct sites on
the original spine. Write \(T_1,T_2\) for their heights,
\(E_1,E_2\) for their sets of half lengths, and \(\delta\)
for the tree distance between their child roots, the
index difference plus two. Each choice \(a\in E_1\),
\(f\in E_2\) gives a simple cycle of length
\(2(a+f+\delta)\), by the two disjoint tree paths
between the child roots. Thus \(E_1+(E_2+\delta)\)
contains no power. Both summand sets are in the
positive interval of length
\(\lfloor\max(T_1,T_2)+B/2\rfloor+\delta\). Therefore
\[
             |E_1|+|E_2|\le\max(T_1,T_2)+B/2+\delta .        \tag{11}
\]

Suppose (8) fails along a sequence with heights \(t\)
tending to infinity. Passing to a subsequence we have
\(B=o(t/\log^{3/2}t)\). Indeed if \(B\ge\sqrt t\)
the logarithms are comparable when the ratio in (8)
is large, and if \(B<\sqrt t\) the assertion follows
directly. Use the many large unused branches above,
since \(B\le C/2\) eventually. Record the index and
height of each. Both lie in \([0,t]\). Partition this
square into \(O(\log^4 t)\) boxes of side at most
\(t/\log^2 t\). Two records lie in the same box.

For each of these two subtrees,
\(a t/\sqrt{\log t}\le T_i\le t\), so (9) gives
\[
            |E_i|\ge T_i/2+\Omega(t/\log^{3/2}t).
\]
But \(\delta\le t/\log^2 t+2\) and
\(|T_1-T_2|\le t/\log^2 t\), in contradiction with
(11). This proves (8).
