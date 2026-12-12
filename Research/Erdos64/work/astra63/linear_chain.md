# A linear bound on chains with a short return

Assume \(N<\infty\) as in the [detour margin](detour_margin.md).
Work in any graph of order \(N\) realizing that minimum.
Use a chain of \(k\) nonbridge blocks with a return as in
[chain returns](chain_returns.md). Precisely, the blocks are
2-connected, each with two distinct ports of degree at least
two, every nonport of degree at least three **inside the block**.
The blocks are disjoint except for identifications of consecutive
exit and entrance ports at some interfaces. Every other interface
uses a single edge. There is a simple path of length \(r\ge1\)
joining the outer ports, internally disjoint from the chain.
Only this subgraph is required. No restriction is imposed on
degrees above the minima or on the rest of the graph.

In block \(i\), let \(a_i,b_i\) be the minimum and maximum
simple port-path lengths **increased by one**. Put
\(M=\max_i (b_i-a_i)\). Then

\[
                      k < \max(100M,10r).
\]

In particular, delete the sole bivalent vertex if present.
The [block chain](serial_alignment.md#the-independent-choices)
left between its neighbors has **fewer than \(100M\)** blocks
of order at least three, taking \(r=2\). The result also
applies inside a single large block and in the absence of any
bivalent vertex. The gain over [serial alignment](serial_alignment.md)
comes from positive surplus and matching only one scale on a
carefully chosen smaller ring. This proof uses the computer-assisted
detour margin.

## Lengths on the full circuit

Suppose the bound fails. Each block has order less than \(N\).
The margin and [nine-edge spread](disjoint_core.md#a-strict-spread-threshold) give
\[
 w_i=b_i-a_i\ge9,\quad
 \sigma_i=b_i-2a_i=w_i-a_i\ge1,\quad
                    2\le a_i\le w_i,\qquad b_i\le2M .
\]
Write \(A,B,W,T\) for the sums of \(a_i,b_i,w_i,\sigma_i\).
With \(f\) identified interfaces put \(e=r-1-f\).
The shortest and longest circuits using the return and one
path in each block have lengths
\[
 P=A+e,\qquad Q=B+e,\qquad Q-P=W,\qquad
 S=Q-2P=T-e\ge 0.9 T\ge 0.9 k.
\]
Indeed \(e\le k/10\). These are physical simple cycles
because the path choices meet only at successive junctions.

All integers from \(P+0.01W\) to \(Q-0.01W\) occur.
Take the \(M\) blocks with least widths, of total width
at most \(MW/k\le0.01W\). Use in \(M-1\) of these a
[pair two apart](general_steps.md#arbitrary-terminal-degrees)
and in the last two values of [opposite parity](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths)
with difference \(g\le M\). Up to translation this gives
the even numbers in \([0,2M-2]\) and their translates by
\(g\), covering \([g-1,2M-1]\) of width at least \(M\).
The two extremes in each other block extend this interval
without gaps. The losses at either end thus come only from
the first \(M\) blocks.

Consequently some dyadic \(D\) satisfies
\[
                 D<P+0.01W,\qquad 2D>Q-0.01W .
\]
Take the largest dyadic strictly below the first upper bound.
It exists since \(P\ge k\). Thus \(S<0.03W\),
\(P=W-S>0.97W\), and \(0.98W<D<1.01W\).
Also \(T\le S/0.9\), hence \(A=W-T>0.96W\) and
\(B=A+W>1.96W\).

Set \(\delta=D-P,\ v=Q-2D\), so \(2\delta+v=S\).
There are two options.

* If \(2\delta\ge S/2\), use weights \(\lambda_i=a_i\),
  dyadic \(x=D/8\) and target weight \(y=x-\delta\).
  Here \(0<\delta<0.01W\).
* Otherwise \(v>S/2\). Use weights \(\lambda_i=b_i\),
  dyadic \(x=D/4\) and target weight \(y=x+v\).
  Here \(0<v<0.01W\).

In either case \(x\ge4\) since \(W\ge9k\ge8100\).
Writing \(L=\sum\lambda_i\) we have
\(0.10<y/L<0.14\) using also \(A\le W,\ B\le2W\).

## A subcollection with room for rounding

Put \(c_i=\sigma_i/T+1/k\) and take the \(2M\) smallest
values of \(c_i+\lambda_i/L\). Their sum is at most
\(6M/k\le0.06\). They have insufficient weight to reach
\(y\). Add remaining blocks in order of increasing
\(c_i/\lambda_i\) until first reaching \(y\).
For the resulting index set \(J\),
\[
 h=\sum_J\lambda_i-y\in[0,2M),\qquad
                  \sum_J c_i<0.38 .
\]
In fact the added part costs at most
\[
 \frac{2}{0.94L}(y+2M)
 \le \frac{2}{0.94}\left(0.14+\frac{2}{0.96\cdot9\cdot100}\right)
 <0.31 .
\]
This uses the weighted average ratio of all remaining blocks
as an upper bound on the ratio in an initial segment.

With subscripts denoting sums on \(J\), we have
\[
          2M\le |J|<0.38k,\qquad
             T_J+h <0.38T+2M\le0.4T<S/2 .
\]

## One forced scale, two possible lifts

Arrange disjoint copies of the selected blocks on a ring.
Identify an exit with the next entrance at exactly \(h\)
interfaces, using one joining edge at every other interface.
This is possible since \(h\) is an integer less than \(|J|\).
The ring is simple since there are at least three blocks
with distinct ports. Each port either gains a neighbor or
is identified to give degree at least four.
The order is less than \(N\), since the original chain
loses at most \(k-1\) sites to identifications and the
omitted blocks have total order at least \(3(k-|J|)>k\).

A forced dyadic cycle traverses each block once. Indeed
no internal cycle qualifies, and a simple cycle going between
blocks has to use both interfaces of each visited block.
It cannot traverse the same interface twice, including at a
single shared vertex. Its length lies in
\([A_J-h,B_J-h]\).

In the first case
\[
 A_J-h=x-\delta>x/2,\qquad
 B_J-h=2x-2\delta+h+T_J<2x.
\]
The only possible dyadic is \(x\). Use those actual paths
in their original positions and shortest paths everywhere
else. This increases \(P\) by \(x+h-A_J=\delta\), giving
length \(D\).

In the second case
\[
 B_J-h=x+v<2x,\qquad
 A_J-h=(x+v-h-T_J)/2>x/2.
\]
Again the dyadic is \(x\). Using longest paths in the
other blocks decreases \(Q\) by \(B_J-h-x=v\), giving
length \(2D\).

Both lifts are physical simple cycles through the specified
return, impossible. No simultaneous disjoint paths in the
same block, or in the exterior, were assumed.
