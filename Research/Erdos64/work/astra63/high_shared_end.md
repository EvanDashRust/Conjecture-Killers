# A larger end sharing a site at the three-edge bound

Use the same setting as [a larger disjoint end](high_large_end.md),
except that the first interior separating pair \(X=\{a,w\}\)
now contains at least one left mark. Again there are at least
three left marks. Let \(E\) consist of the components of
the core off \(X\) containing a left mark, with the two
exits and their incidences into these components. Omit
pair resources. Let \(P\) be \(E\) with the left terminal
\(s\) and all its arms. Require \(|V(P)|<N\), as in
the disjoint case.

If only \(a\) is marked, use the
[shared-exit hypotheses](weighted_shared_end.md).
Also require every left mark to have degree two in
the core. This follows under minimum order then minimum size among
connected violations with terminal degrees at least two
and \(b\le2d+2\), subject to the order bound.
Indeed a core degree at least three at a left mark
would allow deletion of its entire arm except the ends,
retaining at least two other arms at \(s\). This keeps all
degree and connectivity requirements, cannot decrease the
distance or increase the maximum, and reduces order or
at least size. The other hypotheses are the first-pair
conditions in the cited argument.

**Claim.** The ordinary quantities at \(X\) satisfy
\(\Phi\ge3,\ \Psi\ge5\), hence \(O\ge3\).

## Degrees and unrestricted lengths

The completion \(E+aw\) is 2-connected by core
2-connectivity. Both exits have at least two incidences
in \(P\). Indeed both see a component containing a
further mark, and a marked exit has its own arm.
For an unmarked \(w\), no single vertex other than \(w\)
blocks all paths from the other marks to \(w\) in
\(E-a\), by the first-pair condition. This also ensures
at least two neighbors there.

