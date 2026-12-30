# A stationary walk with variable power prices at the marks

30 December 2026 UTC. This adapts the entropy argument in
[large-girth expansion](explicit_girth.md). The mark price enters
the time of the event. The price is never selected by pigeonhole.
The estimates charge the **degree mass** of a taboo set. A bound
on its cardinality alone does not control that mass.

## Physical data and the taboo paths

Let \(F\) be a simple graph with \(u\) sites and \(m>0\) edges,
inside a finite simple dyadic-free host of order at most the
[one-defect minimum](terminal_comparison.md) \(N\). Degrees below
refer to \(F\) alone. Let \(H\) be an arbitrary set of \(h\) actual
sites outside \(F\). At each marked site \(v\) in a set \(A\)
take one actual path of power length \(p_v\le P\), including the
possibilities one and two, from \(v\) to a site of \(H\).
Its open interior misses \(F\cup H\), and these interiors are
pairwise disjoint. The final labels may coincide.

For \(P\ge1\), let \(D_0\) be the first power strictly above \(P\),
\(\lambda=1+\lfloor\log_2 P\rfloor\), and take \(k\ge1\) integers
\[
               D_j=2^j D_0\quad(0\le j<k),\qquad R=2D_{k-1}.
\]
Assume \(F\) has girth greater than \(R\). In particular \(R\le
2^{k+1}P\). A forest is allowed.

Start the taboo set \(B\) with all sites of degree below two and
any further desired exclusions. For each power from four through
\(R\), take a maximal family of paths of that power length
between **distinct** sites of \(H\), consisting of two marked arms
and a simple \(F\)-path between different bases. Require disjoint
open interiors within the family. Put all their \(F\)-sites in \(B\).
Each family has at most \(2h\) members. Repeated ends as an unordered
pair would give twice the price, and any simple dyadic cycle of the
projection would lift with the common multiplier. When the family is
nonempty the projection has order below \(N\) and is 2-degenerate
by the comparison applied to subgraphs. The sum over all prices
adds at most \(4Rh\) sites to \(B\).

For any simple path of positive length \(d\) in \(F-B\) between
marked sites \(v,w\) we now have
\[
              p_v+d+p_w\notin\{4,8,16,\ldots,R\}.              \tag{1}
\]
Coincident labels give a real forbidden cycle. With distinct labels
the path would extend a maximal family, since intersecting another
arm off \(H\) would already repeat its marked base. The remainder
of the entropy proof needs only (1), so a different construction
of \(B\) with this property is also allowed.

## Estimate

Write \(\pi(S)=\sum_{v\in S}d_F(v)/(2m)\), and put
\[
 \alpha=\pi(A),\qquad \beta=\pi(B),\qquad
 \epsilon=\pi(\{v\notin A\cup B:d_F(v)=2\}),\qquad
 q=\lambda(R+1)\beta .
\]
The marks satisfy
\[
                   \boxed{\alpha\le 2^{-k/4}+3q+2\epsilon.}   \tag{2}
\]
One may use \(k=32\) for a first term of \(1/256\). A degree-two
exception without a usable arm can be charged to \(\epsilon\)
without declaring it taboo. No regularity of the other degrees is
assumed. If a maximum degree \(D\) is known, the additional degree
mass paid by the path packing is at most \(4DRh/(2m)\).

For example assume \(2m\le6u\), and write \(b\) for the number
of unmarked degree-two sites and \(b_1\) for the number of sites
of degree below two. In particular an isolated site is included
in \(b_1\). With \(\Phi(F)=\sum_v(3-d_F(v))_+\), we have
\[
         \Phi(F)\le m 2^{-k/4}
           +\tfrac32\lambda(R+1)\sum_{v\in B}d_F(v)
           +3b+3b_1 .                                        \tag{3}
\]
Indeed the marked bivalents number at most \(m\alpha\) and
\(2m\epsilon\le2b\). Thus the conclusion \(\Phi(F)<0.054u\)
of the first part of the expansion proof follows, for instance,
from \(k=32,\ q\le1/512,\ b+b_1\le u/256\), since
\(3(1/256+3/512)+3/256<0.054\). For an application one must
also take the girth large enough for every later use of expansion.

## Proof by a shifted event

Use the stationary nonbacktracking walk on \(F\) in both time
directions, reversing at a leaf. Uniform directed-edge mass is
stationary by the column sums. In a finite vertex window the first
edge is uniform and subsequent allowed steps contribute the factors
\(1/(d_F(v)-1)\) at interior vertices of degree at least two and
one at leaves. This proves reversal symmetry. The site marginals
are \(\pi\). Every window of at most \(R\) steps missing \(B\) is
simple by the girth and nonbacktracking.

Write \(V_i\) for the site at time \(i\). Consider the event \(E\)
that the whole time window \([-R,0]\) avoids \(B\) and
\[
                    V_i\in A,\qquad i+p_{V_i}=0
\]
for some index \(i\) there. There can be at most one such index.
Indeed an equality for two time positions would give the price
twice the larger power in (1), at least four since the powers
differ. For a particular power \(p\le P\), the unconditioned
probability of a mark of that price at time \(-p\) is just its
stationary mass. Summing over the powers and using uniqueness on
the good window gives, for \(\delta=\Pr(E)\),
\[
                  0\le\alpha-\delta\le
                        \lambda(R+1)\beta=q .                 \tag{4}
\]

