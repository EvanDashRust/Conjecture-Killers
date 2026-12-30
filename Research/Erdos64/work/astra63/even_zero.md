# Uniform forty-cycles at zero block excess

30 December 2026 UTC. This extends [the even factor proof](even_center.md) to a case where the list of possible exceptions is infinite.

Take a nonempty finite family of disjoint physical cycles of length 40. Match all their vertices between different cycles with at most one matching edge per pair of cycles. Then the resulting graph contains a simple dyadic cycle. There is no order comparison.

## 1. Assigned turns

Use the path and parity definitions in [the even factor proof](even_center.md#1-prices-and-paths). Here \(k=40,m=20,a=21,r=9,D=[1,17]\). Require every run of at most nine turns to use distinct distances. Nine of the seventeen gains \(20-d\) are odd, so every nine-term block has at least one odd gain. The number of available exits at the terminal is at least eighteen.

The [finite check](check_even_zero.py) gives minimum symmetric interval width \(U=48\) over all 24,310 nine-subsets. The nine smallest gains are \(3,\ldots,11\) with total \(V=63\), giving **equality** \(3V=ra\). The finite stopping argument at positive excess does not apply. However, for a run of \(q\ge9\) assigned turns, writing \(s=q\bmod9\), the guaranteed physical radius around the center is
\[
              U_q=48+63(\lfloor q/9\rfloor-1)+s(s+5)/2
                 =7q-15-s(9-s)/2\ge 7q-25 .
\]
It can still absorb arbitrary corner turns. Use the actual value \(U_q\) for the short tests. Define \(E,\Delta\) as in [the blocked-exit argument](even_center.md#3-two-classes-at-a-blocked-terminal), allowing infinitely many exceptions. For a positive index h the two tests are

* E has \(q=h+1\) with one arbitrary corner,
* \(\Delta\) has \(q=h-1\) with three arbitrary corners.

The center in both tests is \(21(h+2)\). Use automatic exceptions for \(q<9\). Otherwise h can be exceptional only when there is no dyadic in the closed interval about this center of radius \(U_q\). At \(h\ge10\) the E radius exceeds the other one by monotonicity in q, and for smaller h the \(\Delta\) exception is automatic. In particular \(E\subseteq\Delta\).

## 2. Infinite sets of indices

If \(h\in\Delta\) and \(h\ge10\), there is a power of two P with
\[
                         6\le P-14h\le73 .                     \tag{1}
\]
Indeed the smaller interval of radius \(7h-32\) runs from \(14h+74\) through \(28h+10\). It avoids dyadics, so the preceding power P satisfies \(P<14h+74\), \(2P>28h+10\). For \(h\in E\) the radius bound \(7h-18\) gives the sharper
\[
                         13\le P-14h\le59 .                    \tag{2}
\]

Consider a finite set X containing zero, all of whose positive differences are in \(\Delta\). In the **even** case require in addition every nonzero element of X to be in E. For an odd class of blockers take X to be the indices translated by their minimum. For the even class take X to be the original indices **with zero adjoined**. We claim
\[
              |X|\le10\quad\text{in general},\qquad
              |X|\le8\quad\text{in the even case}.             \tag{3}
\]

Suppose first that \(H=\max X>80\) and take P from (1) for H, so \(P\ge2048\). Then every element of X belongs to one of the following groups.

* L consists of indices in \([0,4]\).
* M consists of indices satisfying (1) with power \(P/2\).
* R consists of indices satisfying (1) with power P.

To see this take any \(x\in X\) strictly between zero and H. Both x and \(H-x\) are in \(\Delta\). If either uses the power P in (1), its difference from H is at most four, proving the claim in this case. Neither can use a larger power. Otherwise each has fourteen times its value at most \(P/2\), including the small indices at most nine. If either is small or uses power at most \(P/4\), their sum after that multiplication is at most \(3P/4<P-73\), impossible. Thus both use \(P/2\).

A difference between R and L must use power P in (1). Differences between R and M, or M and L, must use \(P/2\). Indeed in each case fourteen times the difference is within 129 of the indicated power by the group bounds. These differences exceed nine and all other powers are too far away. Each window in (1) contains at most five integer indices. For two nonempty groups of sizes u and v the cross differences have at least \(u+v-1\) values, by traversing one list in increasing order and then the other in decreasing order. Thus any two group sizes sum to at most six. The bound also holds if one group is empty since each group has at most five entries. This gives \(|X|\le9\).

For the even case let \(u=|M|,v=|R|\). Use (2) for the elements of M and R. The offsets \(P/2-14x\) for M and \(P-14x\) for R lie between 13 and 59. Every R offset exceeds every M offset by at least six by applying (1) to the difference. Within either group consecutive offsets differ by at least fourteen. Hence when both are nonempty,
\[
                       14(u+v-2)+6\le59-13 ,
\]
so \(u+v\le4\). This also holds for one group alone by the width in (2). With the other pair bounds this gives \(|X|\le8\).

For \(H\le80\), [the checker](check_even_zero.py) forms the exact exception lists through 80 and uses the include-or-omit recurrence of [the earlier argument](even_center.md#4-reproduction). It gives maxima ten in the general case and seven **before adjoining zero** in the even case. This proves (3).

At most ten odd blockers and seven even blockers therefore exist. One of the eighteen exits extends the path, impossible indefinitely. This proves the result. The [receipt](check_even_zero.txt) concerns integer arithmetic and subset sums. The graph argument is written.
