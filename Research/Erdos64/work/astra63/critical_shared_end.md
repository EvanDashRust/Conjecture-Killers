# A larger end sharing an exit costs at least two

In the [smallest critical graph](smallest_critical.md) take
a larger end in a maximal chain of the disjoint-mark core.
Its terminal \(s\) has at least three marks \(L\).
Use the first pair \(X=\{a,w\}\) and the components of
the core off \(X\) meeting \(L\), with their incidences
to the exits, omitting pair resources. Adjoin the left
arms. Use the [prefix lengths](full_transport.md)
\(f_i,F_i,U_i\), with \(Z=f_a+f_w\).

**Theorem.** If \(X\cap L\ne\varnothing\), then
\[
       \Phi=\max U+\min F-2Z\ge2,\qquad
       \Psi=U_a+U_w-2Z\ge3 .
\]
Thus \(O\ge2\). In particular if both ends are larger
then neither can share a mark with its exit pair. Indeed
the opposite larger end gives \(O\ge1\), and transport
and joining allow total at most two.

Write \(a_i,B_i=2a_i-1+\sigma_i\) for each arm's
minimum and maximum. A nonbare arm has \(\sigma_i\ge1\)
and \(B_i\ge11\). Every marked site on this side has
degree two in the core.

## Two shared marks

A component containing a further mark supplies a path
between the exits of length \(h\ge2\). For either order
\(i,j\) of the exits,
\[
       f_i\le a_i,\quad F_i\ge\max(B_i,2),\quad
       U_i\ge B_j+h .
\]
Indeed either exit is accessible from the further mark
avoiding the other, since the component sees both exits.
Thus \(\Psi\ge2h-2+\sigma_a+\sigma_w\) and
\(\Phi\ge h-2+\sigma_a+\sigma_w\). The latter gains
one more if either arm is bare, since then \(\min F\)
is at least two while \(\min B=1\). These bounds suffice
since \(h=2\) with both arms bare gives a square.

## The block paths for one shared mark

