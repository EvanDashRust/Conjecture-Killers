# How much of a path can be covered by the tips of short jumps?

2 January 2027 UTC. A continuous two-coordinate problem measures the largest possible gap between ordinary physical prices. It isolates the consequence of reversing a real subpath, including the case of coincident jump destinations. The [transfer](jump_prices.md) uses the answer only on a least high path. The lemma itself is elementary and independent of the order comparison.

## 1. Cover lemma

Let \(S\) be a nonempty compact set of pairs
\[
                  0\le x,\qquad x+1\le y\le L .
\]
For all its pairs impose the reversal condition
\[
          x<x',\ y<y' \quad\Longrightarrow\quad
                        x'+y'-x-y\ge1.                         \tag{1}
\]
Overlaps at equal coordinates are unrestricted. Let W be the union of the two coordinate projections. Then

* If W covers \([0,L]\), we have **\(L\ge3\)**.
* If W covers just \([0,1]\) and \([L-1,L]\), we still have **\(L\ge5/2\)**.

Both bounds are sharp for this lemma. In particular the first assertion has no assumption that a particular matching of coordinates exists.

## 2. The two end intervals

Since W misses the open interval \((L-1,1)\) when \(L<2\), suppose \(2\le L<3\). Use shifted coordinates \((x,z)=(x,y-1)\), and put
\[
          D=L-2,\qquad T=1+D,\qquad 0\le x\le z\le T .
\]
Write X and Z for these projections. They contain \([0,1]\) and \([D,T]\), respectively. Indeed a position strictly below one has to be a first coordinate, a position above \(T\) must be a second coordinate before shifting, and both sets are closed. The displacement rule (1) is unchanged.
Every point with \(x>D\) has \(z\ge1\). To see this take any such first coordinate \(x_0<1\) and subdivide \([x_0,1]\) by steps strictly below \(x_0-D\). Starting at any witness and using arbitrary witnesses at succeeding subdivision sites, z cannot increase. Its possible increase is at most \(T-x_0\), so even together with a step it cannot reach one. At the final site \(z\ge1\), proving the claim back at \(x_0\). For \(x\ge1\) the claim is automatic.

Set
\[
             c=\sup\{x:z<1\}\le D,\qquad
             d=\inf\{z:x>D\}\ge1 .
\]
Both defining lists are nonempty by the end coverage. By compactness there are limiting witnesses
\[
                 P=(c,l),\quad c\le l\le D,\qquad
                 R=(h,d),\quad 1\le h\le d.                    \tag{2}
\]
For the upper bound on l, take witnesses with \(z<1\) and first coordinate tending to c. Compare with first coordinates tending to c strictly from above, whose heights are at least one. By (1) the limiting lower height is at most \(T-1=D\). For the lower bound on h compare the witnesses with \(x>D\) and heights tending to d to heights tending to d strictly from below. The latter have \(x\le D\), giving a difference of at least one in the limiting first coordinates. Both comparison lists exist since \(c<1\) and \(d>D\).
There is **no** point with \(x>c,\ z<d\). Such a point would have \(x\le D,\ z\ge1\) by definition. It lies strictly above in both coordinates any witness with \(z\) tending to one from below, since that witness has \(x\le c\). It lies strictly below any witness with x tending to D from above, since that witness has \(z\ge d\). By (1) the limiting coordinate-sum difference must be at least two. Its upper bound is \(D+T-1=2D<2\).

Now compare witnesses at heights tending to d strictly from below with first coordinates tending to c strictly from above. By the preceding exclusion the first list has \(x\le c\), and the second \(z\ge d\). Thus
\[
                   c+T-d\ge1,\qquad c\ge d-D .
\]
Since \(d\ge1,\ c\le D\), this requires \(D\ge1/2\). This proves the second assertion.

## 3. The covered middle

Put \(e=d-1\). Then \(0\le e<c\le D\), with \(c-e\ge1-D\). For every \(t\in(e,c)\), if the original projections cover \(1+t\) then at least one of the following holds:
\[
                 t\in Z,\qquad 1+t\in X .
\]
The former is impossible sufficiently near c. A witness \((x,t)\) is strictly below P in both coordinates and the sum difference is at most \(c+D-t<1\). The latter is impossible sufficiently near e. A witness \((1+t,z)\) is strictly above R in both coordinates and the sum difference is at most \(t-e+D<1\).
For coverage throughout this interval, the two relatively closed sets must therefore meet at some t. The corresponding witnesses give a strictly increasing chain
\[
                         (x,t)<P<R<(1+t,z)
\]
in both coordinates. But the total increase in coordinate sum is at most \(1+T=L<3\), contrary to the three payments of one in (1). This proves the first assertion.

## 4. Sharp sets for the projection test

In the original coordinates take at \(L=3\)
\[
 \{(0,y):1\le y\le2\}
 \ \cup\ \{(x,3):0\le x\le1\}
 \ \cup\ \{(1,y):2\le y\le3\}.
\]
The first and second families compare at vertical cost at least one, the first and third at horizontal cost one. There is no strict comparison between the second and third. All positions are covered.

For \(L=5/2\) take
\[
          (x,2-x),\qquad (x+1/2,5/2-x)
                          \quad(0\le x\le1/2).
\]
Each family is an antichain, and between families each strict comparison costs exactly one. The ends are covered. These examples concern tip coordinates. They need not represent any dyadic-free graph or obey a multi-ear shortening test.
