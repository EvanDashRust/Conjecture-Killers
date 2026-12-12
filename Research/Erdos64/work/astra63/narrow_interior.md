# A disjoint interval in a least narrow graph

Use a [least narrow graph](core_detour.md) in the 2-connected
branch with disjoint mark sets and any maximal chain of the
[core budget](core_budget.md). Take a disjoint interval \(X\)
between consecutive pairs. At each interface measure \(I\)
coming from the corresponding terminal, on physical prefixes
outside \(X\). Each prefix meets the interval just at its
interface and the two prefixes miss each other. Pair resources
may be omitted.

**Theorem.** Extending one prefix across \(X\) and,
separately, comparing the two incoming values gives
\[
                 O'\ge I+1,\qquad I_L+I_R\le-1 .
\]
This includes arbitrary imbalance between the two values.
No arm, rail or two-contact component needs positive surplus.
The proof uses the [nine-edge spread](disjoint_core.md#a-strict-spread-threshold)
and hence its finite computations.

The one-unit gain is sharp for the local hypotheses. In the
[terminal-triangle example](unprotected_triangle.md) the incoming
data are \(Z=3,\ F=(2,2),\ U=(3,2)\), so \(I=-1\),
and \(O'=0\). No realization in a global least narrow graph
is asserted.

The interval has the hypotheses used in the
[step estimate](core_budget.md#the-cost-of-one-step). Its cap
is 2-connected and only the whole sides meet all crossings
in at most two sites. All interior incidences are retained.
For any nonempty connected interior with two exterior neighbors,
the proper minimum \(m\) and maximum \(T\) between them obey
\(T\ge2m-1\) and \(T-m\ge9\). Indeed the piece has
2-connected completion by its contact edge, by the one-deletion
test in the cap. Use leastness after leaf stripping and the
spread estimate. The [three-contact inequalities](three_port_sums.md)
also hold.

## Incoming estimates of either parity

We prove \(\Phi'\ge\Phi+1\). Since the step estimate
already gives \(\Psi'\ge\Phi+2\) and \(O'\ge H_0+2\),
this implies
\[
  O'=\min(\Phi',\Psi'-1)\ge\max(\Phi+1,H_0+2)=I+1 .
\]
The [join](full_transport.md#two-estimates-at-the-same-cut)
with the other incoming \(I\) then gives the second claim.

Use \(A,M,L_{ac},R_a,S_c\) as in the
[two-sided critical comparison](critical_interior.md).
Suppose \(\Phi'\le\Phi=\lambda\). Choose \(a\) maximizing
the incoming \(U\), and \(c\) minimizing the outgoing \(F'\).
Write \(h=\max U-Z,\ k=\max U'-Z'-\lambda\), so
\(\min F=Z+\lambda-h,\ F'_c\le Z'-k\).
Put \(\ell=L_{ac}\).
An unrestricted prefix to \(a\) can take a proper \(ac\)
route to arrive cleanly, or a route avoiding \(b\) to
arrive unrestricted. Any clean prefix can take any crossing
at its last site, arriving cleanly at \(c\) if the route
ends there and avoids \(d\). Since \(Z'\le Z+A\), we get
\[
\begin{aligned}
      \ell&\le A-h-k,& M&\le A+h+k,\\
      R_a&\le A+k-h+\lambda,&
      S_c&\le A+h-k-\lambda .
\end{aligned}                                                    \tag{1}
\]
In particular \(M+\ell\le2A\) and \(R_a+S_c\le2A\).

The [prescribed-input bound](unprotected_plus_two.md) gives
\(M+R_a\ge2A+2\), and in reverse \(M+S_c\ge2A+2\).
Thus \(2k+\lambda,2h-\lambda\ge2\), and \(h+k\ge2\).
In fact
\[
                   2k+\lambda,\ 2h-\lambda\ge3 .                 \tag{2}
\]
Suppose \(2k+\lambda=2\). Then \(M+R_a=2A+2\) and
the sharper column-specific maximum of the prescribed-input
bound must also equal \(2A+2\). Apply its
[equality classification](input_equality.md) at \(a\).
Both possibilities have \(A=3\), so \(\ell\le1\).
In the first graph neither exit is adjacent to \(a\).
In the second, \(c\) must be the unique exit adjacent to
\(a\). In the notation there, with \(k_0\) naming the
triangle site called \(k\), we have \(R_a=3\) but
\(S_c\ge4\) via \(a,y,k_0,b,c\). This contradicts
\(R_a+S_c\le6\). The case \(2h-\lambda=2\) is the
reversed argument.

Consequently \(A-\ell\ge h+k\ge3\).
If a chart omits \(ac\), its three legs force
\(M+\ell=2A\), as in
[the omitted-type proof](critical_interior.md#if-the-short-type-is-omitted).
Then \(M=A+h+k\), and (1),(2) give
\(M-R_a\ge3,\ M-S_c\ge3\). The remainder of that proof
applies unchanged. For the two-contact pieces it uses only
variation, which already rules out their use in a tight chart.

## No chart omitting the short type

We show that the [other chart proof](critical_no_omission.md)
also applies, with two changes. Use its notation
\(u,p,r,q,\delta,\Delta\), with \(r\ge p\), and its chain
\(T\) of all proper \(a,c\) routes. Its two chart orders are
\[
                        a,c,b,d,\qquad c,a,d,b .
\]
Their respective permitted excesses are
\(r-\ell-\Delta,\ p-\ell-\Delta\).
In particular \(r\ge p\ge\ell+\Delta,\ q\ge r+\delta\)
and \(q\ge3\). The estimates (3),(4) of that proof and its
rigid-channel observation are independent of the change from
\(2m\) to \(2m-1\).

### Which two-contact passages are needed

A component with only \(b,d\) as contacts cannot occur.
Its long transit can always follow the \(c,a,d\) portion
of the second chart. Its variation is at least \(q-1\),
strictly above \(p-\ell-\Delta\). Indeed equality could
only occur at \(\ell=1,\Delta=0,p=r=q\), when
\(u+q=p+r\) gives \(q=1\).

A nonedge passage with contacts \(z,d\), \(z\in T\),
used at \(d\) has \(z\ne c\), since \(c\) is already
used. Its minimum \(m\) satisfies \(m\ge r-\ell+1\)
by prefixing an \(a,z\) path in \(T-c\) of length at most
\(\ell-1\). Varying it gains at least \(m-1\ge r-\ell\).
Thus if \(r>p\), neither leg at \(d\) in the **second**
traversal can use such a piece. This is all that is needed
in that case.

If \(r=p\), we exclude such a passage in the **middle**
channel \(a,d\) of the second traversal, and by reflection
in \(c,b\) of the first. Suppose one is used in \(a,d\).
Then equality throughout forces
\[
            \Delta=0,\quad m=r-\ell+1,\quad r>\ell,
            \quad A=2r=u+q .
\]
In fact \(r-\ell\ge9\) by variation. Every \(a,z\)
prefix of a proper \(a,c\) route through \(z\) must have
length exactly \(\ell-1\), so \(zc\) is an edge.
If \(z=a\) this gives \(\ell=1\) and \(T\) is a single
edge. Otherwise the approach to \(z\) in the chart followed
by \(zc\), and the reversed first channel, give internally
disjoint \(a,c\) paths. Thus \(T\) is a single nonbridge block.

There is no direct link to \(d\) from \(T\) since
\(r>\ell\). No further nonedge two-contact variation
is possible in the final \(d,b\) channel, as the full
permitted excess is already spent in the middle channel.
Thus the final channel enters a mixed component \(W\) at
its first edge. It cannot enter \(T\) there. Indeed by
(3) of the other chart proof every mixed attachment on this
single block is at \(a\) or \(c\), both already used.
Every proper \(d,b\) route in \(W\) is available with the
long middle channel, so all have length \(q\).

By reflection assume \(W\) attaches at \(a\), and use its
proper \(a,b\) and \(a,d\) maxima \(P,Q\). We have
\[
         \ell+P+Q\le2A,\qquad P\ge q+r-2,\qquad
         Q\le r+2-(\ell-u)\le r+2 .
\]
The first bound uses \(S_c\ge\ell+P,\ R_a\ge Q\),
the second is (4) there. The rigid-channel observation
forces \(r\le2\), impossible.

These exclusions suffice for the
[direct contact](critical_no_omission.md#a-direct-contact-at-the-more-distant-port)
and [two approaches](critical_no_omission.md#two-disjoint-approaches)
arguments there. In the direct-contact case \(r=p=\ell\)
and all traversals are tight. In the approaches argument
the \(a,d\) channel must therefore use a mixed component.
When \(r=p\), the \(c,b\) channel must also use one,
since a direct link there would imply the single-block
case \(r=p=\ell\) as in that proof. Only when \(r>p\)
does one still need to force the last \(d,b\) channel
of the second traversal through the first mixed component
in the absence of a second one. This is exactly the strict
case of the variation test above.

### Finishing the comparison

The [independent passages](critical_no_omission.md#independent-long-passages)
argument, up to the case \(v=a,w=c\), uses only the
weaker two-contact bound. There all internal sites of \(T\)
retain full degree. If \(u\ge2\), we have
\(\ell\ge2u-1\) by using the component off \(a,c\)
of a shortest path. But (5) there gives
\[
                  \ell\le 2u-2(\ell-u)\le2 ,
\]
a contradiction. For \(u=1\) the same first inequality
forces \(\ell=1\). The
[final two components](critical_no_omission.md#the-edge-between-two-mixed-components)
give the same forbidden octagon, finishing the proof.

## Counting the gains

Let \(n\) count the disjoint intervals between pairs along
the chain, and \(\Lambda\) sum the private rail surpluses
between listed steps as in the [budget](core_budget.md#adding-the-estimates).
Use the end costs \(e_L,e_R\) there, except that at a
two-mark end without a rung use the following adjusted cost
for total arm surplus \(\Sigma\).

* For a disjoint first step use \(\Sigma-1\), since the
  step itself is counted in \(n\).
* For an active first step use \(\Sigma+1\), by the
  [strict active bound](strict_active.md) with \(H_0=\Sigma-2\).

Writing \(e_L^*,e_R^*\) for these costs, the same addition
of estimates for terminal maximum \(b\) and distance \(d\)
gives
\[
              0\ge2(b-2d)\ge e_L^*+e_R^*+\Lambda+n .
\]
Indeed the extreme steps from the two ends are distinct,
and every intervening disjoint step adds at least one
independently of the incoming data. In particular \(n>0\)
forces \(b=2d\), and \(n=2\) forces all four arm surpluses
and all private rail surpluses to vanish. The
[first-region argument](narrow_first.md) also controls where
these steps can occur.
