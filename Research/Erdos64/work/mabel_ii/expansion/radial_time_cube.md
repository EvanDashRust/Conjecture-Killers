# Stretched exponential detour by a dyadic grid in walk time

2 January 2027 UTC. This strengthens the [finite time-and-height lemma](radial_fixed_stretch.md#2-a-finite-time-and-height-calculation). The new step is an elementary expansion argument on a finite binary cube. Neither the cube edges nor the dyadic shifts are treated as physical paths. They select two actual connectors in the original host.

## 1. Improved ratio in the physical graph

Use X and the level gap of [the fixed-stretch theorem](radial_fixed_stretch.md#1-statement), with the same exponent \(p>1\), failure budget \(B(r)\), terminal sets and log conventions. The conclusions of [the quantitative detour test](radial_detour_rate.md), including its costs for many level intervals, hold with
\[
                   \boxed{F(C)=\exp(K_0(\ln(2C))^{5/2})}              \tag{1}
\]
in place of its previous factor. Here \(K_0\) depends only on the fixed analytic inputs. For example with \(T=d/(r+B(r))\to\infty\), for each fixed \(0<\gamma<1\) we can take
\[
           \boxed{\displaystyle
                 C=\exp(c_\gamma(\ln T)^{2/5}),
                          \qquad \sum_v w(v)\le T^\gamma r .}          \tag{2}
\]
The weights hit every simple path of length at most \(Cd\) between the two whole level sets specified there. The possible saving comes from finding a dyadic across one segment of any competing route, with no bound on its speed of crossing the levels.

We prove (1) by providing constants \(A,\kappa\) in the [finite price calculation](radial_fixed_stretch.md#2-a-finite-time-and-height-calculation) with
\(\ln A+\ln(1/\kappa)=O(\ln^{5/2}(2K))\). Here is that precise finite problem. Fix any \(K\ge1,\ r\ge1\) and \(l\ge Ar\). Let F now denote a 1-Lipschitz real function on \([0,M]\), \(M\le Kl\). For at least \(l/2\) different integer labels t we have choices \(s_t,a_t,h_t\) such that
\[
         s_t\in[0,M],\qquad |F(s_t)-t|\le r,\qquad
                       |a_t-t|\le r,\qquad 0\le h_t\le r .
\]
The times \(s_t\) need not respect the order of the labels.

Some two records j,k have \(|j-k|>2r\), \(L=|a_j-a_k|\ge\kappa l\), and a power of two P satisfying
\[
                     0.4L\le P-L-|s_j-s_k|-h_j-h_k\le0.6L .            \tag{3}
\]

Choose
\[
 \begin{gathered}
  m=\left\lceil40+2\log_2(2K)\right\rceil,\quad b=2^m,\quad
                J=\left\lceil10^{10}m^{3/2}\right\rceil,\\
           \kappa=1/(100b^{J+1}),\qquad A=10^8 b^{J+2}.
 \end{gathered}
\]
The asserted logarithmic dependence follows. Suppose (3) fails, including its separation requirements.

## 2. A cube estimate

In the graph on the binary strings of length m, adjacent when differing in one bit, any set of density x has external vertex boundary of density at least
\[
                             x(1-x)/\sqrt m .                         \tag{4}
\]
For \(m=1\) this is immediate. Split at the last bit with densities y and z, so \(x=(y+z)/2\). The two within-half estimates give the lower bound
\[
           \frac{x(1-x)-(y-z)^2/4}{\sqrt{m-1}} .
\]
This suffices if \((y-z)^2\le 2x(1-x)/m\), since \(1-1/(2m)\ge\sqrt{1-1/m}\). Otherwise the last-bit matching supplies at least \(|y-z|/2\) in total density, also sufficient. This proves (4) by induction.

## 3. Removing the times of large empty gaps

Let T be the least power of two at least M, extending F constantly to T. Then
\[
                   l/3\le M\le T\le2Kl,
\]
since the integer t labels lie in a range of length at most \(M+2r\). Divide \([0,T]\) successively into b equal child intervals per parent, through depth J. Assign boundary times to the interval on their right, except at T. Every interval length is a power of two at least \(g_*=T/b^J\). In particular
\[
                 r+\kappa l\le g_*/100,\qquad g_*\ge100 .
\]
For any interval I let \(N_I\) be its count of records and \(\rho_I=N_I/|I|\). The count of different labels always gives \(\rho_I\le1+(2r+1)/|I|\le2\).

Consider a parent with \(\rho_I\ge1/(8K)\), writing g for its child length. Number the children from 0 to \(b-1\), using their m binary digits. Call a child empty if it has no time record. For each maximal consecutive run of j empty children declare bad all children whose centers are at distance at most \(1000jg\) from that run, including the run itself. At most 2003 times the total number of empty children are bad. All other children are good.

The heights F at centers of two good children joined by a cube edge differ by at most \(260g\). Indeed order their centers \(x<y\). Their time gap P is a positive integral power of two since the indices differ in a single bit and g is such a power. Choose \(s\in[x,y]\) by continuity with
\[
                 s-x+1.5|F(s)-F(x)|=P .
\]
Write \(D=|F(s)-F(x)|\). Suppose there are two available records with times within u of x and s respectively. If \(D\ge100(u+r+\kappa l)\), the two records meet (3). In fact their position difference L is within \(2u+4r\) of D, their different labels are more than \(2r\) apart, and
\[
              \left|P-1.5L-|s_j-s_k|-h_j-h_k\right|
                                      \le5u+8r<0.1L.
\]
The records cannot coincide in this range of D. Consequently \(D<100(u+r+\kappa l)\).

We may use \(u=g\) when s is in an occupied child. Then \(|F(y)-F(x)|\le2.5D\le260g\), as asserted. Otherwise s belongs to a run of j empty children. Since the parent is not empty, an adjacent occupied child exists on at least one side. We can use \(u=(j+1)g\), giving \(D\le 300jg\). But \(y-s=1.5D\le450jg\) would put y in the bad dilation of the run. This proves the claim. In particular a single dyadic jump from an occupied time may be obstructed by a large hole, but all the offending **upper centers** are removed by the very same dilations.

## 4. Concentration or an entropy gain

Let \(p_i=N_{I_i}/N_I\) for the children of this parent, and put
\[
           L_I=\sum_{i:p_i>0}p_i\ln(bp_i).
\]
This is nonnegative by convexity. We claim
\[
                              L_I\ge10^{-8}/\sqrt m .                  \tag{5}
\]
If a fraction \(a\ge10^{-8}/\sqrt m\) are empty, then \(L_I\ge-\ln(1-a)\ge a\), again by convexity. Otherwise fewer than \(3\cdot10^{-5} b/\sqrt m\) children are bad.

In the latter case at least \(0.9b\) good centers have their heights in one interval of length \(10^5\sqrt m\,g\). To see this, sort the good centers by height. Remove the \(\lceil b/32\rceil\) highest and lowest for this comparison, leaving more than \(0.9b\). If the remaining height range exceeds the claimed length, it contains at least \(330\sqrt m\) disjoint half-open strips of height \(300g\). For one such strip at most \(b/(330\sqrt m)\) good centers have height there. Take the set of good centers strictly below the strip, including no bad centers. Its density in the entire cube is between \(1/32\) and \(31/32\). Its external boundary is contained in the bad centers and the good ones of this strip by §3. This contradicts (4).

All records in those \(0.9b\) or more good cells have labels in an interval of length at most \(10^5\sqrt m\,g+g+2r\). Their number is at most \(2\cdot10^5\sqrt m\,g\), less than \(N_I/10\) since \(N_I\ge bg/(8K)\) and \(b=2^m>16\cdot10^6K\sqrt m\) by choice of m. Thus a fraction at most \(1/10\) of the cells carries probability at least \(9/10\). Convexity on that sublist and its complement gives \(L_I\ge (8/10)\ln 9\), proving (5).

At each depth consider the potential
\[
                         \sum_I N_I\ln(\rho_I/\rho_0),
\]
omitting empty cells and using the whole-interval density \(\rho_0\). The increment at a subdivision is exactly \(\sum_I N_I L_I\) over nonempty parents. Write N for the total number of records. Parents below density \(1/(8K)\) have total count at most \(T/(8K)\le l/4\le N/2\). Formula (5) therefore gives a gain at least \(10^{-8}N/(2\sqrt m)\) at every one of J steps. Yet \(\rho_0\ge1/(4K)\), so the whole potential is at most \(N\ln(8K)\), and starts at zero. This contradicts the choice of J. The finite calculation (3) is proved.

## 5. Returning to physical prices

Use (3) in [the last-visit argument](radial_fixed_stretch.md#4-last-visits-to-the-intermediate-levels) at \(K=20C\). These new constants still have \(\kappa A>10^4\). The two records still choose **one** physical simple cycle with a geodesic portion of length \(L\ge\kappa l\). The required increase is between \(0.4L\) and \(0.6L\), so [the independent interval payment](radial_fixed_stretch.md#5-closing-one-genuine-cycle) applies unchanged. As in [the constant calculation](radial_detour_rate.md#1-constants-and-a-growing-price-ratio), the factor in the fractional cut is bounded by a fixed multiple of \(A+\kappa^{-1}+1\). This proves (1)–(2).

Thus for instance at a true 2-connected minimum, fixed \(b_0>1/3\), and gap \(d\asymp n^{b_0}\), all costs through
\[
                       d\,\exp(c(\ln n)^{2/5})
\]
are hit by a single weight assignment of total at most \(n^\rho\), for any fixed \(\rho>(1-b_0)/2\) (take \(\rho<b_0\) when seeking a sublinear charge). Use [the difference-count iteration](price_difference_seed.md#3-iteration-consequence) at \(p<2\) close enough to two, then use \(r=\lceil n^{\rho'}\rceil\) with \((1-b_0)/p<\rho'<\min(\rho,b_0)\). The allowed c depends on the power margins and fixed inputs. In the [two-sided volume test](radial_detour_rate.md#4-a-quantitative-demand-on-ordinary-expansion), (6) improves under its same strict power comparisons to
\[
                      \alpha(X)\ll d^{-p_0}
                                     \exp(-c'(\ln n)^{2/5}).
\]
This last formula needs **both** bank populations of linear order and the stated bounds on the powers. At \(p_0=1\) it needs no additional disjoint-path power. A small separator need not put its two large sides at a large ordinary graph distance.

The same constants can also be used for the time-and-height request on [a fixed path support](expander_route_support.md#3-an-avoided-interval) at its specified scales, since (3) uses no geometry other than the Lipschitz condition and the indicator records. The proof does not establish a positive fixed power of n in the allowed stretch.

[Finite controls](radial_stretch_check.py) and [receipt](radial_stretch_check.txt) cover 65,812 exact cube subsets, 7,000 induction and 5,994 dyadic rounding inequalities, 16,857 trimmed contacts, 1,044 simple connector cycles and the additive-slack state graphs. Run `python -B radial_stretch_check.py` with NetworkX. These are controls on the finite interfaces, without assuming the fixtures are minima.
