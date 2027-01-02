# Covered expensive pairs force many different large private pieces

2 January 2027 UTC. This is a many-hub version of [the complete-star result](path_star.md). In particular a triangle of expensive pairs with two other labels left after a cover, and families with disjoint expensive pairs admitting such a cover, have a comparable physical bill. When exactly two labels are left one can use **any fixed gap below D** at their pair. The result does not assert an absolute bound on all the prices in any of these configurations.

## 1. Data and conclusion

Use the genuine connected ordinary owner Z with old label set M in the actual one-defect minimum, the restoration of all ordinary stars except the one possible original bivalent, order strictly below N including the labels, the real access tree and the price notation of [Pass 967](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-967.md) and [Pass 969](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-969.md). Put \(D=m-a\to\infty\), \(H_{yz}=\tau_{yz}+P_{yz}-m\), with \(0\le \tau_{yz}\le a\). Use the physical hypotheses of [the linear color comparison](path_colors.md#1-inputs-and-result), the [full proper price test](path_proper.md), [the signed scale comparison](path_signed_scale.md) and [the proper cut test](shared_proper_power.md#1-a-linear-cost-for-the-low-marks-only) together with [the rooted spread theorem](shared_rooted_spread.md#1-statement). In particular write \(\delta_*>0\) for the [damaged slope improvement](shared_margin_damage.md#1-statement).

Take a set Y of r old labels, with \(1\le r\le\theta D\) at a sufficiently small fixed \(\theta>0\) chosen below. Let \(L=M-Y\), \(|L|\ge2\), and
\[
          B=\max_{y\ne z\in L}H_{yz}.
\]
Require either of the two conditions
\[
  \begin{array}{ll}
     |L|=2,       & B\le(1-\epsilon)D\quad\text{for some fixed }\epsilon>0,\\
     |L|\ge3,     & B\le\beta D,\qquad
                         \displaystyle \beta={1+\delta_*/2\over3+\delta_*/2}.
  \end{array}                                                     \tag{1}
\]
One can use any smaller positive improvement \(\delta_*\). Thus \(\beta>1/3\). Equivalently Y covers every pair of excess above the indicated threshold. There is no upper ratio bound on \(m/D\), or restriction on \(H_{xy}\) at pairs involving Y.

Take the genuine ordinary return core K of L after omitting Y, and use its private branches at the labels of L as in [the single-hub proof](path_star.md#2-uniformly-many-original-arms-at-every-branch). Use K itself as the only branch at two labels. For each branch A write \(b_A\) for its through maximum. Then each A contains \(\gtrsim b_A\) different ordinary joints v of components U outside the core, with these properties.

* U has full ordinary stars, with no original defect and with true exterior contacts precisely v and a nonempty subset \(Y_U\) of Y. The contacts of all these components are outside all the selected open interiors. The interiors are pairwise disjoint. Their total number is \(\gtrsim\sum_A b_A\gtrsim |L|D\).
* Let \(d_U,P_U\) be the minimum and maximum taken over proper prices at **all different pairs** of those actual contacts. Then \(d_U\gtrsim D\). For some fixed \(\lambda>0\), every pair in each retained U has greatest proper signed excess below \(\lambda D\). On this same list each U has a **single actual pair** whose maximum divided by that pair's own minimum tends uniformly to infinity. For \(|Y_U|\le2\) one such pair attains at least \(P_U/2\).
* There is some \(x\in Y\) for which **every** \(H_{xy}\) with \(y\in L\) is superlinear in D. This holds also for the growing covers of §1.
* The constants can depend on the fixed gap margins and on the listed comparison inputs. The general many-hub count uses a **single fixed threshold** \(\lambda\). At the stated fixed-power inputs each open order exceeds every fixed power of the minimum from v to \(Y_U\), uniformly, even if the number of shared labels is of order D. The order and cycle bills appear in §§5–6.

All intervals and joint uses are physical. A component seeing two hubs is not treated as two independent arms from its joint.

## 2. A physical core and the distance to every omitted contact

Use only Z and its actual incidences to the old labels. In the original ambient minimum all ordinary stars of Z are present, so any exterior neighbor of an ordinary vertex of Z lies among M. Write \(\ell_{xy}=m-\tau_{xy}\). Use the original access-tree distances on M, including the [pendant lower bound of Pass 966 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-966.md). In particular
\[
             \ell_{xy}\ge D,\qquad
             \ell_{xy}+\ell_{xz}-\ell_{yz}\ge D
\]
for different labels x,y,z. Every proper y,z path has price between \(\ell_{yz}\) and \(\ell_{yz}+H_{yz}\). These are separate measurements at the original access parameters.

Take K to consist of the vertices on paths between different labels of L in Z with L restored, including those labels and all edges on the indicated vertex set within this test. Each ordinary K site lies on a proper y,z path with y,z in L, by splitting at label visits. Every component outside K attaches to just one K site by [the return-core property](return_volume.md#2-the-entrance-set-and-its-return-core). Since Z is connected on its ordinary sites and K has ordinary vertices, that site is ordinary. Thus no such component sees a label in L. Ordinary K is connected, since a simple path in Z between ordinary K vertices cannot leave and return through the same joint.

Suppose \(w\in K\) is an ordinary site on a proper y,z path of price p. Any x in Y with a path to w of length d having open part in \(Z-K\) satisfies
\[
                 2d+p\ge\ell_{xy}+\ell_{xz},
                 \qquad d\ge(D-B)/2 .
\]
In fact adjoining either part of the y,z path gives a true proper passage for that pair. This includes a direct edge, so no x in Y has an incidence to ordinary K at large D. Every component U outside K sees at least one x in Y, since otherwise its joint v would cut it off from the 2-connected ambient minimum. Consequently all its proper prices with contacts \(v,Y_U\) are at least
\[
           \kappa D,\qquad
           \kappa=\tfrac12\min(\epsilon,1-\beta)>0,               \tag{2}
\]
using \(\ell_{xx'}\ge D\) at two different Y contacts. For uniformity take \(0<\epsilon\le 1/2\), weakening the first case to that value when applicable, and use \(\epsilon=1/2\) for the second case of (1). All its open stars are retained in this test, including any possible original defect.

## 3. Actual joints, rare labels and retained branches

Call a label in Y rare if incident with at most three distinct components outside K. Set aside all components using a rare label. Their number is at most \(3r\) even when a component uses many rare labels. For any other component U, delete its open part from the **whole ambient minimum**. Each of its contacts in Y retains at least three neighbors from other components. Its joint v retains at least two K neighbors. Consequently v retains exactly two neighbors, or else a smaller graph with all degrees at least three except at most one bivalent results. U also cannot contain the original defect, by the same test. These are strict order comparisons as in [Pass 963 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-963.md). In particular these joints are all different, and none supports a second component of any kind. Thus all ordinary bivalents in K except at most \(3r+1\) are true individual joints of full components with contacts as in (2).

At \(|L|=2\) take K itself as one branch A, with minimum \(d_A\ge D\) and maximum \(b_A\le d_A+B\). At \(|L|\ge3\) apply the same return-core construction within K, excluding just y in L. Each component A with a y incidence has its sole other contact \(w_A\), an ordinary joint in the remaining core. There is at least one such component at each y. Indeed the argument of §2 shows that no y edge goes directly to that remaining core. Other labels have no incidence inside A, and all ordinary K sites lie on proper L passages. We have
\[
                       d_A\ge(D-B)/2,\qquad b_A-d_A\le B .
\]
For the spread, concatenate each y-to-\(w_A\) price with one fixed \(w_A\)-to-z continuation outside A to any \(z\in L-\{y\}\), through ordinary K. This is possible since deleting a component attached at one ordinary joint leaves the other ordinary sites connected. Every actual price so obtained is in the original y,z range. The branch interiors are disjoint for different A by [Pass 969 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-969.md). This step uses just that there is a third label and that each open component touches its own label and only its one ordinary outside joint.

Every ordinary branch site in the open part retains its K-star. The through graph with just its two poles restored consists of true pole-to-pole paths. For a vertex this follows by following its original proper L passage, which must use both poles when it meets the open branch. For an edge, add a pole-to-pole marker. Each site is on a cycle with this marker, so the completion stays connected after any single deletion. Thus each edge lies on a cycle with the marker, giving the required passage. No extra price is supplied by that edge. The same argument works for K itself at two labels. The resulting data satisfy
\[
                  b_A\ge d_A\ge\kappa D,\qquad
                  h_A=b_A-d_A\le D,\qquad
                  b_A\le(2+\delta_*/2)d_A .                     \tag{3}
\]
For the last inequality at more than two labels use \(2\beta/(1-\beta)=1+\delta_*/2\).

## 4. The count at one fixed threshold

Fix \(\lambda>0\) sufficiently small compared to \(\kappa\) times each of the positive absolute distance coefficients in [the mixed-center test](leviathan_mixed_block.md#1-a-general-local-claim), [the free-label test](label_signed.md#1-statement), [the proper comparison](path_proper.md#1-result), [the connected comparison](label_detour.md#1-statement-and-price-input) and [the fixed-power cut](shared_proper_power.md#1-a-linear-cost-for-the-low-marks-only). For example take it strictly below one tenth of their minimum times \(\kappa\). For the additional pair conclusions of §6 include also the coefficient of [the connected fixed-power theorem](path_signed_scale.md#1-statement). This is before choosing any fixed comparison of individual maximum to minimum.

At a nonexceptional joint v in A, declare it good if some proper passage menu from v to **one** contact in \(Y_U\) has an interval of signed excess at least \(\lambda D\). Use all of U and its incidences for the full-star restoration at this joint. Its assigned paths miss all other Y contacts. The union of all restorations here and the through branch is a subgraph of the strict owner. The open supports are disjoint and meet the branch only at their own joints.

Apply [the linear color charge (2)](path_colors.md#5-charged-form) with \(K_0=1\), \(\lambda,\kappa\) as fixed above and (3). For some \(\theta_0,\xi>0\), provided \(r\le\theta_0D\), at least \(\xi b_A\) internal bivalents of A fail to be good. These include at most \(3r+1\) sites from §3. Of the remaining pieces, omit any U having a proper interval of excess at least \(\lambda D\) between two different contacts in Y. At most \(r-1\) such U can occur throughout the list. Select one such pair per offending component and use [the true-label forest argument](label_signed.md#4-a-forest-on-true-boundary-sites). A simple cycle in that multigraph, including a repeated pair, would lift using the private open parts to a simple physical cycle with positive interval excess.

Consequently, choosing
\[
                          0<\theta<\min(\theta_0,\xi\kappa/20)
\]
leaves at least \(\xi b_A/2\) pieces in each branch for all large D. Every pair in every remaining piece has proper excess below \(\lambda D\). The lists use only actual open components and different true ordinary joints, so the counts add over the branches.

## 5. Fixed-pair divergence and order at arbitrary arity

Keep one such U with all its contacts. Take each contact as its own class in [the mixed-center test](leviathan_mixed_block.md#1-a-general-local-claim), using \(a=0,\ b=d_U\) in that test. There is no open loss, the order is strict and the label count is at most \(r+1\le d_U^2\) eventually. For any fixed R, if all proper maxima satisfied \(P_{ij}\le R d_{ij}\) at their individual pairs, the resulting excess at one actual pair would be at least \(\gamma d_U/2>\lambda D\). Here \(\gamma\) is independent of R. Thus the largest **same-pair** ratio diverges uniformly over this list. Also the circumference of U including its contacts is \(\gtrsim d_U\) by [the proper comparison (1)](path_proper.md#1-result), even though not all of a longest cycle need be in the open set.

For each U write
\[
                         d_v=\min_{x\in Y_U}d_{vx}\ge\kappa D .
\]
Use [the shared-label price test (4)](shared_proper_power.md#5-shared-labels-at-linear-count-using-one-private-joint) simultaneously over all these U with private joints v, common pool Y and \(D_0=\kappa D\). This union is still a subgraph of the strict owner. It uses no through-branch edges. Open losses vanish and each \(E^\circ_{vx}<\lambda D<a d_v/2\). Omit the \(\lceil\ln(2D)\rceil\) pieces of smallest logarithmic order ratio to \(d_v\) and the bounded quantitative exceptions when using those inputs. At least \(\xi b_A/3\) per branch remain. Uniformly on this **same** list,
\[
                |U|>d_v^p\quad\text{for every fixed p at large D}.
\]
The extra quantitative version gives \(|U|\ge\exp(c\ln^{4/3}d_v)\). These statements follow after discounting \(r+1=O(d_v)\) sites from the closed test and slightly weakening the exponent where needed. In particular the owner order is bounded below by the **sum** of the individual open-order bounds. No number of repeated incidences can duplicate a vertex in this sum.

## 6. Two removed labels and the individual contact bills

Here consider each retained U with \(|Y_U|\le2\). Call a contact heavy if it has at least three incidences into U. There is at most one heavy contact. Otherwise in the closed test with at most three contacts only one might be below degree three. Prune that one if a leaf, leaving a simple graph with at most one bivalent and every other site full, contradicting strict comparison. At two contacts there is no heavy contact by the same argument.

Take **every** different pair i,j containing the heavy contact if one exists, and every pair if none exists. Removing any remaining contact leaves at most two new low sites in U. The prescribed i,j graph now has at most four low sites and its paths are exactly the original proper choices at that pair. The [connected comparison](label_detour.md#1-statement-and-price-input) with tolerance \(\gamma/(2R)\) excludes \(P_{ij}\le R d_{ij}\) for every fixed R eventually, since (2) would force an interval of excess greater than \(\lambda D\). The [fixed-power comparison](path_signed_scale.md#1-statement) likewise proves the order bound at the individual \(d_{ij}\). These conclusions hold uniformly over all the indicated pairs.

At least one such pair has \(P_{ij}\ge P_U/2\). If the largest proper price avoids the heavy contact, approach this maximizing passage from that contact to first hit through U. The two continuations give true proper paths covering the original length, which is the maximum triangle bound. Take this large indicated pair. Remove **all** nonheavy contacts, including the nonheavy end or ends of the chosen path. Retain as terminal each first inward site exposed by this operation, and keep the heavy end as terminal if present. For the inward sites use the edges of a maximizing passage just fixed. The price lower bounds ensure that these sites are distinct. The remaining graph is connected and has at most six low sites. Its terminal maximum equals \(P_{ij}-e\) where e is the number of removed ends of this passage, since every path extends properly by the fixed terminal edges. Its signed excess is less than \(\lambda D+e\) by the same extension. By [the connected long-link estimate (2)](path_proper.md#2-a-long-link-paid-at-its-own-maximum) it therefore has a genuine simple cycle of length
\[
                              \gtrsim P_{ij}\gtrsim P_U ,
\]
since \(\lambda D=o(P_{ij})\). The cycle misses all shared labels except possibly **one** heavy contact. The cycles from different U are edge-disjoint, and vertex-disjoint whenever their retained shared heavy contacts do not repeat.

At least one indicated pair also has the form v,x. For this x and every \(y\in L\), a fixed ordinary K continuation from v to y gives
\[
                      P_{vx}-d_{vx}\le H_{xy}.
\]
Indeed that one continuation with the original access cost \(\tau_{xy}\) can be added to every v,x price of this U, since the open parts miss K. The resulting genuine proper adjusted prices lie between m and \(m+H_{xy}\). This proves \(\min_{y\in L}H_{xy}/D\to\infty\) for that x. Two heavy Y contacts are excluded here. At a shared heavy x one cannot use the same inference at the other label without a new argument.

## 7. Excluding true triangles with isolated labels and sparse covers

For **every** cover under (1) with \(1\le |Y|\le\theta D\), we have
\[
               \boxed{\quad
                \max_{x\in Y}\ \min_{y\in M-Y} H_{xy}/D
                                          \longrightarrow\infty .
                          \quad}                                \tag{4}
\]
At \(|Y|\le2\) this follows from §6. At arbitrary arity apply [the rooted spread theorem (1)](shared_rooted_spread.md#1-statement) on each retained U with contacts \(v,Y_U\). Its minimum is \(d_U\ge\kappa D\), its open low count is zero, there are at most \(d_U^2\) contacts and the interval cutoff \(\lambda D\) meets the required bound by the choice in §4. Thus one x in \(Y_U\) has \((P_{vx}-d_{vx})/D\to\infty\), uniformly over the list. The continuation in §6 works without an arity restriction for proper v,x choices. It proves (4), with all inequalities at the separate y using that **one** x. In particular the set of x with this divergence hits the contact list of every selected component, interpreting the divergence at any fixed ratio threshold and then taking D large enough. At bounded r even one individual ratio \(P_{vx}/d_{vx}\) diverges in each component by [the fixed-arity conclusion](shared_rooted_spread.md#4-a-ratio-conclusion-for-boundedly-many-labels).

At any threshold \(0<t\le(D-6)/3\) draw the expensive pairs \(H_{ij}\ge t\) of [Pass 967 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-967.md). The following conclusions apply at large D.

* A triangle with at least one isolated old label is impossible. Take two of its three vertices as Y. Outside Y remain the third vertex and at least one isolated vertex, with every pair inexpensive. Neither member of Y can have an expensive edge to the isolated vertex, contradicting (4).
* More generally, for every cover of size at most \(\theta D\) leaving at least two old labels, a member is joined to **all** remaining labels, with superlinear minimum incident excess as in (4). In particular two disjoint edges with no other expensive edges are impossible. An isolated vertex is impossible in the presence of such a cover.
* At exactly three old labels, if **any** pair has \(H_{yz}\le(1-\epsilon)D\), each of the other two pair excesses is superlinear in D. The remaining triangle need not have a pair below this threshold. The conclusions give no contradiction if all three excesses are large.
* For a larger cover as in §1 one still has the full private list of §§4–5. In particular if a maximum matching has t' edges with \(2t'\le\theta D\) and \(2t'\le |M|-2\), its endpoints give a cover (if necessary add one vertex when there are no edges). When \(|M|-2\le\theta D\), any one pair below \((1-\epsilon)D\) gives such a test with two remaining labels. In this latter regime any pair below \((1-\epsilon)D\) has a common neighbor at two superlinear excesses, by (4). The expensive graph has diameter at most two. With more labels an isolated vertex forces a matching of order \(\Omega(D)\) unless there are too few labels to apply (1). Indeed a cover omitting the isolated vertex can be taken as the endpoints of any maximal matching. If this covers all but that one vertex, the matching is already linear in the larger regime.

These are statements about actual attaining prices. Even a matching of expensive pairs does not supply disjoint proper paths. The proof does not exclude every triangle on exactly three contacts, every disjoint-pair configuration, or an owner with many genuine large private components. No absolute upper bound on graph order follows here.

[Controls](shared_covered_star_check.py) and [receipt](shared_covered_star_check.txt) test the true cores, restrictions, weight and contact arguments and cover consequences. The analytic comparison inputs are separate.
