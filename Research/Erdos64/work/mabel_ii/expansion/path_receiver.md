# Many divergent private arms at a complete star

2 January 2027 UTC. Use the strict minimum, arm and access hypotheses of [Vivian 967](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-967.md), [968](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-968.md) and [969](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-969.md). This eliminates the case where all the original private arms have bounded detour ratio and the **core** is at bounded relative scale. It does not impose the latter bound on the full star. In particular the longer continuations in [973](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-973.md) cannot be the only way to pay for the divergence in this regime.

## 1. Statement

Use actual x-arms \(U_i\) with different ordinary joints \(v_i\), true x-to-joint minima and maxima \(d_i,P_i\) counting all leads. Write L for the set of old labels other than x and K for their actual return core. Put \(D=m-a\to\infty\) and \(B=\max_{y\ne z\in L} H_{yz}\). Suppose
\[
               |L|\ge2,\qquad B\le(D-6)/3,\qquad m\le R_0D
\]
for some fixed \(R_0\). Assume the complete-star decomposition at this bound, including the private-leaf hypotheses. Use the [guarded damaged slope](shared_margin_damage.md#1-statement) at strict order and the [signed estimate at many joints](path_marks.md#3-a-separating-estimate-for-attached-arms). No claim here uses Pass 804's disputed rate.

For every fixed \(R\ge1\) there is \(a_{R,R_0}>0\) such that **each** actual private branch at a label in L contains at least
\[
                       a_{R,R_0}D
\]
different joints of arms with \(P_i>R d_i\). For \(|L|=2\) use the one entire two-terminal K as the only branch. Thus in total there are at least
\[
               \boxed{\ a'_{R,R_0}\,|L|D\
                       \text{ such distinct original arms.}\ }   \tag{1}
\]
One need not assume a bound on \(H_*=\max_y H_{xy}\). In particular \(\min_y H_{xy}/D\to\infty\), by the all-incident inequality of Pass 967 at even one of these arms. The stronger conclusion is multiplicity and location inside each branch. In fact §4 chooses one list at a fixed threshold, retaining a coefficient independent of R while the order threshold can depend on R.

## 2. Linear loss even at the one-third boundary

For \(|L|\ge3\) take a private branch A at y with its sole ordinary joint w as in [969 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-969.md). Use just the ordinary open set and its actual y,w incidences. Write d,p for the through extrema in this connected physical graph. The inequalities there give
\[
              d\ge D/2-B/2\ge D/3,\quad
                      p-d\le B\le d,\quad p\le m+B .
\]
For two labels use their whole core K and \(d\ge D\) instead, with the same remaining inequalities. All these tests are strictly below N. Every open site has at least two incidences in the test, by membership in the original through core. Let f count low sites in the open part. Each costs only one unit of ordinary deficit. The two terminals cost at most two further units together. Thus the first inequality of [the damaged margin](shared_margin_damage.md#1-statement), at its fixed constants \(\delta_*,K_*\), gives
\[
             (K_*+2)(f+2)\ge(2+\delta_*)d-p
                                           \ge\delta_*D/3.       \tag{2}
\]
This is the step upgrading the constant loss at \(B=(D-6)/3\) under additional guarded inputs. At \(B\le(1/3-\epsilon)D\) for fixed positive \(\epsilon\), the finite charge of Pass 969 suffices for this step.

Every one of the f sites other than the possible original defect is a joint of an omitted original x-arm. In particular a sole arm is impossible at large D before imposing any condition on the arms. We are now in the multiple-arm case, with different joints, q-free arm interiors and \(d_i>D/3\) by the cited private-arm conclusions. Here q denotes the possible true defect of the one-defect minimum.

Every cycle in the branch test costs at most \(2p\). Indeed every ordinary open site is on a true y,w passage. Its occurrence on an old proper through path can only enter and leave this part by those two contacts, since one visit to a single boundary site cannot support an excursion returning to that site. The same assertion holds by definition at two labels. Complete by a marker between the contacts. The resulting graph is 2-connected since it is a union of cycles sharing the marker. Use disjoint approaches from the two contacts to distinct sites of any old cycle, with trivial paths at hits. They cannot use the marker. The two arcs give individual actual through choices, bounding the cycle by \(2p\). No bound on a longest prefix inside this graph follows from this alone.

## 3. Removing the upper cutoff on the rest of the star

Call an x-arm good at R if \(P_i\le R d_i\). In the branch take as M all its **open** joints of good arms. These true arms have signed excess at least \(\gamma d_i/2-O_R(1)\) by the [connected test](label_detour.md#1-statement-and-price-input) on each arm with its two contacts, as in [971 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-971.md). This uses at most two low sites there. Thus one may use \(\lambda=\gamma/7\) at scale D for all large D.

If \(b_A\) counts the open joints of the other arms, there are at most \(b_A+3\) low sites outside M including both ends of the test. Its circumference is at most \(2(R_0+1)D\) by §2. For \(|M|\ge2\), (4) of [the separating estimate](path_marks.md#3-a-separating-estimate-for-attached-arms) gives \(b_A+4\gtrsim_{R_0,R}D\). Indeed x is outside this graph, the original approaches from x meet it only at their separate joints, and a connector within it can visit other joints without touching either installed arm. If \(|M|\le1\), use \(f\le b_A+2\) in (2). This gives the claimed linear count in either case. Different private branches have disjoint ordinary interiors by Pass 969, and each y has at least one. Thus we may add the counts, proving (1).

## 4. A single family for all the ratio and volume tests

Use (1) of [the connected signed bound at every fixed power](path_signed_scale.md#1-statement), with its extra fixed-power inputs, at coefficient \(c>0\). Take
\[
                          0<\lambda<\min(\gamma,c)/10 .
\]
Rerun §3, this time designating **every** joint whose arm contains an interval of signed excess at least \(\lambda D\). No ratio hypothesis enters the separation once the actual intervals are given. The other arms still number at least \(a_{R_0}D\) in each branch at a fixed positive coefficient depending on the indicated inputs. Call them the retained list. If using just the ratio comparison, omit c in the choice of \(\lambda\).

By the connected comparison at any fixed ratio R, every retained arm has \(P_i>R d_i\) at sufficiently large D. Indeed the opposite implication would give excess \(\gamma d_i/2-O_R(1)>\lambda D\). Moreover at physical order \(v_i^*\) of the arm with both contacts, the power estimate gives, for every fixed \(\epsilon>0\),
\[
     c d_i-\lambda D\le C_\epsilon(3+(v_i^*)^\epsilon),
                         \qquad c d_i-\lambda D\ge (c-3\lambda)d_i.
\]
Consequently **the same list** has \(v_i^*>d_i^A\) for every fixed A at sufficiently large D, uniformly in i. With the extra inputs for (2) of the connected bound one gets
\[
                 v_i^*\ge\exp(c_1\ln^{4/3}d_i)
\]
at some absolute \(c_1>0\). The interiors of the arms are disjoint. Thus the owner order is at least \(a''_{R_0}|L|D\) times the minimum of these order bounds up to fixed factors. The proof of the fixed-power assertion uses the independent unweighted route, even if the extra quantitative inputs are set aside.

## 5. An additional internal cycle at each selected arm

On the uniform list let \(c_i\) be the circumference in the arm with its ends, raised to at least three. By [the central interval](path_sections.md#5-the-full-interval-theorem)
\[
                        P_i-2d_i-3C_0'(c_i+3)<\lambda D.
\]
Since \(d_i=o(P_i)\) and \(D<3d_i\), this implies \(c_i\gtrsim P_i\), including at a smallest minimum. All the cycles are real.

There is also a verification using only the earlier ratio condition. We can require the arms counted in (1) also to have physical circumference at least a fixed positive fraction of \(P_i\), on increasing the fixed ratio threshold first. For this observation use any different original arm as a partner chosen at a **minimum**. In fact the single-arm inequality \(d_i\ge D/3\) is a lower bound. It supplies no upper bound on that partner. In using the following argument we choose a partner of no greater minimum than the current arm, omitting at most one smallest arm globally.

The two joints have a true connector in K of price through \(2(m+B)\) as in [973 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-973.md). Each joint is on a proper route between two L labels of cost through \(m+B\). Reach a nearer label, connect labels once, and erase any repetitions. Thus one true x-to-\(v_i\) exterior has price
\[
                         h_i\le d_i+2(m+B)\le(7+6R_0)d_i .
\]
It misses the current arm openly. By [the central interval](path_sections.md#5-the-full-interval-theorem) with two low sites its signed excess satisfies
\[
                    P_i-2d_i-3C_0'(c_i+3)<h_i,\qquad
                       c_i=\max(3,\operatorname{circ} U_i)
\]
with both terminals included in the circumference test. At \(P_i>2(9+6R_0)d_i\) this gives \(c_i+3>P_i/(6C_0')\). For large D this proves the extra assertion, weakening the coefficient to \(1/(12C_0')\). At least \(a'_{R,R_0}|L|D\) actual cycles are obtained up to changing the positive constant. They are in separate closed arms and can share only the common x. In particular they are not all asserted vertex-disjoint.

This argument concentrates the remaining question on actual high-ratio arms with large internal cycles. It does not bound the complete-star scale, rule out disjoint expensive pairs or the triangle alternative, or prove an absolute vertex ceiling. [Controls](path_receiver_check.py) and [receipt](path_receiver_check.txt) check the arithmetic and physical closing conventions.
