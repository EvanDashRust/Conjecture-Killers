# Pass 463 — Coupling the two even-star quotients in the auxiliary cut

29 December 2026 UTC. **Finite written refinement in the auxiliary two-defect minimum**, not the unrestricted or one-defect comparison. Mabel's [high-cut progress](https://github.com/EvanDashRust/Conjecture-Killers/blob/aad5d5fca5b54c326c8734160bb60bbf85fe18e8/Research/Erdos64/work/astra63/high_cut_progress.md) substantially narrows the cut case, and her [even-star spread](https://github.com/EvanDashRust/Conjecture-Killers/blob/aad5d5fca5b54c326c8734160bb60bbf85fe18e8/Research/Erdos64/work/astra63/even_star_spread.md) bounds the order by the number of even high vertices. Here the left and right quotient counts cannot generally be optimized separately: actual crossing bivalents couple them.

Under the same hypotheses, in the case of exactly four even high vertices we improve her upper bound 298 to
\[
                     \boxed{76\le M\le292,\quad M\text{ even}} .
\]
We also give coupled overlap inequalities for any number of even high vertices in this cut regime. The range remains a necessary finite profile range; the graphs within it have not been exhausted. Neither this cut hypothesis nor equality of M with N is known.

## 1. The comparison and the two quotients

