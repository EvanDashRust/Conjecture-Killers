# A two-terminal margin with missing degree

Assume the [ordinary margin](ordinary_margin.md), the interval estimates of [pole transport](pole_transport.md) and [disjoint steps](geodesic_poles.md), and the two extensions in [damaged intervals](damaged_fourport.md) and [larger ends](damaged_ends.md). These are written mathematical dependencies, including indirect computational ones. This is not a formal verification.

**Claim.** There are absolute \(\delta>0\) and K such that any finite simple dyadic-free 2-connected graph X of order below N, with arbitrary distinct terminals s,t and z further bivalents, has
\[
                      b\ge(2+\delta)d-Kz .
\]
Here b and d are the maximum and minimum actual lengths of simple s,t paths. For connected graphs with arbitrary terminal degrees the same statement holds after increasing K and counting the total deficit k of [site deficit](site_deficit.md) in place of z.

Choose \(\lambda=2+\delta\) with \(\delta\) positive and sufficiently small. In particular each undamaged nonbridge block of the class has \(b-\lambda d\ge5/2\), by a convex combination of the ordinary margin and [the three-edge estimate](full_third.md). All estimates below are uniform for \(\delta\) sufficiently small and K sufficiently large. Minimize the order and then the number of edges of a 2-connected violation. Necessarily \(z\ge1\).

On every strictly smaller private piece with j internal bivalents and extrema m,B, the private calculation in damaged_fourport.md gives
\[
                       B\ge\lambda m-(K+4)j-2 .                \tag{1}
\]
For a nonbare ordinary piece \(B+1-\lambda m\ge1\); with \(j>0\) one has \(B+1-\lambda m\ge-(K+4)j\). Indeed if there are u undamaged and v damaged nonbridge blocks with total internal bivalent count J, and h bivalent junctions between successive bridges, at most \(u+v+1+h\) bridges occur and \(J+h\le j,\ v\le J\). The piece has no off-chain component by the one-deletion test after completing it by the end edge. Thus
\[
 B+1-\lambda m\ge (5/2-1-\delta)u-KJ-(1+\delta)(v+h)-\delta .
\]
Its nonbridge blocks are strictly smaller 2-connected tests with their actual chain ends. In particular an arm at a high terminal may use more than one edge there. With j zero the same argument using a slightly larger slope also gives (b) of damaged_ends.md.

## Cases outside the disjoint-mark chain

An edge st would force \(\lambda d-Kz<0\), impossible. When deletion of s,t disconnects X, choose a component with at most z/2 internal bivalents. Both terminals meet it by 2-connectivity. With these contacts it is a proper private piece, since deleting any one vertex leaves every component meeting a surviving contact by the same deletion in X. Its maximum is at most b and minimum at least d. Apply (1), contradicting a violation for sufficiently large K.

