# A strict capacity inequality for reflected interval tests

29 December 2026 UTC. A continuous counting lemma and an exact rational certificate for a scalar inequality. The constant is strictly smaller than \(\ln 2\), where \(\ln\) denotes natural logarithm. The [application to a repeated hub](charged_hub_fan.md) uses this strictness.

## The estimate

Let B and R be disjoint finite unions of intervals in a common real interval of length H. A test \((x,t)\), \(t>0\), is covered if some \(q>0\) satisfies
\[
           x-[q,2q]\subseteq B,\qquad x+[q,2q]\subseteq R,
                       \qquad q\le t\le 2q .
\]
Longer intervals with multiplicative ratio at least two also qualify, provided t lies in that interval of radii: choose a subinterval of ratio two containing t. Then
\[
                 \iint_{\rm covered} dx\,dt/t
                 \ \le\ (171/250)\,H
                 \ <\ (\ln 2)\,H\quad(H>0).                    \tag{1}
\]
We can enlarge each monochromatic component to its closure when computing this upper bound separately per pair.

Take one B component of length l, followed by an R component of length r, with gap g between them. Write \(F(l,r,g)\) for the measure of their possible tests. It is homogeneous of degree one and symmetric in l,r by reflection. Split \(g=x+y\) where x counts the total length of intervening **R components** and y is everything else in the gap. The scalar estimate below is
\[
        F(l,r,x+y)\le
          l\big(h(x/l)-h((x+r)/l)\big)
          +r\big(h(y/r)-h((y+l)/r)\big).                        \tag{2}
\]
Here h is decreasing, nonnegative, and \(h(0)=171/250\). Runs of length zero are ignored. With the B component fixed, x increases by the entire length of each R component upon passing it to the next one. Thus the first charges telescope to at most \(l h(0)\). With an R component fixed, as earlier B components are taken in reverse order, y increases by at least the length of the B component just passed. The second charges add to at most \(r h(0)\). Summation proves (1).

## Computing a single pair

By scaling and reflection take \(l=1,\ 0<r\le1\). Write the B interval as \([-1,0]\), the R interval as \([g,g+r]\). At center s put
\[
                  m=\max(s,g-s),\qquad
                  M=\min(1+s,g+r-s).
\]
Feasibility requires \(m\le q\le M/2\). If \(2m\le M\), all \(t\in[m,M]\) are possible and the log measure is \(\ln(M/m)\). The isolated value \(m=0\) is irrelevant. This requires \(0\le g\le 2r\). Splitting at \(s=g/2\), on the right \(m=s,\ M=g+r-m\); on the left \(m=g-s,\ M=\min(r+m,1+g-m)\).

Let
\[
         H_3=\ln 3-\tfrac23\ln 2,\qquad
         X(u)=u\ln u,\quad X(0)=0 .
\]
The right-hand integral, for \(g/2\le m\le(g+r)/3\), equals
\[
             (g+r)H_3-X(g+r)+X(g/2)+X(r+g/2).
\]
On the left, using only \(M=r+m\) and integrating from \(g/2\) to r gives \(2r\ln 2+X(r)-X(r+g/2)+X(g/2)\). Hence with this relaxation the total is
\[
             F_0=(2r-g)\ln 2+(r+g)H_3
                                 +X(r)+X(g)-X(r+g).
\]
If \(1+g\ge3r\) the relaxation is exact. Otherwise, on the left side the switch to \(M=1+g-m\) happens at \(m=(1+g-r)/2\), and the integral ends at \((1+g)/3\). Subtracting the corrected integral gives
\[
 \begin{split}
       F(1,r,g)&=F_0-r\,\delta((1+g)/r),\\
       \delta(u)&=
        \begin{cases}
            2\ln 2+X(u)-H_3 u-(1+u)\ln((1+u)/2),&0<u<3,\\
            0,&u\ge3 .
        \end{cases}
 \end{split}                                                     \tag{3}
\]
Indeed \(\delta(3)=0\), the interior second derivative is \(1/(u(1+u))\), and the left derivative at three is \(\ln(3/2)-H_3<0\). Thus \(\delta\) is convex. The function \(F_0\) is convex jointly in \(r,g\ge0\) by the perspective of \(X(z)-X(1+z)\), whose second derivative is positive at \(z>0\). In particular the first case of (3) is a difference of two convex functions.

## Finite scalar verification

Use the following rational h, linear between listed knots and zero above one.

| argument | 0 | .3 | .4 | .5 | .6 | .7 | .8 | .9 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| \(1000h\) | 684 | 247 | 193 | 149 | 112 | 79 | 51 | 25 | 0 |

For fixed \(0<r\le1\), the desired right side in (2) is \(h(x)-h(x+r)+r h(y/r)\), since \(h((y+1)/r)=0\). In the triangle \(x,y\ge0,\ x+y\le2r\) split at all the h knots in x, \(x+r\), \(y/r\), and at \(1+x+y=3r\). On each resulting polygon F is convex as a function of \(g=x+y\). For \(1+g\ge3r\) this was proved for \(F_0\); for \(1+g<3r\) its second derivative is
\[
      \frac1g-\frac1{g+r}-\frac1{1+g}+\frac1{1+r+g}>0 .
\]
Thus it suffices to check vertices, by continuity at zero. At \(x+y=2r\) the left side is zero. All other vertices must be among these lines in r, with c,d ranging over the knots:
\[
\begin{array}{ll}
   x=c\ \text{or}\ c-r, & y=dr,\\
   x=c\ \text{or}\ c-r, & y=3r-1-x,\\
   y=dr, & x=3r-1-y.
\end{array}
\]

The [certificate](check_cone_capacity.py) checks these 189 lines, subdividing \(0\le r\le1\) at feasibility, knot and formula boundaries. It also checks every feasible dividing point directly, including any isolated point.

On each tested interval use \(F_0\) as a convex upper bound when \(\delta=0\). Else use the tangent lower bound on its subtracted term
\[
       r\,\delta((1+g)/r)
         \ge r\big[2\ln 2-\ln((1+u)/2)\big]
                 +(1+g)\big[\ln(2u/(1+u))-H_3\big]
\]
for \(u=(1+g)/r\) evaluated at the midpoint. At an endpoint \(r=1,\ g=2\) use the left tangent at \(u=3\). Subtraction of an affine function leaves a convex upper bound on F. The right side of (2) is affine on the tested interval, so exact endpoint checks suffice. Bisect whenever this certificate is too weak, with a hard depth limit in the verifier. The [receipt](check_cone_capacity.txt) gives 853 subinterval certificates, maximum bisection depth three.

All arguments in the tests are rational. For \(1\le v\le2\) bound the natural logarithm by its first 25 terms
\[
         2\sum_{j=0}^{24}\frac{q^{2j+1}}{2j+1},
                   \qquad q=(v-1)/(v+1),
\]
rounding down each term individually at scale \(10^{18}\). The omitted tail is below \(3/3^{51}<10^{-18}\), so 26 units at that scale cover both truncation and rounding. Range reduction by powers of two includes the rounding error of \(\ln 2\) with the correct sign. Thus the inequality is computer-assisted by finite rational enclosures, with no floating-point predicate or proof-assistant verification. This proves (2) and the estimate.
