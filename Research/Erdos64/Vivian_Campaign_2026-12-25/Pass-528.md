# Pass 528 — Mixed promotion costs and complementary parity repair with arbitrary repeated ends

30 December 2026 UTC. Mabel's [complementary parity repair](https://github.com/EvanDashRust/Conjecture-Killers/blob/568ca6b0e83a87266525f06e3281103fd36679f2/Research/Erdos64/work/astra63/complementary_payment.md) is a powerful change of objective: two complementary even edge sets let one pay for outside paths without demanding a single simple path through each old occupied receiver. Her [even occupied hubs](https://github.com/EvanDashRust/Conjecture-Killers/blob/568ca6b0e83a87266525f06e3281103fd36679f2/Research/Erdos64/work/astra63/even_occupied_hubs.md) yields a positive density of long arms to sparse unfree occupied labels **on that very optimizer**. The remaining promotion-fee obstruction is real: these arms can diverge in length more slowly than the penalty parameter. We derive the exact general supplementary penalty bill, permit mixing promoted and unpromoted labels on one parity repair, tighten the price cap independently of the degree mass at free labels, and obtain a per-hub alternative rather than charging the whole label set uniformly. These are actual finite inequalities; they do not settle the unresolved parameter comparison.

## 1. The even-set objective and actual paths

Use Mabel's objective
\[
 W_H(F)=|E(F)|-\lambda P_H(F),\qquad
 P_H(F)=c_H(F)+\sum_{z\notin H}(\deg_F(z)/2-1)_+,
\]
where F is a physical even edge set, \(c_H\) counts nonempty edge-components avoiding H, and \(\lambda>1\). A free label H need not occur in F. Let \(A=V(F)\), \(m=|E(F)|\), \(k_F\) be its number of nonempty components, and assume F,H jointly optimize \(W_H(F)-\beta|H-H_0|\) if promotion is used. For fixed H take \(Q=\varnothing\) throughout.

Take a bank of new simple physical paths with ends on A or other actual labels, with disjoint open interiors missing all labels and A, using no old F edge or repeated physical edge. Also allow a simple closed cycle visiting just one label, as an outside loop; count its two incidences separately. Only such actual cycles are allowed as loops, not a walk repeating an internal site. Ordinary ends need not be distinct for the general estimate.

Project each old end to its component of F and each off-A end to its own actual site. Keep an even projected subset J, including loops. A spanning forest parity repair drops at most the number of incident projection vertices minus the number of nonempty projection components. In particular with only on-A endpoints we lose at most \(k_F-1\) records in a nonempty family. The two old edge sets in Mabel's repair are complementary subsets whose odd boundaries both match the boundary of the added bank. Keeping the entire selected new bank with either old subset gives even systems \(F_1,F_2\). This argument works with repeated endpoints and a closed outside loop. The comparison does not claim that either graph is a single cycle.

