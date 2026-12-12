# Ordinary maxima at a first bare disjoint interval

Use the physical interval and two-contact hypotheses of
[the tight chart](tight_chart.md), with bare arms \(sc,sd\),
no input rung and no exit rung included. Use **ordinary**
maxima throughout, with no assumption about missing lengths.
For \(i=x,w\) let \(U_i\) be the maximum simple length
from \(s\) to \(i\), and \(f_i,F_i\) the minimum and
maximum avoiding the other exit. Put
\[
  W=\max(U_x,U_w),\quad Z=f_x+f_w,\quad
  \Phi=W+\min(F_x,F_w)-2Z,\qquad
  \Psi=U_x+U_w-2Z .
\]

**Claim.** We have \(\Psi\ge4\) and \(\Phi\ge2\).
For \(\Phi=2\) the prefix including \(s\) must have
one of these [masks](spare.md), with columns up to exchange.

| Mask | Possible \(s\) | First clean lengths | Second clean lengths | Both unrestricted maxima |
|---|---|---|---|---|
| 380208 | 0, 1, 2 | \([2,4]\) | \([2,4]\) | 6 |
| 91311172 | 1, 2 | \([3,5]\) | \([2,6]\) | 7 |

In both rows \(\Psi=4\). The proof uses the existing finite
checks, including the ordinary physical tests of the tight
chart search. The main additional step is bounding its
parameters when the first clean spread is three and
traversals of **different** lengths are permitted.

## Small clean spread

