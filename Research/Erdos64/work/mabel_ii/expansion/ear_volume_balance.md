# Balancing the two physical costs inside a low-width arm

2 January 2027 UTC. An inexpensive marked return within a large rigid skeleton can be expensive to make usable on the required terminal path. Conversely failing to reach another start through a first marked link can demand expensive single-site repairs. We make the two losses comparable by taking the return budget almost square-root in the tested price. A third alternative retains actual private arms with the earlier arithmetic restrictions.

## 1. Statement

Use all hypotheses of [the physical arm descent](radial_affordable_descent.md#1-result). In particular in a 2-connected physical host of order n under the comparison guards and at bounded original damage we start with a genuine full two-contact open test of strict order, an actual exterior bypass and maximum at least \(D\ge n^a\) for some fixed \(a>0\). Its true proper prices through D contain no integer interval of width \(k=n^{o(1)}\), \(k\ge2\). Take an available exponent \(q>2\) in the [moving deletion cost](radial_moving_hubs.md#1-the-count).

For every sufficiently small fixed \(\epsilon>0\) there is a descendant at a price \(D^{1-\epsilon}\le d\le D\) with a logical terminal route of length \(m\ge d^{1-\epsilon}\) and one of the following:

* A disjoint family of physical tests inside the occurrence, each made on a connected support with one or two of its own vertices removed. Two surviving sites on this support are connected but far apart after those deletions. The total volume required in the original X satisfies
\[
                    \boxed{ n\ \ge\ m\,d^{q/2-\epsilon}.}        \tag{1}
\]
We give the sizes of the supports and the separate distance inequalities in §2.
* The [entire private-arm conclusion there](radial_affordable_descent.md#1-result) holds on \(\Omega(m)\) starts. In this version the logical length budget per arm is \(t=\lfloor d^\theta\rfloor\) with \(\theta\) just below \(1/2\), every arm has fewer than k marked links, and all its prices extend with a single fixed exterior below d. The number of labels is \(O(m d^{-\rho+o(1)})\) for a fixed \(\rho>0\); the price threshold with only \(O(1)\) complementary pairs at each retained arm is \(\lfloor d^{\rho/2}\rfloor\). The total complement count on an arm is \(O(k\ln(2k))\), and its entire menu has no interval of width k. There is no claim that multiple arms at one hub are independently usable beyond the verified pairs.

Moreover for any number \(b_0\) of such initial tests with disjoint open sets meeting only at common exterior poles, if a fixed positive fraction give the first alternative then
\[
                      n\ \ge\ b_0\, D^{1+q/2-O_q(\epsilon)} .    \tag{2}
\]
In particular on the linear family of the [long turn alternatives](radial_apex_arms.md#1-statement-at-a-growing-turn) this case costs at least \(D^{2+q/2-O_q(\epsilon)}\) in the scale of the original turn. To make this reading precise take the cap in the initial tests to be \(D_{\rm turn}/100\), decreasing the fixed positive factor further if necessary for their actual maxima. Use the threshold k above their guaranteed interval widths, of subpower size with the quantitative choices. This reading is conditional on the availability of those true private tests. The volume charge does not yet eliminate the other alternative.

## 2. The two costs

At a descent call use \(L=\lceil\log_2(2n)\rceil\), and parameters
\[
       J=\lceil8/a\rceil+10,\qquad
       0<\eta<\epsilon/(10J),\quad
       0<\lambda<\eta/10,\qquad
       \theta=1/2-\epsilon/(4q),\quad \rho=\epsilon/4.
\]
Use [the low-width opening](radial_affordable_rigid.md#1-statement) at exponent loss \(\lambda\), so \(m\asymp d^{1-\lambda}\). In particular m need not be of order \(d^{1-\theta}\). Use \(U=\lfloor d/(4R)\rfloor\) for the logical terminal budget, where \(R=d^{o(1)}\) pays for the marked price pairs and true minima. We have \(m+(2k+1)t\le U\) eventually. Mark the nonbare links. Write N just in this paragraph and the next for a maximum vertex-disjoint packing of marked P ears through t, with tips counted and the two marker ends avoided.

If \(N\ge m d^{-\rho}\), apply the [decreasing layers](short_connectivity_certificate.md#5-consecutive-groups-in-decreasing-layers) with
\[
              Z=\lceil500 k^2 L(m/N+t)\rceil=d^{\theta+o(1)} .
\]
The depth logarithm there can be increased to L. There are \(j\ge m d^{-\rho-o(1)}\) disjoint H of order in edges at most Z, with distance lower bound \(\Lambda=\lfloor U/(100Z)\rfloor=d^{1-\theta-o(1)}\) after deletion of a specified pair.
Lift at the true minima. The supports occupy at most \(ZR=d^{\theta+o(1)}\) edges each. The two surviving sites are at distance above \(\Lambda-2R\) after the specified physical deletions, by [the lifting test](short_connectivity_certificate.md#3-marked-returns). This exceeds the price requirement in the moving deletion bound since \(\theta<1/2\) and the protected scale is of subpower order. Hence
\[
          n\ge j\,d^{q(1-\theta)-o(1)}
                  \ge m d^{q(1-\theta)-\rho-o(1)} .
\]
Here \(q(1-\theta)-\rho=q/2\), leaving room for all constant and logarithmic losses.

Below that packing threshold apply [the residual cover](ear_residual_cover.md#6-interaction-with-the-bare-approach-and-first-deletion-test). Its costs show the total label count including the earliest short blocking is \(O(m d^{-\rho+o(1)})\). If the one-site failures occur at a linear number of starts, their pairwise disjoint connected physical supports have order at most \(O(L+R)\) and distance after deletion at least \(\Omega(t/L)\). Now the same moving deletion bound gives
\[
                  n\ge m d^{q\theta-o(1)}
                          =m d^{q/2-\epsilon/4-o(1)} .
\]
These two calculations give (1).

## 3. The arm price at the larger logical cutoff

In the remaining case use [the private labels and their actual extensions](radial_affordable_labels.md#4-which-arm-prices-extend-to-a-short-terminal-path). All their short route conditions hold since \(t=d^\theta,\ \theta<1/2\) and \(m+(2k+2)t\le U\) eventually. Losing \(O(k|Q|)\) arms still costs \(o(m)\). Each retained arm has its fixed extending logical route of length at most \(m+2t\), hence **fewer than k marked links** even if those links admit arbitrarily expensive individual choices.
If at least half have a link of maximum at least \(d^{1-\eta}\), they give disjoint open tests at scale \(\lfloor d^{1-\eta}\rfloor\) as in [the private descent](radial_affordable_descent.md#3-either-descend-or-price-the-entire-arm). Use a smallest one. The extension cost through the other links at minima is \(O((m+2t)R)+o(d)=o(d)\), leaving the required room below the earlier cap. At most J such transitions are possible by the same calculation since every surviving scale exceeds \(D^{1-\epsilon}\) and each transition drops the order by a factor at least \(n^{a/3}\) eventually.

Otherwise retain the arms missing all those links. The total maximum of each is at most
\[
                        t+k d^{1-\eta}=o(m),
\]
since every unmarked edge of the skeleton is a bare unit. Multiplying the large price by t instead would not suffice here. Therefore every actual option lifts to the current test within the cap d. Take the common count of [§4 of the label proof](radial_affordable_labels.md#4-which-arm-prices-extend-to-a-short-terminal-path), exactly as in the previous descent. For the smaller absolute complement count use \(B=\lfloor d^{\rho/2}\rfloor\), since \(B(1+|Q|)=o(m)\). The compatible pair cycles and bounds on the list counts are unchanged. This proves the remaining alternative.

## 4. Summing over different openings

At each initial test giving the first alternative use its final supports in §2, retaining their actual location in that test. Drop any support touching a shared original pole. This costs at most two of a diverging number per test. The remaining supports of different initial tests are disjoint. Use the more frequent case and the most frequent descent depth, losing a bounded factor. These choices have common d and common budgets. Apply [the moving deletion bound](radial_moving_hubs.md#1-the-count) once to the combined list.
The sums in §2 now have an additional factor of order \(b_0\) before the last exponent comparison. The logarithms stay subpower since \(D\ge n^a\). Substituting \(d\ge D^{1-\epsilon},\ m\ge d^{1-\epsilon}\) proves (2). In the application to the last pieces of a punctured geodesic only one common y need be dropped and the original supports of the pieces are separate. This application is to the actual full pieces **without** their initial price shifts. The known narrow interval conclusion applies there, independently of the separate shifted-power test.

The finite [scan and residual checks](ear_residual_check.py) and [receipt](ear_residual_check.txt) isolate the costs and new geometric steps. See also [marked arms](radial_sparse_check.txt) and [moving deletions](radial_affordable_check.txt).