Suppose only \(a\) is a mark. Use the
[shared-exit construction](weighted_shared_end.md#the-two-paths-through-the-block).
Write \(E\) for the left core piece, \(c\) for the
unique neighbor of \(a\) there, and \(I=L-\{a\}\).
Recall that \(E+aw\) is 2-connected and no vertex other
than \(w\) meets every path from \(I\) to \(w\) in
\(E-a\). Otherwise that vertex and \(a\) give an
earlier pair.

Root the blocks of \(E-w\) at \(a\), and choose any
outermost marked block \(T\), with junction \(u\)
toward \(a\). Here \(u\ne a\) since \(ac\) is the
initial bridge and \(|I|\ge2\). Take any mark \(i\)
in \(T-u\) and any contact from \(v\in T-u\) to
\(w\), either an edge or through a hanging component.
Such a contact exists by the completion hypothesis.
Its minimum and maximum are \(q,Q=2q-1+\lambda\),
with \(\lambda\ge1\) unless it is an edge, by the
unmarked two-contact comparison. Put
\(r=\operatorname{dist}_T(i,v)\).

In the two orders \(v,i,u\) and \(i,v,u\), allowing
\(i=v\), take paths in \(T\) and continue from \(u\)
to \(a\) in the ancestor blocks. Their lengths are
\(r+2+e_1,r+2+e_2\) with \(e_j\ge0\), by the two-fan
argument there. Equality \(e_1=0\) implies \(u=c\)
and \(ic\) is an edge. Equality \(e_2=0\) implies
\(u=c\), \(vc\) is an edge, and the \(i,v\) part of
this second route has length \(r\) and avoids \(c\).

Put \(\theta=(a_a-f_a)+(a_i+q+r-f_w)\ge0\) using the
actual clean approaches. We have
\[
 \begin{aligned}
      U_w&\ge B_a+Q+r+2+e_1,\\
      F_a&\ge B_i+r+2+e_2,\qquad
      F_w\ge B_i+Q+r .
 \end{aligned}
\]
Use the first route reversed for \(U_w\), the second
for \(F_a\), and a shortest \(i,v\) path in \(T\)
for \(F_w\). Consequently
\[
 \begin{aligned}
 U_w+F_a-2Z&\ge1+\sigma_a+\sigma_i+\lambda
                    +e_1+e_2+2\theta,                    \tag{1}\\
 U_w+F_w-2Z&\ge2(q-1)+\sigma_a+\sigma_i+2\lambda
                    +e_1+2\theta .                       \tag{2}
 \end{aligned}
\]
In both inequalities
\[
                        \sigma_a+\sigma_i+e_1\ge1 ,
\]
since otherwise \(s,a,c,i,s\) is a square. In
particular (1) already gives \(U_w+F_a\ge2Z+2\).

We use the following observation from the
[shared-exit equality proof](weighted_shared_end.md#why-equality-cannot-survive).
If every outermost marked block has junction \(c\), then
every mark in \(I\) lies in one of these blocks off \(c\).
Only the initial bridge \(ac\) can have a marked descendant
with junction \(c\) without itself being outermost among
marked blocks. If \(c\) were marked, its degree two would
leave a single forward edge, necessarily a bridge to the
sole other mark of \(I\). This mark would block all paths
from \(I\) to \(w\) avoiding \(a\).

## Two unrestricted paths

Suppose \(\Psi\le2\). Then (1) gives equality throughout
for every choice, with \(U_a=F_a\) and
\(\lambda=e_2=0\). Thus every outermost marked block
has junction \(c\), and all the contacts considered
are edges \(vw\) with \(vc\) also present. There is
only one possible \(v\) by square exclusion. Hence there
is a single such block \(T\), and all marks of \(I\)
lie in \(T-c\) by the observation.

Let \(W\) be the component of \(E-\{c,w\}\) containing
\(T-c\). Its only neighbor of \(w\) is \(v\). Indeed
every other incidence from this branch to \(w\) would
give another contact from \(T-c\), possibly through a
hanging component. Since \(v\) is not a blocker, a path
from \(I\) to \(w\) in \(E-a\) avoiding \(v\) must
pass through \(c\). Its suffix supplies a \(c,w\)
path avoiding \(W\) and \(a\).

Take the long arm at \(i\), the \(r\)-edge route to
\(v\) avoiding \(c\) given by \(e_2=0\), then \(vw\),
this suffix in reverse and \(ca\). It is simple since
the first route stays in \(W\). Its length is at least
\(B_i+r+3\), contradicting the equality
\(U_a=F_a=B_i+r+2\). This proves \(\Psi\ge3\).

## The smaller clean maximum

If \(\Phi\le1\), (1) forces the minimizing clean site
to be \(w\). Then (2) gives equality throughout, so
\(U_w=\max U\), \(q=Q=1\), \(\theta=0\), and
\(\sigma_a+\sigma_i+e_1=1\) for every choice.

If the arm of \(a\) is nonbare then every such \(i\)
is bare and \(e_1=0\). All the junctions are \(c\),
and every mark of \(I\) sees \(c\) by the observation.
Two such marks give a square through \(s\). Thus \(a\)
has a bare arm. If a chosen \(i\) has a nonbare arm,
then \(e_1=0\) gives \(U_w=4+r\) while
\(F_a\ge B_i+r+2>4+r\), impossible. Hence
\(e_1=1\) and both arms in the comparison are bare.
In particular
\[
                           F_w=f_w=2+r .
\]

Delete \(a\) on this side, retaining the other arms.
The resulting graph \(D\) is connected since \(E-a\)
is connected. Every simple \(s,w\) path in \(D\)
has the same length. Let \(J\) be the union of these
paths, a chain of blocks between \(s,w\). At least two
edges of \(J\) leave \(s\), since each of the other
marks reaches \(w\) in \(E-a\) and has its own arm.

All sites of \(D\) except \(s,w\) retain their degrees
of at least three with at most the exception of \(c\),
since the deleted mark has only \(s,c\) as neighbors
in the left piece. A component off \(J\) attaches to
it at just one vertex by the block decomposition. Such
a component must contain \(c\), since otherwise deleting
its attachment disconnects the original 2-connected
critical graph. Its only possible exterior accesses
besides that attachment would be through the removed
site \(a\), and \(s,w\) are already in \(J\).
Thus \(J\) has at most one internal bivalent exception,
either \(c\) or the attachment of this component.

Every nonbridge block in the chain would be rigid
between its chain ends, by concatenation. It has at
most one bivalent away from these ends. The
[rigid-block lemma](apex_width_one.md#rigid-parts)
applies with a fresh vertex linked just to this possible
exception, which creates no cycle. Hence no nonbridge
is possible. The chain is a single path, contradicting
its two edges at \(s\). This gives \(\Phi\ge2\) and
proves the theorem.
