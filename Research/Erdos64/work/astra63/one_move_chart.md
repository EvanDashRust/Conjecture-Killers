# Ordinary maxima after one bare move

Let the prefix be a triangle \(s,u,v\), an edge \(uy\)
and a disjoint interval \(E\) on inputs \(y,v\) and exits
\(x,w\), sharing only its inputs with the earlier part.
Assume the [interval and private-piece hypotheses](tight_chart.md)
with the present prefix, including absence of squares and
octagons. Take ordinary lengths, with \(f_i,F_i\) the least
and greatest simple lengths from \(s\) to exit \(i\) avoiding
the other exit and \(U_i\) the unrestricted maximum.
Put
\[
  W=\max U,\quad Z=f_x+f_w,\quad
  \Phi=W+\min F-2Z,\quad\Psi=U_x+U_w-2Z,\quad
  O=\min(\Phi,\Psi-1).
\]

**Computer-assisted claim.** We have \(O\ge3\) except for
[mask 91311172](spare.md) with \(s=0\), the
[exceptional hexagon](unprotected_triangle.md) with
\((f_i,F_i,U_i)=(3,5,7)\) at both exits and \(O=0\).
There is no hypothesis on missing path lengths.

## Short prefixes and small clean spread

If either \(U_i\le13\), use the identical [short-prefix
test](rung_predecessor.md#the-short-prefix-obstruction).
In mask 48641120 both minima are two via vertex 7.
The clean maxima are six and unrestricted maxima seven,
giving \(O=5\). The other mask is precisely the exception.

Take both \(U_i\ge14\). Name the exits so that \(F_x\)
is smallest. Put \(f=f_x,\ p=f_w,\ j=F_x-f\).
A shortest clean approach to either exit uses a proper
channel in the interval, since after visiting both inputs
one could shorten at the second by its own short approach.
The short approaches have lengths \(m_y=2,m_v=1\).
Each input has a clean approach of length two avoiding
the other input. To a proper channel we can also prepend
an approach one longer than the shortest, since visiting
the other input is then allowed. Thus \(j\ge1\).

Use [complementary traversals](chart_ports.md) of orders
\(x,d,w,c\) and \(w,c,x,d\), where \(\{c,d\}=\{y,v\}\).
Each leg to \(x\) or \(w\) costs at least \(f-m_i\) or
\(p-m_i\), respectively, at input \(i\). Appending the clean
two-edge approaches to the last inputs gives
\[
    U_x\ge f+2p-1-m_d,\qquad U_w\ge 2f+p-1-m_c.
\]
In particular \(\Psi\ge Z-5\), so \(\Psi\le3\) would imply
\(Z\le8,\ U_x+U_w\le19\), impossible.
Suppose \(\Phi\le2\). Then
\[
 14\le W\le f+2p+2-j,\qquad f\le p+3+m_c-j,\qquad
 W\le3p+7-2j,\qquad j\le 3+m_d.                         \tag{1}
\]
The excess over the three leg floors of any traversal
\(x,d,w,c\) is at most \(3+m_d-j\), and likewise with
the inputs exchanged if that order exists. In particular
all contacts to \(w\) used in these traversals are direct
in the [trimmed chain](unprotected_triangle.md#the-trimmed-chain)
of \(y,v\) paths in \(E-w\), since a nondirect contact
would have spread at least nine.

Suppose \(j\le3\). If both leaf interiors miss \(x\),
every contact there is direct by the [two-leaf construction](fork_disjoint.md#two-leaves-away-from-x).
At each leaf the spread of lengths between its input
and its junction is at most \(j-1\), since they extend
towards \(x\) by a fixed continuation and have both
consecutive approaches at the input. Look just at the
leaf of \(v\). A bridge gives \(p\le2\), since \(v\)
has at least two interval incidences. For a nonbridge
use the [width-three list](apex_width_three.md), as
all internal bivalents see \(w\). It needs \(j\ge2\),
and gives \(p\le3\) at \(j=2\) and \(p\le4\) at \(j=3\).
In all cases \(p\le j+1\) contradicts (1).

Otherwise by a fan some path from \(x\) in the chain
visits both inputs. Any inter-input leg costs at least
three by the exterior two-edge path and omission of \(yv\).
The order \(x,v,y\) would give \(F_x\ge f-1+3+2=f+4\),
impossible. Thus there are multiple blocks, \(x\) is in the
leaf at \(y\), and the order \(x,y,v\) occurs. Every such
leg from \(y\) to \(v\) costs exactly three. Indeed its
approach from \(x\) costs at least \(f-2\) and we can end
with the two-edge approach at \(v\). The far leaf at \(v\)
has rigid junction-to-input length at most two by fixing
the part through \(y\) to its junction. It is a bridge
by simplicity and square exclusion. Hence \(v\) needs a
contact to \(w\), and it must be direct, since it can
replace the passage between them on the traversal.
Again \(p\le2\) is impossible.

## Unequal initial distances

Thus \((j,m_d)\) is one of \((4,1),(4,2),(5,2)\),
and (1) gives \(p\ge5\). Define
\[
 a=f-m_d,\quad b=p-m_d,\quad \Delta=2m_d-3,\quad
 k=j+m_d-2,\quad M=f+2p-j .
\]
We have \(a+k\le b+4\). All input-to-exit paths in
\(E\) have length at most \(M\) by the two-edge clean
approaches to both inputs. Avoiding the other exit, the
lower bounds from \(d\) to \(x,w\) are \(a,b\), and from
\(c\) they are \(a+\Delta,b+\Delta\). For either input
the clean upper bound to \(x\) is \(a+k\).

Choose a shortest traversal of order \(x,d,w,c\).
Use segments \(A:d\to x,B:d\to w,C:c\to w\) of
lengths \(a+e_A,b+e_B,b+\Delta+e_C\), with nonnegative
extras totaling at most \(3+m_d-j\le1\).
The [least-traversal lemma](bare_ordinary_chart.md#the-chart-of-least-length)
applies verbatim to ears on each segment. It uses only
that segment replacements can increase length by at most
one and cannot decrease it. Each off-chart component has
at most three contacts per segment, and cannot have contacts
confined to one segment.

Suppose \(b\ge 2k+4-\Delta\). There is no ear from
\(B_i\ne w\) to \(C_t\ne w\) for \(i\ge k\) or
\(t\ge k\), by the clean upper bound along \(A,B\),
the ear and \(C\) to \(c\). This includes \(d=B_0\).
Take \(B_\beta\) for \(\beta=b-1\), and the four sites
\(C_t\) for \(k\le t\le k+3\). They are all internal
and need a third incidence. Hence each has an ear to \(A\),
since same-segment chords and single-segment components
are impossible. We can take a positive index on \(A\) for
the ear from \(B_\beta\), since \(d\) already belongs to \(B\).

Use the [common return argument](bare_ordinary_chart.md#a-common-return-site)
with the following explicit changes. For an ear of length
\(h_B\) from \(B_\beta\) to \(A_{r_B}\), going from \(x\)
via that ear to \(d\) gives \(r_B\ge e_A+b-k\).
For any ear from \(C_t\) to \(A_{r_t}\) of length \(h_t\),
we have
\[
      r_t\ge r_B,\qquad h_t\ge r_t-e_A+\Delta-t .
\]
Indeed the first two ears have disjoint interiors by the
\(B,C\) exclusion. With \(r_t<r_B\), go from \(x\)
via the first ear back to \(d\), along \(A\) to the
second, then by that ear and \(C\) to \(c\). This clean
path costs at least \(\beta+t+3>b+4\), impossible.
The other inequality is the clean floor to \(c\) via
just the second ear.

Every ear from \(C_k\) to \(A\) has length at least
\(b-2k+\Delta\ge4\). Choose its component \(V\). Some
\(C_t\), \(k<t\le k+3\), misses \(V\). Choose its ear
to \(A\) and compare with any ear through \(V\) from
\(C_k\) to \(A\). If the two indices differ, replacing
the section between them in the clean path \(A\) gives
\[
 |r_k-r_t|+k-e_A\ge h_k+h_t+t-k
       \ge r_k+r_t-2e_A+2\Delta-2k .
\]
Hence \(2(e_A+b-k)\le3k+e_A-2\Delta\), impossible
since \(k\le5\). Thus \(V\) has only one contact
\(A_r\) on \(A\).

With only one contact on \(C\) the clean variation already
contradicts spread nine. Otherwise take the least index \(l\)
of a contact of \(V\) on \(C\). The
[short return through the component](bare_ordinary_chart.md#a-short-return-through-the-component)
gives an ear from \(A_r\) to \(C_l\) of length at most three.
The proof uses only the same-segment ear bounds and that
clean variation via this contact is below nine, here at most
\(k-\Delta\le6\). Hence
\[
 a+\Delta\le a+e_A-r+3+l,\qquad
 e_A+b-k\le r\le e_A+3+k-\Delta,
\]
contradicting our assumption. This proves \(b<2k+4-\Delta\).

## Finite calculation

Use the [same coverage and ear proof](tight_chart.md#finite-verification)
with the floors, upper bounds and segments just given. The
[search](check_one_move_chart.py) ranges over the three pairs
\((j,m_d)\), \(5\le p<2k+4-\Delta+m_d\),
\(2\le f\le p+6-m_d-j\), \(f+2p+2-j\ge14\), and
the stated triples of extras giving positive leg lengths.
All initial paths satisfy the crossing bounds. The path
between the inputs initially costs at least \(2p-3\ge7\).
In addition to squares and octagons within \(E\), forbid
input-to-input lengths two, five and six by the two exterior
paths of lengths two and three. The [direct checker](one_move_physical.cpp)
restores those edges in every ear test.

With Python 3, assertions on and g++ supporting C++17, run

~~~sh
set -e
python3 -B check_one_move_chart.py --audit > /tmp/one64
diff -u one_move_chart.txt /tmp/one64
~~~

The [log](one_move_chart.txt) has 309 starts, 3,950 states,
3,641 extensions, largest visited order 49 and agreement
on 750,068 sets of ear lengths. There was no degree-complete
state. As in the tight chart, the two tests share the search
tree. This finishes the proof.