Moreover \(P\) is 2-connected. After deleting one
vertex in \(E\), every component meets a surviving
exit. Each component meets a surviving mark as well.
For an unmarked exit this follows from the no-blocker
condition when the component misses \(a\) and the
deletion is not \(a\). If \(a\) is deleted, \(E-a\)
is connected. Thus adding \(s\) adjacent to all marks
gives a 2-connected graph, and restoring the physical
arms preserves this by completion. Only \(a,w\) may be
bivalent, so in fact both are bivalent. Write \(a_i\)
for arm minima and \(B_i=2a_i-1+\sigma_i\) for maxima.
As in [the disjoint case](high_large_end.md#physical-prerequisites)
we have
\[
       U_a,U_w\ge14,\qquad \sigma_i\ge2
                          \quad\text{for nonbare arms}.
\]

## Two marked exits

Each has clean minimum at most its arm minimum and
clean maximum at least both its arm maximum and two,
by approaching from another mark. A further component
gives an inter-exit route in \(E\) of length \(h\ge2\).
Thus \(U_i\ge B_j+h\) for either order \(i,j\) of
the exits. With two nonbare arms this gives
\[
       \Psi\ge2h-2+\sigma_a+\sigma_w,\qquad
       \Phi\ge h-2+\sigma_a+\sigma_w ,
\]
as required. With both bare \(Z\le2\), so the unrestricted
bound suffices.
With just one nonbare arm of minimum \(m\) and maximum
\(B\), \(Z\le m+1,\ \max U\ge B+h,\ \min U\ge B\)
and \(\min F\ge2\). Thus \(B\ge2m+1\) gives
\(\Phi\ge h+1\), and \(B\ge m+9\) gives \(\Psi\ge18\).

## One marked exit

Let \(a\) be marked and \(w\) unmarked. The only
neighbor of \(a\) in \(E\) is \(c\), because \(a\)
is bivalent in \(P\) and \(E\) is connected.
Write \(I\) for the remaining marks. Keep \(s\) and
the arms to \(I\), together with \(E-a\), calling the
result \(D\). There is a two-fan from \(w\) to \(s,c\)
in \(D\). A single blocker other than \(s,w\)
would have to block every path from \(I\) to \(w\)
in \(E-a\), or, if inside one arm, could be avoided
by starting with a different arm. A blocker at \(s\)
is impossible since \(c\) reaches \(w\) in \(E-a\).
Thus a simple path in order \(s,w,c,a\) gives
\[
                         U_a\ge f_w+2 .                   \tag{1}
\]

Use [the outermost marked blocks](critical_shared_end.md#the-block-paths-for-one-shared-mark)
of \(E-w\), rooted at \(a\). Choose any such block
with junction \(u\), any mark \(i\) in its interior,
and any contact from an interior site \(v\) to \(w\)
of minimum \(q\), maximum \(Q=2q-1+\lambda\).
For a link edge \(\lambda=0\). Otherwise \(\lambda\ge2\)
by the private-piece argument. Put \(r\) equal to the
block distance from \(i\) to \(v\).

The two routes from \(v\) through \(i,u\) to \(a\)
and from \(i\) through \(v,u\) to \(a\) have lengths
\(r+2+e_1,r+2+e_2\), respectively, with nonnegative
extras, as in the cited argument. In particular \(e_1=0\)
forces \(u=c\) and \(ic\) an edge. We have
\[
 \begin{aligned}
   U_w&\ge B_a+Q+r+2+e_1,\\
   F_a&\ge B_i+r+2+e_2,\qquad F_w\ge B_i+Q+r,\\
   f_a&\le a_a,\qquad f_w\le a_i+q+r .
 \end{aligned}
\]
Consequently
\[
 \begin{aligned}
 U_w+F_a-2Z&\ge1+\sigma_a+\sigma_i+\lambda+e_1+e_2,\\
 U_w+F_w-2Z&\ge2(q-1)+\sigma_a+\sigma_i+2\lambda+e_1 .
 \end{aligned}                                                   \tag{2}
\]

First suppose the arm at \(a\) is nonbare and either
\(\Phi\le2\) or \(\Psi\le4\). For \(\Phi\le2\)
the minimizing site must be \(w\), and the second
inequality in (2) forces \(i\) bare and \(e_1=0\).
For \(\Psi\le4\) the first inequality forces \(i\)
bare. By (1) and the bound for \(U_w\),
\[
        \Psi\ge q+1+\sigma_a+\lambda+e_1\ge4+e_1 ,
\]
again forcing \(e_1=0\).

Thus every outermost junction is \(c\), and the marks
in their interiors are bare neighbors of \(c\).
All marks in \(I\) other than possibly \(c\) occur in
these interiors, since any marked block has an outermost
marked descendant or is itself outermost, and \(ac\)
is the initial bridge. If \(c\) itself were marked,
its core degree two would leave just one further edge,
necessarily a bridge to the sole other mark. This other
mark would block all \(I,w\) paths in \(E-a\).
Consequently at least two bare marks see \(c\), giving
a square through \(s\). This proves both bounds for a
nonbare arm at \(a\).

## A bare arm at the marked exit

Here \(f_a=1\). If \(\Psi\le4\), (1) gives
\(U_w\le f_w+4\). If \(\Phi\le2\) and
\(F_w\le F_a\), the same conclusion follows from
\(F_w\ge f_w\). In the other case of \(\Phi\le2\),
the first inequality in (2) requires \(\lambda=0\),
so \(q=1\). Therefore \(F_a\ge B_i+r+2\ge f_w+1\)
and again \(U_w\le f_w+4\).

In all three cases the \(s,w\) paths of \(D=P-a\)
have spread at most four. The only possible bivalent of
\(D\) other than \(s,w\) is \(c\). In the chain \(J\)
of blocks between \(s,w\), at most one further bivalent
besides the ends is possible. Indeed any component off
that chain attaches at one vertex and must contain \(c\)
by 2-connectivity of \(P\). In that event only its
attachment can be the extra bivalent in \(J\).

In fact \(J\) is a single nonbridge block. No vertex
of \(D\) other than the ends can meet all \(s,w\) paths
by the no-blocker argument for (1), and \(s,w\) are
nonadjacent since \(w\) is unmarked.

In this block the maximum between its ends is
at most ten. Indeed the [longest-path reduction](apex_width_four.md#checking-the-spine)
through its exclusion of \(m\ge11\) only requires both
ends to have degree at least two and at most two additional
bivalents. The extra degree at the first end is used only
in the shorter-path checks. With spread below four
one can also use the [width-three list](apex_width_three.md),
adding a fresh vertex adjacent to just the extra bivalent.
By the [spare theorem](spare.md) the block therefore
has at most eight sites. We obtain \(f_w\le7\), so
\(U_w\le11\), contradicting \(U_w\ge14\). This proves
the claim.