Otherwise use the [arm pruning](core_detour.md#core-and-arms). This uses only 2-connectivity and connected terminal deletion. It leaves two mark sets with at least two marks each, distinct private arm interiors and every component after deleting one core site meeting both surviving mark sets. For the initial and final arms with minima \(a_i,b_j\) put
\[
 e_i=(K+4)z_i+2,\quad e_j=(K+4)z_j+2,\quad Z_{ij}=d-a_i-b_j ,
\]
using the separate arm damage counts. A simple core route of length h between those marks, including a trivial route at coincidence, satisfies
\[
            Z_{ij}\le h < \lambda Z_{ij}-Kz+e_i+e_j .        \tag{2}
\]
The two bounds use the arm minima and maxima respectively, extending separately at the two ends. Any four distinct arm charges total at most \((K+4)z+8\).

* At two common marks the diagonal Z values are nonpositive, so the two crossed upper bounds contradict nonnegative lengths by equality of the sums of Z.
* At a unique common mark x take marks i,j on opposite sides and core orders x,i,j and x,j,i by [the one-spare argument](spare_detour.md#pruning-and-the-common-marks). In a leaf interior off x use both surviving marks and the orders from its junction, and in a single nonbridge block use two-fans. Put \(p=Z_{ix}, r=Z_{xj}, m=Z_{ij}, \epsilon=-Z_{xx}\ge0\), so \(p+r=m-\epsilon\). The two route lengths are bounded above in sum by \(\lambda(p+r)-Kz+4z+8\), so \(p+r>0\). Their sum is at least \(2m+p+r\), applying the lower estimates separately to the initial and final legs of both. This is at least \(3(p+r)\), impossible since \(\lambda<3\). These are two separate routes with four distinct arms charged once apiece in the upper comparisons.
* At a cut of the disjoint-mark core or in the absence of an interior separating pair, choose four marks and complementary charts as in [the same proof](spare_detour.md#the-interior-pair). Their two traversals have combined length at least 3A for A the smaller matching sum of proper minima. The selected endpoints occur once each in the two upper estimates, and the sum of the corresponding Z values equals the sum for the matching realizing A, hence is at most A. Thus (2) gives at most \(\lambda A-Kz+4z+8\), again impossible. The cut case only needs the two end blocks with both colors of marks surviving off their junctions. A single bridge cannot contain two disjoint mark sets of size at least two.

We are left with a 2-connected disjoint-mark core with an interior separating pair. On a side with three or more marks every such mark has core degree two: otherwise delete its arm except the ends. Its remaining degree is at least three, at least two other arms remain at that terminal, and 2-connectivity holds by the core and all remaining arm completions. The damaged count cannot increase. The minimum cannot decrease or the maximum increase, contradicting the choice of X.

## Corrected transfer

Take the [listed steps and gaps](core_budget.md#the-steps-and-the-numbers) between the two ends on a maximal chain with an interior pair. A two-mark end stops at its extreme pair, starting with the raw independent terminal arms F=U at their maximum prices. A larger end stops at its first pair, omitting all pair resources. The physical end regions satisfy the one-deletion and separator conditions of [weighted first](weighted_first.md) or [weighted shared end](weighted_shared_end.md) as appropriate, by the core, maximality of the chain and the degree-two conclusion above. In particular any rung at either interface belongs to the intervening chain and is used only once. Both larger ends may be at a common pair, allowing just its optional rung and empty gaps between them. The arms, initial side interiors and intervening gap and step interiors are disjoint, by the open-side decomposition in [pair pockets](pair_pockets.md).

Write \(S=\max U+\min F,\ \theta=\max U-\max F,\ \gamma=\min U-\min F\). Use global distances g from s throughout the chain. At the left start with O-type quantity \(S_O=S-\mathbf1_{\gamma=0}\), at the end use I-type \(S_I=S+\mathbf1_{\theta=0}\), allowing empty gaps. Use the letter V for the auxiliary potential of pole_transport.md. The [end estimates](damaged_ends.md) give for some \(H_L,H_R\ge0\)
\[
\begin{split}
 S_{O,L}-\lambda\textstyle\sum g_{L,i}
      &\ge H_L-1.2Kz_L-C,\qquad
 V_L\ge-C(H_L+Kz_L+1),\\
 S_R-\lambda\textstyle\sum f_{R,i}
      &\ge H_R-1.2Kz_R-C,\qquad
 \theta_R\le C(H_R+Kz_R+1).
\end{split}                                                   \tag{3}
\]
Here \(f_{R,i}\) are clean minima from t. The short estimates from s can only weaken when replacing the clean minima by g. Both discrepancy bounds follow from the controls on the largest \(U_i-F_i\) there. With only two marks use H zero and (1) on the two arms. Each contact used in the end estimates omits at least the opposite terminal, so the private induction always applies. The constants in (3) are independent of K.

Use \(\widehat{\mathcal E}\) from [damaged intervals](damaged_fourport.md) on damaged active and disjoint steps and the unaltered integer movement errors elsewhere. A damaged rung can be *ignored*: keep F and U, allowing a loss at most two in the I-to-O comparison and no change of V. Break every zero-error string there. Pay one more absolute constant for every damaged step. Let \(z_0\) count interior losses on listed steps. Let R count nonbare **moving rails** over all private gaps, L total A,D plus bare gap movers, \(\Lambda\) the sum of nonnegative short slacks, and \(\mathcal H\) the sum of nonnegative corrected errors (zero on ignored rungs). All rail counts refer to whole pieces between successive listed steps. By (B) and its damaged version,
\[
 V_f-V_L\ge cL-C(1+z_0+R+\mathcal H+\Lambda).
\]
The raw O-to-I propagation of S minus \(\lambda\sum g\) gains at least
\[
 \mathcal H-Cz_0+\lambda\Lambda-\delta L
       +R_0-(K+4)z_1 ,
\]
where \(R_0\) counts ordinary nonbare moving rails and \(z_1\) counts damaged interior sites of private rails. Indeed a moving rail contributes its adjusted surplus \(B+1-\lambda m\), using the sharper private estimates above for a nonbare mover. A bare mover has adjusted surplus \(-\delta\). The gap update itself does not use an interior degree condition. We have \(R\le R_0+z_1\). For disjoint and active steps subtracting the extra slope costs at most \(\delta A,\delta D\), respectively, since g is 1-Lipschitz, and every short slack contributes \(\lambda\) times its amount.

First choose \(\alpha>0\) sufficiently small in terms of the absolute constants, and then \(\delta\) small enough that \(\delta<c\alpha\). Addition of \(\alpha\) times the V estimate gives
\[
 S_{I,f}-\lambda\textstyle\sum g_{f,i}+\alpha V_f
 \ge S_{O,L}-\lambda\textstyle\sum g_{L,i}+\alpha V_L
              -(K+C)z_1-Cz_0-C .                            \tag{4}
\]
For a chain with no listed steps between its two interfaces the same estimate follows from the single possibly empty gap, or directly from \(S_I\ge S_O\) when there is no movement.

## Joining, and arbitrary connected graphs

The physical join gives
\[
               2b\ge S_f+S_R+\max(0,\gamma_f-\theta_R).
\]
For the first choice use the best unrestricted prefix from each side separately with a clean prefix to the same interface site from the other side. For the second choice add the two unrestricted prices on the propagated side and two clean prices at the same sites on the right. These are separate simple routes. Since \(S_f\ge S_{I,f}-1\) and \(V_f\le1.1\gamma_f\), the last term pays \(\alpha V_f-1.1\alpha\theta_R\) when \(1.1\alpha\le1\). Also \(g_{f,i}+f_{R,i}\ge d\) for either site by the triangle inequality in X. Substituting (3) and (4) yields
\[
 2(b-\lambda d)\ge -(1.2+C\alpha)K(z_L+z_R)
                             -(K+C)z_1-Cz_0-C .
\]
Choose \(\alpha\) small so \(1.2+C\alpha\le1.5\) and the H coefficients remain nonnegative. The interiors charged among \(z_L,z_R,z_0,z_1\) are disjoint. Some damaged boundary sites may be uncharged. Since \(z\ge1\), a sufficiently large K makes the displayed lower bound at least \(-2Kz\). This contradicts the violation. No terminal degree cap was used.

For an arbitrary connected graph retain the terminal block chain and charge each newly deficient site to a separate original loss in an omitted branch exactly as in [site deficit](site_deficit.md). Each nonbridge block with j positive internal bivalents has excess at least \(-Kj\); an undamaged one has at least \(5/2\). If there are u undamaged and v damaged nonbridge blocks, at most \(u+v-1+a\) bridges occur, with a counting leaf terminals and bivalent junctions between consecutive bridges. This remains valid with no nonbridge block. Then \(a+v\le k\), and addition gives \(b-\lambda d\ge-(K+2)k\), as claimed.
