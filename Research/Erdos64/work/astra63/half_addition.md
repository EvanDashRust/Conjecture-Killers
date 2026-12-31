# Two half-dense prefixes force an interval with any third dense menu

31 December 2026 UTC. A finite integer estimate followed by applications to [terminal width](width_rank_budget.md) and [half prefixes](width_prefix_half.md). The third menu can have an arbitrary common divisor, and in the quantitative form its diameter need only dominate the **deficit from half**, even if the target is much larger.

## 1. The finite estimate

Let A,B,C be nonempty finite sets of nonnegative integers, \(0=\min C,\ H=\max C>0,\ k=|C|-1,\ g=\gcd C\). Set
\[
                 u=\left\lceil\frac{12H}{k}\right\rceil .
\]
Let t be a nonnegative integer. Suppose \(a\in A,b\in B\) satisfy
\[
                 g\mid t-a-b,\qquad t-a-b\ge (u+2)H .          \tag{1}
\]
Then either \(t\in A+B+C\) or
\[
   t+1-|A\cap[0,t]|-|B\cap[0,t]|
                  \ \ge\ \frac{k^2}{(2H-1)(2u+2)} .            \tag{2}
\]
For \(k\ge\beta H\) this is a positive constant times H. No upper bound on t is required.

**Proof.** Assume a miss. Write \(A'=A\cap[0,t]\), \(B'=B\cap[0,t]\), and
\[
                  Z=((A'+C)\cap[0,t])\setminus A'.
\]
Because C contains zero and \(t-B'\) is disjoint from \(A'+C\), the left side of (2) bounds \(|Z|\) from above. The point \(y=t-b\) does not belong to \(A'+C\). On any increasing integer walk from a to y with all increments in C, the first exit from \(A'\) is in Z. In particular it is an **internal** point of the walk.

Choose f with at least \(k^2/(2H-1)\) ordered representations
\[
                    f=c+c',\qquad c,c'\in C\setminus\{0\}.
\]
This is pigeonhole on \([2,2H]\). Their first entries c are all different. Put \(L=y-a-f\). Then \(L\ge uH\) and \(g\mid L\). Make a single fixed walk of total L using increments in C as follows. First use \(\lfloor L/H\rfloor-u\) copies of H. The remainder is in \([uH,(u+1)H)\) and is a multiple of g. It is a sum of at most \(2u+1\) positive entries of C. Indeed apply [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) to \(2u+1\) copies of \(C/g\). Their endpoint loss in the original units is \(12H^2/(gk)\le uH\). Remove increments of zero.

For each representation take first the increment c, then this same fixed walk, then \(c'\). All internal points are
\[
                  a+c+v
\]
for v a prefix sum of the middle walk, including zero and L. For a fixed possible obstruction point z, the permitted v's lie in the H consecutive integers from \(z-a-H\) through \(z-a-1\). The initial progression of prefixes of step H contributes at most one v. The remaining prefixes number at most \(2u+1\). Each v determines at most one representation. Thus at most \(2u+2\) walks use z internally. Since Z intersects every walk this proves (2).

The walks use **arithmetic** copies of C. The only conclusion about actual realizability is a sum with exactly one element from each of A,B,C. No traversal through several copies is needed.

## 2. Almost full sums and a third arbitrary menu

Take \(T\to\infty\). Assume for every fixed \(0<\lambda<1\), uniformly for \(\lambda T\le t\le T\),
\[
             |A\cap[0,t]|+|B\cap[0,t]|\ge t-o(T).
\]
Assume also that for each fixed positive integer g every residue modulo g has a representative in \(A+B\) of cost \(o(T)\), uniformly over its finitely many classes. Then
\[
               |[0,T]_{\mathbb Z}\setminus(A+B)|=o(T).          \tag{3}
\]

Suppose there are at least \(\zeta T\) holes, with \(\zeta>0\) fixed. At least \(\zeta T/2\) of these exceed \(\zeta T/4\), for large T. Divide the axis into a fixed sufficiently large number N of equal bins with integer rounding. One bin has at least \(\zeta T/(2N)\) such holes. Let t be their largest member and take C to consist of the differences between t and those holes, including t itself as a subtrahend. Then \(t\notin A+B+C\). Here \(H\le 2T/N\), \(k\ge\zeta T/(3N)\), \(k/H\ge\zeta/6\), and \(g\le H/k\le6/\zeta\). Thus \(u\le72/\zeta+1\). Take N so large at the outset that \((u+2)2/N<\zeta/8\). The cheap residue hypothesis supplies (1) simultaneously for these possible g. The right side in (2) is \(\Omega_{\zeta,N}(T)\), contradicting the hypothesis. This proves (3).

Consequently for **any** third finite integer menu V with at least \(\kappa T\) distinct entries in some interval \([z,z+T/4]\), \(\kappa>0\) fixed, we have
\[
                  [z+T/4,z+T]_{\mathbb Z}\subseteq A+B+V       \tag{4}
\]
eventually. For each desired target subtract the indicated entries of V. The distinct differences all lie in \([0,T]\), so (3) suffices. There is no congruence hypothesis on V and no requirement on the sign of z. Even at a specified integer target D a miss requires
\[
                  |V\cap[D-T,D]|=o(T).                        \tag{5}
\]
When using (4) with actual cycle lengths a large shift z may put the entire interval in a dyadic gap. The individual target statement (5) avoids that ambiguity.

## 3. All prefixes above an ordinary body's logical scale and width

Let A be the actual terminal menu of a raw or a nonbare serial slot strictly below the one-defect minimum N. Use L for its own maximum opened logical circumference increased to three, w for the width of its longest consecutive run, and \(p=\max A\). Then
\[
    \begin{split}
            p&=O((L+w)\log^C(2L)),\\
            L+w=o(T),\quad T\le p
            &\quad\Longrightarrow\quad |A\cap[1,T]|\ge T/2-o(T).
    \end{split}                                                 \tag{6}
\]
In fact the additional scale hypothesis \(p\log(2p)=o(T^2)\) in [the prefix theorem](width_prefix_half.md) now follows automatically.

To check the price bound, invoke [width rank](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). In any one raw of this derivation a maximizing traversal has \(O(L+w)\) logical edges, including at an unqualified root. All its nonbare slots of maximum at most w have summed maxima \(O(w)\), and only \(O(1)\) others occur. A single slot is on an actual marker-free logical circuit and has maximum at most \(O(L\log^C(2L))\) by [near-linear circuit pricing](nearly_linear_prices.md). This gives the first assertion for the raw. On a serial slot apply the width list test to its independent raw terms first. At most a constant number exceed w, all the others together cost \(O(w)\), and the join count is at most one more than the term count. Each raw has width at most w by translation. This proves the assertion for the slot too.

For \(L+w=o(T)\), the right side is \(O(T\log^C(2T))\), giving the extra scale condition. The [one-prefix result](width_prefix_half.md#1-statement) now applies at T and uniformly at all t comparable to T below it. Also A contains representatives of every fixed residue at cost \(o(T)\). Here is a direct check avoiding any qualification of the initial root.

For any fixed r an individual raw of maximum above a fixed threshold offers r consecutive prices at cost \(O_r(L)\). Indeed take an opening at this raw. Some slot has maximum over the necessary fixed cutoff by [marked slot loss](marked_slot_loss.md) or the dipole count, since a bounded cutoff on all slots would bound the maximum. On a shortest route use [the one-ear insertion](cheap_consecutive_prices.md#4-unqualified-roots-at-their-own-price) through this slot if necessary. The shortest cost and the cost of the inserted ear at the true minima are at most the maximum true circuit minimum K, with \(K=O(L)\). In the chosen slot one large **proper** raw supplies the run at cost \(O_r(L)\) by [cheap consecutive prices](cheap_consecutive_prices.md#3-location-on-the-common-scale) if that raw exceeds the fixed run cutoff. This follows uniformly by restriction to its price \(O(L)\) or its price at least L. With bounded L, all such prices are bounded by the circuit bound. Without such a raw the large slot has enough bounded raw terms for the required independent unit changes. Fix all other prices at their minima. This proves the individual assertion.

On a serial slot use one such raw or the independent bounded changes. The remaining terms at minimum cost \(O(L+w)\) together by the width list test and the \(O(L)\) minimum of each of the boundedly many exceptional terms. Thus each fixed residue is available at \(O_r(L+w)=o(T)\), as claimed.

## 4. A ban on three large independent terms

Suppose A,B are two such menus, with maxima at least T and both local widths and logical circumferences \(o(T)\). Then (3)–(5) hold. In particular, in a root with terminal width \(o(T)\), any template
\[
                               A+B+V
\]
of genuine independent choices inside the root must have **\(o(T)\) different V prices in every interval of length T**, uniformly over the starting point. Indeed one of four subintervals would meet the premise of (4) on a contrary sequence, contradicting the width of the root. This covers shifts of V by any fixed costs.

In particular no third independently variable ordinary raw or nonbare slot of maximum at least T can occur in this template. Such a third menu of maximum p has \(\Omega(p)\) distinct members by [linear terminal counting](linear_terminal_unbounded.md) and the chain sum rule. Some interval of length \(T/4\) contains \(\Omega(T)\) of them by dividing \([1,p]\) into consecutive bins. The third term need not satisfy (6). The same conclusion applies to any such dense movement list.

Apply this at [the lowest large opening under a width failure](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure). Work with the common M and a rigid occurrence of circumference \(\Omega(M)\) in which all strictly lower circumferences are \(o(M)\). For every fixed \(c>0\), uniformly on all its logical terminal routes, at most **two** slots can have true maximum at least \(cM\). All slots have width at most the original \(o(M)\) by substitution. Moreover at two slots g,h of that size, fix those two whole positions but vary the remaining logical terminal route in **every** way still using both. Let V be all the true outside prices so obtained, with no artificial marker price. Each such price permits **all** choices on g and h, since directions may be reversed independently in the underlying undirected bodies. All sums extend to the same initial terminal problem up to fixed ancestors. Therefore the local count of V on every interval of length M is \(o(M)\). This is a conclusion on the union over all such routes. It does not require one route to realize the other routes' choices at additional prescribed edges.

The ordering and the terminal qualification matter. For a family of simple **cycles** with two fixed whole slots one still has (5) at each dyadic target, with the complementary costs of those cycles. They need not be uniformly sparse in every translated interval. These conclusions supply no prohibition of a lone large slot or of a pair with too few outside prices. They do not exclude all width failures.

[Arithmetic checks](check_half_addition.py) and [receipt](check_half_addition.txt) test the translated walks, congestion at internal points and the missing-price conversion. They do not certify the analytic or graph inputs.
