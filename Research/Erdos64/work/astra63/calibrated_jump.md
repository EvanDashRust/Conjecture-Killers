# A necessary jump in consecutive gaps

Let \(H\) have the least order \(N<\infty\) as in the
[detour margin](detour_margin.md). Take a chain and a return in
\(H\) as in [linear chains](linear_chain.md), with \(k\ge2\)
blocks. If \(f\) interfaces are identifications and the return has
length \(r\), assume \(e=r-1-f\le1\). In particular this allows
every return of length one or two.

Use the simple port-path length sets increased by one, denoted
by \(S_i\), and put
\[
 a_i=\min S_i,\quad b_i=\max S_i,\quad w_i=b_i-a_i,\quad
 \sigma_i=b_i-2a_i,\quad
 g_i=\max\{v-u:u,v\text{ consecutive in } S_i\}.
\]
Both ports are bivalent in their block since each block omits
a vertex of \(H\). Thus the [third margin](third_margin.md) and
[spread nine](disjoint_core.md#a-strict-spread-threshold) give
\[
               \sigma_i\ge2,\quad w_i\ge9,\quad a_i\ge2.
\]
Write \(A,B,W,T\) for sums of the four quantities \(a,b,w,\sigma\)
and use subscripts for partial sums. Set \(P=A+e,\ Q=B+e\).
The cycle lengths using the return are exactly
\(e+\sum_i S_i\) within the specified subgraph.

* In **any ordering** take a prefix of \(m\) blocks, with maximum
  width \(M\). If \(m\ge6M\), some later block has
  \[
                   g_i>(1-M/m)W_{<i}.
  \]
  In particular this exceeds \(7W_{<i}/8\) when \(m\ge8M\).
* If \(0\le e\le1\), take \(M\) over the entire chain. Then
  \(k<9M/2\). Additional restrictions for short chains appear
  in [partition phases](partition_phases.md).

The second part applies after deleting the bivalent vertex of
a minimum chosen as in [serial reassembly](serial_reassembly.md),
since \(r=2\) and \(f\le1\) there.

## Choosing a smaller ring

Use a prefix of size \(m\ge3M\), possibly all the blocks.
Subscript \(0\) denotes the prefix. For weights
\(\lambda_i=a_i\) or \(b_i\) let \(c=1\) or \(2\), respectively,
so that \(\lambda_i+\sigma_i=cw_i\).
For an integral target weight \(y=\mu\sum_{i\le m}\lambda_i\)
with \(0<\mu\le3/4,\ \mu m\ge M\), we can select a subset
\(J\) of the prefix satisfying
\[
 \sum_{i\in J}\lambda_i=y+h,\quad
 0\le h<cM,\quad
 T_J+h\le \mu T_0+cM,\qquad
 \lfloor\mu m\rfloor\le |J|\le\mu m+1 .
\]

Indeed minimize \(\sum_{i\le m}\sigma_i z_i\) over the unit cube
subject to \(\sum z_i=\mu m,\ \sum\lambda_i z_i=y\).
The constant vector is feasible with cost \(\mu T_0\).
An extreme optimum has at most two fractional coordinates, by
linear dependence of any three columns of the two equations.
Keep the ones and round up an inclusion-minimal subset of the
fractional coordinates whose weights cover their combined
fractional weight. Round the rest down. The overshoot \(h\)
is zero or less than the largest weight, hence less than \(cM\).
If both fractional coordinates round up, their combined
fractional weight exceeds the larger weight, so their
coefficients sum to more than one. Thus the total positive
change of coefficients is at most one in every case. At most
one coefficient decreases. This gives the asserted size bounds,
and the increase in cost plus \(h\) is at most
\(\max_{i\le m}(\lambda_i+\sigma_i)=cM\).

When \(h\le |J|\), put these blocks on a ring with \(h\)
identifications and one joining edge at every other interface.
We have
\(|J|\ge M\ge9\). The ring is simple with minimum degree three.
Its order is strictly below \(N\) since every omitted block has
at least eleven vertices by spread nine, and
\(11(k-|J|)\ge11(k/4-1)>k\) for \(k\ge27\), exceeding all
original identifications. Its forced dyadic traverses all blocks
as in [the smaller ring proof](linear_chain.md#one-forced-scale-two-possible-lifts).
In particular its length lies in \([A_J-h,B_J-h]\).

Take dyadic \(D\ge4\) and write
\[
            t=D-P,\qquad v=Q-2D,\qquad 2t+v=T-e.
\]
For an auxiliary dyadic \(x\ge4\) we obtain two tests under
the conditions on \(\mu\) above.

* If \(0<t<x/2\), use \(\lambda=a,\ y=x-t\). Then
  \[
                         2t\le\mu T_0+M.
  \]
  Otherwise the smaller ring's interval has ends
  \(x-t>x/2\) and \(2x-2t+h+T_J<2x\). Here \(h<M\le |J|\).
  Its forced length is \(x\), so its actual paths increase
  the shortest choices in \(J\) by \(t\) in total.
  With shortest choices elsewhere the original chain and
  return give a physical cycle of length \(D\).
* If \(0<v<x\), use \(\lambda=b,\ y=x+v\). Then
  \[
                         v\le\mu T_0+2M.
  \]
  Indeed for \(h\le|J|\) a violation gives interval ends
  \((x+v-h-T_J)/2>x/2\) and \(x+v<2x\).
  Length \(x\) reduces the longest choices in \(J\) by
  \(v\) in total. With longest choices elsewhere the
  original cycle has length \(2D\).

  If \(h>|J|\), remove a rounded-up block \(i\) from \(J\)
  and fix it at its **minimum** outside. Its weight \(b_i\)
  exceeds \(h\) by inclusion-minimality. For \(J'=J-\{i\}\)
  replace \(v\) by \(v'=v-w_i\). The new overshoot is
  \[
       h'=B_{J'}-x-v'=h-a_i,\quad
       0\le h'<w_i\le M\le |J| .
  \]
  Thus \(h'\le |J'|\), and there are still at least eight
  blocks. If the stated bound fails, then
  \(x>v'>T_{J'}+h'\) since
  \(T_{J'}+h'+w_i=T_J+h\).
  The same lift now works, with remaining reduction \(v'\).

## Intervals and arbitrary later blocks

Take the \(M\) smallest widths in a prefix and denote their
sum by \(C\le MW_0/m\). The prefix sumset contains an integer
interval \([A_0+c_1,B_0-c_2]\) with nonnegative losses
\(c_1+c_2\le C-M\). Indeed by the
[interval argument](linear_chain.md#lengths-on-the-full-circuit)
the chosen blocks supply \(M-1\) pairs at distance two and
one pair at an odd distance at most \(M\), giving an interval
of width at least \(M\). The remaining prefix blocks extend it
by their widths.

Suppose all later gaps obey \(g_i\le W_{<i}-C+1\).
Adding \(S_i\) to the current interval extends it by \(w_i\),
since its integer translates touch or overlap. Therefore
all integers in \([P+c_1,Q-c_2]\) are realized by cycles.
Take the largest dyadic \(D<P+c_1\), available since \(P\ge k\).
Then \(2D>Q-c_2\), so
\[
 t<c_1,\quad v<c_2,\quad t+v<C-M,\quad T<2(C-M)+1.
\]

If \(m\ge6M\) then \(C\le W_0/6\), so \(T<W_0/3\),
\(A_0>2W_0/3\) and \(B_0>5W_0/3\). For positive \(v\)
choose the least dyadic \(x>\max(v,B_0/6-v)\). Then
\[
  1/6<(x+v)/B_0\le\max(3v/B_0,1/3-v/B_0)\le1/3 .
\]
Thus \(v\le T/3+2M\), also valid for \(v\le0\).
In particular \(t>0\) since \(T\ge12M\).

Choose the least dyadic \(x>\max(2t,A_0/6+t)\), giving
\[
  1/6<(x-t)/A_0\le\max(3t/A_0,1/3+t/A_0)\le3/4 .
\]
If \(t\ge A_0/6\), the first entry of the maximum dominates,
giving \(2t\le 3tT/A_0+M<3t/2+M\), impossible since
\(A_0>2W_0/3\ge36M\). Thus
\[
             2t\le(1/3+t/A_0)T+M<T/2+M .
\]
Using \(T=t+(t+v)+e\) and \(t+v<W_0/6-M\) now gives
\(3T/4<W_0/6\), so \(T/A_0<2/7\). Consequently
\[
  \frac{t}{A_0}\le\frac{T/3+M}{2A_0-T}
       <\frac{5}{72}.
\]
Adding the two tests yields
\(T-1\le(2/3+5/72)T+3M\le71T/72\), impossible as
\(T\ge12M\ge108\). Hence some later gap exceeds
\(W_{<i}-C+1>(1-M/m)W_{<i}\).

## Entire chain

Take \(0\le e\le1\) and suppose \(k\ge9M/2\).
Use the interval argument on the whole chain, so \(C\le2W/9\).
Then \(T\ge9M,\ W\ge9k\), and
\[
 P=W-2t-v>5W/9+2M,\qquad
 D=W-t-v>7W/9+M,\qquad Q=P+W.
\]

When \(v>0\), set \(x=D/2=(Q-v)/4>v\). As
\(Q-8v=2W-2t-9v>9M\), we obtain
\[
    \frac14<\frac{x+v}{B}=\frac{Q+3v}{4B}<\frac{11}{32}.
\]
Here \(3(Q-8v)>11e\) gives the strict upper bound.
Thus \(v\le 11T/32+2M\), also valid if \(v\le0\).
In particular \(2t=T-e-v>0\).

**Recentering at the lower scale.** We have \(t<D/4\).
Otherwise, in order of decreasing width, take blocks until
their total width \(\delta\) first exceeds \(t-D/4\). Then
\[
    \delta\le t-D/4+M<W/36,\qquad D\le4t<8W/9-4M.
\]
Fix these blocks at their maxima and apply the lower test on
the remaining blocks with \(t'=t-\delta\), \(x=D/2\).
This test is unchanged since the original length still needs
to increase by \(t'\) from the new base choices. We have
\(D/4-M\le t'<D/4\), and at least \(35k/36\) blocks remain
by the decreasing order. Their summed minima \(A'\) satisfy
\(19W/36<A'\le P\le3D/4\). Thus
\[
 \frac13<\frac{x-t'}{A'}\le\frac{D/4+M}{A'}<\frac8{19}.
\]
The test gives \(D/2-2M\le2t'<8T/19+M\), impossible since
\(D>7W/9,\ T<4W/9,\ W\ge 81M/2\).
If the remaining maximum width is smaller than \(M\),
all the rounding and size estimates still hold with \(M\)
as an upper bound.

Now use \(x=D/2>2t\) directly. Put \(u=t/A\).
Since \(A>5W/9\), the lower test gives
\[
  \frac13<\frac{x-t}{A}
         =\frac{1-u}{2}+\frac{e}{2A}
         <0.505-u/2,\qquad 2t<(0.505-u/2)T+M.       \tag{1}
\]
This also forces \(u<0.11\). Indeed \(t+v=T-e-t<2W/9-M\)
and \(W=A+T\), so otherwise
\[
   7T/9+M-e<(1+2/(9u))t<3.021(0.45T+M)/2 ,
\]
contrary to \(T\ge9M,\ M\ge9\).

## The last rounding

Use \(x=D/4>2t\), and put
\[
       \mu=\frac{x-t}{A}=\frac{1-3u+e/A}{4}.
\]
Here \(1/6<\mu<1/4\), so \(\mu k>3M/4\).
If the lower test gives \(2t\le\mu T+M\), combining it with
the upper test yields \(T-1\le19T/32+3M\), impossible.
Perform the same fractional minimization and rounding without
assuming \(\mu k\ge M\). All the stated cost and cardinality
estimates are independent of this last assumption.
The only possible failure of the lift is \(h>|J|\), since we still
have at least six selected blocks and ample order room.

Suppose \(h>|J|\). Then
\[
        3M/4<\mu k<|J|+1\le h\le M-3,
\]
using \(a_i\le M-2\). Hence \(M\ge13\) and
\[
      u>u_0=\frac{1+24/M}{27},\qquad \mu<2/9 .
\]
Write \(R=T/M\ge9\). From (1) and the upper test,
using \(1-0.505-11/32>4/27\),
\[
       R< R_0=\frac{3+1/M}{4/27+u_0/2},\qquad
       \frac AM < \frac{(0.505-u_0/2)R_0+1}{2u_0}.
\]
In particular
\[
                   \frac{5A}{6M}<5+\frac{33M}{16}.        \tag{2}
\]
For a direct arithmetic check substitute the preceding
upper bound into (2). Clearing positive denominators with
\(z=M-13\) reduces the claim to
\(495z^3+7362z^2+10646z+65735>0\).

More than \(7M/2\) blocks are unused. Their total excess of
\(a_i\) above two is less than
\[
        5A/6-3M/4-7M< (11M/4)(3M/4-1)
\]
by \(A_J=\mu A+h\) and (2). Thus fewer than \(11M/4\)
of these have \(a_i>3M/4+1\). Also at most \(3M/5\)
blocks have
\[
                 \sigma_i>L=2+5(R-9)/3,
\]
since \(\sum_i(\sigma_i-2)\le(R-9)M\), with no exceptions
when \(R=9\). Consequently more than \(3M/20\) unused
blocks satisfy both \(a_i\le3M/4+1\) and \(\sigma_i\le L\).

Drop one rounded-up block in \(J\). By inclusion-minimality
its weight exceeds \(h\), so the shortfall is positive and
less than \(M-h<M/4\). Add blocks from this unused collection
until reaching or exceeding the target. This is possible since
each weight is at least two. The new selection \(J'\) has
at least \(|J|\) and at most \(M+M/8\) members, and the new
overshoot \(h'\) is at most the final added weight minus one,
hence at most \(3M/4\) and therefore at most \(|J'|\).
Before the last addition the added surplus is at most
\(LM/8\). The last surplus plus \(h'\) is at most the last
width, hence at most \(M\). As \(T_J\le\mu T+M-h\), the
same ring lift gives
\[
       2t\le T_{J'}+h'<2T/9+(5/4+L/8)M.
\]
Adding the upper test and dividing by \(M\) yields
\[
    R-1/M < (2/9+11/32)R+13/4+L/8 ,
\]
impossible since \(R\ge9,\ M\ge13\) and \(L=2+5(R-9)/3\).
This proves the chain bound.
