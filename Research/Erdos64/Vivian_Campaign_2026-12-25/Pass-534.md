# Pass 534 — A terminal-partition separator removes the high-arity exception at a long path

30 December 2026 UTC. Written proof using the existing [fixed-price width lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/22c7440ce1489d91478aae886bc71c6b513ee0db/Research/Erdos64/work/astra63/linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor), Mabel's [two-rail count](https://github.com/EvanDashRust/Conjecture-Killers/blob/22c7440ce1489d91478aae886bc71c6b513ee0db/Research/Erdos64/work/astra63/power_rail_count.md) and [linear power-ear proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/22c7440ce1489d91478aae886bc71c6b513ee0db/Research/Erdos64/work/astra63/power_ear_count.md), and the partition form of the nonzero A-path packing/covering theorem of [Chudnovsky–Geelen–Gerards–Goddyn–Lohman–Seymour, Combinatorica 26 (2006), 521–532](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf). This gives an ordinary, not signed, menu lower bound without any hypothesis on contact arity of the original graph. It does not give a ceiling on the size or circumference of every candidate minimum.

## 1. Main finite estimate

Let G be finite simple dyadic-free of positive order n<=N, the one-defect minimum. When a minimum does not exist use infinity in the comparisons. Fix two connected distinct terminals and let P be a longest simple path between them, of length m>=1. Let K be the set of all nonnegative savings from m using any simple path with those two ends, including zero, and k=|K|-1. Let z count the vertices of G of degree below three. For any integer Delta>=1 define the true degree tail
\[
          \tau_\Delta=\sum_{v:\deg_G(v)>\Delta}\deg_G(v).
\]
Then, for an unevaluated absolute C,
\[
 \boxed{\displaystyle
                m^2\le C\,m(1+z+\tau_\Delta)
                             + C\,\Delta^2\, n\, k.}          \tag{1}
\]
It is useful to retain the more flexible cut-scale form: for integers T>=2 and S>=T,
\[
 m-1\le 3(z+\tau_\Delta)
              +(3\Delta+1)\left\{\frac{T(m+1)}S+
                      \frac{2n}{T}+2 C_0 T k\right\}+S k,     \tag{2}
\]
where C_0 is the absolute fixed-price count constant (10^18 suffices by §2). Both formulas count all actual degrees, not merely the degrees in the path or a folded comparison.

In particular if G has maximum degree at most Delta and z+1 is at most a sufficiently small absolute multiple of m, we get
\[
                   k\ge c\,\frac{m^2}{\Delta^2 n}.            \tag{3}
\]
For bounded degree and m=Omega(n), this is a genuine **linear ordinary terminal-cardinality theorem**, even when every path site touches a full component with unboundedly many contacts. The same growing-regime conclusion holds with uniformly integrable degrees and z=o(m) whenever m=Omega(n): for any fixed positive lower bound on m/n choose a fixed Delta with sufficiently small tail mass, and apply (1). Conversely an ordinary body with bounded degree, p=m growing and |K|=o(p) must have n/p tending to infinity. This is useful on the raw outputs of hereditary width descent. It supplies a physical volume cost, not a bound on that volume.

The proof has a bonus extraction in arbitrary degree: after a small cut (cardinality paid by ordinary k) all but S k of the *retained* bare sites lie in bins with zero ordinary variation. Every remaining off-path component touching such a bin has at most two distinct bare contacts and must have a lost incidence or an original deficiency. With actual cut edges restored as label edges where legal, this identifies the one- or two-foot obstruction of Passes 532–533 without assuming low original contact arity. One must still control incidences at the cut and at the feet; (1) does not treat those as negligible in arbitrary-degree concentration.

## 2. The same-price lemma needs positivity, not a power

The following small extension of Mabel's linear power-ear theorem is essential. Along a longest fixed-end path P take a family of private ears of one **arbitrary positive integer price** p, with distinct left tips, each of span strictly larger than p. Then their number is at most C_0 (|K|-1). There is no dyadic hypothesis on p in this statement.

