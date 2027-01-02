# An actual crossing of controlled price between two spheres

2 January 2027 UTC. We combine [the two distance cuts](shared_initial_gap.md#2-two-opposite-spheres), [colored traces](expander_colored_prices.md#2-a-physical-carrier-with-just-two-formal-endpoints) and [the selected incidence calculation](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows). There is no premise about the maximum of an actual transverse menu. The two physical labels that will be used can vary with the test.

## 1. A finite crossing test

Let X be simple, dyadic-free and 2-connected of order \(n\le2N\), with the numerical one-defect test strictly below N. Write z for its low count. Take a connected nonempty open set W whose actual outside neighbors have been partitioned into two nonempty classes A and B. Let m be the least price of a proper A,B crossing (its open part is nonempty and wholly in W). Let \(\tau_m\) be the codimension of the cycles through length m in **X**.

Use a slope \(2\le\lambda\le 5/2\) from either of the following zero-weight applications.

* At \(\lambda=2\) use [the explicit crossing test](../../astra63/weighted_crossing.md#application-to-proper-crossings).
* At \(\lambda>2\) use the separate [multiplicative test](../../astra63/weighted_damage.md#physical-conclusion), decreasing its slope as necessary. This is a written input with the dependencies there. No numerical value for the excess over two is assumed.

For any fixed \(0<\epsilon<1/4\), if \(m\ge C_\epsilon(z+\tau_m+\ln(2n))\), then either
\[
             \boxed{\text{some proper crossing has length in }
                            [(\lambda-\epsilon)m,\ 10m]}          \tag{1}
\]
or a connected open set in W of order at least \(N-2\) occurs in the union of crossings below this interval.

## 2. The low crossing component

Suppose (1) fails. Use the union of actual paths of price at most \(a=\lceil(\lambda-\epsilon)m\rceil-1\). Take the component Z of their open parts containing the interior of one shortest crossing. Let F consist of Z and the exterior incidences of these paths at Z, using only edges in the union. Every edge of F is on a low crossing in F, since the interior of a witnessing crossing is connected.

Temporarily identify A to s and B to t on F. Keep parallel incidence records, or suppress duplicates when asking only for prices. A simple s,t path in this folded graph lifts to a proper crossing with its actual first and last labels. Hence every such path has length at most a, by the [middle-vertex argument](geodesic_rise.md#2-an-exact-union-of-cheap-paths), since \(10m>3a+2\). This includes all paths obtained by combining pieces of different low witnesses.

Let v be any Z site missing an X incidence in F. At v the parity of all F incidences vanishes on every length-\(\le m\) X cycle. Indeed, otherwise take the trace containing its mixed turn at v. This is either an internal cycle in W or a path between exterior labels with internal sites in W, possibly returning to one actual label. In the graph with both classes folded the trace is a simple cycle (possibly a parallel pair) or an s,t path. The latter is already a low crossing. For a cycle use the witnessing low path through its F edge at v. The missing edge lies on a section between consecutive visits of the folded cycle to this path. These visits are distinct by the shared edge. Substitute the section, increasing price by at most m, or exchange parallel records. The path opens to a genuine crossing with the missing edge at v. Its length is at most \(a+m\le10m\), hence at most a. The open part still contains v and thus belongs to Z, a contradiction.

Apply [the selected-row rank bound](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows) to this connected physical F. At most \(2+2\tau_m\) open sites miss incidences. Thus there are at most \(z+2+2\tau_m\) low sites in Z with the F incidences. If \(|Z|+2<N\), apply the stated crossing comparison to **F with real exterior labels**, taking \(L=n\) for all its prices. Its minimum transverse length is m. The maximum is at least
\[
                      \lambda m-O(1+z+\tau_m+\ln(2n))>a
\]
for sufficiently large \(C_\epsilon\), a contradiction. This proves the alternative in §1. We neither made a minimum-order claim on the folded graph nor charged the degrees of any lost exterior names.

## 3. Choosing one interval at arbitrary true terminals

For two vertices u,v of X at distance d, put \(f=\operatorname{dist}_X(u,\cdot)\) and \(g=\operatorname{dist}_X(v,\cdot)\). Suppose
\[
        C_\epsilon(z+\tau_m+\ln(2n))\le m\le d/1000 .
\]
Choose one of the three cut positions
\[
         i=\lfloor d/3\rfloor+4jm,\qquad j=0,1,2,\qquad
         l=d-m-i .
\]
In each trial take the component W of \(\{f>i,\ g>l\}\) containing the open middle m steps of a geodesic. Its neighbors lie on the two spheres \(f=i,\ g=l\), respectively. Indeed both coordinates are 1-Lipschitz and \(f+g\ge d\). These spheres are disjoint, and every route between them costs at least m. The selected geodesic gives equality.

If a trial fails (1), all vertices in its large Z of §2 satisfy \(i<f\le i+a<i+3m\), since each is on a low path from the first sphere. These ranges for the three i are disjoint. Three failures would use at least \(3(N-2)>2N\) sites when \(N>6\); the hypotheses exclude smaller cutoffs, by taking \(C_\epsilon\ge100\), and an infinite cutoff allows no exception. Therefore some i gives (1). For that choice fix the true first and last labels x and y. In particular
\[
    \operatorname{dist}_X(u,x)=i,\qquad \operatorname{dist}_X(y,v)=l,
         \qquad i,l\ge d/4 .
\]
No assumption that either label belongs to the originally chosen geodesic has entered.

A geodesic from u to x and one from y to v now close this section to an actual u,v path. More generally both can be replaced by arbitrary simple paths whose nonendpoint sites lie respectively in \(f<i\) and \(g<l\), using just x at \(f=i\) and just y at \(g=l\). The two closed balls are disjoint by \(i+l=d-m\); the crossing is strictly outside both except for its ends. For points of the crossing itself including x,y, use \(i+10m<d\) and \(l+10m<d\) to put them inside both open d-balls.

There is a genuine issue at the **opposite** ball for each newly priced side. A label x at \(f=i\) need not have \(g=d-i\), so an arbitrary path inside the open i-ball of x can still leave the open d-ball about v. The [two collars](two_sphere_interval.md#3-two-short-collars) address this loss. No assertion about the opposite ball follows just by concatenating the two independently obtained paths.
