# A strict active step after a terminal run

Use an active overlap in the [core geometry](overlap_run.md#geometry-of-an-overlap),
with moving ends \(a,z\) and stationary site \(w\). Omit
pair edges and pieces attached at a pair. All lengths refer
to physical paths. Use \(D,B,P,Q,M,N\) from the
[active overlap comparison](active_overlap.md).

**Claim.** The active interval satisfies
\[
 N+P\ge2D+3,\qquad M+Q\ge2D+3,\qquad
 \min(M,N)+B\ge2D+3 .
\]
The two-contact comparison permits equality for every piece.
In particular the [transport quantity](full_transport.md)
satisfies
\[
                O'\ge F_a+F_w-2Z+3 .
\]
This gives \(O'\ge1\) for incoming clean maxima totaling
at least \(2Z-2\), where \(Z=f_a+f_w\). No further
lower bound on the unrestricted prefixes is needed.
In particular both sites can have normalized values
\((F_i-Z,U_i-Z)=(-1,-1)\).

## The sum involving the moving maximum

We have \(B\ge D\) and \(M,N\ge D+2\) by the
active comparison. Suppose \(B=D\) and \(N=D+2\).
Every link to \(w\) from an internal site \(h\) of
the moving block can follow a path in that block from
\(z\) through \(a\) to \(h\), by a two-fan at \(a\).
Since the path up to \(a\) costs at least \(D\), every
link must be an edge. Every internal bivalent of the
moving block therefore sees \(w\). Indeed an off-block
component at such a site would also reach \(w\) by the
core geometry, giving a link of length at least two.
The [rigid case of the punctured graph lemma](apex_width_one.md#rigid-parts)
excludes \(B=D\). This proves \(N+B\ge2D+3\),
and the same argument applies to \(M+B\).

## The pieces at equality

For the first remaining sum the active comparison gives
\(N+P\ge2D+2\). Suppose
\[
                         N+P=2D+2 .                       \tag{1}
\]
Since \(P\ge2\) and \(N\ge D+2\), we have \(D\ge2\).

Use the proof of [the active comparison](active_overlap.md#keeping-the-actual-route-through-the-moving-endpoint)
with the moving ends reversed. Take **any** simple \(z,a,w\)
route through the moving block and an internal link. If
the ordinary component of its \(z,a\) leg misses \(w\),
a maximum on that leg costs at least \(2D-1\). Together
with the remaining two edges or more and \(P\ge2\) this
contradicts (1). Thus that component meets all three ports.

Use the final approach to \(a\), of minimum \(q\),
and the initial piece at \(z\) up to the first site \(u\)
of \(J\), as in that proof. If the enlarged initial
component \(R^*\) has all three contacts \(z,u,a\),
let \(Y,A\) be the proper maxima from \(a\) to
\(z,u\), respectively, in that component with those
contacts. By the [three-contact estimate](three_port_sums.md),
\(Y+A\ge2D\). Extend the \(a,u\) route by a path in
\(J\) to \(w\), giving \(P\ge A+1\). For the other
comparison **replace the whole initial leg up to** \(a\)
of the actual \(z,a,w\) route by the reversed \(Y\)
route. The original suffix from \(a\) to \(w\) misses
the interior of \(R^*\). To enter and leave it the suffix
would need to return to \(a\) or use \(z,u\), both
already visited on the original leg. Thus \(N\ge Y+2\).
These two estimates contradict (1).

The two remaining pieces are single edges or have just two
contacts, with full ordinary degrees at their interior
vertices. Write \(r\) for the initial minimum and use
maxima \(2q-1+\sigma_q\) and \(2r-1+\sigma_r\), with both
surpluses nonnegative. Keeping these surpluses in the
[three inequalities](active_overlap.md#the-additional-length)
gives, with the same intermediate distance \(t\) there,
\[
 D\le r+t+q,\quad P\ge 2q+t+\sigma_q,\quad
 N\ge D+r+1+\sigma_r .
\]
Indeed the first long replacement uses the final approach
in reverse, and the second varies only the initial piece
of the actual route through \(a\). Thus
\[
              N+P\ge2D+q+1+\sigma_q+\sigma_r .
\]
Equality in (1) forces \(q=1\), both surpluses zero,
and equality in all three comparisons. In particular the
suffix of the actual route from \(a\) to \(w\) has length
exactly two. Indeed in the lower bound for \(N\) the longest
initial choice costs \(2r-1+\sigma_r\), the unchanged
continuation up to \(a\) costs at least \(D-r\), and the
suffix was counted at only two.

## Two distinct neighbors

Write the suffix as \(a,h,w\). There is also an edge
\(uw\). In detail, the lower bound for \(P\) uses the
long final approach from \(a\) to the approach site \(v\)
in reverse, then a path in \(J\) from \(v\) to \(w\)
through \(u\). Its part up to \(u\) costs at least
\(t=\operatorname{dist}_{J-w}(u,v)\), and at least one edge
follows. Equality leaves exactly one edge, as claimed.

Now \(u\) is internal to the moving block, since it lies on
the actual route from \(z\) to \(a\) before reaching \(a\).
In particular \(u\ne h\). By a two-fan at \(a\) take a
simple \(z,u\) path in this block through \(a\) and append
\(uw\). This is another route of the kind considered above.
Its suffix from \(a\) to \(w\) must again have length two,
so \(au\) is an edge. The square \(a,u,w,h,a\) contradicts
the hypotheses. This gives \(N+P\ge2D+3\). Interchanging
the moving ends gives \(M+Q\ge2D+3\).

## Prefixes

As in [the transport estimate](active_overlap.md#consequence-for-transport),
\(Z'\le Z+D\), and
\[
 \min F'\ge F_a+\min(B,P),\qquad
 U'_w\ge F_a+M,\qquad U'_z\ge F_w+N.
\]
The last two inequalities use clean prefixes followed by
unrestricted routes. Thus
\[
 \begin{aligned}
  \Phi'&\ge F_a+F_w-2Z+N+\min(B,P)-2D\ge F_a+F_w-2Z+3,\\
  \Psi'&\ge F_a+F_w-2Z+M+N-2D\ge F_a+F_w-2Z+4.
 \end{aligned}
\]
Taking \(O'=\min(\Phi',\Psi'-1)\) proves the claim.