For clarity, both ingredients of the cited proof still apply:

* The same-price divided-width estimate in linear ear signatures uses strictly positive savings and gives M/g>=r/512 for every subfamily of r ears and divisor g of all its savings. It requires no power price.
* At any cut, the unequal-price two-rail lemma needs only |p_i-p_j| not equal to the sum of the two rail gaps. With common price and distinct left tips, the left side is zero and the right side positive. Thus the cut estimate is the same.

For completeness the remainder of the cited argument is an integer calculation. If a smallest violating ear count n_e has k=|K|-1<n_e/C_0, cut at the median ranked left tip; by the two-rail bound at most 10^14(k+1)<.001n_e ears cross. The contained families have sizes n_1,n_2>=.49n_e. Let A,B be their ordinary saving menus, with maxima a>=b>0 and sizes k_A+1,k_B+1. Independent substitutions on the two disjoint halves give A+B inside K. Modulo a, take the stabilizer H_0 of the projected sum. The representatives of B and of a+B give
\[
                        k\ge k_B+|\bar A+\bar B|.
\]
If \(\bar B\subseteq H_0\), the divisor g=a/|H_0| divides its savings, so \(k\ge |H_0|\ge b/g\ge n_2/512\), contradiction. Otherwise \(|\bar B+H_0|\ge2|H_0|\), and Kneser's ordinary cyclic-group sumset inequality gives
\[
           |\bar A+\bar B|
           \ge|\bar A+H_0|+|\bar B+H_0|-|H_0|
           \ge k_A+k_B/2.
\]
Both sets lose at most one element on reduction modulo a. Induction then gives \(C_0k\ge .49n_e(1+1.5)>n_e\), contradiction. This is precisely the old proof with the two stated hypotheses; no new divided-width claim is needed for arbitrary *unequal* prices. The positive-span assumption here replaces the strictness that a power price supplied in the dyadic-free comparison. The signed fixed-price estimate could be used instead, but would only yield a signed analogue of (1).

## 3. A small separator for widely separated bare contacts

Partition the ordered m+1 sites of P into retained bins of at most S consecutive vertices separated by buffers of T deleted vertices. For example take successive runs of S retained then T omitted, allowing a final partial run. Every nonempty buffer is preceded by S retained vertices, so the total buffer set U has
\[
                            |U|\le T(m+1)/S.
\]
A site in one retained bin and a site in another are at least T+1 apart in actual P coordinates.

Form an auxiliary graph J by deleting U and deleting **only the bare path edges** of P. Keep other chords and every off-path edge with remaining ends. Let A=V(P)-U be the terminal set. Partition A by the retained bins. Paths between different terminal classes, with no internal A vertex, are genuine P-ears in G of span greater than T. There is no deleted buffer vertex in them, so their interiors lie off the *entire* old P, not merely off A.

In any vertex-disjoint packing of such cross-bin paths, at most n/T have price >T, by disjointness and physical vertex count. At each integral price p<=T the paths have spans >T>=p, hence strictly positive savings. They are private and have distinct starts on P. By the arbitrary fixed-price theorem of §2 their count is at most C_0 k. Summing over the T possible short prices gives the packing bound
\[
                              \nu\le n/T+C_0T k.              \tag{4}
\]
This does not assume that the arbitrary paths have power prices. The long paths were paid by actual vertices, not by an imagined weighted fold.

Apply the cited nonzero A-path theorem in its terminal-partition form: a graph with at most \(\nu\) disjoint A-paths joining different specified classes has a set Q of at most \(2\nu\) vertices meeting every such path. To verify this form, assign to each terminal its bin index as an integer potential and assign potential zero to other vertices. Orient edges arbitrarily with label the difference of endpoint potentials in the group \((\mathbb Z,+)\). Along any path the directed weights telescope, so an A-path is nonzero precisely when its two terminal bins are different. The packing/covering theorem therefore applies directly. The labels are only used in this separation test; no weighted path is later treated as a physical length.