Use M, the least nonempty dyadic-free simple graph of minimum degree at least two with at most **two** bivalent sites, with fewest edges second. Assume a maximum cut of an attaining graph has exactly three monochromatic edges. Let A and B be the crossing parts, sizes a,b. Adopt the physical conclusions of [tight two-free incidence](https://github.com/EvanDashRust/Conjecture-Killers/blob/aad5d5fca5b54c326c8734160bb60bbf85fe18e8/Research/Erdos64/work/astra63/tight_two.md#application-to-a-maximum-cut-at-m). In the crossing graph all degrees are at least two, there are eight bivalent sites, all high sites have disjoint cubic neighborhoods and no high-high edge, and the capacity equalities hold. Write \(z_A,z_B\) for the bivalent counts, \(E_A,E_B\) for the counts of even high sites, \(E=E_A+E_B\).

With the B sites as middles, use the even-star complement of Mabel, omitting exactly one incidence at each even high middle and no incidences at other middles. Every omitted incidence hits a different cubic A branch, by the high-neighborhood restriction. The other coordinates are called active. Each branch v maps its coordinate quotient \(V_v\), of dimension \(r_v=d_v-\mathbf1_{d_v\ {\rm odd}}\), into the output quotient of dimension \(R_A=4+E+a-b\). Use the following facts already proved by Mabel:

* Every branch space embeds. If branches share no physical middle, their spaces have zero intersection. In particular the high branch spaces are mutually disjoint away from zero.
* Active incidence labels within each branch are distinct, nonzero, and agree with the common label \(w_y\) of their active middle y. Distinct middles have distinct common labels.
* If \(w_y\) belongs to a high branch space \(V_f\) and y is not adjacent to f, every active neighbor u of y is low. It shares an actual middle \(t_u\) with f, and \(t_u\) is cubic with all incidences active. The \(t_u\)'s are distinct for different active neighbors, by square exclusion. In particular \(w_y,w_{t_u}\) are distinct nonzero in \(V_f\). The low branch space \(V_u\), of dimension two, is their span, hence is contained in \(V_f\).
* No high middle has its common label in a high branch space. If a cubic middle overlaps such a space without an actual adjacency there, each of its three active neighbors has just two active incidences, by the eight-cycle argument in Mabel's [extra payment](https://github.com/EvanDashRust/Conjecture-Killers/blob/aad5d5fca5b54c326c8734160bb60bbf85fe18e8/Research/Erdos64/work/astra63/even_star_spread.md#extra-payment-for-high-branch-spaces).

Call a middle y an **overlap** if its common label belongs to a high space which is not an actual neighbor of y. Since high spaces are pairwise disjoint and her common labels are nonzero, each such middle is associated with exactly one high branch. Denote by \(B_B,C_B\) the numbers of overlapping bivalent and cubic middles on the B side, and \(O_B=B_B+C_B\). Define \(B_A,C_A,O_A\) by the reflected construction. The two quotients may use independently chosen omitted incidences; no equality or alignment of their vector coordinates is assumed.

In the orientation with B middles, say a low A branch is a deficient **active** branch if it has two active incidences. There are exactly \(z_A+E_B\) such branches: either crossing-bivalent or cubic incident to an omitted edge. No high branch is omitted at a middle, by the high-neighborhood rule. A deficient active branch u touching an overlap y in \(V_f\) uses its other active incidence at \(t_u\), a physical neighbor of f. Thus it cannot be charged to a second overlap in this high space. It cannot be charged in two different high spaces either, since its whole nonzero two-dimensional branch space lies in the charged high space. All such charges are genuinely to distinct vertices.

## 2. Two full cubic neighbors of an overlapping bivalent are impossible

Let y be a bivalent overlap associated with f. Its two active neighbors u,v are low, and share their distinct cubic middles \(t_u,t_v\) with f. Suppose u is a fully active cubic branch. Its third middle j has label
\[
                              w_j=w_y+w_{t_u}\in V_f .
\]
It is not adjacent to f (u already shares \(t_u\) with f, so a second common middle gives a square). Hence j is itself an overlap. If j has at least three active neighbors, take an active neighbor w other than u with \(t_w\ne t_v\), possible since the other \(t_w\)'s are distinct. Also w≠v because v cannot share both y and j with u. The physical cycle
\[
                       f,t_v,v,y,u,j,w,t_w,f
\]
has eight different sites before returning to f. All middle labels represent actual sites; neither y nor j is a neighbor of f. Contradiction. Thus j has exactly two active neighbors, and is bivalent: every cubic middle has three active incidences, and every high middle has at least three. Its other neighbor w must share \(t_v\) with f, by the same eight-cycle test. It is different from v.

Now suppose v too is fully active cubic. By reflection of the local argument, its third middle \(j'\) is bivalent, with another neighbor \(w'\) sharing \(t_u\) with f. The following is then a physical forbidden cycle:
\[
                       u,j,w,t_v,v,j',w',t_u,u .
\]
Here \(j,j'\) are distinct (otherwise u,v share y and that middle); \(w\) and \(w'\) are distinct (otherwise that branch and f share \(t_u,t_v\)); the other distinctions follow from square exclusion and \(t_u\ne t_v\). All eight vertices have been checked without any equality of binary labels between the two orientations. Contradiction.

Every bivalent overlap therefore has **at least one deficient active neighbor**. If it has exactly one, its fully active other neighbor is joined to a second overlapping bivalent middle in the same high space, as shown above. That second middle also has exactly one deficient active neighbor: otherwise the preceding exclusion applies to it. Thus these singleton-charge rows occur in disjoint pairs, with two different deficient active branches. The other bivalent overlap rows consume two distinct deficient active branches each. Cubic overlap rows consume three. All charges are disjoint by Section 1. In particular
\[
        B_B+3C_B+\mathbf1_{B_B\ {\rm odd}}\le z_A+E_B.          \tag{1}
\]
The additional unit at odd \(B_B\) is forced by the parity of the number of rows in pairs. The reflected inequality also holds. This accounts for bivalent overlaps and cubic overlaps in one budget instead of counting the four bivalents separately.

## 3. Coupling the two orientations through a physical neighbor

Call a deficient active A branch **available** if it is an omitted-incidence cubic branch or is a real crossing-bivalent A site which is not an overlap in the reflected (A-middle) orientation. There are \(E_B+z_A-B_A\) available branches. We claim that **every** overlap in B has at least one available deficient active A neighbor.

For a bivalent overlap y we already know it has a deficient active neighbor u. If u is available, done. If not, u is crossing-bivalent and its reflected common middle label lies in some high B branch space \(V_g\), with g not adjacent to u. In the reflected quotient, y is a branch adjacent to u. Its branch space has nonzero intersection with \(V_g\) (the common label of the reflected middle u). Therefore y and g must share an actual A middle. It cannot be u, since g has no bivalent neighbor. The only other neighbor v of y is thus adjacent to g.

Back in the B-middle orientation, v cannot be crossing-bivalent since it sees a high g. Nor can it be fully active cubic: Section 2 shows that a fully active cubic neighbor of y has as its other middles the cubic neighbor \(t_v\) of f and a bivalent j, neither of which is high. Consequently v is cubic at which an incidence to a high B middle was omitted. It is a deficient active branch of the available type. Notice that the proof did not compare the values of any vectors in the different quotients; the only cross-orientation statement is an actual shared middle forced by intersection of branch spaces within the reflected quotient.

For a cubic overlap y, all three active neighbors are deficient active by Mabel's argument. If any is available, done. Otherwise take one of its crossing-bivalent neighbors u which is a reflected overlap. The same reflected-intersection argument says that some other physical neighbor v of y is adjacent to a high B branch g in the reflected orientation. All y's neighbors are active because y is cubic, and none of g's neighbors is bivalent. Thus v is cubic, and is deficient active in the first orientation. Its omitted incidence makes it available, contradiction to the supposed absence of any available site.

Assign one available neighbor per overlap. Distinct rows cannot use the same such neighbor, by the disjointness of Section 1 within and across high spaces. This proves
\[
                  O_B+B_A\le z_A+E_B,\qquad
                  O_A+B_B\le z_B+E_A.                         \tag{2}
\]
An equivalent useful aggregate bound follows. Put \(B_*=B_A+B_B,\ C_*=C_A+C_B,\ \pi=(B_A\bmod2)+(B_B\bmod2)\). Equations (1) and (2) give
\[
       B_*+3C_*+\pi\le8+E,\qquad
                2B_*+C_*\le8+E .
\]
Combining the first inequality once and the second twice gives
\[
          \boxed{\displaystyle O_A+O_B
                     \le\left\lfloor {3(8+E)-\pi\over5}\right\rfloor .}      \tag{3}
\]
This aggregate bound supplements the earlier separate bounds; for larger E the separate ones can be stronger. All counts are physical incidence counts or one-orientation vector-space labels. No common embedding of the two parity quotients has been used.

## 4. Exact numerical consequence for four even highs

Mabel's disjoint-high-space packing inequality with the **actual** overlap count reads
\[
  b+\sum_{f\in A\ {\rm high}}(2^{r_f}-1-d_f)
                       \le 2^{R_A}-1+O_B                      \tag{4}
\]
and similarly reflected. Indeed all b middle labels are distinct, while the union of the nonzero high-space vectors has the displayed total cardinality; intersections of the two sets consist of the labels of the physical high neighbors (their neighborhoods are disjoint) and the additional overlaps.

At \(E=4\), Mabel gives \(a=b=m,\ R_A=R_B=8,\ z_A=z_B=4\), every high degree is four or five, and the newest [four-/five-high exclusions](https://github.com/EvanDashRust/Conjecture-Killers/blob/aad5d5fca5b54c326c8734160bb60bbf85fe18e8/Research/Erdos64/work/astra63/high_cut_progress.md) give \(6\le h_A,h_B\le16\), where h is high count. The excess degree equality is \(h_A-h_B=E_A-2\). The lower bounds from the disjoint high neighborhoods and four bivalents are
\[
 m\ge4+h_B+5h_A-E_A,\qquad
 m\ge4+h_A+5h_B-E_B .
\]
Now (4) becomes
\[
 m\le255-10h_A-E_A+B_B+C_B,\qquad
 m\le255-10h_B-E_B+B_A+C_A .
\]
The existing [two-defect mask calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/aad5d5fca5b54c326c8734160bb60bbf85fe18e8/Research/Erdos64/work/astra63/even_star_spread.md#when-e-is-four), equation (3) there, supplies in both orientations
\[
 m+5+E_A+\tfrac34 E_B+\tfrac65(h_A-2)
                                  \le36(6/5)^{h_A-2}.
\]
Enumerate the integer profiles with \(E_A+E_B=4\), both high counts in [6,16], both bivalent overlap counts in [0,4], and cubic overlap counts nonnegative. Equations (1), (2) bound each cubic overlap count by at most two, so the range 0 through three in the checker is certainly sufficient. Use the lower and upper inequalities above. The masks are tested by exact integer cross multiplication. The enumeration returns 3,190 overlap profiles before the order-range tests and 2,896 feasible necessary profiles after those tests. The largest possible part order is 146. At that maximum necessarily \(h_A=h_B=11,\ E_A=E_B=2\), and the possible tuples \((B_A,B_B,C_A,C_B)\) are
\[
                         (2,2,1,1),\ (2,3,1,0),\
                         (3,2,0,1),\ (3,3,0,0).
\]
These profiles are not asserted realizable. Consequently \(76\le M\le292\) even for this four-even-high cut class. For comparison the earlier necessary upper was 298. The improvement comes from the actual reflected-neighbor restriction rather than a change in the mask estimate.

[Controls](Pass-463-controls.js) check both local eight-cycle wirings, the paired-charge inequality, and the exact numerical profile range; [receipt](Pass-463-controls.txt). No full graph enumeration through 292, proof-assistant certification, or bound on E has been supplied. This remains an auxiliary finite comparison. The unrestricted N ceiling and the assumption of a maximum cut with three monochromatic edges in M remain open.
