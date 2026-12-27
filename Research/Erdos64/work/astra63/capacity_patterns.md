# Local rank charges and simultaneous physical matchings

Use the physical setup and proof of [capacity stars](capacity_stars.md). Assume exact weighted equality \(\delta=0\) with a nonempty middle set. The following test permits any number of high vertices. Its failure gives a strictly smaller unrestricted graph by the same binary equations and private length-two lifts. Orders are checked there.

## The ordinary incidence matrix

Take all high middles and optionally some further middles as a family \(\Gamma\). Require that the neighbors of those middles are cubic branches, with no common branch among distinct family members. Outside \(\Gamma\) every middle has degree two or three. One-contact middles are omitted before specifying this relation. Write H for the high branches and \(h=|H|\ge1\). At equality every branch has degree at least two, by removing a lower degree one in the weighted inequality.

Put \(\tau=\sum_{a\in H}d_a-|N(H)|\), where \(N(H)\) is the set of distinct middle neighbors of H. A repeated neighbor of high branches is counted only once in \(N(H)\). Such repetitions need not be excluded in a one-sided tight test.

Let C be the cubic branches with no neighbor in \(\Gamma\). Let Y consist of the middle sites outside \(\Gamma\) with no neighbor in H. Use the physical binary incidence matrix
\[
                    P=(\mathbf 1_{bc\in E})_{b\in Y,\ c\in C},
 \qquad \kappa=|C|-\operatorname{rank}P,\qquad
                    L=\ker P^{\mathsf T}.
\]
For each \(z\in\Gamma\) and neighbor i of z let \(u_{zi}\in\mathbb F_2^Y\) be the vector of incidences from i to Y. Write \(s_{zi}\in L^*\) for the resulting linear form on L. These are just sums of up to two bits. Equality of two forms is tested by checking whether the sum of their incidence vectors is in the column span of P.

For degree two, three or four let \(r_z\) be the largest multiplicity of a single value among the \(s_{zi}\) at z. Give z the following charge:
\[
 \eta_z=
 \begin{cases}
   2 & d_z\ge5,\\
   \min(2,r_z-1)& d_z=3,4,\\
   r_z-1& d_z=2 .
 \end{cases}
\]
Then
\[
                \boxed{\ \tau+\kappa+\sum_{z\in\Gamma}\eta_z\le2h-2.\ }       \tag{1}
\]

To prove this, set \(w_z=\min(2,d_z-1)\). Before restoring \(\Gamma\), each of its neighbors has degree exactly two, and no other degree has changed. Counting retained incidences as in (4) of capacity stars, the zero restrictions at high branches remove exactly \(|N(H)|=D-\tau\) coordinate sites. Thus
\[
                          \dim L=\sum_{z\in\Gamma}w_z-2h+2+\kappa+\tau.
\]
For every z of degree at most four choose a pair or triple of neighbors as appropriate for a trimming. On \(\lambda\in L\) impose that their \(s_{zi}(\lambda)\) all agree. With a repeated form retain as many copies as possible. This requires at most \(w_z-\eta_z\) linear equations. This includes degree four with two pairs of identical values, where retaining a repeated pair and one more index suffices.

No equation is needed at degree at least five. If a nonzero \(\lambda\) obeys the other conditions, choose three same-bit neighbors at every such z, independently. Assign zero to the remaining old middles incident with H, and to every z assign the common bit on its retained neighbors. The cubic branches in C have even total and each newly cubic branch at a z has even total. Every incidence at a high branch sees zero. Unretained neighbors of z are now bivalent and require no equation. These bits form a nonzero dependence of the middle equations in the reduced binary system of capacity stars, contradicting (3) there. Thus the imposed equations have rank at least \(\dim L\). Rearrangement proves (1).

The result is local. For example, in a four-vertex star at z, a neighbor i whose other two neighbors already touch H has \(s_{zi}=0\). Two such i cost one unit and three cost two. The same charge applies to less visible coincidences that hold only modulo the ordinary column span.