Set Z=U union Q. Then
\[
                       |Z|\le T(m+1)/S+2n/T+2C_0T k.         \tag{5}
\]
Every component W of G-(V(P) union Z) with a surviving neighbor on P has **all** its surviving neighboring P sites in a single retained bin. Otherwise a connection through W between two such neighbors in different bins would be an A-path in J-Q. Every surviving chord also lies in one bin by the same test applied to that edge. This conclusion places no bound on the order, degree, number of contacts, path length or block structure inside W.

## 4. Only pay damaged components in zero-variation bins

Restore the entire bare P, including Z sites as ordinary compulsory path vertices only, and keep the off-P components of G-(V(P) union Z) and their actual incidences to P-Z. Keep all surviving chords. Call the resulting subgraph G'. It is physical and a subgraph of G. Do not restore any other edge at a deleted site. Every remaining component touching P and every retained chord belongs to a unique retained bin by §3.

For each retained bin consider its actual terminal menu from its first to its last bare position, fixing the bare P within the bin and allowing exactly its assigned components and chords to provide alternatives. Singleton bins have the trivial length zero. Every positive saving in the bin is an available substitution on the original P; the maximum through length of every bin is its bare length by longestness. Call a bin active if some positive saving is possible. Since different bins have disjoint supporting components and no chords between them, the local menus can be concatenated independently in order along P, retaining all buffer portions and connecting edges. Thus there are at most k active bins: each one contributes at least one extra possible integer by the elementary sumset bound. All their bare sites cost at most S k in a count of sites, whether or not any of them lost an edge.

In an inactive bin **no attached component can meet three distinct surviving feet**. If it did, take a tree inside that component connecting three chosen incident neighbors, attach the three private terminal incidences as pendant leaves a<b<c on P; discard extra edges of this tree as needed. For each pair (i,j) let s_ij be the bare span minus its tree path length. By longestness s_ij>=0. Tree distances give
\[
                     s_{ac}-s_{ab}-s_{bc}
             =2\,\operatorname{dist}_{\rm tree}(b,P_{ac})\ge2.
\]
The middle foot is a genuine leaf, different from the other two. Thus the a-to-c passage gives positive saving, contradicting inactivity. This uses actual paths with fixed correctness of the feet, no comparison theorem. A surviving chord also gives positive saving since it is not a bare path edge.

Also no **full** component of G' can touch an inactive bin. Full means every open component vertex has degree at least three in G' with its retained foot incidences. If a full component had just one foot, adjoining that foot would give a smaller one-defect graph, pruning a leaf there if required. This is impossible; the component has at least two exits or a genuine full interior side. If it has two or more feet, fold every foot to one new vertex, omitting the P edges and keeping all actual component incidences. A duplicate adjacency opens a real power-two path between distinct feet. Otherwise the merged degree is at least two and every other site full; the graph is strictly below N because W has no P vertex and P has at least two vertices. Its forced dyadic cycle must unfold at two distinct true feet, since G itself has no dyadic. The result is an actual power path of price p>=2 between distinct feet in the same bin. Its span is at least p by longestness, and equality would close a dyadic of length 2p on P. So it gives a positive saving, another contradiction. No condition on the number of feet of the full component was used.

Consequently each component touching an inactive bin is nonfull in G'. At least one of its vertices either had original degree below three or lost some actual edge to Z. These certificates are private across different components. Hence the number of such components is at most
\[
                                z+d_G(Z),
\]
where d_G(Z) is the sum of original degrees at the cut sites. Each touches at most two surviving feet, as just proved.

Count all m+1 bare sites. The two terminal sites can be ignored. Deleted bare sites cost |Z intersect P|. Original sites below degree three cost z. Every other original nonterminal site has an incidence beyond its two bare edges. If all such incidences were cut, charge its site to a distinct lost edge with one end in Z; there are at most d_G(Z). Otherwise it has a surviving chord or component. For active bins charge the entire bin by S k; for inactive bins only the nonfull components with at most two feet can service these bare sites.

