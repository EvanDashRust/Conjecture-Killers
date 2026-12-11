# Compressing a chain inside one block

**Written result, 11 December 2026.** Let \(H\) be the
[least one-defect obstruction](terminal_comparison.md#exact-reduction),
including the case where \(H\) is cubic. All smaller comparisons
below are in that enlarged class. All paths and cycles are simple.
A dyadic is a power of two at least four.

Write \(H=U\cup R\), with the edge sets disjoint and exactly two
common vertices \(x,y\). Suppose \(U\) is a chain of \(k\ge3\)
2-connected blocks running from \(x\) to \(y\). Each block has
distinct entry and exit ports. Successive blocks either identify
one exit with the next entrance or join these vertices by a single
edge. There are no other identifications. Every nonport in a block
has degree at least three. In particular the possible defect of
\(H\) is outside the chain interior. The exterior \(R\) has at
least one \(x\)–\(y\) path. No width or degree cap is assumed on
either part. The blocks here are those of \(U\), which can all lie
inside a **single** 2-connected block after a return is added.

For block \(i\), write \(S_i\) for the set of its port-path lengths
increased by one. Let \(a_i=\min S_i,\ b_i=\max S_i,\ M=\max b_i\).
Call \(i\) critical if \(b_i=2a_i\). Take the gcd \(g\) of those
values \(a_i\) occurring at least \(M\) times among critical blocks.
Use \(g=1\) if this set is empty. Let \(\tau\) be the order of
two modulo the odd part of \(g\), with \(\tau=1\) for odd part one.
Thus \(\tau\le\lfloor M/2\rfloor\).

Let \(r,s\) be the minimum and maximum return lengths in \(R\)
and \(G\) the largest difference of **consecutive distinct**
return lengths, zero for a single length. Put \(C=M^2\).
Then
\[
 \begin{split}
 k&<256\,2^\tau (M^3+Mr+s),\\
 k&<512\,2^\tau (M^3+Mr)
       \quad\text{or}\quad G\ge 2k-2C+2 .
 \end{split}
\]
The second assertion requires a genuinely missing interval in the
exterior when the chain is long relative to \(M,r\). There is also
a [polynomial exclusion](#a-polynomial-exclusion-using-two-different-returns).
When \(k\ge256(M^3+Mr)\), no return length lies between \(2r+2M^2\)
and \(k/(32M)\), inclusive. It uses the two-apart theorem to match
the two dyadic scales with different return paths.

## The interval and available charges

Let \(f\) count the identified interfaces, \(A=\sum_i a_i\),
\(B=\sum_i b_i\). Crossing cycles are exactly the sums
\[
   \sum_i S_i -1-f+X
\]
where \(X\) is the return length set. Indeed there are \(k-1-f\)
joining edges, and each cycle meeting both sides uses one path in
each side since the two shared sites are the only transitions.
Every choice of a port path in each block and a single return is
compatible. With the shortest return put
\(P=A-1-f+r,\ Q=B-1-f+r\) and write \(Q_*=Q+s-r\).

First take \(k\ge 256(M^3+Mr)\). Each block is strictly smaller
than \(H\), so its ports admit both parities by the
[parity argument](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths)
and a pair of lengths two apart by the
[terminal theorem](general_steps.md#arbitrary-terminal-degrees).
Thus \(b_i-a_i\ge2\) and \(M\ge4\).
The [interval argument](serial_alignment.md#the-independent-choices)
applies unchanged. Use the two-apart pairs in \(M-1\) blocks and
opposite parities in another to start an integer interval of width
at least \(M\), then extend by the extreme options in each remaining
block. For every \(u\in X\), the entire interval
\[
                [P+C+u-r,\ Q-C+u-r]
\]
occurs in \(H\). The losses at either end among the initial \(M\)
blocks are bounded by \(C\).

Fewer than \(4M\) blocks have \(b_i<2a_i\). Otherwise take one
of smallest order \(n_0\) among these, with charges \(a,b\).
For a dyadic \(L\in[2a^2,4a^2)\), join
\(m=\lfloor L/a\rfloor+1\le4M\) copies in a ring by single
edges. Its crossing lengths lie strictly between \(L\) and \(2L\)
since \(ma>L\) and \(mb\le2L+2a-m<2L\). This is a smaller full
minimum-degree-three obstruction. Indeed
\(|H|\ge1+\sum_i(|U_i|-1)>4Mn_0\) where \(U_i\) are the blocks,
using the at least \(k-4M>4M\) remaining blocks beyond the first
\(4M\) selected. Internal cycles are inherited.

Let \(D\) be the largest dyadic strictly below \(P+C\).
Then \(2D>Q-C\) by interval coverage and
\[
 -8C-r\le Q-2P=\sum_i(b_i-2a_i)+1+f-r<3C .
\]
Thus \(f\le r+11C\) and there are at most \(r+16C\)
noncritical blocks. Also
\[
  -C<P-D<(9C+r)/2,\qquad
  -10C-r<Q-2D<C .
\]
These follow by substituting \(P>D-C\) and \(Q<2D+C\)
in the preceding bounds. In particular some critical charge
occurs at least \(M\) times.

## Removing a prescribed total and shifting the interfaces

Write \(N=M^3+Mr+s\). Consider **any** dyadic \(D'\) with
\[
                 64N\le D'\le D/2 .
\]
Put \(L=D-D'\). For any integer \(z\) with
\(|z|<g,\ z\equiv L\bmod g\), we can delete a collection of
critical blocks of total minimum charge \(T=L-z\).

Here is the subset argument, including its slack. Reserve \(M\)
critical blocks of one frequent charge \(a\). Use at most \(a-1\)
other frequent terms to match \(T\bmod a\). Indeed the residues
generated by nonnegative sums of frequent charges form the subgroup
of multiples of \(g\) modulo \(a\). A shortest expression has no
repeated partial residue and uses no zero step, so the needed copies
are present. Its sum is at most \(M^2<T\). Among the remaining
critical blocks group each charge into bundles of \(a\) equal
terms, leaving fewer than \(a\) unused per charge value.
Each bundle contributes a multiple of \(a\) at most \(aM\).
The total minimum charges outside the bundles, including the
noncritical ones, are at most
\[
            M(r+16C)+2M^2+M(a-1)M\le Mr+19M^3 .
\]
Since \(A=P+1+f-r>D-C-r\), the bundle sum exceeds \(T\).
Take a prefix up to the residual target and use the reserved
copies to fill the gap, a multiple of \(a\) below \(aM\).

Keep \(R\) exactly as it is. Reassemble the remaining blocks as
a chain, with their original port orientations, but choose
\(f+\delta\) identifications, where \(\delta\) is either \(z\)
or \(2z\) and \(f+\delta\ge0\). There are enough interfaces.
The remaining minimum charge is \(A-T>D'-C-r-M\), so the
number of blocks exceeds \(f+2M+2\) by the bounds above.
Use fresh disjoint copies, identifying only consecutive ports as
specified and the outer ports with the actual \(x,y\) of \(R\).
There is no duplicate edge since no retained block contains both
outer ports. Each interior port has either two block incidences and
a bridge or incidences in two blocks. At either outer port the block
supplies at least two edges and \(R\) supplies at least one.
The possible defect elsewhere in \(R\) is unchanged. The order
decreases by \(\sum_{\rm deleted}|U_i|+\delta>0\), since
\(T\ge D'-M\), each charge is at most \(M\), and \(|\delta|\le2M\).

By minimality a dyadic is forced, necessarily crossing. Its length
lies between \(P-T-\delta\) and \(Q_*-2T-\delta\).
The endpoint estimates and \(D'\ge64N\) put this range inside
\((D'/2,4D')\), so the only options are \(D'\) and \(2D'\).
In lifting, keep the actual return and the individual port paths.
Restoring shortest paths in the omitted blocks adds \(T+\delta\)
to the length, while restoring longest paths adds \(2T+\delta\).
These are sums for newly assembled simple cycles of \(H\). No
vertices are identified in a projected walk.

* With \(\delta=2z\), the upper option would lift to \(2D\).
  Therefore the lower option occurs and lifts to **\(D+z\)**.
* With \(\delta=z\), the lower option would lift to \(D\).
  Therefore the upper option occurs and lifts to **\(2D-z\)**.

In particular \(g\) cannot divide \(D-D'\). For its least positive
residue \(z\), both comparisons are legal. Consequently
\[
                  P-D\le z,\qquad 2D-Q_*\le z .
\]
If \(f\ge2(g-z)\), the same comparisons with \(z-g\) instead give
the additional lengths \(D-(g-z),2D+(g-z)\). The returns in the
two comparisons need not be the same.

## Consequences

If \(k\ge256\,2^\tau N\), then \(D\ge(P+C)/2\ge k/2\), so
\(D'=D/2^\tau\) is eligible. Its size guarantees divisibility by
the power-of-two part of \(g\), and the definition of \(\tau\)
now gives \(g\mid D-D'\), impossible. This proves the first bound.

For the second assertion assume \(k\ge512\,2^\tau(M^3+Mr)\).
If \(G\le2k-2C+1\), the intervals for successive returns overlap
or abut because \(Q-P\ge2k\). Hence \(Q_*-C<2D\), implying
\(s-r<11C+r\). It follows that \(N\le 4(M^3+Mr)\).
Here we use \(M\ge4\). Since \(P\ge k+1\), \(D/2^\tau\ge256(M^3+Mr)\ge64N\).
The same forbidden divisibility applies. Thus \(G\ge2k-2C+2\).

A useful special case needs no hypothesis on \(s\) or \(G\).
If \(f\ge r-2\), then \(k<256\,2^\tau M^3\).
Use the shortest return only, rewriting the shift as \(1-f'\)
with \(f'=f+2-r\ge0\). In the proof of
[serial alignment](serial_alignment.md) the same negative-block
test applies and \(P\ge k+1\) suffices throughout. Use its reduced
ring with \(f'\) identified interfaces and one subdivided join,
discarding \(R\) during comparison. Its order is
\(1-f'+\sum_{\rm kept}|U_i|\), strictly smaller than
\(|H|\ge r-1-f+\sum_i|U_i|\). Either lifted length uses the fixed
shortest return and exactly the same total offset.

The theorem still permits a single large block with no such chain.
Even on a long chain, large jumps among exterior path lengths are
not excluded in general.

## A polynomial exclusion using two different returns

There is a stronger test that **does not involve the order of two
or the maximum return length**. Under exactly the same hypotheses,
\[
 k\ge256(M^3+Mr)
 \quad\Longrightarrow\quad
 X\ \cap\ [\,2r+2M^2,\ k/(32M)\,]=\varnothing .
\]
An exterior that realizes even one path in this range is impossible.
This also applies to a chosen subchain, with all other edges in the
exterior. The proof uses two different return paths in two different
lifts. They can share vertices and edges arbitrarily.

Suppose \(u\in X\) is in this interval. Keep the notation and bounds
of the first section. In particular \(D\ge k/2\). Put \(L=D/2\).
We will delete critical blocks, choosing two available charges
\(\ell_i<h_i\) in each deleted block, so that
\[
                  \sum_{\rm deleted}(h_i-\ell_i)=L+r-u .
\]
The charges need not be the two extremes. Our smaller graph will
have **no copy of \(R\)** and will be forced to use one of just
two dyadic scales.

### Choosing exact differences

Some critical charge \(a\) occurs at least \(2M\) times by the
noncritical count. Use at most \(M\) such blocks to realize a sum
of differences \(F\equiv L+r-u\pmod a\). For odd \(a\), use
between zero and \(a-1\) differences of two. For even \(a\) and
an odd target, first use an odd difference in one block. The
remaining even residue needs at most \(a/2-1\) differences of two.
The parity and two-apart results above apply to each block,
independently of the lengths chosen in the others.

The target exceeds \(M^2\ge F\), since \(L\ge k/4\) and
\(u\le k/(32M)\). Reserve \(M\) other copies of charge \(a\).
Group the remaining critical blocks by equal charge into bundles
of \(a\) as before, using **the full difference** \(2a_i-a_i=a_i\)
in each. The total charge available in bundles again exceeds the
target. Indeed it is at least \(A-Mr-19M^3\), and
\(A>D-C-r=2L-C-r\) with \(L\ge64(M^3+Mr)\).
Fill \(L+r-u-F\) by a prefix of bundles and fewer than \(M\)
reserved copies as before. Only the at most \(M\) initial blocks
can use nonextreme charges.

Put
\[
 T=\sum_{\rm deleted}a_i,\qquad
 p=\sum_{\rm deleted}(\ell_i-a_i),\qquad
 q_0=\sum_{\rm deleted}(2a_i-h_i).
\]
Then \(0\le p+q_0\le C\) and \(T=L+r-u+p+q_0\).

### Building and lifting the smaller ring

On the remaining blocks use a ring as in the
[serial proof](serial_alignment.md#lifting-at-either-scale),
with one subdivided interface, exactly
\[
                 f'=f+2+u-2r-2p-q_0
\]
identified interfaces, and ordinary edges everywhere else.
Here \(f'\ge f+2\) by the lower bound on \(u\).
Also \(f'\le 11C+2+u\). There are enough blocks, since
\[
 A-T>L-2C-2r\ \ge k/8,\qquad
 k/(8M)>11C+4+k/(32M).
\]
Each charge is at most \(M\), so more than \(f'+2\) remain.
The graph is simple with one bivalent vertex. Its order
\(1-f'+\sum_{\rm kept}|U_i|\) is strictly below \(|H|\) by
\(f'\ge f+2\), even before counting the exterior's own interior
vertices.

A forced dyadic crosses all the blocks. Its minimum and maximum
possible lengths are respectively
\[
  A-T+1-f'=P-L+p,\qquad
  B-2T+1-f'=Q+u-r-2L-q_0.
\]
They are strictly inside \((L/2,4L)\) by
\(P>D-C,\ Q<2D+C,\ D=2L,\ u\le k/(32M)\).
If the cycle has length \(L\), restore the deleted blocks with
charges \(\ell_i\) and use the length-\(r\) return. The gain is
\[
                  T+p+f'-f-2+r=L .
\]
If the cycle has length \(2L\), restore charges \(h_i\) and use
the length-\(u\) return. The gain is
\[
                  2T-q_0+f'-f-2+u=2L .
\]
Either way the restored cycle is simple, keeps the individual
paths chosen by the comparison in the retained blocks, and has
length \(D\) or \(2D\) in \(H\). This proves the exclusion.
