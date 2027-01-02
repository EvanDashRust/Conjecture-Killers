# Arbitrarily small powers of the label count on a prescribed cut

2 January 2027 UTC. This strengthens [the linear-label argument](radial_cut_linear.md) when the **cut** is prescribed but the actual pair may be chosen. We use the same [central-ear transversal](expander_cut_torso.md#1-statement), [local length bound](expander_cut_many.md#3-all-local-prices-are-bounded-before-any-label-fold) and [guarded signed intervals](label_detour.md#1-statement-and-price-input). The depth of the argument is fixed before taking order limits.

## 1. Result

Let a simple dyadic-free graph consist of a nonempty connected open graph Z and its incidences to actual exterior labels \(L=A\sqcup H\), each used. The two classes are nonempty. There are no edges between labels. The order must be strictly below the numerical one-defect comparison N. Let z count sites in Z below degree three including their label incidences. A transverse path goes from A to H with nonempty open part wholly in Z. Denote their minimum and maximum prices by D,P. At a pair \(x\in A,\ y\in H\) let \(d_{xy}\) be the least proper price, \(E_{xy}\) the greatest \(u-2l\) over actual integer intervals \([l,u]\) of proper prices.

For every fixed \(\alpha,\eta>0\), some true pair across the cut satisfies
\[
           \boxed{E_{xy}\ge\gamma d_{xy}-\eta P
                          -C_{\alpha,\eta}(1+z+|L|^\alpha).}    \tag{1}
\]
Here \(\gamma\in(0,1]\) is the connected signed coefficient. The constant is independent of N. This conclusion does not prescribe x,y. It uses one fixed pair for the entire interval, while allowing different pairs at successive stages of the proof.

## 2. A family induction

Take t tests in one dyadic-free host of order strictly below N. The ordinary open sets are disjoint and all miss the union Y of their label sets. Labels can repeat with arbitrary incidence multiplicity and different colors across tests. Each test measures low sites on its own open set with its own edges.

For each fixed integer \(s\ge1\), consider a sequence with \(D_0\to\infty\) and
\[
 \rho D_0\le D_i\le P_i\le R D_0,\quad
 \max_i z_i=o(D_0),\qquad
                 (|Y|+t)\ln(2D_0)=o(tD_0^s) .                \tag{2}
\]
Here \(\rho,R\) are fixed positive constants. For fixed \(0<\xi<\gamma\) we claim that all but \(o(t)\) tests give a pair with
\[
                           E_{xy}\ge(\gamma-\xi)d_{xy}.         \tag{3}
\]

First take \(s=1\). Use [the simultaneous cut calculation](radial_cut_linear.md#2-simultaneous-cuts-with-one-projection-count), with a modification at its final successful branches since the individual label counts can now be large. Suppose a positive fraction of tests fail. Each has \(\Omega(D_0)\) disjoint exits from a fixed central portion of a shortest transverse path, since a sublinear count gives the signed passage at the actual chosen shortest pair by [the first and last retained sites](expander_cut_many.md#7-keeping-exactly-the-required-terminals). Obtain the private branches as there. At most \(O((|Y|+t)\ln(2D_0))=o(tD_0)\) fold failures must be discarded by the one common projection. Branches with internal damage also cost \(o(tD_0)\).

For successful branches use [the two actual menu tests](expander_cut_many.md#5-a-fixed-true-label-and-a-full-interval-near-a-power). At a near separator the routes of positive interval excess between private separator sites and original labels have private interiors, even with a visit to the base. These project to a forest by [signed closure](label_signed.md#4-a-forest-on-true-boundary-sites), with both ends among Y and the private separators. There are only \(O(|Y|+t)\) of them.

Otherwise the route to a true label starts at a base with a short approach to the central portion. Partition the approach feet along this portion into boundedly many bins as in [the short tree construction](expander_cut_many.md#6-projecting-powers-on-one-short-tree), keeping a most numerous bin per original test. The bin and its short approaches avoid all selected open sets in this case, and all final labels. Any two bases in the bin admit a simple connection there of length at most \(3\theta D_i\), where \(\theta=\gamma\kappa/10^5\). Here \(\kappa>0\) is the fixed central tolerance of the simultaneous test. Each of their interval excesses is at least \(\gamma\kappa D_i/2\).

Represent this one bin per test by one new vertex, projecting all retained arms to edges between these vertices and the real final labels. The projection is a forest. At a visited bin a simple circuit requires just two of the arms, and the actual short connector between them costs less than their total excess. All connecting subgraphs used are disjoint across tests and off all selected interiors and real final labels. Thus a simple circuit, including a repeated pair, would lift to a single simple cycle of positive excess, impossible. This costs \(O(|Y|+t)=o(tD_0)\) successful starts, including the bounded bin loss. The contradiction proves the base case.

**Common order.** The family assertion also holds in a common simple dyadic-free host of order at most \(2N\), provided every *individual* test retains strict comparison. This changes only the failed-fold count. Every simple dyadic-free projection on r sites with \(r\le 2N\) has at most \(Cr\) edges for an absolute C. At large N partition the sites into five nearly equal classes. Each pair of classes has strict order and induces a 2-degenerate graph by comparison. Summing all pairs gives \(C=8\). At bounded N use simplicity. All later tests are inside the individual strict tests.

## 3. Active bins at the next depth

Assume the assertion at \(s-1\), with \(s\ge2\), and that a positive fraction of the tests fail (3). Work in these failing tests. Write \(d\in[\rho D_0,RD_0]\) for a particular shortest price and Q for a shortest transverse path from A to H. Put
\[
       b=\xi\rho/1000,\quad K=10+\lceil 2R/b\rceil,\quad
                   \nu=\xi\rho/(100R).
\]
Split the ordinary sites of Q at coordinates in \([bD_0,d-bD_0]\) into at most K consecutive bins of at most \(\lfloor bD_0\rfloor\) positions each. Include every position of this segment, filling all bins except possibly the final bin to capacity. Every route through Z from such a bin J to any label costs at least \(bD_0\), by extending in the opposite direction to the other color and erasing loops for the distance bound.

With \(C_\nu\) the coefficient for the connected signed comparison at tolerance \(\nu\), choose fixed positive constants
\[
 \beta_0<\min\!\left(b/100,\frac{\xi\rho}{1000K(1+C_\nu)}\right),\qquad
 \beta_j=\frac{\beta_0}{(100K)^j}\quad(0\le j\le K+1),\qquad
 \delta=\beta_K/1000,\quad \theta=\gamma\delta/1000 .
\]
For this parent choose one of the \(K+1\) disjoint count ranges \([\beta_{j+1}D_0,\beta_jD_0)\) missed by the exit counts of all its at most K bins, and put \(\beta=\beta_j\). Call J active if it has at least \(\beta D_0\) disjoint paths in Z to neighbors of L. No true label is part of a counted path. At every other bin take a vertex cut of size below \(\beta D_0/(100K)\) stopping all these paths, allowing removal of endpoints. The union T of all such cuts costs at most \(\beta D_0/100\).

Use the [central-ear construction](expander_cut_many.md#2-many-exits-would-give-private-branches) separately at every active J, placing the first mark at Z-distance at least \(\theta D_0\) from J. Its topology uses only a consecutive rail J and this distance condition. By [the torso lemma](expander_cut_torso.md#1-statement) its private S has order at most \(s_0=O_{R,\theta}(1)\). Keep at least \((\beta-o(1))D_0\) distinct branches \(U_i\) with bases \(v_i\), trimming the bounded exceptions for S and Q and the sublinear losses. In detail:

* Every \(U_i\) misses Q. It is connected, full with its original incidences, and has contacts only at \(v_i\), S and L, including some label of L. The bases are distinct and avoid all these branch interiors. Each is within Z-distance \(\theta D_0\) of J.
* The proper prices using the contacts \(v_i,S,L\) are at most \(2RD_0\) by [the local cap proof](expander_cut_many.md#3-all-local-prices-are-bounded-before-any-label-fold). For this proof prune the indices at each S contact left with at most two adjacent branches, as there. This costs at most \(2s_0\) indices. No cap on the size of L enters.

There is no requirement that the branches constructed at two different bins be disjoint.

## 4. Giving each child a near end with access to this bin

Fix one active bin and its list. For each S site at distance at most \(2\delta D_0\) from J, take a shortest route in Z to J. Remove from the list every branch whose **open set** \(U_i\) meets one of these fixed routes. This costs \(O_{s_0}(1)\) indices. Indeed on a simple route with both ends outside every \(U_i\), visiting \(U_i\) requires at least one of its two outside contacts to lie in S, since in Z the only other possible contact is its single base. At most two such visits to different branches are paid by each S site per route. The bases themselves are not yet removed. For classifying bases also include the Q subpath within rail distance \(\theta D_0\) of J in the list of fixed routes. It misses all \(U_i\). Any base lying on Q is on this subpath, since the original Q is geodesic between its ordinary sites.

Split the list into three types and keep a most numerous one. It has at least \(\beta D_0/4\) branches eventually. The following are actual child tests for this type.

* **Far only.** The branch has no S contact within \(\delta D_0\) of J. Take \(U_i\) as the open graph, with near label \(v_i\) and far labels all its S and L contacts. Each transverse path costs at least \((\delta-\theta)D_0\). Keep a shortest route from \(v_i\) to J in Z. It costs at most \(\theta D_0\) and avoids all open sets in this type. Any visit to one would require a far S site by its sole ordinary attachment.
* In the other two types there is some S contact within \(\delta D_0\) of J. Split the S contacts at a gap of at least \(\delta D_0/(s_0+1)\) in their ordered distances from J, using the gap endpoints in the range \([\delta D_0,2\delta D_0]\). Such a gap exists by adjoining both range endpoints and considering only distances inside. Give the lower side, including the left endpoint, the near color. The upper side and all L labels are far. For every near S label use its fixed access to J.
  * **Base outside the fixed routes.** Keep \(v_i\) as an additional ordinary open site with \(U_i\), retaining only edges touching \(U_i\). This is connected with at most one ordinary low site. None of the fixed routes meets the resulting open sets of this type.
  * **Base on a fixed route.** Use \(U_i\) alone as open set. Keep \(v_i\) as a near label too. Give it as access the part toward J of one fixed route containing it, costing at most \(\theta D_0\) by shortestness of that route, with zero cost when it is in J. The fixed routes miss the \(U_i\) by construction. This distinction matters since one short route might have visited many different bases.

In the last two types any crossing to a far S site costs at least the chosen gap by distance in Z. A crossing to an L label costs at least \((b-2\delta)D_0\). All crossing maxima are bounded by \(4RD_0\), splitting at the ordinary base if visited internally and using the original \(2RD_0\) bound. This split only bounds length. It does not assert independent realization on the same branch.

Thus all child tests have minima at least \(\rho'D_0\) for fixed \(\rho'=\delta/(2(s_0+1))\), maxima at most \(4RD_0\), and at most one low site. Their open sets, denoted \(V_i\), are disjoint in the retained bin list and avoid all child labels in that list. Each near label has an access of at most \(2\delta D_0\) to J avoiding all these \(V_i\).

## 5. Use the induction once per active bin

By passing to a fixed positive fraction, keep a common count threshold, number of bins and pattern of active bins and retained types among the original failing tests. There are only finitely many patterns. At each active bin collect the corresponding child tests over all these parents. Their number \(t'\) is \(\Theta(tD_0)\). All new label sites belong to the old Y or to the \(O(t)\) private separators or \(O(tD_0)\) bases. Thus
\[
                (|Y'|+t')\ln(2D_0)=o(t'D_0^{s-1}).
\]
The actual test orders are within the same common strict host. For this one bin all required disjointness conditions hold. Apply the induction at \(s-1\) with \(\rho',4R,\xi/4\). Repeat for the finitely many active bins, as **separate** tests, each with its own choice of pairs. The total exceptional count is \(o(tD_0)\). Consequently at least one parent failing (3) has, at every active bin, at least \(\beta D_0/5\) successful children. This also covers bounded t. If there are no active bins take any of the parents.

From now on work inside this parent. In each successful child we have an actual interval of excess at least \((\gamma-\xi/4)d_i'\), where \(d_i'\) is the proper minimum for the particular pair supplied. It joins a near label to a far label. We show that all but \(O(1)\) of these successes in one bin have their far end in the original L.

* Two S ends occur only boundedly often. A second copy with the same near and far sites closes a simple cycle with positive excess on the two disjoint open sets.
* With near end \(v_i\) and far end in S, in the far-only type the excess is at least \((\gamma-\xi/4)(\delta-\theta)D_0\). Bin the J ends of the short accesses in spans at most \(\theta D_0\). Two with common far end and common bin close using a path between their bases of length at most \(3\theta D_0\), by joining the accesses and erasing loops. Their far S site cannot occur there by its distance. The cycle interval still has positive excess. This gives a fixed bound on their number.
* For bases on fixed routes with far end in S the gap defining \(\rho'\) may be arbitrarily small relative to \(\theta\). Instead group by the **particular fixed route** through the base, by the far S label, and by position along that fixed route in spans below \(\gamma\rho'D_0/4\). Two in a group use the intervening subpath to close. This subpath lies within distance \(\theta D_0\) of J, also for the additional Q subpath, so it avoids the far S site. The open sets avoid the route. This is again a cycle of positive excess. All group counts are bounded in the fixed data, independently of \(D_0\).

Of the remaining children at an active bin keep a majority according to whether the original end of the offered interval belongs to A or H. There are at least \(\beta D_0/12\) choices of the same type, with disjoint ordinary open sets \(V_i\) in Z. Retain that original color for this bin. Each offer leads to an actual root in Z with the indicated short access. Its replacement options contain no L site except their one original end.


## 6. Two offers from different bins and one middle piece

Give the actual initial site of Q color A and the final site color H as two additional positions, each equipped with a zero-cost trivial offer there. Among the colored positions in order take two consecutive ones of colors A then H, ignoring the inactive bins. Between the chosen positions there are only inactive bins.

For each selected active bin discard offers whose \(V_i\) meets the cut union T. Disjointness and \(|T|\le\beta D_0/100\) ensure that at least \(\beta D_0/20\) offers per selected active bin remain.

The two choices can be made so that their open supports are disjoint and both short accesses miss both open supports. Here are the intersection details when both bins are active. Write \(n_1,n_2\) for the two remaining list sizes. The number of pairs with intersecting original branch interiors \(U_i,U_j\) is \(O_{s_0}(n_1+n_2)\). Indeed, for a fixed \(U_i\) any intersecting \(U_j\) not contained in it meets an ordinary outside neighbor of \(U_i\) by connectivity in Z. There are at most \(s_0+1\) such neighbors. Reverse the count for strict containment and allow the equal sets separately. Adding the optional base to each interior changes this count by at most \(n_1+n_2\) since the enlarged interiors of either one list are disjoint. Each short access, including the root, hits at most \(2\delta D_0+1\) candidate interiors in the other list by disjointness. Hence at most
\[
           (2\delta D_0+O_{s_0}(1))(n_1+n_2)<n_1 n_2
\]
pairs are excluded for large \(D_0\). This permits the required choice. All selected \(V_i\) miss Q, including any added base by §4.

If the two positions are adjacent without inactive bins, connect the two offered roots along their short accesses and the intervening Q section, simplifying to a simple path. Including a possible partial bin the end allowances fit within \(2bD_0+3\) each. A trivial connector at a common root is allowed. All fixed costs together are at most \(10bD_0\). The same bound applies when one position is a trivial terminal offer.

Otherwise let I be the nonempty rail segment formed by all the intervening inactive bins. In \(Z-T\) retain every component meeting \(I-T\), restore T and take the induced graph. Every retained vertex outside T keeps its entire ordinary star and has no label incidence, since its original component cannot reach a label neighbor by the cuts of §3. Take the connected component C containing I, which was restored in full. It has low count at most \(z_{\rm parent}+|T|\). It misses both open supports of the chosen active offers. Indeed each such support is connected, misses T and sees an original label of L, so cannot be reached off T from I. This holds also when a base was added to the support.

From each offered root take its access and the Q segment to the nearer boundary of I in the indicated order, erase loops and trim at first entry into C. For a trivial offer just use the corresponding Q end portion. The two walks avoid both open supports and their total length is at most \(10bD_0\). No internal site on either walk is a true label. If they meet, simplify their union to a direct connection between the roots of no greater length. If disjoint, join their distinct entry sites by the signed interval test **inside C**. Its maximum is at most \(P_i\le RD_0\) since every path there concatenates simply with the two accesses and the two offers. If the entrance cost minimum inside C is h, the connected interval supplied there has excess at least
\[
                   \gamma h-\nu RD_0-C_\nu(1+z_{\rm parent}+|T|).
\]
In the direct-connection cases put \(h=0\) with a zero interval. Every concatenation here is a single simple genuine A-to-H path. In particular the choices on different open supports and inside C have no shared open vertices. No virtual path assembled through a third exterior label is used.

## 7. The price comparison and conclusion

Let \(d_1',d_2'\) be the selected proper minima of the two offers, using zero at a trivial offer. Let l be the total fixed price on the connecting sections, so \(l\le10bD_0\). Using all minima gives for the resulting actual end labels \(x,y\)
\[
                  \rho D_0\le d_{xy}\le d_1'+d_2'+h+l .
\]
All the indicated integer intervals add on that same route, even if their lower endpoints exceed these minima. Thus
\[
 \begin{aligned}
 E_{xy}
 &\ge(\gamma-\xi/4)(d_1'+d_2'+h)-l
                       -\nu RD_0-C_\nu(1+z_{\rm parent}+|T|)\\
 &\ge(\gamma-\xi/4)d_{xy}
                       -(1+\gamma)10bD_0-\nu RD_0
                         -C_\nu(1+z_{\rm parent}+\beta D_0/100)\\
 &\ge(\gamma-\xi)d_{xy}
 \end{aligned}
\]
eventually, by §3 and \(z_{\rm parent}=o(D_0)\). This contradicts our choice of a failing parent. It proves (3) at every fixed depth. In particular, the open support choices in different bins were used jointly only for the indicated adjacent colored positions after checking their disjointness.

To obtain (1) take a putative sequence failing it with \(C_{\alpha,\eta}\to\infty\). A singleton at a shortest transverse pair gives \(P\le (1+\gamma)D/\eta,\ D\to\infty,\ z+|L|^\alpha=o(D)\). Use the family assertion at \(t=1,\ D_0=D,\ \rho=1\) and any integer \(s>1/\alpha\). Condition (2) holds. With \(\xi<\min(\eta,\gamma)\), the resulting excess at its selected pair is at least \(\gamma d_{xy}-\eta P\), impossible. This establishes the claimed coefficient without a numerical evaluation. No logarithmic bound on the label dependence or absolute graph-order bound follows.

## 8. A simultaneous bound of arbitrary moment

Use the family hypotheses on a finite list in a common host of order at most \(2N\), with strict order for each test. Fix \(s>0,R\ge1,\ 0<\xi<\gamma\). There exist \(A,C<\infty\) depending only on these data such that
\[
 \boxed{\displaystyle
   \sum_{\substack{i\ {\rm failing}\ (3)\\
       P_i\le RD_i,\quad D_i\ge A(1+z_i)}}D_i^s\ \le\ C|Y| .}   \tag{4}
\]
Every cut may be chosen individually. For fixed integer \(p>s+1\), the number t of the indicated failures at \(d\le D_i<2d\) satisfies
\[
                    td^p\ll_{p,R,\xi}|Y|\ln(2d)
\]
at every dyadic \(d\ge1\). Otherwise take failures with both the threshold A and the implicit comparison factor tending to infinity. Then \(d\to\infty,\ \max z_i=o(d)\), and \((|Y|+t)\ln(2d)=o(td^p)\). Apply §2 at \(p,\rho=1,2R\), contradicting failure at every test. Summing the displayed dyadic bound against \((2d)^s/d^p\) gives (4).

In particular if \(D_i,P_i\) now denote the **extremes over all different labels** in each test, form a graph on its label set by drawing every pair satisfying (3). Except for a sublist of total \(s\)-moment at most \(C|Y|\) among tests satisfying the ratio and low-site conditions of (4), each such graph is connected. Indeed, choose a cut with no such edge at each disconnected test. Its transverse minimum is at least its all-pairs minimum, and its transverse maximum cannot increase. This proves the claim with no union bound on the number of cut choices. A connected graph of supplied pairs by itself does not give simultaneous physical adjustments for several passages in one test. See the [distinct fixed-visit statement](radial_cut_forest.md) for an incidence forest with first-moment payment.

[Finite controls](radial_cut_check.py) and [receipt](radial_cut_check.txt) cover the slack choices, disjoint count ranges, support conflicts, signed access joins and dyadic weights in these cut arguments. Run `python -B radial_cut_check.py` with NetworkX. They do not check the asymptotic input constants.