Fix \(D=D_j\). Every positive-probability prefix through time
\(-D\) under \(E\) has **one possible next step**. Suppose two
continuations differed there. In each follow the walk to its shifted
mark of price \(p\) or \(p'\), both strictly later since \(D>P\).
The two paths have lengths \(D-p,D-p'\). They cannot meet again,
since their first rejoining would give a cycle shorter than \(2D\)
in \(F\). Their union is a simple path in \(F-B\) between distinct
marked sites. With the two arm prices its total becomes \(2D\),
contrary to (1). This argument allows different mark prices and
different real labels on the two continuations.

Reflect the event \(E\) about time \(-D\), using the window
\([-2D,R-2D]\). A reflected mark is at a time \(j\) with
\(j-p_{V_j}=-2D\). The original and reflected events are disjoint.
If both occurred, their marked positions would be on opposite
sides of \(-D\), both within \([-R,0]\). The connecting portion
is simple and misses \(B\), with total after the two arms again
\(2D\). The two events have equal probability even after intersecting
each with any specified condition on \(V_{-D}\), by stationarity
and reversal. Apply this with degree two outside \(B\) to obtain
\[
               \Pr(E,\ d_F(V_{-D})=2)
                        \le(\alpha+\epsilon)/2.               \tag{5}
\]
The mark event itself does not require that the physical site at
time zero be marked.

If \(\delta>0\), the base-two relative entropy of the window law
conditioned on \(E\) with respect to the unconditioned law equals
\(\log_2(1/\delta)\). By the chain rule every conditional increment
is nonnegative. At each of the k forced positions it contributes
at least one bit whenever the current site has degree at least
three, because the unconditioned walk has at least two equally
likely choices. The incoming edge is already in the prefix.
Consequently
\[
               \log_2(1/\delta)\ \ge\
                 k\left(1-\frac{\alpha+\epsilon}{2\delta}\right).
\]
If \(\delta>2(q+\epsilon)\), the bracket is at least \(1/4\)
by (4). Otherwise \(\alpha\le3q+2\epsilon\), including the case
\(\delta=0\). This proves (2).

## Omitting very long private arms

There is a separate inexpensive count for arms whose price is too
large for the stationary window. Fix an integer \(s\ge2\) less
than the girth of \(F\). At each site in a set \(M\subseteq V(F)\)
assume a path menu to a fixed actual site of \(H\) contains a
consecutive interval of excess at least \(2s\), where excess is
upper endpoint minus twice the lower. Use supports private off
\(H\) and meeting \(F\) just at the indicated sites. Then
\[
               |M|\le \frac{u}{\lfloor s/2\rfloor+1}
                            +b_1+(2s+3)h.                    \tag{6}
\]

Take a maximal family of vertex-disjoint paths of at most \(s\)
edges between different sites of \(M\) in \(F\). Appending the
two endpoint intervals gives positive excess. Equal labels are
impossible. The resulting projection on \(H\) is a forest because
every simple circuit including a parallel pair would lift to an
actual cycle interval of positive excess. Thus the union \(Z\) of
the selected \(F\)-paths has at most \((s+1)h\) sites. The remaining
marks are mutually farther than \(s\) in \(F-Z\).

For every remaining mark at distance at most \(r=\lfloor s/2\rfloor\)
from \(Z\), take a shortest path up to its first \(Z\)-site. They
are disjoint outside \(Z\) by the separation. Appending the single
arm interval on each gives another positive-excess projection, now
on \(H\cup Z\), hence at most \(h+|Z|\) such marks. The other marks
have disjoint radius-r balls in \(F-Z\). A ball with fewer than
\(r+1\) sites is the whole original component, since it cannot reach
\(Z\) and its center has eccentricity less than r. Such a component
is a tree and contains a site of degree below two. Adding the bounds
gives (6).

In particular a successful [pendant comparison](pendant_unit.md)
can first choose **a power price** \(p\) to a true label, allowing
two via a common neighbor and otherwise identifying the two terminal
sites. The merger has degree at least two and all others are full,
so the smaller comparison gives this price. At that chosen final
edge the prescribed-exit estimate gives excess at least
\(c p-C_0L\log(2L)\), even when a different final edge was used
for a unit change. For prices above
\((2s+C_0 L\log(2L))/c\), use (6) and pay degree-two exceptions
in \(\epsilon\). For the other prices use (2). The physical
supports and the cutoff's degree mass remain hypotheses to check
in each application. The calculations here are written arguments,
without a formal-verification claim.

[Finite checks](check_power_mark_entropy.py) and their
[receipt](check_power_mark_entropy.txt) use exact rational stationary
weights on a theta graph. They test the shifted event, forced next
steps and mirror exclusion on 480 mark and taboo assignments, and
the index arithmetic over a larger range. The test uses (1) on all
eligible short paths, even when a continuation of such a path would
hit the taboo set. It does not establish the physical arm hypotheses.
