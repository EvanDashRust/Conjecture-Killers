# An interval on one fixed pair of true labels

2 January 2027 UTC. The [isolated-component proof](label_detour.md) yields more than detour divergence. Removing the exterior assumption entirely, we obtain a positive signed interval on one **fixed pair** of actual labels in an open problem, at bounded price ratio. Hence direct addition on a true cycle of such components gives a rank obstruction. The gain is in the minimum proper price, with no logarithmic or linear payment for the number of labels.

## 1. Statement

Use Z,L,D,P,z and strict order as in [the detour statement](label_detour.md#1-statement-and-price-input), **without any exterior connections**. For distinct labels x,y write
\[
             E_{xy}=\max\{u-2l:\ [l,u]\subseteq\mathcal L_{xy}\}
\]
using integer intervals of actual simple path lengths with those ends and all other sites in Z. There is an absolute \(c>0\) such that for every \(\eta>0\) there is a finite \(K_\eta\) with
\[
                   \boxed{\displaystyle
             \max_{x\ne y} E_{xy}\ \ge\ c D-\eta P-K_\eta(1+z).} \tag{1}
\]
Use the same uniform path comparisons as in that statement. There is no bound asserted for an arbitrarily prescribed pair. The chosen pair is fixed for the entire interval and may be different from any pair attaining D.

Take \(\gamma\in(0,1]\) from [the guarded connected signed bound (2)](label_detour.md#1-statement-and-price-input). Fix
\[
                q=\lceil 101/\gamma\rceil,\quad
                \kappa=1/(10q),\qquad c=\gamma\kappa/2 .
\]
A denial at fixed \(\eta\) along \(K_\eta\to\infty\) would have \(D\to\infty,\ z=o(D),\ P\le(1+c)D/\eta\), since the singleton at D gives excess \(-D\). In this sequence each \(E_{xy}<cD\).

## 2. The two changes to the proof

Apply [the open minimum, ladder and short-return tests](label_detour.md#2-a-minimal-open-test-now-minimizing-sites) with the fixed \(\kappa\) above. For (3) of that proof, only this value is now claimed. When there are two label-bearing bridges near each other on one rail in §4, their two intervals each have excess at least \(\gamma\kappa D-o(D)\). If their labels agree the proof closes a true cycle as before, without any exterior. If the labels differ, their independent addition with the intervening approaches and rail segment gives an interval of **proper paths** at those fixed true ends, with excess at least \(2\gamma\kappa D-o(D)\). Either case is impossible. All unlabelled tests are unchanged. The A,T cut bound therefore holds.

Continue through [retention and the exceptional component](label_detour.md#5-retaining-the-route-while-dropping-the-exceptional-component), forming the actual H there. Each connected component J of H contains \(O(1)\) true labels and has \(o(D)\) sites below degree three. We show that it contains at most one label even without any exterior hypothesis.

* No block of J can contain two different labels. For a bridge this is immediate. On a nonbridge block every site below degree three in it either was already low in J or loses an attached part containing a J-low site by strict comparison. These parts pay at different joints, so the block has \(o(D)\) low sites. Any path between different labels in this block has length at least D and at most \(O(P)\) by dividing at successive labels. The [guarded arbitrary-terminal estimate](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) makes this impossible in a 2-connected block.
* If J has at least two labels, choose two minimizing distance in the tree with one node per block and one node per site, joined by membership. This is the usual block-cut tree extended by nonjoint leaves. No third label belongs to any block on that chain. Indeed a third label on an end block contradicts the first point. On an intermediate block it would be at smaller tree distance from an end.
  Every simple J path between the chosen pair uses only blocks on their chain. Thus all these prices are proper, with minimum at least D and maximum at most P. Use the connected signed bound in J to get \(E_{xy}\ge\gamma D-o(D)\), again impossible.

So the exceptional component E exists, and the two retained legs with the fixed connecting segment of cost \(w\le 2d_*/q+2\) give an actual interval between s,t as in that proof. This time we leave the route open. The excess is at least
\[
               \gamma(d_*-w)-w-o(D)\ge
                        (\gamma-4/q)d_*-o(D)>cD,
\]
a contradiction. This proves (1). In particular the use of the guarded arbitrary-terminal estimate above does not require uniform mesh on a fold or on the two original endpoints after a vertex deletion.

## 3. Consequences in the actual exterior

A path of length h between the selected labels wholly outside Z closes every price in (1). Consequently if every pair is connected off Z at cost at most h, then
\[
                    \boxed{cD\le h+\eta P+K_\eta(1+z).}        \tag{2}
\]
Indeed any excess at least h gives a cycle interval with upper endpoint at least twice its lower endpoint and therefore a power of two. The coefficient of h does **not** deteriorate with \(\eta\). The guard for (1) remains on Z with the original label incidences only.

For the [receiver application](label_detour.md#6-applications-at-a-cut-and-a-price-gap), the boundary distances in F are at most a and \(D_Z\ge b-a\). Thus, for each individual Z,
\[
                    \boxed{c b\le (1+c)a+\eta P_Z+K_\eta(1+e).} \tag{3}
\]
For any fixed \(0<\nu<c/(1+c)\), at \(a\le\nu b,\ b\to\infty,\ e=o(b)\), **every** open component has \(P_Z/b\to\infty\), uniformly. Failure on a subsequence of components at a bounded ratio would contradict (3) with a sufficiently small fixed \(\eta\).

## 4. A forest on true boundary sites

In a single simple dyadic-free graph take pairwise disjoint tested interiors \(Z_i\) meeting a common set T of exterior sites through the label lists \(L_i\subseteq T\). Keep every \(Z_i\) off T. Require the strict order test separately on each component with its own labels. Ignore any other edges when measuring degrees. Write
\[
             w_i=cD_i-\eta P_i-K_\eta(1+z_i).
\]
Select one pair by (1) for each component. For **every** simple multigraph cycle of selected pairs, including a parallel pair, one has
\[
                            \sum_{i\text{ on cycle}} w_i<0 .       \tag{4}
\]
Indeed the true intervals add, since the paths are proper and their open supports are in different interiors. They join in one simple physical cycle. A nonnegative sum of excesses already forces a power. In particular all components with \(w_i\ge0\) select a forest of distinct pairs. This gives their bound by \(|T|-1\) for nonempty T and by the same count on any sublist with its own actual union of labels.

Each such pair also has exterior distance strictly greater than \(w_i\) if connected off its own interior. More generally, paths of the selected forest can be closed by actual exterior routes missing the traversed interiors and the internal sites of the chosen boundary path. Any such return costs strictly more than the sum of corresponding weights. A mere walk on T without this disjointness is insufficient.

A useful constant-scale test follows. Fix R. If the tests all satisfy \(P_i\le RD_i\), \(D_i\to\infty\) uniformly and \(z_i=o(D_i)\) uniformly, take \(\eta\le c/(4R)\). Then eventually \(w_i\ge cD_i/2\). No bound on label degree is required. Unlike an argument using a small fixed set of available exit pairs, this charges a forest even though all the lists may grow. It still permits a tree of such pieces or components of unbounded price ratio.

## 5. Stronger form with both prices at the selected pair

Combine with [the maximal-loss omission](radial_same_detour.md#3-choose-an-omitted-component-even-without-exceptional-damage). In (1) the coefficient c can be increased to **the full connected coefficient** \(\gamma\), and both price scales can be measured at the selected pair. More precisely, for every \(\eta>0\) there is a uniform \(J_\eta\) such that for some actual pair x,y,
\[
             \boxed{E_{xy}\ge\gamma d_{xy}
                              -\eta p_{xy}-J_\eta(1+z).}         \tag{5}
\]
Here \(d_{xy},p_{xy}\) are the true proper extrema in the original test. The constant can be very large. There is no evaluation of either it or the coefficient in (2) of [the detour proof](label_detour.md#1-statement-and-price-input).

It suffices to take \(0<\eta<\gamma\). A denial along \(J_\eta\to\infty\) would give, simultaneously for every pair, by the singleton bound,
\[
       p_{xy}\le R d_{xy},\quad R=(1+\gamma)/\eta,\qquad
       z+1=o(D),\qquad E_{xy}<(\gamma-\eta)d_{xy}.
\]
Follow that same detour proof now at scale \(d_*\ge D\) and \(q>100/\eta\), \(\kappa=1/(10q)\), using no exterior. The original label minimum D still determines B. The cycle test and unlabelled bridge maxima extend to s,t and are controlled by \(p_{st}\le R d_*\). For a one-label bridge, [the individual estimate](radial_same_detour.md#2-only-the-selected-span-is-used) bounds its relevant maximum by \(O_{R,\kappa}(m)\) at its own minimum \(m\ge\kappa d_*-o(d_*)\). Thus (2) of the detour proof gives an interval of excess at least \(\gamma m-o(m)\), even for \(m\gg d_*\).

Two such bridges on the same side with nearby feet give a dyadic for equal labels. For different labels x,y, their independent minima give
\[
                       d_{xy}\le m_1+m_2+o(d_*).
\]
Their intervals give \(E_{xy}\ge\gamma(m_1+m_2)-o(m_1+m_2)\), impossible. Hence the same bounded cuts exist.

For the final S choose E with **most losses** among components meeting Q, even when no component meets the former exceptional threshold. If that maximum is at least \(|S|\), dropping E pays every new loss at S. Otherwise only \(O(|S|^2+|S|)\) losses are retained including S, eventually below B. Thus each retained connected open component, before adjoining its label sites, is a proper smaller test with at most B losses. Each sees at most one true label by minimality. Even after adjoining labels, a path between different labels would have a section violating this fact. The two signed end legs and the short Q segment therefore still give
\[
                E_{st}\ge\gamma(d_*-w)-w-o(d_*)
                       >(\gamma-\eta)d_*\ge(\gamma-\eta)d_{st}.
\]
Here their maxima are at most \(R d_*\) and \(w\le 2d_*/q+2\). This proves (5).

Using \(E_{xy}\le p_{xy}-2d_{xy}\) now gives a second proof of [a strict slope at the same pair](radial_pair_margin.md) with the additional guarded detour inputs. In (4) one can use the weights on the right of (5) at the chosen pairs. In (3) one can take c equal to \(\gamma\). In fact, at \(a\le\nu b,\ \nu<\gamma/(1+\gamma)\), some **individual pair ratio** in every open component must diverge. Otherwise (5) and the short exterior would give \(\gamma d_{xy}\le a+\eta R d_{xy}+o(b)\) with \(d_{xy}\ge b-a\), impossible at fixed sufficiently small \(\eta\).

## 6. Checks and comparison status

[Open tests](free_label_check.py) check 92,393 labelled graphs up to six ordinary sites, permitting at most four different labels and one label per site, with unlabeled connected open graphs from the NetworkX atlas. They include 34,287 rooted mixed tests and the final cut-and-retain geometry, including nonconsecutive visits. [Receipt](free_label_check.txt). [Rail geometry](label_topology.py) separately checks attachments to cores, 3,534 actual through routes, 18,000 common-label cycles, 10,900 closures at different labels and 1,536 block-chain routes. [Receipt](label_topology.txt). The constructions use ordinary graph paths and include hosts with forbidden lengths. All interval estimates are written implications. These checks do not prove the uniform analytic comparisons.

The unweighted loss test and its strict variant, the isolated-component proof and the maximal-loss variation received separate internal adversarial readings. In particular, the proof at the bounded-loss scale uses no budget computed from the unknown minimum order. The rank inequality in (4) cannot charge the same interior twice on a single circuit. One can apply it to any system with **independent** supports, but not to the union of all test pairs arising from a common component.