There is also a subset version. For any \(Y'\subseteq Y\), restrict P to \(Y'\) and repeat the label calculation on \(\ker(P|_{Y'})^{\mathsf T}\). Extend a proposed row dependence by zero outside \(Y'\). The same proof gives
\[
  |Y'|-\operatorname{rank}(P|_{Y'})
                \le \sum_{z\in\Gamma}(w_z-\eta_z(Y')) .          \tag{2}
\]
Thus each subset of residual rows must supply its own rank, even if the unrestricted dimension count has slack.

## A physical matching even when every very high star is ignored

Now take \(\Gamma\) to be exactly the high middles. Let \(\Gamma_4\) and \(\Gamma_5\) denote those of degree four and at least five, respectively. At each \(z\in\Gamma_4\) omit **any one** of its four neighbors. Form the actual incidence matrix R with

* rows \(Y\cup\Gamma_4\),
* columns C and the three retained neighboring branches at every \(z\in\Gamma_4\).

Then R has full row rank over \(\mathbb F_2\), simultaneously for every omission pattern. In fact any nonzero row dependence on R would extend over \(\Gamma_5\) by choosing three equal bits as above, starting with zero at all old rows touching H. At a degree-four row the three retained neighbors already have the required common bit. The projected physical comparison is exactly the one in (1).

Thus the indicated residual row set has a matching into distinct ordinary branches in these actual incidences, **avoiding all neighbors of every degree-five-or-higher middle**. A square full-rank minor counts an odd number of perfect matchings modulo two. This is a matching of sites in the incidence graph, not a path-length or cycle assertion about a determinant.

There are exactly \(2(h-1-|\Gamma_5|)-\tau\) more columns than rows in R. Indeed the number is \(|C|+2|\Gamma_4|-|Y|\), using the dimension formula and \(\operatorname{rank}P=|C|-\kappa\). In particular when \(|\Gamma_5|=h-1\), (1) forces \(\tau=0\) and the entire indicated graph must have an odd number of perfect matchings **for every choice of the omitted neighbors**. This conclusion does not use equality in the opposite orientation.

## Which degree-four stars can supply this rank

At the saturation \(|\Gamma_5|=h-1\), formula (1) forces \(\tau=\kappa=0\) and four distinct neighbor forms at every \(z\in\Gamma_4\). They can be ordered more precisely. In each group label the forms \(s_0,s_1,s_2,s_3\) and write
\[
       r_1=s_1+s_0,\quad r_2=s_2+s_0,\qquad
                  \alpha=s_0+s_1+s_2+s_3 .
\]
The pairs \((r_1,r_2)\) for the degree-four stars form a basis of \(L^*\). To see this, use the three same-bit conditions on indices 0,1,2 and the full-rank calculation. There are exactly \(\dim L=2|\Gamma_4|\) coordinates. Changing the retained triple permits replacing either one of its two basis forms by that form plus \(\alpha\), keeping the other. For example replacing \(r_1\) gives \(s_2+s_3\) together with \(s_0+s_2\), the two equalities on indices 0,2,3.

Order the stars so that every \(\alpha\) uses only basis forms at earlier stars. Draw an arrow \(i\to j\) when \(\alpha_j\) uses a basis member at i. In a shortest directed cycle, including a loop, each \(\alpha_j\) uses exactly one preceding block among the cycle vertices. From each such block choose a coordinate appearing in the next \(\alpha\). Make the corresponding single-coordinate changes at all those stars. Modulo all unchosen coordinates the sum of the changed ones vanishes, contradicting the basis test for simultaneous omissions. This is the triangular change argument of [one high](one_high.md#free-choices-at-all-high-rows), now with arbitrarily many high columns and all higher-valence rows already omitted.

Consequently if there are any degree-four stars, at least one has \(\alpha=0\). Its four distinct forms give a whole binary affine plane. In terms of physical rows, the sum of its four vectors \(u_{zi}\) is in the column span of P, although the sum of no two of them is there. These four vectors have pairwise disjoint supports in Y by square exclusion, since common support would give a square through z. At least three are nonempty. Thus their total is nonzero, and a **nonempty** selection of C has exactly that total as its odd rows in Y. In particular C cannot be empty. The same conclusion applies to the first remaining star after passing to the quotient by all earlier basis forms, with the corresponding enlarged old span.

## Two directions in a four-deficit bipartite graph

Assume the four-deficit setting of [capacity stars](capacity_stars.md#application-to-four-units-of-deficit). Both sides are tight and have high sites. With the high-site independence stated there every high site has only cubic neighbors and no two high sites share a neighbor. Thus both directions apply with the high middles as \(\Gamma\), and both values of \(\tau\) vanish. Write \(q_A,q_B\) for the counts of degree-four vertices. Let \(\kappa_A\) denote the column nullity when the ordinary columns are in A, and \(\kappa_B\) the opposite nullity. The two charge sums yield
\[
        2(q_A+q_B-2)
              \ \ge\ \kappa_A+\kappa_B+\sum_{z:\deg z=4}\eta_z .         \tag{3}
\]
Thus two degree-four vertices are possible only under simultaneous exact rank in both ordinary incidence matrices, four distinct neighbor forms at each such star, and odd matching counts after every omission in both orientations. Any positive charge forces at least a third degree-four site. This detects a failure by binary elimination followed by a strictly smaller one-defect or unrestricted comparison. It does not assert that the remaining tight patterns exist or that every small core contains a bipartite four-deficit part.
