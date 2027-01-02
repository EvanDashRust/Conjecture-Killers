# The short crossing has a uniform metric cost

2 January 2027 UTC. In the [collapsed interval](metric_jump_core.md) we improve the cost of switching from one end of an isolated pair to the other. We use the genuine exterior crossing of the two rails and a shortest path after forbidding the ordinary exterior. Its length in the middle is controlled by the **ambient** bisection test. The parts paid near the two ends in this calculation do not count toward the number of switches.

## 1. Input and output

Let g tend to infinity, \(1\le T=o(g)\). In a simple graph X assume that for a geodesic and any other simple path with the same ends each geodesic site has X-distance at most T from the path. Let P be a simple path of length \(O(g)\) immediately above a gap of size g in the ordinary or specified-edge test, with the same compact limit convention as in [the gap selection](metric_jump_core.md#1-what-survives-inside-one-relative-gap). Choose one isolated closed pair A and B as in [the rail statement](metric_jump_core.md#4-a-short-crossing-on-an-isolated-pair). Read A forward from left to right and B backward, so the pair is increasing in these coordinates. Their coordinate starts are called the outer ends, their finishes the inner ends. The sum of the two limiting rail lengths is below \(1/5\).

In particular there is an actual jump E of price \(o(g)\) from a P position between the two rails to one on a flank of P outside both rails. Both tips are a fixed positive normalized distance from the rails. We need the earlier short route, of cost \(o(g)\), meeting P only on the two rails, from near the outer ends to near the inner ends. All closeness assertions here concern the scaled coordinates.
We claim there is such a route W with
\[
                          \boxed{|E(W)|\le 20(T+1).}           \tag{1}
\]
The approach errors at both ends may still be \(o(g)\). Hence in [the ordered conversion](../../astra63/corridor_conversion.md#1-ordering-the-switches) we can take \(O(T)\) real rungs, adding at most \(o(g)\) fixed steps at the end portions on the rails. The estimate will be applied with \(T=O(z+\Psi_0(n))\) or \(O_c(z+n^c)\) by [metric damage](metric_damage.md#4-application-to-damage).

## 2. The two forbidden ends

Take a sufficiently small fixed \(\delta>0\). Let U consist of the first \(\delta g\) sites on each of the two rails, and V of the last \(\delta g\) on each, rounding as needed. No contact in the limiting relation goes between the two closed collars if \(\delta\) is sufficiently small. Otherwise a limit of such contacts would be between opposite corners or span a single rail. The former contradicts monotonicity and the presence of an interior pair, the latter the minimum jump span.

Choose two further actual jumps of cost \(o(g)\), one between the two U portions and one between the two V portions, whose ends tend to the corresponding paired ends. This uses the inside approximations at both ends and diagonalization. Write D for the forbidden set consisting of

* all sites of P outside the two closed rails,
* the open parts of E and of these two additional jumps.

All of U and V lie in one component of \(X[D\cup U\cup V]\). Indeed the P arc between the rails joins the V portions, E joins this middle to one of the outer flanks and the extra U jump connects the other flank. The extra connector at U matters since E alone need not reach both outer rails. Connections here are used only for a physical path in the metric test.

Here is the useful separation. A site of either rail outside U and V cannot reach D at cost \(o(g)\) while avoiding \(U\cup V\). Otherwise stop at the first hit of D and use the portion after the last preceding rail visit. If the first hit is on P, this gives a shortcut with limiting tips in a rail interior and in the closed exterior of the open rails. The tips are positively separated since the last rail site is outside both fixed collars. If the first hit is inside an added jump, continue on that jump to one end and erase loops. This gives the same contradiction, since its end tends to a point outside both rail interiors. Both arguments use isolation, including the absence of interior-to-boundary contacts. The original forbidden edge could not have been used before reaching D.

## 3. A central geodesic in X

Trim the available \(o(g)\)-route from its last U visit before first reaching V through that V visit. There is an internal rail hit. Otherwise a single leg connects the collars at cost \(o(g)\), contrary to §2. Every interior point can reach the interior hit along the route avoiding the collars. The separation just proved thus shows that the whole trimmed route misses D.

Take W shortest between U and V in \(X-D\). Write w for its cost, \(w=o(g)\). It misses both collars internally, has an internal rail visit by the same argument, and every interior point can reach that visit off U and V at cost \(o(g)\). In particular no interior point can reach D off the collars at cost at most w. For the point at time i, its X-distance to the union \(D\cup U\cup V\) is therefore
\[
                              \min(i,w-i).                       \tag{2}
\]
In fact a shorter path could not meet D before a collar, and then would improve W within the deletion.
For \(w>20\), take the subpath with index range
\[
                      \lceil 3w/8\rceil\le i\le\lfloor5w/8\rfloor .
\]
It is geodesic in X. Any shortcut has price less than \(w/4\) and stays off D by (2), impossible by shortestness of W in that deletion. Connect its ends the other way round, using the W flanks and a simple route inside \(D\cup U\cup V\) from §2. This is a simple path since W has no internal visits to that set. The middle W site is at X-distance at least \(w/8-2\) from this whole route. This follows from (2), since distance to a vertex set is 1-Lipschitz and drops by at least that much from the middle to every point of the return. The assumed metric property gives (1). The two units cover rounding of both the middle site and the quarter endpoints. The [finite fixtures](metric_jump_check.txt) detect failure with just one unit.

All this holds for each sufficiently small **fixed** collar width \(\delta\). The uniform number in (1) does not depend on it. Diagonalizing to \(\delta\downarrow0\) slowly gives (1) with the required approach errors, since the first and last sites of W lie in the selected collars. This proof needs neither an estimate on the length of an arbitrary longitudinal path nor a cap on the order behind either rail. [The next step](metric_jump_bands.md) uses the resulting number of switches.
