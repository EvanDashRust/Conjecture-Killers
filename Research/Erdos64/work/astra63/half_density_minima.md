# A half-density bound with polynomial loss at the minimum-price scale

29 December 2026 UTC. Work in any [physical ordinary derivation](general_pole_geometry.md#physical-bodies-and-decomposition) below the one-defect minimum N, with no interval predicate imposed. Take
\[
             K\ge\max\{3,\ \max_C\sum_{e\in C} d_e\}
\]
an integer, using all simple logical circuits in all opened atoms and the actual slot minima. The two branches at a parallel node count as a circuit. Every raw menu has minimum at most \(K/2\) and internal gaps at most K by [minimum switching](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). This use of that proof has no V hypothesis.

For an integer menu X write \(m(X)=\max X,\ f(X)=|X|-1\) and \(d(X)=\max X-\min X\). Take X to be a **charged** menu \(1+A\) of a proper raw body in this derivation, or any nonempty arithmetic sum of such menus. Then with absolute constants,
\[
               f(X)\ \ge\ \tfrac12 m(X)
                      - C K^3\log^{C}(2K) .                      \tag{1}
\]
For a real nonbare slot the same bound holds, enlarging the absolute constant. The proof uses the [initial density estimate](unrestricted_reserve.md#4-initial-density-for-numerical-sums), the earlier additive inputs of [unrestricted pricing](no_raw_prices.md) and a new count of the price runs. The sums in this numerical argument can use copies. Every application in a physical sum uses distinct actual occurrences.

## Steps one or two in a menu with missing density

For a raw charged menu X let \(r_j=|(X+j)\setminus X|\) for \(j=1,2\). This counts the maximal strings of step j in X, including singleton strings. Their convex hulls cover at most \(2|X|\) integer sites. There are at most \(r_j-1\) intervening holes in their union of hulls, each of length at most K by the gap bound. As the charged minimum is at most \(K/2+1\),
\[
                   m(X)\le 2|X|+K(r_j+1)+1.                    \tag{2}
\]
In particular when \(f(X)\) is well below half the maximum, *either* shift by one or by two adds many new elements, even if the parities have very different sizes. The loss at the left end is why (2) is used on an individual body.

## Raising the coefficient

Use \(\gamma>0\) so that \(2d(X)-m(X)\ge\gamma m(X)\) for these menus and sums, decreasing it to be at most one. This follows from the charged margin. Every such set has a unit step. For \(F_\alpha=f-\alpha m\) start with
\[
                     F_\beta\ge-E,\qquad E=C_0K^3
\]
on every menu and sum, with fixed \(\beta>0\), by [the frontier estimate](unrestricted_reserve.md). Increase \(C_0\) as needed. We prove the same assertion at \(\alpha=\min(3\beta/2,1/2)\) with error \(C_1 E\log(2E)\). It suffices to consider \(\beta<1/2\).

Fix \(0<c_0\le\min(\gamma,\beta)/8\), independent of K. Write
\[
        T=\lceil4(K^2+2)/c_0\rceil,\quad
        A=\lceil10(E+2)/c_0\rceil,\quad
        Q=\lceil C_2 E\log(2E)\rceil
\]
with \(C_2\) sufficiently large in terms only of the fixed constants. In particular take Q so large that
\[
             Q>10K(T+5),\qquad
             \beta Q-E > 2 C_3 A\log(2A)+2.                    \tag{3}
\]
Here \(C_3\) is a constant from [the additive gain lemma](no_raw_prices.md#2-full-additive-gain-above-a-nearly-linear-threshold).

In a binary split \(Y+Z\) of a sum with \(d(Y)\ge d(Z)\), [Lev–Smeliansky as used for series addition](series_density.md#series-addition) gives
\[
 F_\alpha(Y+Z)\ge\min\{F_\alpha(Z)+(\gamma/2)m(Y),\
           F_\alpha(Y)+(2\beta-\alpha)m(Z)-2E-1\}.
\]
Thus for \(m(Z)\ge A\) we can keep one summand and gain \(c_0\) times the discarded maximum. If \(m(Z)<A\) and the combined maximum exceeds \(2Q\), then \(m(Y)>Q\) and (3) gives \(|Y|>2C_3d(Z)\log(2d(Z))\). The additive gain lemma gives \(f(Y+Z)\ge f(Y)+d(Z)\), paying at least \(c_0m(Z)\) after the slope charge. In particular a split above \(2Q\) need never incur an additive loss. This uses a uniform positive starting coefficient, independent of K.

## No loss from a small step

Suppose a proper body X has \(F_\alpha(X)<-4Q\). Take a maximizing terminal route, of at most \(K^2\) logical steps by the minimum-weight argument in [the frontier estimate](unrestricted_reserve.md#2-what-the-maximizing-choices-buy). Its chosen raw children in charged coordinates have sum Y with
\[
                m(X)=a+m(Y),\qquad f(X)\ge f(Y),\qquad
                               a\le K^2+1 .
\]
Indeed a equals one plus the number of actual units minus the number of children. With no children the entire charged maximum is below the threshold. Group the children by binary sums. At each split above \(2Q\) retain one as just proved. A stop below or at \(2Q\) would imply \(F_\alpha(X)\ge-Q-(K^2+1)\) since a negative translation only helps. Thus some actual child \(X'\) is reached, and
\[
         F_\alpha(X)\ge F_\alpha(X')+c_0\Delta-(K^2+1),
                 \qquad\Delta=m(X)-m(X')>0 .                  \tag{4}
\]
Here use \(\alpha+c_0\le1\) and the sum of the discarded maxima.

If \(\Delta>T\) we have \(F_\alpha(X)\ge F_\alpha(X')\). At a plain step the same holds since the price advances by exactly two and cardinality by at least one. At any other step with \(\Delta\le T\), (4) gives \(F_\alpha(X')<-3Q\). Therefore
\[
                 m(X')-2|X'|>6Q-2 .
\]
By (2) and (3) we have \(r_1,r_2>T\) on this very child. By [the physical maximizing-step tests](no_raw_prices.md#1-actual-menus-and-maximizing-steps), the parent contains two translates of \(X'\) at displacement one or two, using the same child in each. Their union gives \(f(X)\ge f(X')+T\), so again \(F_\alpha(X)\ge F_\alpha(X')\). This step uses neither a cheap connector nor a terminal price of prescribed parity.

The supposed violation descends to a proper child every time, impossible. This proves \(F_\alpha\ge-4Q\) on bodies. The binary calculation then proves it for all sums by descending to an individual body or to combined maximum at most \(2Q\). This argument only uses the beta estimate at the previous stage for the sum tests.

The number of coefficient increases is bounded by an absolute constant since the starting beta is fixed. At every increase the error changes from E to \(O(E\log(2E))\), with absolute constants. This proves (1). For an actual slot the shift from the sum of charged menus is at most one, so the same conclusion holds there as well.

The polynomial loss is in K. There is no assertion yet that K grows only polynomially in the opened logical circumference when raw signed excesses are unrestricted. Also density near one half does not mean that any particular price is present.
