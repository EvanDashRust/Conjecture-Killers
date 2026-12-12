# A larger end and an exceptional prefix cannot meet

Use the disjoint-mark case of the
[smallest critical graph](smallest_critical.md), with
terminal distance \(d\ge8\) and maximum \(2d+1\).
Take any maximal chain and count
[regions](critical_center.md#consequence-for-all-regions)
including each end with at least three marks.

**Theorem.** A larger end with \(O\ge2\) is impossible.
In particular neither exit can be a mark of a larger
end, by [the shared-end bound](critical_shared_end.md).

Indeed, a [sole larger end](critical_large_end.md) has
already been excluded. There are at most two regions.
Suppose the left end is larger with \(O\ge2\). The
rightmost region cannot give \(O\ge1\) since transport
and joining allow total at most two. Thus by the
[first-region proof](critical_chain.md#obtaining-a-positive-estimate)
it is the exceptional disjoint step from a two-mark
right end. Its exits \(x,w\) both have
\((f_i,F_i,U_i)=(3,5,7)\) on the right. On this
side there are paths of every length two through seven
between these exits.

As in the [exceptional-prefix proof](critical_chain.md#the-exceptional-prefix),
only zero moves or one bare move can intervene before
the larger end. Indeed a nonbare move or two bare moves
give \(I\ge1\). With zero or one bare move the
exterior lengths preclude a unit rung, and a long rung
gives \(O\ge1\).

With no move keep the two-edge path \(x,a,w\) from
the exceptional prefix and the entire left end, taking
\(a\) as new right terminal. Both exits have at least
two left incidences as shown in the
[sole larger end proof](critical_large_end.md), so the
degrees suffice. The graph is connected and has smaller
order. Each new terminal path lifts to an old one two
edges longer and separately four edges longer, replacing
its last edge with a clean approach of length three
or five. Hence its new minimum is at least \(d-2\)
and maximum at most \(2d+1-4\), contradicting the
choice of the critical graph.

For one move let \(xz\) be the moving edge, with
\(w\) stationary. The right side supplies clean lengths
\(4,6\) at \(z\) and \(3,7\) at \(w\). At \(w\)
the old unrestricted path is clean by freshness of
\(z\). The pair has exterior lengths three through
eight, so **every** left-side path between \(z,w\)
has length at least six by octagon exclusion.

Write \(f_i,U_i\) for the left clean minima and
unrestricted maxima. Joining against the right clean
approaches gives
\[
 f_z\ge d-4,\quad f_w\ge d-3,\qquad
 U_z\le2d-5,\quad U_w\le2d-6.
\]
Thus \(\Psi=U_z+U_w-2(f_z+f_w)\le3\).
If either exit \(i\) is a left mark, its arm minimum
is at least \(d-4\ge4\), so its maximum is at least
\(2(d-4)\). Following that arm with a left path to
the other exit gives \(U_j\ge2d-2\), impossible.
Such a path exists through a component containing a
further left mark.

Otherwise take the [selected quartet](weighted_first.md#the-two-unrestricted-paths)
in the larger end. Let \(A\) be its smaller matching
sum of proper minima and \(G\) its larger matching sum
of unrestricted maxima. The complementary charts give
\[
                           G\ge\max(14,3A) .
\]
Indeed each of the two traversals contains an exit-to-exit
path and an additional channel. Their combined lengths
are also at least three matching sums counting repetitions.
If the two selected arms have minima \(a_i\) and surpluses
\(\sigma_i\), the short matching gives
\(f_z+f_w\le\sum a_i+A\), while the long matching
with the long arms gives
\[
             3\ge\Psi\ge G-2A-2+\sum\sigma_i .
\]
Each comparison uses its two paths separately and the
private arms allow even unrestricted crossings. Thus
\(A\le5\) and \(2A\ge9\), forcing \(A=5\) and both
arm surpluses zero. But the selected arms are then bare.
Their proper crossings to \(z,w\) cost at least
\(d-5,d-4\) respectively by the clean minimum bounds.
This gives \(A\ge7\), the final contradiction.
