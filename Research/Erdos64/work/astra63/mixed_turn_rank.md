# The cost of individual parity exceptions and two numerical obstructions

31 December 2026 UTC. This is a finite calculation for [intervals at the turns of a cubic quotient](rank_intervals.md#3-using-turns-instead-of-edge-costs). It permits an exceptional parity in that test. A general removal of the parity hypothesis at the level of prescribed turn intervals alone is impossible, even at very small order. The numerical examples are **not graphs witnessing a failure of Erdős–Gyárfás**.

## 1. Setup

Let Q be a nonempty connected simple cubic quotient on n sites, of cycle rank \(r=n/2+1\). At each unordered pair of distinct incidences at v prescribe an integer \(a_{ij}\ge 2\), including one outgoing seam. Assume that each simple quotient circuit C with j turns independently provides all sums obtained by choosing integers in
\[
                         [a_{ij},2a_{ij}-1]
\]
at its turns. Write \(A_C\) for the sum of the starts, so this gives \([A_C,2A_C-j]\). This can also be a purely numerical hypothesis with no physical realizations. Call a site exceptional when the sum of its three starts has the minority parity. Fix either choice in a tie. Let B be the set of these sites and \(b=|B|\).

Suppose every indicated interval misses the powers of two at least four. For each C let D be the largest power strictly below \(A_C\). Then
\[
 D\ge(3j+1)/2,\qquad 1\le s_C=A_C-D\le(j-1)/2 ,
\]
since \(2D>2A_C-j\) and \(A_C\ge2j\). In particular all such D exceed their j. In characteristic two use the polynomial
\[
                      P(t)=\sum_F t^{\sum_{C\in F}s_C}
\]
over edge-disjoint simple-cycle families, including the empty one. These are exactly even edge sets, since Q is cubic. In particular \(P(0)=1\).


## 2. A direct inequality

We claim
\[
             r-b\le \operatorname{ord}_{t=1}P
                  \le \deg P
                  \le \left\lfloor (n-1)/2\right\rfloor=r-2 .    \tag{1}
\]
Consequently the rank test forces a physical dyadic even with **one arbitrary site of opposite parity**. More generally if the actual intervals reach \(2A_C-b_C\), with \(D\ge |C|\) under dyadic exclusion, the last bound can use \(\max_F \sum_{C\in F}\lfloor (b_C-1)/2\rfloor\). The setup gives the upper estimate by disjointness.

At each exceptional site choose one pair of incident edges \(e_v,f_v\) and subtract one at just this turn. This is only a change to an auxiliary principal cost. The altered starts all have the same sum parity at their respective sites. Hence as in the cited argument their total cost is a sum of **integer edge charges** over the circuit. In detail the three incidence charges at a site are recovered as half the sum of the two turns involving that incidence minus half of the opposite turn. They are all integers or all strict half-integers throughout Q. Summing the two charges on each edge gives its weight \(w_e\).

For an even edge set with bits x the original sum of starts therefore equals
\[
                  \sum_e w_e x_e+\sum_{v\in B}x_{e_v}x_{f_v}.
\]
Take any residual graph obtained by deleting edges of a correction family W. Let its rank be \(r'\), and \(b'\le b\) count exceptional sites not on W. At any site visited by W the remaining degree is one, so all bits there vanish. We claim the sum of the monomials of original starts over the residual even sets vanishes to order at least \(r'-b'\) at one.


Indeed expand using \(t^{w_e x_e}=1+(t^{w_e}-1)x_e\) and \(t^{x_ex_f}=1+(t-1)x_ex_f\), allowing Laurent weights in the auxiliary calculation. If a term takes p edge factors and q turn factors beyond the constants, it has order at least \(p+q\). Its sum over the binary cycle space is zero unless \(p+2q\ge r'\), since the incidence constraints on those coordinates must have full rank for an odd fiber count. Thus \(p+q\ge r'-q\ge r'-b'\).

Finally replace \(t^{A_C}\) by \(t^{s_C}\). Each correction vanishes to order \(D\) since the difference equals \(t^{s_C}(1+t)^D\). In the [deletion expansion](dyadic_slack_rank.md#2-the-deletion-identity) the contribution of W therefore has order at least
\[
             r'-b'+\sum_{C\in W}D_C\ \ge\ r-b ,
\]
by the edge bound on rank loss. This proves (1).

## 3. Countermodels to a free parity rule

Here are two numerical assemblies. Specify the starts in lexicographic order of neighbor pairs at each site, the neighbors ordered increasingly. Each turn offers the entire interval in §1 and no other price in the model.

* Take edges \(02,03,04,13,14,15,24,25,35\) of a triangular prism. The six triples are
\[
 (250,2,2),\ (251,2,249),\ (7,2,2),\
 (2,2,253),\ (2,56,4),\ (2,2,3).
\]
The three odd sites are \(2,3,5\). The 14 simple circuits avoid all dyadics in the stated intervals. There are 16 even sets. The order at one and degree of P both equal two, at cycle rank four.


* For small numbers as well, take edges
\(03,06,07,14,15,16,24,25,27,36,37,45\) and the triples
\[
  (2,2,3),\ (3,2,2),\ (4,2,2),\ (2,2,4),\
  (5,3,2),\ (5,3,3),\ (3,5,2),\ (3,5,2).
\]
The three odd sites are \(0,1,5\). Every local triple satisfies \(a_{ij}\le a_{ik}+a_{kj}\), so all the incidence charges of the **original** starts are nonnegative. All 22 simple circuits again avoid the dyadics in their entire intervals. There are 32 even sets. The order and degree both equal three at cycle rank five.

These examples disprove the unqualified interval-sum implication even for nonnegative charge data. They do not disprove the version where each \(a_{ij}-1\) is the actual shortest distance in a three-pole. The second example fails that strict metric condition, for instance at site 2. Genuine physical pieces could supply additional prices or additional cycles. The examples have no physical existence claim.

[Exact check](check_mixed_turn_rank.py) and [full interval receipt](check_mixed_turn_rank.txt). The verifier uses no external packages. It forms every sum by literal independent additions, checks every simple quotient cycle and evaluates the two polynomial orders. Search used a bounded integer feasibility experiment. The displayed controls are independently replayed by the verifier. No completeness claim for the search is needed or made.


## 4. Two adjacent exceptions and cuts

If the minority class consists of two adjacent vertices, delete the edge joining them in the quotient, retaining all sites. The rank drops by at most one, and the capacity stays n since the two resulting bivalents still count one each. At either of these bivalents there is just one turn left. Its incidence charges can be chosen in the same integer or strict-half-integer class as at all the other sites. Thus every remaining circuit is priced with integral edge charges and \(2r'\ge n\), contradicting [the interval theorem](rank_intervals.md#1-from-actual-intervals-to-a-dyadic).

More generally delete any edges while retaining minimum degree two. Let \(b'\) be the number of exceptional **trivalent** sites still present, choosing the minority class anew in each component. Exactly the same proof as (1), choosing the two local charges at every bivalent as above, gives
\[
              r'-b'\le\lfloor(n-1)/2\rfloor.
\]
Thus every such deletion must have rank loss plus the remaining exceptional count at least two. In particular deleting any set of bridges of pairwise disjoint ends has no rank loss, even when splitting the graph into several components. The stated tests all concern the original single-visit turn menus.


## 5. Extra turns or gaps above the selected intervals

Allow arbitrary nonnegative integer bonuses \(g_{ij}\) at each turn, requiring the extended independent intervals \([a_{ij},2a_{ij}-1+g_{ij}]\). Write \(g_C\) for their sum on C. Then \(2s_C\le j-1-g_C\). By [the half-cut bound](half_cut_rank.md#5-cubic-mixtures), if the alternating rank is \(2k\) and there is no physical dyadic, some nonempty family F satisfies
\[
     n-l(F)+|F|+\sum_{C\in F}g_C \ \le\ 2k-2 .
\]
Indeed \(\deg P\ge r-k\) and every nonempty score is bounded as above. Thus at rank four **two distinct sites offering one extra unit at every turn suffice**. The inequality charges one unit for each such site whether missed or used, and the family itself costs at least one. Without those bonuses and at rank four, a maximizing F is either one circuit on n or \(n-1\) sites or two circuits on all n sites, and \(P=(1+t)^{r-2}\) by (1) with the half-cut valuation.

The turns need not supply the whole extra interval separately. For example, let \(\gamma_v\) bound below the length of every quotient circuit visiting v. If a turn at v offers, in addition to the original interval, any single price from \(2a_{ij}\) through \(2a_{ij}+\gamma_v-1\), that turn can pay one bonus. For one circuit, order the extra choices by nonincreasing gain t above the corresponding original upper endpoint. Thus \(1\le t\le j\). Use the intervals obtained by taking the first i extras at their fixed new prices and keeping the old intervals everywhere else. The upper endpoint rises by \(t_i\) at step i. The new interval joins the preceding one if \(t_i\le j-i+1\), since the remaining old widths total at least \(j-i\). This holds at the first step. At a first failure, the previous \(i-1\) steps have already gained at least
\((i-1)(j-i+2)\ge j\), enough to cover all requested bonuses. This uses only one real turn per site in any test.

The final verifier check tests all 66,188 sorted lists of these extra gains at lengths three through nine, including absence of an extra price. It uses old width one throughout. The proof permits larger widths.
