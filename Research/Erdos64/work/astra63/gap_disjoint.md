# Disjoint first intervals with missing terminal lengths

Use [transport with missing lengths](gap_transport.md)
with \(\lambda=1/2\), in a block with the stated five
deficits absent. Write \(O,\Phi,\Psi,F,U\) for the
adjusted data **after** a first disjoint interval with
no rung at the two input marks. Retain all ordinary
degree and two-contact hypotheses of the
[serial case](fork_blocks.md). Let \(a_i,B_i=2a_i-1+\sigma_i\)
be the ordinary minimum and maximum of the arms from \(s\)
to the input marks \(i\). A bare edge has \(a_i=B_i=1\).
A nonbare arm has \(\sigma_i\ge1\) and \(a_i+\sigma_i\ge10\).
Write
\[
        \bar\sigma_i=M_{1/2}(L_i)-2a_i+1
\]
for the adjusted surplus of its length set \(L_i\).

**Local conclusions.**

* With two nonbare arms we have \(O>2\). If each has
  \(\bar\sigma_i\ge2\), then \(O>4\).
* With just one nonbare arm, \(O>4\).
* With two bare arms, \(\Psi>5\). If \(\Phi\le4\)
  and the smaller adjusted clean maximum occurs at \(x\),
  all ordinary clean lengths at \(x\) have one of three
  forms described below.

The conditions are local to the first interval except
for the five absent deficits and the bounds on private
pieces. In particular one may use the first \(O>2\)
bound before proving anything about smaller gap blocks.

## The two unrestricted families

Let \(p,q\) be the matching sums of the four proper
minima in the interval, \(A=\min(p,q)\), and \(G\)
the larger matching sum of unrestricted maxima.
Write \(Z\) for the sum of the two clean minima to
the exits \(x,w\) from \(s\), and let
\(j=a_1+a_2+A-Z\ge0\). Put \(S=\bar\sigma_1+\bar\sigma_2\).
Appending actual interval paths to whole arm families gives
\[
 \Psi\ge S-2+G-2A+2j,\qquad
 \Phi\ge S+2j .                                          \tag{1}
\]
For the second bound use the reversed
[prescribed-input estimate](unprotected_plus_two.md)
at the exit minimizing \(F\). The two interval paths
start at distinct inputs, the one to the chosen exit
avoids the other exit, and the other path is unrestricted.
The complementary charts give \(G-2A\ge\max(p,q)\),
and [small matching](small_matching.md) gives \(G-2A\ge4\).

With two nonbare arms it remains only to exclude equality
\(\Phi=S\) when both adjusted surpluses are one, or both
two. Each then equals its ordinary value because the
smallest positive adjustment is two. The prescribed-input
inequality must be sharp. In the
[two equality graphs](input_equality.md) every unrestricted
crossing type has lengths four and five, and maximum five.
For the first graph in that notation, go from \(c\) to
\(a\) via \(c,b,d,y\), then directly or through \(v\).
Go from \(c\) to \(b\) via \(c,v\), then to \(y\)
directly or through \(a\), then via \(d\). Reflect to
start at \(d\). In the second graph use the following
pairs of paths, in vertex order.
\[
 (cbkya,cbkdya),\ (caykb,caydkb),\
 (dkbca,dykbca),\ (dyacb,dkyacb).
\]
Thus the unrestricted part of the comparison in (1)
can always be improved using a fixed longest arm followed
by lengths four and five. This proves strictness.

With one nonbare arm of minimum \(a\) and surplus
\(\sigma\), suppose \(\Psi\le5\). Then
\(\max(p,q)+2j\le7-\sigma\).
The two proper minima in the row of the bare arm
sum to at most \(p+q-2\). Thus \(Z\le p+q\),
so \(j\ge1+a-\max(p,q)\ge4\), impossible.

With both arms bare, assume \(\Psi\le5\). The two
chart orders \(x,d,w,c\) and \(w,c,x,d\), for marks
\(c,d\), give
\[
       U_x\ge f_x+2f_w-2,\qquad U_w\ge f_w+2f_x-2 .
\]
Each chart can follow one edge from \(s\) in reverse
order, and each channel costs at least the clean minimum
to its exit minus one. Thus \(Z\le9\) and
\(U_x+U_w\le23\).