Let \(x\) minimize \(F_i\), and set \(f=f_x,\ p=f_w,\ j=F_x-f\).
If either \(U_i\le13\), the [short-prefix table](bare_one_four.md#the-short-prefixes)
gives \((\Phi,\Psi)=(2,4),(3,4),(5,6),(2,4)\) in row order.
So take both \(U_i\ge14\). The two charts give
\(U_x\ge f+2p-2,\ U_w\ge 2f+p-2\).
Hence \(\Psi\le3\) would imply \(Z\le7\) and
\(U_x+U_w\le17\). Assuming \(\Phi\le2\) yields
\[
   14\le W\le f+2p+2-j,\qquad f\le p+4-j,\qquad
   W\le3p+6-2j,\qquad j\le4 .                       \tag{1}
\]

If \(j\le2\), use the [two-leaf construction](tight_chart.md#reduction-to-three-segments)
with \(k=j\) up to the point where predecessors are considered.
In detail, in the chain of \(c,d\) paths of \(E-w\), a
path from \(x\) visiting both marks would give two clean
lengths differing by at least three, since \(cd\) is absent
and a two-edge leg gives a square through \(s\).
The chain contains \(x\) by the second chart, so there are
two leaf interiors missing \(x\). Each contact to \(w\) from
a leaf interior is usable on a traversal starting at \(x\)
through one input, then \(w\), then the other input. Its
excess over \(f+2p-3\) in \(E\) is at most \(4-j\), so a
private contact of spread nine is impossible. Every bivalent
off the junction and mark in a leaf therefore sees \(w\)
directly. With a fixed prefix from \(x\) to the junction,
the mark-to-junction spread is at most \(j\).

Two bridge leaves give a square through \(s,w\).
Thus \(j>0\), by the [width-three list](apex_width_three.md),
and a nonbridge leaf has type T, A or C. A bridge gives
\(p\le2\), and T and A give \(p\le3\) via a neighbor
of the mark seeing \(w\). In C only mark 5 can have
\(p>3\), since mark 3 sees 4. If both leaves are C with
mark 5, the two routes \(5,0,4,w\) avoid both junctions,
closing an octagon through \(s\). Hence \(p\le3\).
This gives \(W\le13\) by (1), a contradiction.

## The chart of least length

Use the parameters and segment names of the tight chart,
with \(k=j\in\{3,4\}\) by setting
\[
       a=f-1,\qquad b=p-1,\qquad m=a+2b+4-j.
\]
In particular \(b\ge4,\ 1\le a\le b+4-j,\ m\ge13\).
All crossings in \(E\) have length at most \(m\).
Avoiding the other exit they have length in \([a,a+j]\)
at \(x\) and at least \(b\) at \(w\).
Name the input marks so that a traversal \(x,d,w,c\)
exists. Its segments indexed from the inputs are
\(A:d\to x,\ B:d\to w,\ C:c\to w\), of lengths
\(a+e_A,b+e_B,b+e_C\). The extras are nonnegative integers
of sum at most \(4-j\).

For \(j=4\) all traversals in this order have the same
length, so [the rigid chart bound](tight_chart.md#a-uniform-bound-on-the-second-scale)
applies directly and gives \(b\le10\). Its argument only
uses rigidity of these traversals and the actual crossing
bounds. We prove **\(b\le9\) for \(j=3\)**.

Choose a shortest traversal of the prescribed order.
An ear is a chord or a path with both ends on the traversal
and all its internal vertices outside it. Every ear with
ends on a single segment at separation \(g\) has length
in \([g,g+1]\). Indeed replacing that part preserves the
order, and there is at most one unit of slack. In particular
there is no chord within a segment.

Each component off the traversal has at least two contacts
on it, by 2-connectivity of the cap. On any one segment a
component has **at most three contacts**. Take its extreme
contacts on that segment at separation \(g\), and any path
\(Q\) joining them internally in the component. Approach
\(Q\) from an intermediate contact via the component, first
meeting \(Q\) at an internal vertex. For approach length
\(h\), the two paths obtained along \(Q\) to the extremes
have sum
\[
                     |Q|+2h\le g+2 .
\]
Thus \(h=1,\ |Q|=g\), and each of the two lengths is
exactly one plus its corresponding gap on the segment.
The approach site on \(Q\) is at the same position as
the intermediate contact on the segment. Starting with
any neighbor in the component proves it must be this
site, so the neighbor is unique and compulsory on every
\(Q\). Two intermediate contacts would give an ear
between them two longer than their separation, impossible.

A component cannot have all its contacts on one segment.
Two contradict private spread nine. For three, retain
the component with the two extremes and their links.
The neighbor of the middle contact is a compulsory junction
in the chain of blocks between the extremes. No component
can hang from that chain, since it cannot use the middle
contact to escape and the cap is 2-connected. Every
nonbridge block would have rigid lengths between its chain
ends, with degree at least three off them, impossible by
private spread nine. Thus there is only a path, and its
only possible internal site is the compulsory junction,
by degree. Its length two equals the gap between the
extremes and yields a square.

## A common return site

Suppose \(b\ge10\). There is no ear from \(B_i\ne w\)
to \(C_t\ne w\) when \(i\ge3\) or \(t\ge3\).
Indeed go from \(x\) along \(A,B\) to \(B_i\),
take the ear, then return on \(C\) to \(c\).
This exceeds \(a+3\) while avoiding \(w\).

Consider \(B_\beta\) with \(\beta=b-1\) and the four
sites \(C_t\) for \(3\le t\le6\). Each needs an extra
incidence, hence an ear to \(A\). In fact any component
giving such an incidence meets \(A\), since otherwise it
would have only single-segment contacts. For \(B_\beta\)
take one such ear of length \(h_B\) to \(A_{r_B}\).
For \(C_t\) consider any such ear of length \(h_t\)
to \(A_{r_t}\). The two ears are disjoint off the
traversal by the preceding exclusion. The clean route
from \(x\) via the first ear to \(d\) gives
\[
            r_B\ge e_A+h_B+\beta-3\ge e_A+b-3 .
\]
We have \(r_t>0\) by the same \(B,C\) exclusion with
\(B_0=d\). If \(r_t<r_B\), start at \(x\), take the
first ear to \(B_\beta\), return to \(d\), go up \(A\)
to \(A_{r_t}\), take the second ear and finish along
\(C\) to \(c\). This is simple and clean, and costs at
least \(\beta+t+3\ge b+5>a+3\). Therefore
\[
          r_t\ge r_B,\qquad h_t\ge r_t-e_A-t ,
\]
where the latter bound uses the clean minimum to \(c\)
via the second ear alone.

Fix one ear from \(C_3\) to \(A\). Its length is at
least \(b-6\), so it comes from a component \(V\).
Some \(C_t\), \(4\le t\le6\), has no contact with
\(V\), by the three-contact limit. Fix its ear to \(A\).
Compare this ear with **any** ear from \(C_3\) through
\(V\) to \(A\). If \(r_3\ne r_t\), replace the part
of \(A\) between the feet by the two ears joined by
the segment of \(C\) between \(C_3,C_t\).
This clean path from \(x\) to \(d\) gives
\[
  |r_3-r_t|+3-e_A\ge h_3+h_t+t-3
                   \ge r_3+r_t-2e_A-6 .
\]
Thus \(2\min(r_3,r_t)\le9+e_A\), contrary to the lower
bound \(2(e_A+b-3)\). All contacts of \(V\) on \(A\)
are therefore a single site \(u=A_r\), \(r\ge e_A+b-3\).

## A short return through the component

The remaining contacts of \(V\) are on \(C\), possibly
including \(w\). If only \(C_3\) occurs there, varying
the private passage \(u\) to \(C_3\) contradicts the clean
spread at \(x\). With two or three \(C\) contacts, retain
\(V\) with the two extremes \(C_l,C_h\) and the links to
them. Write \(J\) for this graph, so \(l\le3\le h\).
If there is a middle contact, its unique neighbor in \(J\)
is compulsory on every \(C_l,C_h\) path as shown above.

Nothing hangs from the chain of blocks joining the two
extremes in \(J\). Otherwise a component off this chain
with chain attachment \(v\) must also meet \(u\), by
2-connectivity of the cap and the compulsory-neighbor
property. Here \(v\) is not either extreme, since \(V\)
is connected even after omitting both extremes. The
component with contacts \(u,v\) has 2-connected completion
by \(uv\), again by 2-connectivity of the cap. Vary the
passage \(u\) to \(v\), with prefix from \(x\) along \(A\),
a fixed continuation on the chain to \(C_l\) avoiding
\(C_h\), and suffix along \(C\) to \(c\). This would
vary clean lengths by at least nine.

In every nonbridge block of the chain, the bivalents
off its chain ends must see \(u\) directly, since a middle
contact on \(C\) can only supply a junction. The spreads
of these blocks add and their sum is at most one. By
[width one](apex_width_one.md), there is at most one
nonbridge block and it is a triangle. With a middle
contact, all lengths in the chain are rigid so there is
no such block.

Now \(C_l\) reaches \(u\) in at most three edges
internally in \(V\). If either of the first two blocks
is a triangle, use its third site, which sees \(u\).
Otherwise the first two blocks are bridges, since every
route through \(V\) has at least two edges. Their meeting
site sees \(u\) unless supplied by the middle contact.
In that exception the chain is a path of length \(h-l\),
which cannot be two by square exclusion. Its second
internal site then sees \(u\). In all cases the resulting
clean route to \(c\) gives
\[
                  a\le a+e_A-r+3+l,\qquad
                  r\le e_A+6 ,
\]
contradicting \(r\ge e_A+b-3\). This proves \(b\le9\).

## Finite conclusion

The [tight chart replay](tight_chart.md#finite-verification)
covers \(k=j=3,4\), \(4\le b\le10\), all \(a,m\)
and all triples of extras in the ranges above. In particular
its [ear test](check_tight_chart.py) uses only the ordinary
upper and clean bounds and the indicated physical cycle
exclusions. It imposes no equality among traversal lengths
or missing predecessor. Its absence of degree-complete
states therefore applies here as well. This proves the claim.
