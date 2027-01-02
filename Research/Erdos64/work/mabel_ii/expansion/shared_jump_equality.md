# The full-cover equality case at gap length three

2 January 2027 UTC. At normalized length three the [two-jump cover lemma](jump_projection.md) alone allows many configurations. A further restriction comes from **three real jumps taken on the same path**. With it, every full cover at equality is the one reflected ladder of [the short-walk argument](jump_ladder.md#6-ruling-out-one-entire-limiting-arrangement), up to reversing the entire line. No regularity, injection or selection of a continuous matching from the limiting set is assumed.

## 1. Price consequence

Use the hypotheses and error scale \(t_0\) of [the price-gap theorem](jump_prices.md#1-results), including the protected prices at arbitrary fixed upper multiple. There exist \(\sigma>0\) and a finite C at those fixed inputs such that
\[
                    \boxed{ b\le (3/2-\sigma)a+C t_0 } .         \tag{1}
\]
This holds for adjacent simple path lengths at any fixed pair, and for adjacent simple cycle lengths through any specified edge. It also holds for the **two-label** proper test there on replacing \(t_0\) by \(t_0+h\). The argument needs full projection coverage, so it does not assert this result for unrestricted numbers of outside labels. The statement for the list of all simple cycle lengths also follows by cutting at any edge of the upper cycle, as in the price-gap argument.

Indeed, in a sequence denying (1) with \(\sigma\downarrow0,\ C\to\infty\), put \(g=b-a\). Increase b to the least high price as needed in the proper test. In the cycle case remove the required edge, decreasing both prices by one and forbidding its use. For the unrestricted cycle list choose any edge of the upper cycle. These conventions preserve the denial. We have \(g/t_0\to\infty\), and \(h=o(g)\) in the proper case. By applying the earlier \(3/2+\eta\) bound for every fixed \(\eta>0\), we obtain \(b/g\to3\).

Use [the limiting jump set](jump_prices.md#2-a-normalized-set-of-short-jumps) S of the b-edge path P, scaled by g. Its points are the limits of tips of permitted jumps of price \(o(g)\). All approximations at a fixed finite list of points are available on the same subsequence. We have
\[
\begin{gathered}
     0\le i,\qquad i+1\le j\le3\quad ((i,j)\in S),\\
   (i,j),(i',j')\in S,\quad i<i',\quad j<j'
                \quad\Longrightarrow\quad i'-i+j'-j\ge1 .       \tag{2}
\end{gathered}
\]
The two projections together cover \([0,3]\). In the cycle and two-label cases this is [the clean-interval argument](jump_prices.md#3-one-open-interval-suffices). For a fixed pair with no required closing, the [empty-set argument and jump components](jump_prices.md#4-the-terminal-test-without-an-exterior-price) apply unchanged at equality. In the empty case \(a/g\to2\) still contradicts the final thinning inequality there. Otherwise each component of the jump intervals is fully covered and has length at least three by the cover lemma. Thus there is just one such component occupying the entire line.

## 2. The additional simultaneous test

Choose three jumps whose six limiting tips are strictly ordered as
\(p_1<\cdots<p_6\). Put
\[
                      F=(p_2-p_1)+(p_4-p_3)+(p_6-p_5).
\]
Use the three jumps as a matching on these six positions. If this matching together with the pairs \((2,3),(4,5)\) connects all six positions, then
\[
                                      F\ge1 .                  \tag{3}
\]
To prove it suppose \(F<1\). None of the three small omitted gaps can be a jump by (2). Each pair \(\{1,2\},\{3,4\},\{5,6\}\) therefore supplies two jump ends going to the other pairs. The three jump edges on these pairs form a triangle. Hence **every two jumps** have a pair of tips separated strictly between zero and one. If their physical open parts met, the corresponding approaches up to a meeting would give a short connection of price \(o(g)\) between these tips, otherwise off P. Erasing loops gives a forbidden positive saving below g by single substitution. Thus all three physical open parts are disjoint. The same reasoning avoids the forbidden edge if present and uses only ordinary open sites in a proper test.

Keep the initial and final P tails, the two displayed internal portions of P and all three jumps. By connectedness of the little graph this is one genuine simple path. The retained portions have disjoint interiors and no jump visits P in its open part. One of the retained positive internal intervals suffices for a nonempty proper interior. The saving divided by g tends to \(F\in(0,1)\), impossible. This proves (3). There is no such inference from a disconnected matching.

Use three forms of point, with \(s,t\in(0,1)\) and all other parameters in \([0,1]\).
\[
  A(x,s)=(x,1+s),\qquad B(t,z)=(1+t,2+z),\qquad
                               C(u,v)=(u,2+v).
\]
Membership in A, B or C below means membership of the indicated point in S. The span condition gives \(x\le s,\ t\le z\). In particular every central index \(q\in(0,1)\) is present as some s or some t. Every left position \(u\in(0,1)\) occurs in A or C, and every right position \(2+v\), \(0<v<1\), in B or C.

For a triple \(A(x,s),B(t,z),C(u,v)\) with \(x\ne u,\ s\ne t,\ v\ne z\) the conclusion of (3) reads
\[
                         |x-u|+|s-t|+|z-v|\ge1 .                \tag{4}
\]
Here are exactly the orders for which we will invoke it.
* If \(s<t\), use \(x<u\) and \(v<z\).
* If \(s>t\), it suffices that \(x<u\) **or** \(v<z\).

Indeed a disconnection occurs precisely if the matching has a pair \((2,3),(4,5)\) or \((1,6)\). A doubled retained edge is a separate component, and a four-position cycle leaves just the outer pair. Checking the ranks of the tips gives the two rules. No equality between two tips is used to select a triple.

Some direct consequences of (2) will also be used. For points present as indicated,
\[
\begin{aligned}
 A(x,s),B(t,z)&\ \Longrightarrow\ x+s\le1+t+z,\\
 A(x,s),C(u,v),\quad x<u&\ \Longrightarrow\ x+s\le u+v,\\
 C(u,v),B(t,z),\quad v<z&\ \Longrightarrow\ u+v\le t+z.          \tag{5}
\end{aligned}
\]
On an open interval where every s has an A choice, the x choices are nonincreasing as s increases, for arbitrary choices at different s. Indeed on any compact subinterval with upper endpoint \(s_0<1\), at a step of size less than \(1-s_0\) a strict x increase would bring total displacement below one since \(x\le s_0\). Subdivide to prove the assertion. On an interval of t with B available the z choices are likewise nonincreasing, using \(z\ge t\) and the positive lower endpoint on each compact subinterval.

Reflection \((i,j)\mapsto(3-j,3-i)\) interchanges A and B, sending \(A(x,s)\) to \(B(1-s,1-x)\), and sends \(C(u,v)\) to \(C(1-v,1-u)\). It preserves (2) and (3).

## 3. The first low target and the forced constant

Assume **both A and B are nonempty**. Let
\[
                    r=\inf\{s:A(x,s)\},\qquad
                    b_*=\sup\{t:B(t,z)\},
\]
with the other coordinate existential in each set. We have \(r\le b_*\) by the central coverage. In this section let \(r>0\). The compactness of S gives \(A(x,r)\) at a largest possible x. We prove that there is a number V with
\[
\begin{array}{ll}
 z=V &\text{at all B with }0<t<r,\\
 v=V &\text{at all C with }u=x+\delta
                         \text{ for sufficiently small }\delta>0 .
\end{array}                                                       \tag{6}
\]
All these t and u have the asserted witnesses. In addition
\[
        V>r,\qquad B(t',z')\text{ occurs with }z'\to V
                            \text{ strictly from below and }t'\ge r.       \tag{7}
\]

The interval \(0<t<r\) must use B. A left coordinate \(x+\delta<1\) with \(0<\delta<r/4\) must use C. Indeed an A point there would have \(s>r\) by maximality at r, but \(\delta+s-r<1\), contradicting (2). Such a C satisfies \(v\ge r-\delta\) by (5). For any B with \(3r/4<t<r\) we have \(z\ge t\). If \(v\ne z\), the second rule of (4) applies at \(s=r\) and its left hand side is less than \(r/4+r/4+1-3r/4<1\). Hence all these v and z are a common V.

We have \(V\ge r\) by letting t increase to r. The remaining B choices with \(0<t<r\) have \(z\ge V\) by monotonicity. If \(z>V\) take \(\delta<t\) sufficiently small. Then the second rule again gives a contradiction since
\[
                          \delta+r-t+z-V\le\delta+1-t<1 .
\]
This proves (6).

For \(C(u,v)\) with \(v<V\), (5) and \(t\downarrow0\) give \(u+v\le V\). If such points occur with \(v\to V-\), their first coordinates tend to zero. They become strictly comparable with a fixed \(C(x+\delta,V)\) of (6), with displacement tending to \(x+\delta<1\), impossible. Thus heights v sufficiently close to V from below must be covered by B alone. By (6) they have \(t'\ge r\). Since \(t'\le z'<V\), this proves (7).

## 4. Neither end has its own type

Suppose \(r>0\) and \(b_*<1\). Apply §3 also after reflection. Put \(z_*\) equal to the smallest z of a B point at \(t=b_*\). The reflected statement gives a constant U such that
\[
        x'=U\quad\text{on A at }s>b_*,\qquad
                         C(U,z_*-\delta')\in S
                              \quad (0<\delta'\text{ sufficiently small}).
\]
The A choices at all \(s>b_*\) and B choices at all \(t<r\) exist. Letting \(s\to1,\ t\to0\) in (5) yields \(U\le V\).

In fact \(U>x\). Otherwise fix \(s\in(b_*,1)\), use \(A(U,s)\) and use \(B(t',z')\) from (7). We have \(t'\le b_*<s\). Take \(C(x+\delta,V)\) with \(\delta\) fixed sufficiently small. The second rule in (4) applies and gives the impossible bound
\[
           1\le x+\delta-U+s-t'+V-z'
                           \le \delta+s+V-z'<1 ,
\]
where \(x\le r\le t'\), and \(z'\) is taken sufficiently close to V. Reflection gives \(z_*>V\). Now \(C(x+\delta,V)\) and \(C(U,z_*-\delta')\) are strictly comparable for sufficiently small positive offsets. Their displacement sum is
\[
                       U-V+z_*-x-\delta-\delta'<1,
\]
contradicting (2).

## 5. Exactly one end has its own type

Suppose \(r>0,\ b_*=1\). By a limit of B points \(S\) contains \((2,3)\). For any \(B(t,z)\) with \(z<1\), comparison with it gives \(t+z\le1\). In particular there are \(B(t,1)\) with t in the open interval. By (7), \(V=1\) would require \(t'\ge r,\ z'\to1-\), impossible. Thus \(V<1\). Put \(w=\inf\{t:B(t,1)\}\). Since \(w\ge r>0\), the infimum is attained. Comparing \(B(w,1)\) to the initial B points of (6) gives
\[
                            1>w\ge r+V .                      \tag{8}
\]

For heights v tending to one strictly from below, points \(C(u,v)\) must occur. Indeed a B there would have \(t\le1-v<r\) and so would have height V. Take a subsequence with \(u\to u_*\). Comparing with \(B(w,1)\) gives \(u_*\le w\).

There is also a lower estimate on \(u_*\). For two C points with different first coordinates and different heights in \((0,1)\), the jump \((2,3)\) implies
\[
                          |v_1-v_2|\le |u_1-u_2|.             \tag{9}
\]
Otherwise the six-point list consists of the two ordered left tips, 2, the two ordered right tips and 3. The matching uses \((3,6)\) and two links from positions 1,2 to positions 4,5. It connects with the two retained pairs of §2. Its F is \(1+|u_1-u_2|-|v_1-v_2|<1\), impossible.

Apply (9) with \(C(x+\delta,V)\), taking arbitrarily small fixed positive \(\delta\) with \(x+\delta\ne u_*\). The other C points eventually have both coordinates different from those of this fixed point. Taking limits gives \(|u_*-x|\ge1-V\). By (8), \(x\le r<1-V\), so \(u_*\ge x+1-V>x\). Comparing to the same fixed points by (2) and then taking \(\delta\downarrow0\) gives \(u_*\ge x+V\) as well. In particular
\[
                           1/2\le u_*\le w<1 .                \tag{10}
\]

Every \(s\in(w/2,w)\) must be covered by A. Indeed at such a B point we would have \(z<1\) by minimality of w and \(s+z\le w\) by comparison with \(B(w,1)\), contradicting \(z\ge s\). The A choices on this open interval have first coordinate at most \(w/2\) by monotonicity and the bound by s near \(w/2\). Take such \(A(x',s)\) with s tending up to w. Now use \(B(w,1)\) and the C points with \(u\to u_*,\ v\to1-\). The first rule of (4) applies since \(x'\le w/2<1/2\le u_*\). Its left hand side is at most \(u+w-s+1-v\), with limit \(u_*<1\). This contradiction handles the case. The reflected proof handles \(r=0,\ b_*<1\).

## 6. Both end types present

Finally suppose \(r=0,\ b_*=1\). Then \((0,1),(2,3)\) both belong to S. Define
\[
             I=\{s:A(0,s)\},\qquad J=\{t:B(t,1)\}.
\]
The set I approaches zero since every A at \(s<1/2\) has \(x=0\), by comparison with \((0,1)\). Similarly J approaches one. There are arbitrarily close **distinct** positions \(s\in I,\ t\in J\).

To see this last fact, suppose distinct cross-pairs have a positive minimum separation bound. Choose \(s_0\in I,\ t_0\in J,\ s_0<t_0\). Take the first \(t\in J\) strictly after \(s_0\) up to \(t_0\), and the last \(s\in I\) in \([s_0,t)\). Both exist by the separation bound and closedness away from 0 and 1. Neither list meets \((s,t)\). For \(q\in(s,t)\), any A there has \(x>0\) and \(x+q-s\ge1\), so \(q\ge(1+s)/2\). Any B there has \(z<1\) and \(q+z\le t\), so \(q\le t/2\). But the interval
\[
                \big(\max(s,t/2),\ \min(t,(1+s)/2)\big)
\]
is nonempty, contradicting coverage.

If \(C(u,v)\) has \(0<u<v<1\), the first or second rule of (4) with those close distinct s,t gives \(1\le u+|s-t|+1-v\), impossible. Thus no such point exists.

Fix \(s_0\in I\). For small positive u the required point with first coordinate u cannot be A. In fact \(A(u,s)\) would require \(u+s\ge1\) by comparison with \((0,1)\), so \(s>s_0\) for small u. Then \(u+s\ge1+s_0\) by comparison with \(A(0,s_0)\), impossible. Thus we have \(C(u,v)\) with \(v\ge s_0-u>u\). Necessarily \(v=1\). By reflection we also have \(C(0,v)\) for v sufficiently near one from below. Comparing these to \(C(u,1)\) for u sufficiently small contradicts (2). All cases with both types present have now been excluded.

## 7. A pure middle interval

Up to reflection only A occurs in the open middle interval. At every \(s\in(0,1)\) the corresponding first coordinate is zero by monotonicity and \(x\le s\). Closedness supplies \((0,1),(0,2)\). For \(C(u,v)\) with \(u>0\), (5) gives \(u+v\ge1\) on letting \(s\uparrow1\). In particular \(C(u',v')\) occurs with \(u'\to0+\), \(v'\to1\), by the left coverage. This rules out \(C(0,v)\) at \(0<v<1\) by strict comparison.

Consider any \(C(u,v)\) at \(0<v<1\), so \(u>0\). Use a fixed small \(s>0\) and \(A(0,s)\), then the preceding \(C(u',v')\) with \(u'<u,\ v'>v\). The order is
\[
                          0,\ u',\ u,\ 1+s,\ 2+v,\ 2+v'.
\]
Even \(u=1\) is strictly inside the omitted first interval of the single A jump. The matching is \((1,4),(2,6),(3,5)\), connected with the retained pairs. By (3)
\[
                         1\le u'+1+s-u+v'-v .
\]
First use the limit in \(u',v'\), then \(s\downarrow0\). Thus \(u+v\le1\). Every such v must occur in C by the absence of B. We have the entire diagonal \(u+v=1\) including both ends by closedness.

At \(v=0\) only \(u=0,1\) are possible. At \(v=1\) a point with \(0<u<1\) violates (2) by comparison with a diagonal point at a smaller positive first coordinate. The two remaining possible extras are \((1,3)\) and \((2,3)\) in original coordinates. For \((1,3)\) take \(A(0,s)\) at small positive s and the diagonal point \((u,3-u)\) with small \(0<u<1\). The order is \(0,u,1,1+s,3-u,3\), with matching \((1,4),(2,5),(3,6)\) and \(F=2u+s<1\). For \((2,3)\) take s near one instead. The order is \(0,u,1+s,2,3-u,3\), with matching \((1,3),(2,5),(4,6)\) and \(F=2u+1-s<1\). Both contradict (3). Consequently the exact answer in these coordinates is
\[
               S=\{(0,y):1\le y\le2\}
                        \ \cup\ \{(u,3-u):0\le u\le1\}.
\]

This is precisely [the excluded arrangement](jump_ladder.md#6-ruling-out-one-entire-limiting-arrangement). In a proper test with exactly two exterior labels the same local clearance applies. A first departure from U reaches one of the two P ends. From an interior point of either protected rail such a first exit of price \(o(g)\) would give an excluded limiting jump after the last P visit, using only open U sites beforehand. The direct exterior edge, if present, cannot be used before that first visit. The resulting lower-path substitutions are proper since their untouched parts have interior U sites. This establishes the contradiction in every listed case, proving (1).

[Finite controls](shared_jump_check.py) and [receipt](shared_jump_check.txt) check the matching criterion, all coordinate orders of the three-jump rule, lifts with real subdivided jumps, and the sharp limiting examples. The closed-set argument itself is independent of a finite mesh.
