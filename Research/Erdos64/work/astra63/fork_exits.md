# A clean-length obstruction at the first interval

Use a block with \(\delta_i=1\) from the
[serial fork restriction](fork_blocks.md). Thus its
port lengths have minimum \(d\), maximum \(b=2d+2\)
and lack deficits \(1,2,3,5,6\) below \(b\).
Suppose its first step from the left is a disjoint
interval with input marks \(c,d'\) and exits \(x,w\).
Use \(a_i, B_i=2a_i-1+\sigma_i\) for left arm extrema.
On the right at the exits take the clean suffix minima
and maxima \(f_j,F_j\), avoiding the other exit. The
right suffix includes all remaining steps. Omitting
resources at the exit pair does not change its clean data.

**Claim.** Its clean sum satisfies
\[
                    H_0=F_x+F_w-2(f_x+f_w)\le -2.
\]
This is an obstruction to a first disjoint interval,
not an exclusion of every chain.

## The weighted comparison

Set \(\tau_j=F_j-2f_j+1\), \(T=\tau_x+\tau_w=H_0+2\),
\(\Sigma=\sigma_c+\sigma_{d'}\). Suppose \(T\ge1\).
Individual \(\tau_j\) may be negative. For every simple
interval crossing from \(i\) to \(j\), including one
using the other input and other exit, its length \(l\)
satisfies
\[
 z_{ij}\le l\le H_{ij},\qquad
 z_{ij}=d-a_i-f_j,\qquad
 H_{ij}=2z_{ij}+4-\sigma_i-\tau_j .
\]
Moreover
\[
                 H_{ij}-l\in\{0,4\}\cup[7,\infty).       \tag{1}
\]
Indeed the matching arm and one clean suffix can be
appended independently, first using minima and then
maxima. This never requires using two right suffixes
at once.

The [interval properties](disjoint_core.md#the-intervals)
allow [complementary charts](chart_ports.md). Write \(m_{ij}\)
for the minimum proper length between the given sites,
avoiding both other ports. Denote by \(p\) the matching
sum of the two omitted types, by \(q\) that of the other
two, and put \(A=\min(p,q)\). Each matching sum of the
\(z\)'s is the same \(Z\le A\), and each matching sum
of the ceilings is \(K=2Z+8-\Sigma-T\).
A traversal of either chart costs at least
\(p+q-m_{ij}\) between the omitted pair. Thus
\[
   p+2q\le K\le2A+7-\Sigma,\qquad
               \max(p,q)\le7-\Sigma.                    \tag{2}
\]

One bare and one nonbare arm are impossible. Indeed
the nonbare minimum is at least \(10-\Sigma\)
by spread, exceeding the bare one by at least
\(9-\Sigma\). In a single column the difference of
the two \(z\)'s is at most \(p+q-2-Z\), since the
two entries use opposite matchings, each proper
minimum is positive, and in a matching of sum \(p\)
each \(z\) is at least its proper minimum minus
\(p-Z\), and likewise for \(q\).
But \(p+q-2-Z\le5-\Sigma\) by (2) and \(q\ge Z\).

## Both bare

The ceilings depend only on the exit. Their sum is
at most \(2A+7\le21\), so one is at most ten.
Keep the interval with just the two bare arms and
their source \(s\). Each exit has at least two
interval neighbors by the charts. Every other site
except \(s\) has all its incidences since no rung
at the marks is possible. This graph is 2-connected.
Indeed the interval is connected by the charts and
the connected completion. After deletion of any
one interval site every remaining component meets a
surviving input by the interval property, hence reaches
\(s\). Deletion of \(s\) leaves the interval.

All path lengths from \(s\) to the chosen exit are
at most eleven, using its ceiling plus one. The
[three-terminal classification](spare.md) therefore
applies with the other exit as spare. The triangle
is impossible by order. The longest length is at
least six and its immediate predecessor also occurs.
Both would have to be at least seven below the
ceiling plus one, by (1). This is impossible.

## Both nonbare

Now \(\Sigma\ge2\), so
\[
               p+2q\le K\le 2A+5,\qquad
               2\le A\le \max(p,q)\le5.
\]
Consider deficits \(H_{ij}-m_{ij}\) in the omitted
matching. If one vanishes, its proper minimum
\(u\) satisfies \(2u\ge p+q\), so \(p\ge q+2\).
The possibilities are as follows.

* At \((p,q)=(4,2)\), the deficit sum \(K-p\)
  is four or five. Five is impossible by (1), and
  four makes the other matching's deficit sum six,
  also impossible.
* At \((5,2)\) we have \(u=4\), leaving the
  other minimum one. Its deficit is at least five
  by the traversal, but \(K-p\le4\).
* At \((5,3)\) the deficit sum is six.

Thus each omitted deficit is at least four. Their
sum \(K-p\le A+5\le10\) forces both exactly
four by (1). Consequently \(K=p+8\), \(3\le A\)
and \(q\le4\). For each omitted minimum \(u\)
we have \(2u+4\ge p+q\), so the two omitted
minima differ by at most \(4-q\).
When \(q=3\), \(p+8\le2A+5\) forces \(p=3\).
When \(q=4\), \(p\) is even and hence four.

For \(p=q=3\), necessarily \(Z=3\), \(T=1\),
\(\Sigma=2\), and each \(z\) equals its minimum.
Both arm surpluses equal one. In each column the
deficit at the nonomitted type therefore equals
four plus its minimum minus the omitted minimum.
The minima are one or two, forcing equality within
each column by (1). This gives equal arm minima
and a two-edge route between their marks, via the
column containing unit edges. It violates the
[sibling comparison](weighted_strict.md).

For \(p=q=4\), necessarily \(Z=4\), so again
each \(z\) equals its minimum. The omitted types
have minimum two and ceiling six. The nonomitted
minima cannot be one and three. Indeed the column
of the three would give that entry a ceiling of
seven, eight or nine, since \(\Sigma\le3\) and
the input surpluses differ by at most one.
The corresponding crossing offers both three and
five. To see five, use the two omitted two-edge
routes and the unit edge. Their two middle sites
are different since otherwise the type of minimum
three has a two-edge route. No such ceiling allows
both three and five by (1).

This leaves four two-edge minima. The charts use
these very lengths, by equality \(p+2q=K\).
Uniqueness and the octagon argument in the
[block proof](fork_blocks.md#disjoint-marks-without-a-separating-pair)
give the final contradiction.
