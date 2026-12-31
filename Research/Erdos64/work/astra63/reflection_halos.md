# Near-perfect sign reversals at independently chosen radii have vanishing density

31 December 2026 UTC. This resolves the variable-radius obstruction in [variable reflections](variable_reflections.md). It uses a published bilinear maximal theorem on the real line. The reduction back to ordinary price sets uses the existing graph arguments cited below, without any equidistribution, common choice of radius or physical volume bound.

## 1. The real-line estimate

Let J be a bounded real interval, and let g be a sign on J, constant on each of finitely many subintervals partitioning it. Values at their endpoints will be immaterial. At each center y allow **any** symmetric interval \(I=[y-R,y+R]\subset J\) of positive length. Define its error to be
\[
         e(y,R)=\frac{|\{z\in I:g(z)=g(2y-z)\}|}{|I|}.
\]
Vertical bars in the continuous argument denote Lebesgue measure. For \(0<\eta\le 1/16\), the set of centers admitting \(e(y,R)\le\eta^2/256\) has measure at most
\[
                       C\eta^{1/4}|J| .                         \tag{1}
\]
Here and below C can be an absolute unevaluated constant. In particular the estimate has no dependence on the ratio of the largest to the smallest radius used. The error is continuous in y and positive R by translation continuity on finite step functions. Taking J closed, the center set is measurable by restricting first to \(R\ge1/k\), hence projecting compact sets, then taking their countable union.

