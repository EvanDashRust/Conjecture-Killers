# Two nearly tight turns out of one terminal

Let R be finite simple, 2-connected and dyadic-free, of order below
the [one-defect minimum](terminal_comparison.md) N. Let s be
bivalent. Take two further distinct sites x,y. Require every degree
off these three sites to be at least three. For \(i=x,y\) write
\(d_i,b_i\) for the minimum and maximum simple s,i lengths. Put
\[
                 E=1+\max_i(b_i-2d_i).
\]
By the [one-spare estimate](spare_detour.md) both differences
are nonnegative.

**Claim.** Subject to the large disjoint step inequality and the
three-contact equality estimate specified below,
\[
          |d_x-d_y|+|b_x-b_y|+\operatorname{dist}(x,y)=O(E).
\]
The constants are absolute. No hypothesis about the excess on the
third turn is required. This is a conditional deduction using
computer-assisted detour bounds. The two further estimates
come from the work on general four-port intervals. They are identified
separately to track their review.

## Reducing to the two extreme marks

In \(R-s\) mark the two neighbors of s on the left and x,y on the
right. Perform [arm pruning](core_detour.md#core-and-arms) moving
marks up to the junction when a component after one deletion
has no opposite mark. Only left arms need to move. A branch missing
the remaining left marks would have no access to s except via
its junction even in R, contradicting 2-connectivity. The left
marks stay distinct by a two-fan from s to x,y. Thus each of the
two arms uses just one edge at s, they have disjoint interiors,
and neither has any right mark in its interior. Their maxima are
at least twice their minima minus one by the ordinary block
count in [the spare proof](spare_detour.md). Every component
after one deletion in the resulting core meets both sets of
surviving marks.

First suppose there is a common mark, say x. Let J be its private
s,x arm, H the remaining side from s to x, which contains y.
H is a chain of blocks, bridges allowed. Any branch off that
chain would be cut off by its junction in R. The only possible
degree loss off its ends is at y. If y is a junction of H let
\(A=X=y\) and treat its middle block as trivial. Otherwise take
the block containing y internally, with input A and output X
along the chain. Denote the prefix and suffix distances outside
this block by \(a,c\), respectively. Within the block put
\[
         u=d(A,X),\qquad v=d(A,y),\qquad w=d(X,y).
\]
The block in the nontrivial case is 2-connected. Each internal
turn has maximum at least twice its corresponding distance by
the spare estimate. The prefix and suffix separately have
maxima at least twice their distances minus one. These are
ordinary chains with possibly low ends.

Hence \(d_x=a+c+u+O(E)\), by using H in both its short and
long versions. Also
\[
               d_x+c+w-O(E)\le d_y\le a+v ,
\]
using J to reach x before returning to y for the lower bound
and the prefix for the upper. Indeed J has minimum at least
\(d_x\), and these pieces meet only at their joins. This forces
\(2c+u+w\le v+O(E)\), so \(c=O(E)\) and \(v=u+w+O(E)\).
In the nontrivial middle block an A,X path through y gives
\(v+w\le2u+O(E)\) by using H. An X,y path through A after J
gives \(u+v\le2w+O(E)\), since \(d_y\le a+v\) and
\(d_x=a+c+u+O(E)\). Thus \(2w\le u+O(E)\) and
\(2u\le w+O(E)\), so \(u,v,w=O(E)\) as well. Now x,y can be
joined in \(c+w\) edges.

For disjoint marks, if the core has a cutvertex or lacks an
interior separating pair, use the [leaf-block argument](fixed_chart.md)
or the [chart lemma](chart_ports.md), respectively. Let A be
the smaller matching sum of the four proper crossing minima.
The two complementary chart traversals have lengths totaling
at least \(3A\). Prefix their left ends by their corresponding
long arms. Their right ends differ, and each traversal gives
a simple path. Using the short arms with the minimizing matching
in the upper bound on \(d_x+d_y\) shows that the total of the
traversal lengths is at most \(2A+2E\). Thus \(A=O(E)\)
and either traversal joins x,y within \(O(E)\).

## The first step from the right

In the remaining case use the [separator chain](core_budget.md)
and the [joining estimate](full_transport.md). The core is
2-connected. Give the right ports **numerical** charges
\(f_i=C-d_i,\ F_i=U_i=2f_i\) with C sufficiently large.
On the right propagate short charges by the potential
\(f_i=C-\operatorname{dist}_R(s,i)\) at every physical site.
This is 1-Lipschitz, so either matching bounds the increase in Z.
In particular a shortest-price comparison may start at a
stationary site that is also an output. It need not be clean.
At any join the left clean minimum plus the right charge
at that site is at least C. The letters F,U retain their
meanings as longest clean and longest unrestricted costs. These charges
are added once, at the right port actually used. Every short
comparison from s to this end costs at least C and every long
one costs at most \(2C+E\). For the prices at any pair write
\[
      Z=\sum f_i,\quad \Phi=\max U+\min F-2Z,\qquad
      \Psi=\sum U_i-2Z,\quad O=\min(\Phi,\Psi-1).
\]
Initially \(\Phi=0\) at the right. There is no private gap
before the first listed right step by 2-connectivity of the
core. The left estimate at the output of that step is at
least \(-2\) by the ordinary transport from the two physical
arms. In detail, their surpluses are nonnegative and all
sums of intervening private surpluses are nonnegative.
The listed steps have separate first and last members.
Thus \(O'\le2E+2\) by joining, and
\(\Phi'\le2E+3\) since \(\Psi'\ge\Phi'\).
For a rung of length h this gives \(h=O(E)\), as required.

For a disjoint interval use the **large disjoint step estimate**
\[
  \max U'+\min F'\ \ge\ \max U+\min F+(2+\epsilon)A
\]
for a fixed \(\epsilon>0\) when the smaller proper minimum
matching sum A is sufficiently large. This is the one-sided
inequality. The alternating sum estimate alone would not suffice.
We need this only for the clean input \(F=U\).
Since \(Z'\le Z+A\), we obtain \(A=O(E)\).
Every input port has a proper passage to each output, so
\(\min F'\ge\max F\), and
\[
            |F_x-F_y|\le \Phi'+2A=O(E).
\]
Furthermore \(\max U'\le \min F+2A+O(E)\). Each chart
traversal gives a candidate for U' by taking the indicated
charge. Hence either chart joins the input ports within
\(O(E)\).

## An active first overlap

Write the input pair as \(a,w\) and the output as \(z,w\).
Use [the active interval](active_overlap.md) with proper
maximum prices \(B,P,Q\) for az,aw,zw, unrestricted maxima
\(M,N_*\) for aw,zw and proper minima \(D,p,q\)
respectively. No endpoint rung is counted. Translate both
charge maxima and twice both short charges by a common value
to put \(F_a=0,\ F_w=t\). Then \(2Z=t\). We have
\[
\begin{split}
 Z'&\le Z+\min(D,p+q),\\
 \max U'&\ge \max(B,t+N_*,M),\\
 \min F'&\ge j:=\min(B,\max(P,t)).
\end{split}                                                     \tag{1}
\]
For the second short bound use the Lipschitz inequalities
along proper zw and aw passages separately. In particular
\[
            \max(B-t,N_*,M-t)+j\le2D+O(E).
\]
Since \(N_*+\min(B,P)\ge 2D\), we also have
\(p+q\ge D-O(E)\).

Here is a useful lower bound on \(N_*\). If n is the unrestricted
minimum zw then \(N_*\ge2n-O(1)\) by [the deficit bound](site_deficit.md)
in the connected interval with just three possibly low sites.
Also \(N_*+n\ge 2D\). This is immediate if a shortest route
uses a. Otherwise take its last site r on the moving block,
with tail of length l to w. By the [geometry](overlap_run.md)
the route up to r stays in the block, and r is internal.
A fan gives a z,a,r path in the block of length at least
\(D+\operatorname{dist}_{\rm block}(a,r)\). Append the tail
and use \(D\le n-l+\operatorname{dist}_{\rm block}(r,a)\).
Consequently \(N_*\ge 4D/3-O(1)\).

Suppose \(D/E\) is unbounded, and take a sequence tending
to infinity in that ratio. Divide by D and pass to limits.
Then \(j\le2/3\) in the limit. As \(B\ge1\), we have
\(P,t\le j\). All numbers in (1) are bounded in these units,
including t from below by \(M-t\le2+o(1)\). By the
[three-contact sums](three_port_sums.md) \(P+Q\ge2\)
in the limit. Therefore
\[
          j=P,\qquad N_*=Q=2-P\ge4/3,\qquad M\le2 .
\]
Every component off the three ports meeting w sees all
three by the moving-block geometry. In each such component
the proper az minimum is at least one and the maxima to w
are at most P,Q respectively. Hence the same three-contact
comparison forces equality in all these bounds. Also the
proper minima to w sum to at least one by \(p+q\ge1\).
Use the following **three-contact equality estimate** in such
a component. If there is an a,z,w passage inside the component
apart from its ports then its maximum is at least
\(1+3Q/2\) in the limit. This uses the two private approaches
to z in that passage, as detailed in the four-port proof.

There is an a,z,w passage by the fan in the active interval.
If the two legs use different open components, or the first
is a single edge, its second leg can be maximized to Q
independently. This gives \(M\ge1+Q>2\) in the limit.
Otherwise the equality estimate gives \(M\ge1+3Q/2>2\).
Both contradict \(M\le2\). Thus \(D=O(E)\) and (1) yields
\(N_*=O(E)\). A z,a,w passage exists as well, so it joins
the input sites within \(O(E)\).

This proves the asserted distance bound in all cases.
The other two bounds follow from the triangle inequality
and the definition of E. The argument does not apply at a
cutvertex separating two independent long arms.