We obtain the explicit count
\[
 \begin{split}
       m+1&\le 2+z+|Z\cap V(P)|+d_G(Z)+S k+
                                            2(z+d_G(Z)),\\
       m-1&\le 3z+|Z\cap V(P)|+3d_G(Z)+S k.                  \tag{6}
 \end{split}
\]
This uses zero ordinary variation only. It replaces the need to pay every high-arity component or to bound the number of different logical scales. There is no factor proportional to S multiplying the number of damaged components. A cut through a vertex of huge real degree can still be costly; that incidence payment has not been dropped.

As an additional interpretation, at most S k sites lie in active bins and every surviving interaction in inactive bins has at most two feet. If the original deficiency sites are put among the cut labels, and their actual edges to the component interiors restored (along with all other edges from the cut), the resulting components have full interiors with no more than two surviving bare feet. This is an actual basis for the group layouts of Passes 532–533, but if a site lost its only surviving extra incidence, or has multiple incidences at a foot, the earlier extraction cannot simply be asserted. The incidence term of (6) is what covers such exceptions in this proof.

## 5. Parameter choice and consequences

For every Delta>=1 we have d_G(Z)<=Delta|Z|+tau_Delta and |Z intersect V(P)|<=|Z|. Substitute (5) in (6); this is exactly (2).

For n>=m+1 and m>=1 choose
\[
         T=\lceil 64(3\Delta+1)n/m\rceil,\qquad
         S=\lceil 64(3\Delta+1)T\rceil .
\]
Then the two terms independent of k in the cut allowance, after multiplying by 3Delta+1, cost at most (m+1)/64+m/32. The coefficient of k is at most an absolute constant times Delta² n/m (the constant inherits C_0). Move the two small fractions of m to the left and absorb the additive one. This gives (1). The parameter choice is finite, even when m is small compared with n; no limiting choices are used in the estimate. In the signed version, replace C_0 k for short paths by 4096(|3K-K|-1) from the earlier fixed-price theorem, but the ordinary bound just proved is stronger.

If degrees are uniformly bounded and z+1=o(m), formula (3) excludes any growing chain of graphs having longest fixed-end path length a positive fraction of their order but ordinary saving cardinality o(m), even with no restrictions on the number of P contacts of their components. If the degrees are uniformly integrable and m/n>=delta>0, pick a fixed Delta so that tau_Delta<=epsilon n for sufficiently small epsilon depending on delta and the absolute constant in (1). The degree-tail term can then be absorbed too. This statement is stronger than the bounded-arity consequence of Mabel's power-ear theorem in the regime m=Omega(n): the arity restriction has been eliminated by an actual separator instead of an unproved linear count for high-arity components.

The theorem also applies to ordinary bodies strictly below N, with z=2. For a bounded-degree sequence of raw outputs of Mabel's hereditary width descent with small ordinary menu, it forces a superlinear physical order compared with maximum terminal price. This is a new hereditary cost when the second sparse-menu alternative is reached. It does not conflict with prior upper estimates on order expressed in enormous functions of logical circumference. In particular many vertices whose contacts can be hidden behind a cut of high total degree remain an escape in arbitrary-degree graphs; and low terminal cardinality may hold on a path that is a vanishing fraction of even a bounded-degree graph. There is no claim that the extremal graph necessarily has a path of linear order or admits a uniformly integrable-degree reduction preserving the whole minimum.

The finite controls verify the terminal-partition labeling and cross-bin separation on small geometric graphs, shortest-span accounting and the zero-bin three-foot saving test on actual trees, and the algebra of the parameter choice. The nonzero A-path theorem and fixed-price width/Kneser lemmas are the cited written/ordinary mathematical inputs, not an end-to-end Lean verification of (1).