The external input is Michael T. Lacey, [*The bilinear maximal functions map into* \(L^p\) *for* \(2/3<p\le1\)](https://arxiv.org/pdf/math/0008019), Annals of Mathematics 151 (2000), 35–57, Theorem 1.1. Take \(\alpha=-1,\ p=q=3/2,\ r=3/4\) in the theorem's notation. For measurable sets A,B of finite measure on the real line, with indicators extended by zero, write
\[
 {\cal M}(A,B)(y)=
     \sup_{R>0}\frac{1}{2R}
           \int_{-R}^R {\bf1}_A(y+s)\,{\bf1}_B(y-s)\,ds .
\]
The quoted bound and integration of the \(3/4\)-power give
\[
       |\{y:{\cal M}(A,B)(y)>\lambda\}|
             \le C \lambda^{-3/4}|A|^{1/2}|B|^{1/2} .           \tag{2}
\]
This is the place where an exponent **strictly below one** is used.

## 2. Two local density estimates

For \(E\subset I=[a,b]\) a finite union of intervals and \(0<\lambda<1\), let \(H_\lambda(E;I)\) consist of the points in \(I\setminus E\) where an interval in I containing the point has E-density strictly above \(\lambda\). A right or left interval with the point at one end suffices, by splitting an arbitrary witness there. Then
\[
  |H_\lambda(E;I)|\le 2(1-\lambda)|E|/\lambda .
\]
If \(|E|\le\lambda |I|\), there is also the **inside-I lower bound**
\[
  |H_\lambda(E;I)|\ge (1-\lambda)|E|/(2\lambda).                \tag{3}
\]

Here is a proof keeping track of both boundary terms. Put \(F(t)=\int_a^t({\bf1}_E-\lambda)\). A right witness exists just where \(F(t)<\max_{s\in[t,b]}F(s)\). This open set relative to I contains almost every point of E. On each component its running right maximum is constant and the values of F at the ends agree, except for a possible component starting at a. Its total integral of \({\bf1}_E-\lambda\) is therefore \(\max F-F(a)\), including zero if no such exceptional component occurs. This also follows by summing the rises on the finitely many components of the piecewise linear F. Similarly for the left witnesses the integral is \(F(b)-\min F\). Thus the measures of their portions outside E are
\[
       \frac{(1-\lambda)|E|-(\max F-F(a))}{\lambda},\qquad
       \frac{(1-\lambda)|E|-(F(b)-\min F)}{\lambda}.
\]
This proves the upper bound. If \(F(b)\le F(a)\) the two subtracted terms sum to at most \((1-\lambda)|E|\). Indeed, if a maximum precedes a minimum, the two rising portions lie in disjoint intervals and are paid by the total positive variation. If a minimum precedes a maximum, the sum is at most \(\max F-\min F\), paid by the rise between them. The union has measure at least half the sum of the two outside-E measures. This proves (3).

## 3. Transfer across a good reflection

On **all of J** fix
\[
    A=H_{1-\eta}(\{g=+1\};J),\qquad
    B=H_{1-2\eta}(\{g=-1\};J).
\]
Thus A consists of negative sites, B of positive sites, and both have measure \(O(\eta |J|)\).

For y in the test (1) choose one witnessing I. Denote its error set by U. Apart from U the reflection pairs opposite signs, so \(E=I\cap\{g=+1\}\) has measure between \(|I|/3\) and \(2|I|/3\). Consequently (3) gives at least \(\eta|I|/6\) sites in A with their positive-density witness **entirely inside I**. Drop all sites of \(U\cup H_\eta(U;I)\), whose total measure by the upper bound of §2 is at most
\[
              2|U|/\eta\le\eta |I|/128.
\]
For each remaining z the point \(2y-z\) is positive. In the witnessing interval through z at most an \(\eta\) fraction lies in U. Its reflected interval therefore has negative density strictly above \(1-2\eta\). This puts \(2y-z\) in B. We have shown
\[
                     {\cal M}(A,B)(y)>\eta/8 .
\]
Using (2) yields (1). Only the witnesses' locations depend on y. The two sets tested by (2) are global and fixed.

## 4. Centers in integer words

Let \(g:[1,n]_{\mathbb Z}\to\{-1,+1\}\) have \(o(n)\) changes between adjacent positions. Then only \(o(n)\) centers x can each admit an integer \(b_x\to\infty\) with \([x-b_x,x+b_x]\subset[1,n]\) and
\[
     \#\{1\le a\le b_x:g(x+a)=g(x-a)\}=o(b_x),                \tag{4}
\]
where both asymptotics are uniform over the tested centers.

Mark both ends of every change. Apart from \(o(n)\) centers x, every integer interval containing x has an \(o(1)\) fraction of marks, uniformly. To check this assertion for m marks choose a threshold \(\rho\to0\) slowly enough that \(m/\rho=o(n)\). At each failed center choose one interval of density greater than \(\rho\), then greedily keep disjoint intervals by decreasing size. Their triple enlargements cover the failed centers, giving \(O(m/\rho)\) of them.

Extend g constantly on each unit cell centered at its integer index, taking \(J=[1/2,n+1/2]\). For a remaining tested center x use **every** real center y in its unit cell and radius \(R=b_x\). The resulting I lies in the union of the cells for \([x-b_x,x+b_x]\). For reflection around x the number of bad unit cells inclusive of the middle one is at most twice the count in (4) plus one. Reflection around y changes the reflected coordinate by at most one. Both reflected images stay in that same union of cells, and except on endpoints their signs can differ only when the image under reflection around x is in a marked cell. Thus \(e(y,R)=o(1)\) uniformly. The good integer centers have now given real centers of total measure equal to their number. Apply (1) for each fixed \(\eta\), take the upper limit in n, and then send \(\eta\) to zero. This proves the assertion. The change bound was used in passing to full cells of real centers.

## 5. Consequence for actual ordinary menus

For a genuine ordinary body strictly below the one-defect minimum N let A consist of all its terminal prices, \(p=\max A\), and \(j(A)=|\{a:a,a+1\in A\}|\). Then
\[
                             j(A)\ge c p                       \tag{5}
\]
for an absolute positive constant c. Indeed a sequence with ratio tending to zero must have \(p\to\infty\) by the [unit theorem](spare_unit.md). The reduction in [variable reflections §§1–3](variable_reflections.md#1-what-failure-would-force) applied to \(g(t)=(-1)^t(2{\bf1}_A(t)-1)\) gives \(o(p)\) changes and (4) at a positive proportion of positions. Even the retained plain positions alone suffice. This contradicts §4. The internal dyadic tests of [variable reflections §4](variable_reflections.md#4-interior-reflection-at-all-powers) are not required.

Single-raw leads preserve the result, and the [serial argument](adjacent_prices.md#1-a-half-density-estimate-paid-by-adjacent-prices) already gives (5) for chains of at least two raws. Thus (5) holds for all true nonbare ordinary slots in that comparison class. It counts **locations** of unit changes, without assuming a jointly realizable sum of those changes. It gives neither a single linear-length integer interval nor a signed lower endpoint estimate on its own.

The [finite controls](check_reflection_halos.py) and [receipt](check_reflection_halos.txt) check both boundary terms, subcell witness widths and reflected overlaps using exact integer arithmetic. They do not verify Lacey's theorem or the graph reduction. No proof-assistant certification is claimed.