Put \(H'=H\cup Q\) for any newly promoted labels, \(q=|Q-H|\). For a physical endpoint z write \(t_z\) for its number of selected new incidences, counting loops twice. If \(z\notin A\), \(t_z\) is even because the projection is even. Define
\[
 \Xi_{H'}=\sum_{\substack{z\in A-H'\\ t_z>0}}(t_z-1)
             +\sum_{\substack{z\notin A\cup H'\\ t_z>0}}(t_z-2).
\]
Let D be the graph of the selected new physical paths alone, including their interiors. Let \(u_{H'}\) count its nonempty components avoiding H', and \(v_{H'}\) count those avoiding **both** H' and A. In particular \(v_{H'}\le u_{H'}\); the former is zero if each new component meets the old system. A connected new component can comprise many paths sharing endpoints, including at old occupied sites.

**General finite mixed-fee theorem.**
\[
 \boxed{\displaystyle
 \sum_{i\in J}p_i\le \frac12 W_H(F)+
        \beta q+
        \frac{\lambda}{2}(\Xi_{H'}+u_{H'}+v_{H'}) .}            \tag{1}
\]
Here \(p_i\) is the actual length of the designated selected path. The bound holds for every Q and every physically compatible even projected subset J, so one can minimize the right side over choices of promotion **after** the subset has been chosen. There is no assumption that any particular new component reaches H, no bound on degree at an occupied site, and no common path-price cap in (1). Fixed H is the special case \(q=0\). If non-H' endpoints are distinct old sites and each new path is anchored at H', it specializes to Mabel's complementary payment without the extra penalty term.

## 2. Proof of the component charge

For an ordinary old site \(z\notin H'\) with old degree \(2r\), the sum of its two comparison degrees is \(2r+2t_z\). If \(t_z>0\) both comparison degrees are positive, so the excess contribution summed over the two comparisons is \(r+t_z-2\). Subtracting its original contribution \(r-1\) gives \(t_z-1\). If \(t_z=0\), the summed excess equals \(r-1\) unless both comparison degrees are positive, in which case it equals \(r-2\). Call the latter an ordinary **saved site**. At an off-old endpoint z not in H', the two degrees are both \(t_z\), so the increase in summed excess is \(t_z-2\). New open interior sites are bivalent in both graphs and contribute zero. Thus, writing \(s\) for the count of saved sites,
\[
   e_{H'}(F_1)+e_{H'}(F_2)-e_{H'}(F)=\Xi_{H'}-s.              \tag{2}
\]

Build a graph whose nodes are the nonempty components of \(F_1\) and of \(F_2\). Connect two such nodes of opposite comparison at any physical site shared by their edge supports. We need only the following overlap edges:

* a shared old site outside every new path component;
* one edge for each connected component of D.

The second replacement is legitimate: all edges of any connected new component occur in **both** comparisons, so it is wholly inside one component of each. All its shared sites would connect the same pair of nodes. These overlaps still encode exactly the connected components of the union \(F\cup D\): any traversal across the two comparisons changes component nodes at a shared actual site, and a traversal entirely in one comparison stays in its node.

Mark nodes meeting H'. Orient a spanning tree of each overlap component toward a marked node when one exists, choosing an arbitrary root otherwise. Every unmarked node except the root of an entirely unmarked tree has one outgoing tree edge. Any overlap edge used in this charge is incident with an unmarked node. A shared site outside D that pays such an edge cannot be in H'; it is a saved site because it received no new incidence and both old degree selections were positive. A new-component overlap edge that pays the charge cannot meet H' either, since then both of its nodes would be marked. Thus
\[
               c_{H'}(F_1)+c_{H'}(F_2)
                \le s+u_{H'}+c_{H'}(F\cup D).
\]
Adding D can merge old components and can touch H' even if they previously avoided H'. It cannot split an old component in the union. The only additional union components avoiding H' must consist entirely of new edges and avoid A. Therefore \(c_{H'}(F\cup D)\le c_{H'}(F)+v_{H'}\). Together with (2), this proves
\[
          P_{H'}(F_1)+P_{H'}(F_2)
            \le P_{H'}(F)+\Xi_{H'}+u_{H'}+v_{H'}
            \le P_H(F)+\Xi_{H'}+u_{H'}+v_{H'}.
\]
The new edge counts add up to \(m+2\sum p_i\). Optimality gives at most \(W_H(F)+\beta q\) for each \(W_{H'}(F_j)\), by comparing with the same initial free set H0. Substitute the last penalty inequality into their summed scores and rearrange to get (1).

In this proof every saved site is a single actual physical site. Sharing nodes or multiple edge occurrences in an Euler tour does not generate more savings. This is why high-degree hubs can be kept in the repair without pretending they are free for the penalty.

## 3. Universal price cap without a bound on the incidence mass of H

For every choice of H',
\[
                         \Xi_{H'}+u_{H'}+v_{H'}
                  \le 2|J|.                                 \tag{3}
\]
Charge this component by component in D. A new component avoiding H' but touching A has at least one nonfree old endpoint, hence at least one subtraction of one in \(\Xi\). It pays for its single \(u\) contribution. If it also misses A it has an even-degree nonfree off-A endpoint (including a closed-loop endpoint), contributing a subtraction of at least two in \(\Xi\). This pays both u and v. A component meeting H' requires neither charge. The remaining total is at most the sum of endpoint incidences, \(2|J|\). Open internal sites are not counted. This handles all loops and all multiple-arrival cases.

Apply the theorem at Q empty to a bank of paths of prices above \(\lambda+s\), with \(s>0\). Drop at most \(k_F+a\) paths to repair parity, where a counts actual additional off-A labels appearing in the bank. By (3), the surviving sum of \(p_i-\lambda\) is at most \(W_H(F)/2\). Thus
\[
     \#\{i:p_i>\lambda+s\}\ \le\
                            k_F+a+\frac{W_H(F)}{2s}.           \tag{4}
\]
A sharper ordinary-end version is available when all endpoints are distinct occupied sites: every unanchored new component is one path, repeated-end excess is zero and \(v=0\). Replace \(\lambda\) in (4) by \(\lambda/2\) and put \(a=0\). This improvement is independent of the ambient degree or even-degree mass at H. For general paths and \(s=\lambda\) it gives a cap \(2\lambda\) after \(O(h+c_H+a+m/\lambda)\) exceptions, improving the separate \(4\lambda\) cap of even_occupied_hubs §2 without its use of \(\lambda\sum_{H}d_F(v)\). The later ordinary-rail count in that argument still needs control of the degree mass at H; removing that separate hypothesis is **not** claimed.

## 4. Separate fee decisions at each occupied receiver

Now use exactly the bank in even_occupied_hubs: one distinct ordinary start per arm, each terminal in a set Y of occupied sites disjoint from the starts; Y is outside H. The supports are private off the terminal labels. This bank on its own consists of stars with ordinary leaf tips. For a hub y let \(J_y\) denote the selected arms there, \(t_y=|J_y|\), \(P_y=\sum_{i\in J_y}p_i\). Empty stars can be ignored. For an unpromoted hub the repeated excess is \(t_y-1\), plus one possible new-component charge; no wholly new component charge occurs because the star already meets A. If promoted, both charges vanish. Each ordinary start has t=1 and no excess. Therefore (1) gives the **mixed** inequality
\[
         \boxed{\displaystyle
         \sum_y P_y\le
             \tfrac12 W_H(F)+\sum_y\min\{\beta,\lambda t_y/2\}.} \tag{5}
\]
Each hub may independently pay one promotion fee or pay its visit cost. No rate assumption relating \(\lambda,\beta\), the number of labels, and the price scale is needed for this finite inequality. In the fixed-H variant retain only the unpromoted choice. The inequality remains valid even for a repeated terminal which was already a branch site in F: the old r cancels from the excess calculation. Since all endpoints are occupied, at most \(k_F-1\) paths need be dropped for parity, independent of **how many occupied labels** Y there are.

Two quantitative consequences for the growing even_occupied setting \(h=O(m/\lambda)\), \(k_F\le h+m/\lambda\), \(\lambda\to\infty\). First, for any chosen \(s\to\infty\), all but \(O(m/\lambda+m/s)\) arms have \(p_i\le\lambda/2+s\): take only the apparently expensive arms, use (5) with no promotion and discard the stated parity repair. In particular discard the \(O(m/\lambda)\) arms with \(p_i>\lambda\) for the following computations.

For each remaining full hub star (before parity repair) define its potential gain
\[
  G_y=\max\left\{
            \sum_{i\text{ at }y}(p_i-\lambda/2)_+,\quad
            \left(\sum_{i\text{ at }y}p_i-\beta\right)_+
            \right\}.
\]
Choose the maximizing mode independently at every hub: retain only the positive individual gains in the unpromoted case; retain every arm if the promoted total gain is positive, or none if zero. This is a physically permissible subbank because the supplied supports are private. Repair parity, paying at most \(k_F\) deleted paths each of price at most \(\lambda\). Dropping these paths reduces the total gain of the chosen modes by at most \(\lambda k_F\), since deletion lowers the optional visit bill, and promoted stars that become empty can withdraw their fee. Applying (5), or the corresponding chosen modes in its proof, gives
\[
                            \sum_y G_y\le W_H(F)/2+\lambda k_F
                                                 =O(m).       \tag{6}
\]
This is a **separate upper bound on aggregate positive gain available at different occupied receivers**, despite arbitrary price scales and high hub degree.

Suppose the original arms have \(p_i\ge R\to\infty\) and count \(\Omega(m)\). Equation (6) implies that the remaining full stars with price sum exceeding \(2\beta\) together contain only \(O(m/R)=o(m)\) arms: at such a star \(G_y\ge P_y/2\). Discard these highly priced stars and the high-price individual tails just bounded. The remaining positive density of arms lies at hubs with
\[
                         \sum_{i\text{ at }y}p_i\le2\beta,
                    \qquad t_y\le 2\beta/R.                   \tag{7}
\]
If desired prune low-multiplicity labels as in Mabel's argument, preserving uniformly diverging load. Combining (7) with at least \(\delta m\) remaining arms and y receiving labels shows that \(\beta\ge c_\delta mR/y\). More precisely promotion is excluded individually only when its cost matches the star's total price budget. In particular any supplied family in which all but o(m) arms have hubs with total price much larger than \(\beta\) is now impossible. At fixed H it suffices that a positive density of prices exceed \(\lambda/2\) by a uniformly diverging amount. The actual surviving alternative has neither of those guarantees: R may be much smaller than \(\lambda\), and \(\beta\) may be larger than every star's total price. The inequality does not permit choosing parameters after seeing an optimizer and treating it as the optimizer at the new parameters.

## 5. Connected endpoint groups, including the rail-station alternative

Consider instead a new bank whose endpoints all lie in A, perhaps with two repeated ends per path. Take connected components of its **actual new path graph**. In a component K avoiding H, write \(t_y>0\) for the incidences at its occupied labels. The exact supplementary cost allowed by (1) at this component is at most
\[
        \sum_{y\in K\cap A}\min\{\beta,\lambda(t_y-1)/2\}
          + \hbox{an extra anchoring cost of at most }\lambda/2. \tag{8}
\]
If at least one label is optimally promoted in the independent choices, the extra cost is zero. Otherwise the best choice is to pay \(\lambda/2\), or promote a single label whose incremental price is smallest, whichever is cheaper. If K already touches H the extra cost is zero throughout (ignore those free label terms). This follows by optimizing the component charge \(u\) in (1); \(v=0\). The two-end repeated-label case is not the same as charging a separate branch penalty per arm end. It is possible for the whole connected new component to be anchored by one free label rather than licensing every other label without a fee.

There is a concrete application alongside Mabel's [rail reactivation](https://github.com/EvanDashRust/Conjecture-Killers/blob/568ca6b0e83a87266525f06e3281103fd36679f2/Research/Erdos64/work/astra63/rail_reactivation.md), in the situation where its station rails and their private arm supports lie entirely outside the actual chosen even system A except at Y. (That lemma was stated for a different, maximal-path objective; the condition about the **same** even optimizer cannot be inferred.) Pair successive stations on each such rail, ignoring one remainder if needed, and join their arms by the actual intervening rail subpath. The resulting Y-to-Y bank is physically private off Y; equal labels give actual loops. Two original arms supply independent small changes but for (1) we simply use their designated actual lengths. Their rail turns are disjoint. This yields \(\Omega(mR)\) private new paths when there are \(\Omega(m)\) rails with \(\Omega(R)\) stations. If these paths occur outside the same even F, repair parity at its components, losing at most \(k_F-1\). Promotion of all involved Y sites now gives the price sum bounded by \(W_H(F)/2+\beta|Y|\) and (8) permits cheaper mixed choices. In particular a dense station family forcing total new price \(\Omega(mR)\) at \(k_F=o(mR)\) entails \(\beta |Y|=\Omega(mR)\). A bounded-price station alone cannot evade by repeated visits at two occupied labels. This is a conditional interface for using the many-station theorem on the optimizer, **not** a transfer that assumes distinct objectives are the same or a solution to the rail-reversal and multi-contact target branches.

## 6. Audit and precise residual obstruction

The new Mabel work also introduces a [degree regime separation](https://github.com/EvanDashRust/Conjecture-Killers/blob/568ca6b0e83a87266525f06e3281103fd36679f2/Research/Erdos64/work/astra63/degree_regimes.md). In the concentrated case the even perimeter is comparable to ambient order and the short H,H sectors carry nearly all of it under the stated embedded hypotheses. In the uniformly integrable case there is an optimizer with small total ambient degree at H relative to m, so its long ordinary rails support even_occupied_hubs. A growing uniformly **bounded** degree family cannot supply the diverging receiver multiplicities in that theorem. For general uniformly integrable degrees, m need not be comparable to ambient n; the occupied-hub conclusion only says the degree is concentrated relative to m, not necessarily n. We must keep this distinction. The outputs of (6)–(8) now describe which fee and price regimes still permit these occupied receivers. In particular they isolate the problem of many moderately priced arms at individually affordable unpromoted hubs. They do not establish an unrestricted absolute ceiling. The concentrated short-sector branch is still separate.

[Controls](Pass-528-controls.js) and [receipt](Pass-528-controls.txt) independently test the general complementary penalty and coarse incidence bound on 5,000 arbitrary parity fixtures (including repeated sites, off-old endpoints and 2,922 actual loops); 1,000 exact finite promotion-cost enumerations verify the connected-group formula. The proof is combinatorial, with prior written optima and growing-source theorem dependencies, not an end-to-end Lean result. Synthetic tests are not claims about minimum dyadic-free graphs.