Adjoin the bare arms to the interval. This gives a
2-connected graph. Indeed the interval is connected by
the charts and its connected cap. After deletion of
any one interval site every component meets a remaining
input, hence reaches \(s\), by the
[interval properties](critical_first_bias.md).
The four ports have interval degree at least two
by the two charts. Thus the only possible bivalents
are \(s,x,w\). Since one ordinary unrestricted maximum
is at most eleven, [the one-spare theorem](spare.md)
applies to that exit with the other as spare. The triangle
is too small. In every other row the distances between
bivalents are at most three and all paths attaining
these distances avoid the third site since any path
through it costs at least four. Hence \(Z\le6\).
Both unrestricted maxima are at least six and have an
immediate predecessor, so each adjusted value is at
least \(6+7/2\). This contradicts \(\Psi\le5\).

## One nonbare arm and a small clean maximum

Suppose now just one arm is nonbare and \(\Phi\le4\).
Let \(x\) minimize \(F\). Write
\[
 z_i=f_x-a_i,\quad p_i=f_w-a_i,\quad
 S_i=\max\{\text{length from }x\text{ to }i
                   \text{ in the interval avoiding }w\}.
\]
Both families are nonempty, and \(S_i\ge z_i\).
For any traversal of order \(x,d,w,c\) with excess
\(e\) over \(z_d+p_d+p_c\), and any traversal
\(w,c,x,d\) with excess \(e'\) over \(p_c+z_c+z_d\),
respectively, we have
\[
 S_d\le z_c+6-\sigma-e,\qquad
 S_c\le p_d+6-\sigma-e'.                                 \tag{2}
\]
Both excesses are nonnegative. Append the long arm at
the last mark in reverse order for the unrestricted path,
and the other long arm to a path realizing the indicated
\(S_i\) for the clean path. These ordinary lengths already
give (2) by \(\Phi\le4\), as in the
[weighted calculation](critical_first_bias.md).

For any traversal of the first order, \(a_c-a_d\le
6-\sigma\) by \(S_d\ge z_d\). The actual difference
in absolute value is at least \(9-\sigma\), and
\(\sigma\le4\) by (1). Thus \(d\) must be the
nonbare mark whenever that traversal exists.

Use the [trimmed chain](unprotected_input.md#the-trimmed-chain)
of \(c,d\) paths in the interval minus \(w\).
It contains \(x\) by the second chart. Each contact at
a chain site leading to \(w\) is an edge or a private
two-contact piece of minimum \(k\), maximum \(T\)
with \(T\ge2k-1\) and spread at least nine for a
nonedge.

* With two leaf blocks whose interiors miss \(x\),
  both orders \(x,d,w,c\) and \(x,c,w,d\) occur by
  the [two-leaf construction](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit).
  This is impossible.
* With multiple blocks and \(x\) in a leaf interior,
  name the marks \(d\) in that leaf and \(c\) in
  the opposite leaf. The
  [exit-leaf argument](weighted_first.md#the-chosen-exit-inside-a-leaf)
  supplies \(x,d,w,c\). At a contact in the opposite
  leaf interior it gives \(S_c\ge t+1+p_c-k\), where
  \(t\ge2\) is the maximum from \(x\) to the junction
  of that leaf, and a traversal \(w,c,x,d\) with
  \(e'\ge T-k\). Indeed in the opposite leaf go from
  the junction via the contact site to \(c\) for the
  first estimate, and from the contact site through
  \(c\) to the junction for the second. The second
  can continue through \(x\) to \(d\). Thus (2)
  gives \(a_d-a_c=p_c-p_d\le6-\sigma-t-(1+T-2k)\),
  impossible.
* In a single block use the original two charts. A
  two-fan at \(c\) gives \(S_d\ge z_c+2\), since
  \(cd\) is absent. Thus every traversal \(x,d,w,c\)
  has \(e\le4-\sigma\). Both of its contacts at \(w\)
  are direct, since otherwise one could vary a private
  transit by at least nine. Pick one such contact at
  \(h\ne x\). In the block take an \(x,c\) path through
  \(h\), allowing \(h=c\). Replacing its initial part
  through \(h\) by \(wh\) gives \(S_c\ge p_c\), so
  \(a_d-a_c\le6-\sigma\) by (2), impossible.

## The remaining clean lengths with two bare arms

Suppose \(\Phi\le4\). The traversal bound for \(U_x\)
gives \(F_x-f_x\le6\). Write \(l\) for the **ordinary**
clean maximum at \(x\). By the adjustment rule the
clean family is contained in one of
\[
      \{l,l-4\},\qquad \{l,l-3,l-4\},\qquad
      \{l,l-1,l-2\}.
\]
Indeed with zero adjustment the deficits through six
are only zero and four. With adjustment two the spread
is at most four and deficits one and two are absent.
With adjustment \(7/2\) the spread is at most two.
When \(\Phi\le2\), only the first possibility remains
because \(F_x-f_x\le4\). These are necessary conditions.
