# How much of a minimum exchange must remain frozen

2 January 2027 UTC. This applies [the fixed-pair factor-two bound](radial_same_pair.md#1-one-genuine-pair-at-factor-two) to a *partially released* crossing exchange. It gives a lower bound on actual shared strip length at arbitrary degrees and a second, simultaneous bound on lost sites at the still frozen ends. It needs no order-power estimate.

## 1. A fact about any through path

Let G be simple and dyadic-free, of order strictly below the one-defect cutoff N. Use any two connected terminals s,t, consecutive simple prices \(a<b\), gap \(g=b-a\), and \(W=P-b\) at the maximum P. Write z for the number of sites of degree below three, **excluding** the two terminals.

Suppose v on a real high terminal path is on no low one, using low for prices at most a and high for prices at least b. Let Z be its component off the union of low paths. Let \(z_Z\) count only the low sites of G inside Z. Then
\[
                     \boxed{g-W\le8+3z_Z.}                     \tag{1}
\]
There is no connectivity requirement beyond the paths under discussion. Indeed the chosen high path enters and leaves Z at **two different contacts**. All Z degrees are retained in the test of Z with its actual incidences to the low union. The [two-approach proof](radial_label_spine.md#5-an-actual-gap-gives-the-required-separation) works for each pair of contacts separately and needs no completion. Every proper passage extends using that pair's same approaches of combined length at most a. All extended prices are high, so the proper minimum is at least g and each pair's total width is at most W. The fixed-pair comparison proves (1).

In particular at \(g>W+8+3z\), every site on any through path lies on some low path. The same is true of every through edge. For an edge with both ends in the low union the same two-approach proof gives a simple path of price at most \(a+1<b\) when inserting the edge itself. If one approach uses the edge then its two ends would have to occur on the same approach, impossible. This is an individual coverage assertion. One low path need not cover several designated sites.

## 2. Releasing two inner substrips

Use [the minimum-perimeter crossing](radial_exchange.md#1-the-physical-exchange-and-its-price-threshold). Its active contacts are x,y, the two internally disjoint tracks have lengths \(\ell<L\), and the shared external strips have lengths \(c_x,c_y\), from s to x and y to t respectively. Set
\[
              c=c_x+c_y,\qquad B=c+L,\qquad H_0=B-a\ge g .
\]
The perimeter is M. In the graph with the fixed exterior vertices removed, distances on the active cycle C are its circular distances. Also a first approach from C to an exterior strip at distance j along that strip from x, respectively y, pays at least the circular distance to x, respectively y, minus j. This follows from [Vivian 824 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/05addd59/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-824.md), splitting first at the last C contact and using relative isometry up to it. These are geometric consequences of minimum M alone.

Choose integers \(0\le r_x\le c_x,\ 0\le r_y\le c_y\), \(r=r_x+r_y\). Release the portions of these lengths adjacent to x,y. Thus the new terminals are the two outer ends of the released parts, possibly x or y themselves. Delete the remaining exterior strips excluding the two new terminals. Call the deleted set F. It has exactly \(c-r\) sites. All paths in the new graph between its indicated terminals lift to original simple paths with unchanged price shift \(c-r\). Both old tracks still extend in this graph.

Suppose
\[
                    2r+(|r_x-r_y|-\ell)_++1<H_0 .              \tag{2}
\]
There is a site on the longer track on no low path between the new terminals, with low meaning price at most \(a-c+r\). Indeed assume \(r_x\ge r_y\) by orienting the tracks, and take the site at coordinate
\[
                    j=\left\lfloor
                     \frac{L+\min(\ell,r_x-r_y)}2
                              \right\rfloor
\]
from x on the long track. Its circular distances to x,y are \(j,L-j\), since \(2j\le L+\ell\) and \(2j\ge L-1\). Any path from this site to either new terminal must reach x or y or a released strip site. Its cost up to the first such visit is at least
\[
                         \min(j-r_x,L-j-r_y)
\]
by the strip approach inequality. Thus a path between the new terminals through this site has length at least
\[
                   L-r-(|r_x-r_y|-\ell)_+-1>a-c+r ,
\]
where the last comparison is exactly (2). The site is still on the given high route and is internal by this inequality.

## 3. The simultaneous price and star charges

Take the greatest new price at most \(a-c+r\) and the least at least \(b-c+r\). They form an actual adjacent pair of gap at least g and headroom at most W. Apply (1) to the component Z of the missing site of §2 off all new low paths. At least
\[
                      \boxed{ (g-W-8)/3-z }                     \tag{3}
\]
sites **of that component itself** have lost a neighbor in the still deleted F. The old terminals are either deleted or new terminals. They never count as sites of Z. Each site that has fallen below degree three from its originally full degree has necessarily lost a neighbor in F.

In particular, whenever \(g>W+8+3z\) the full release is impossible in (2). Therefore
\[
       \boxed{2c+(|c_x-c_y|-\ell)_++1\ge B-a,\qquad
                                     3c\ge g-1 .}              \tag{4}
\]
If the two strips are balanced to within \(\ell\), one gets \(2c\ge g-1\). These bounds on strip **length** have no maximum-degree assumption.

For the additional charge let k be the number of nonempty deleted strips, at most two. Their internal edges number at least \(|F|-k\), and at least k edges lead to the retained new terminals rather than into Z. The actual usable incidences from F to Z are therefore at most
\[
                  k+\sum_{u\in F}(\deg_G(u)-2).
\]
Use (3) to obtain
\[
            g-W\le8+3z+3k+3\sum_{u\in F}(\deg_G(u)-2)           \tag{5}
\]
at every release satisfying (2). At \(g>W+8+3z\) one may release **any** total \(r=\lfloor(g-2)/3\rfloor\) split within the available lengths, by (4) and \(3r+1<g\). For maximum degree \(d\ge3\) this yields, for example,
\[
          c\ge\left\lfloor(g-2)/3\right\rfloor+
                   \frac{(g-W-14-3z)_+}{3(d-2)} .
\]
The first term is a metric exclusion. The second is a separate payment on the sites beyond those already released. High degrees may reduce only the latter term in this calculation.

If two releases are ordered by inclusion, each old low path extends along the newly released strips, so the low vertex sets are nested. In particular every Z in (3) is contained in a component off the original low set of the fully frozen test. All restored positions themselves lie on a low path. This does not assert independent spending for several incomparable releases.

The unrestricted residual case can retain both a long common exterior and enough original incidences far from the active contacts. Even at a top gap these bounds give no upper limit on the original receiver order.

[Control](radial_release_check.py) and [receipt](radial_release_check.txt) inspect 11,492 actual released states, 3,832 protected components and 181 tests with strip imbalance exceeding the short track. They enumerate true terminal paths in each residual graph and compare the orientated distance, reachability and incidence bills. The synthetic hosts may have dyadic cycles. Run `python -B radial_release_check.py`.
