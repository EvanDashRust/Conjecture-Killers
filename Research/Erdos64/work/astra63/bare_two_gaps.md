# A bare first interval with two prohibited deficits

Keep the local hypotheses and geometry of
[the bare disjoint interval](fork_disjoint.md).
Use a different adjustment on each clean and unrestricted
family \(L\). For \(l=\max L\), put
\[
 \widehat L=l+\frac32\,\mathbf1_{L\cap\{l-1,l-2\}\ne\varnothing}.
\]
This is the half-weight for prohibiting just the two
deficits one and two. It is monotone under inclusion,
since it equals the mean of \(l\) and the least \(a\ge l\)
such that \((a-L)\cap\{1,2\}\) is empty.

**Conclusion.** With these adjusted maxima,
\(\widehat\Phi>2\). There is no global minimum
assumption beyond the local bound on two-contact pieces
in the linked proof.

## Changed numerical bounds

Suppose instead \(\widehat\Phi\le2\). As in the linked
proof, choose the minimizing clean exit \(x\), denote
the other by \(w\), and set
\[
 f=f_x,\quad p=f_w,\quad j=F_x-f,\quad
 g=\widehat F_x-f,\quad
 W=\max(\widehat U_x,\widehat U_w).
\]
The two complementary chart traversals still give
\[
          f+2p-2\le W\le f+2p+2-g ,
          \qquad g\le4.                                 \tag{1}
\]
The ordinary clean length set at \(x\) now has
precisely the following possibilities, with both extrema
of every indicated range attained.

| \(j\) | Clean lengths | \(g\) |
|---|---|---|
| 0 | \(\{f\}\) | 0 |
| 1 or 2 | contained in \([f,f+j]\) | \(j+3/2\) |
| 3 | \(\{f,f+3\}\) | 3 |
| 4 | \(\{f,f+4\}\), optionally also \(f+1\) | 4 |

Indeed at spread three or four the penalty is impossible.
At spread four, (1) and \(W\ge F_x=f+4\) give
\(p\ge3\).

Call the inputs \(c,d\). For orders \(x,d,w,c\)
and \(x,c,w,d\), every traversal in the interval
has excess from zero through \(4-g\) over
\(f+2p-3\). Both contacts at \(w\) are direct,
since independent variation of a nonedge contact
would give spread at least nine. For \(j>0\)
the integer excess is zero or one. It is the
same for all traversals. Otherwise the two values,
extended by the initial bare edge in reverse order,
would force
\[
               W\ge f+2p-2+1+3/2,
\]
contradicting \(4-g\le3/2\). In particular
all excesses vanish when \(j=4\).

## Using the same local structure

The [two-leaf argument](fork_disjoint.md#two-leaves-away-from-x)
uses only the clean spread at most four, direct contacts
on the indicated traversals, and equality of traversal
lengths when \(j>0\). All hold. Thus in the trimmed
graph \(H\) a path from \(x\) through both marks exists,
say in the order \(x,c,d\). As in
[the leg argument](fork_disjoint.md#paths-through-both-marks)
both its prefix through \(c\) and the whole path give
clean lengths on adding one. Its last leg costs three
or four since \(cd\) is absent and a two-edge route
gives a square.

For a four-edge leg we still have no two clean lengths
differing by two, and its prefix costs \(f-1\).
Thus the identical bypass argument supplies either two
bivalent sites on the leg with a common middle neighbor,
or two alternative bivalent middle sites with a common
neighbor. For their contact extrema \(k_i,T_i\), the
actual comparisons in that argument give, for \(r=1\)
in the first case and \(r=2\) in the second,
\[
 W\ge f+2r+T_1+T_2,\qquad p\le1+r+\min k_i .
\]
With \(g=4\) in (1) this forces
\(T_1+T_2\le2\min k_i\). Both contacts must be
direct by spread, giving the same square contradiction.

For a three-edge leg when \(j=3\), the two internal
sites are bivalent by the same argument using the
clean lengths \(f,f+3\). With \(r=1\) the displayed
comparison gives \(T_1+T_2\le 1+2\min k_i\)
since now \(g=3\). Both contacts are direct, so
\(p\le3\). The unrestricted family to \(x\) includes
both \(f+3\) and \(f+4\) by the physical detour
through \(w\). Monotonicity yields
\[
 W\ge f+4+3/2>f+5\ge f+2p+2-g ,
\]
impossible.

Finally, in the [three-edge case at spread four](fork_disjoint.md#a-three-edge-leg-when-j4),
all of \(f,f+1,f+4\) occur, since a difference
of three occurs. The two-leaf configuration there
with \(x\) in one leaf would force \(p\le2\), already
excluded here by \(p\ge3\). The rest of that argument,
including the component at the last mark and its rigid
chain, needs only the same clean lengths, the exclusion
of four-edge last legs and zero traversal excess.
It applies verbatim, finishing the proof.
