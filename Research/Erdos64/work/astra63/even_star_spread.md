# A finite order bound from the even high vertices of a two-free cut

29 December 2026 UTC. This is a consequence of [even-star rank](even_star_rank.md) in the **two-defect comparison**. Write M for the least order of a nonempty dyadic-free graph of minimum degree at least two with at most two bivalents, using the notation of [tight incidence](tight_two.md). This order need not equal the one-defect or unrestricted minimum. We use the earlier two-free comparison including its finite small inputs. There is no assumption on eigenvalues, girth beyond physical exclusions, or a growing sequence.

## The result

Take a graph attaining finite M, with fewest edges second, and a maximum cut with exactly three monochromatic edges. Write A,B for the sides, \(a=|A|,\ b=|B|\). All degrees below refer to the crossing graph. Let \(E_A,E_B\) count the sites of **even degree at least four** on each side, \(E=E_A+E_B\). At a vertex v define \(r_v=d_v-\mathbf1_{d_v\ {\rm odd}}\) and put
\[
                              R=4+E+a-b .
\]
Then for any two distinct high sites \(f,g\) in A, with high meaning degree at least four,
\[
 \begin{split}
                  r_f+r_g&\le R,\\
              1+\sum_{v\in A\ {\rm high}}(2^{r_v}-1)
                              &\le2^R,\\
                            b&\le2^R-1.
 \end{split}                                                     \tag{1}
\]
All conclusions apply also after reflection, replacing R by \(4+E+b-a\). Thus a bound on the number of even high sites alone would give a bound on **all degrees and the order** in this cut case. This is not a bound on E itself and the argument does not imply that the minimum admits such a cut.

In particular at \(E=4\) the sides are equal, all degrees are at most five, and each side has at most 17 high sites by the second bound. There is a stronger packing inequality below. The [previous result](tight_two.md#application-to-a-maximum-cut-at-m) applies when each side has only two high sites, giving \(M\le36\).

## Input and binary spaces

We use the [maximum-cut calculation](tight_two.md#application-to-a-maximum-cut-at-m). Each side has at least two high sites, high sites are independent with disjoint cubic neighborhoods, all other crossing degrees are two or three, and there are eight bivalents, counting all the lost incidences. Write \(z_A,z_B\) for these counts and \(S_A,S_B\) for the degree excesses above three. Then
\[
   2b-z_B=2a-4,\quad 2a-z_A=2b-4,\quad
                  S_A-S_B=a-b,\qquad |a-b|\le2.
\]

Use the map of [even-star rank](even_star_rank.md#injectivity) on the same middle spaces \(T_y,\ y\in B\). At every even high middle y take as complement the even words **zero in one fixed incidence**, called the omitted incidence. All other incidence coordinates are called active in this proof. Thus at least two active incidences remain at every middle. Put
\[
            V_v=\mathbb F_2^{d_v}/R_v\quad(v\in A),
\]
where the subspace \(R_v\) is zero at even degree and the all-ones line at odd degree. Its quotient has dimension \(r_v\). Read the middle coordinates at the other ends to get a map
\[
                         \Psi:\bigoplus_{y\in B} T_y\to
                                    \bigoplus_{v\in A}V_v .
\]

**Any two branches with no common middle can be omitted from the output without losing injectivity.** Indeed make those two the free branches in the polynomial proof. The degree sum \(2a-4\) is exactly the new capacity. A nonzero state using zero or two at each middle and good at all other branches would give a nonempty physical projection with at most these two exceptional branches. They have no common middle, so they are nonadjacent in the projection. Prune their possible leaves, then a further leaf if necessary, as in [the two-free argument](clarence_review.md#two-free-vertices-down-to-five). A nonempty graph with total deficit at most two remains at an order less than M, since \(a<M\). All other steps of the multilinear proof use only the displayed degree equality and this impossible state.

## The quotient and its incidence labels

In particular \(\Psi\) is injective by taking any two high branches. Its domain has dimension \(2a-4+S_B-E_B\) and the full output has dimension \(2a+S_A+E_A\). Hence
\[
                  W=\left(\bigoplus_{v\in A}V_v\right)/
                                  \operatorname{im}\Psi
\]
has dimension R. If two branches share no middle, their two coordinate spaces map injectively together into W by the omission property. In particular the high spaces give pairwise disjoint subspaces away from zero. This proves the first two inequalities of (1).

Each individual branch space maps injectively. For a low branch v, take a high middle y not adjacent to v, which exists by disjointness of high neighborhoods and the two high middles. Among the at least four branches meeting y, at most three share any middle with v. Indeed a middle at v cannot touch two neighbors of y by square exclusion. Omit v together with a remaining neighbor of y.

Within any branch, incidence coordinates give distinct nonzero labels in W. This holds already in \(V_v\), including at degree two. All active incidence labels at one middle y agree: the corresponding two bits form an available member of \(T_y\). Call this common label \(w_y\).

**Different middles have different common labels.** Otherwise two middles with the same label have disjoint active branch sets by the within-branch assertion. Across these two sets every branch pair shares some middle, since their spaces intersect in W. Use two active sites from each set. If the two physical middle neighborhoods are disjoint, the four cross pairs require four distinct middles by square exclusion. Their cycle on these four branches lifts to an eight-cycle.

For completeness the same conclusion holds if one of the omitted incidences gives a shared physical neighbor of the two middles. Such a neighbor cannot exist between two high middles. If neither is high, there is no omitted incidence. In the remaining case let y be the high middle and z the other. The sole shared neighbor would be the omitted branch t at y and active at z. Choose an active **low** branch u of z different from t. If z is bivalent both its neighbors are low, and if it is cubic at most one neighbor is high. The at least three active branches at y must all share middles with u. Each requires a different one, none equal to z since t is already a common neighbor of y and z. But u has degree at most three and already uses z. This excludes equality in the last case. The nonzero distinct labels prove the third bound in (1).

## Extra payment for high branch spaces

Identify the coordinate spaces with their images in W. Put \(H_A,H_B\) for the high sets. Then
\[
 \begin{split}
       |H_B|+\sum_{v\in H_A}(2^{r_v}-1)&\le 2^R-1,\\
     b+\sum_{v\in H_A}(2^{r_v}-1-d_v)
                            &\le2^R-1+z_B+
                                    \left\lfloor\frac{z_A+E_B}{3}\right\rfloor .
 \end{split}                                                       \tag{2}
\]

Fix a high branch v. Consider a middle y not adjacent to v with \(w_y\in V_v\). Each active neighbor u of y is low by disjointness of the high spaces. It shares a middle \(t_u\) with v by the two-free test. These \(t_u\) are distinct for different u at y, by square exclusion. Each is cubic, so the labels of both y and \(t_u\) at u are their common active labels. These are distinct and nonzero. Thus they span \(V_u\), of dimension two, and \(V_u\subseteq V_v\).

Suppose y has at least three active neighbors. No such u can be cubic with its third incidence active. Otherwise denote its third middle by j. It is not adjacent to v by square exclusion, and \(w_j\in V_u\subseteq V_v\). Another active neighbor w of j likewise shares a middle \(t_w\) with v. It cannot meet y, by square exclusion. Among the other active neighbors of y choose a branch l with \(t_l\ne t_w\), possible since there are at least two choices with different contacts. Then
\[
                         v,t_l,l,y,u,j,w,t_w,v
\]
is a physical eight-cycle. All four middles are distinct since y,j miss v, and the four branches are distinct by construction.

In particular y cannot be high, since all its neighbors would be cubic and could not meet any other high middle to supply an omitted incidence. This proves the first bound of (2). The nonadjacent cubic y's in this count each consume three distinct sites among the bivalent branches and the ends of omitted incidences. None can be charged twice. Within one high space a charged site has only y and its contact at v active. Across different high spaces its whole two-dimensional space cannot belong to both. Hence at most \(\lfloor(z_A+E_B)/3\rfloor\) such cubic y's occur. Counting all bivalent middles as potential overlaps, and the \(d_v\) neighboring labels at a high v separately, proves the second bound.

### When E is four

Both \(R\) and its reflection must be at least eight since the two high spaces have dimensions at least four. At \(E=4\) this forces \(a=b,\ R=8\). Every high degree is four or five. The [earlier four-site conclusion](tight_two.md#application-to-a-maximum-cut-at-m) gives at least four degree-four sites, so exactly four occur. The first inequality in (2) improves the 17 above to at most sixteen per side. Also
\[
                 b\le259+\lfloor(4+E_B)/3\rfloor-10|H_A|-E_A
\]
and its reflection.
In fact this cut class has
\[
                                    \boxed{M\le298.}
\]
Indeed put \(h=|H_A|\), \(h'=|H_B|\). Equal excess gives \(2h-E_A=2h'-E_B\), so \(h'-E_B=h-2\). Use [the sharpened two-defect mask inequality](two_defect_masks.md) on this crossing relation. In the two-free regime both branch orders are strictly smaller than M. There are four bivalents per side, \(R(d)=6\) at either high degree, and the resulting bound is
\[
               b+5+E_A+\tfrac34 E_B+\tfrac65(h-2)
                                   \le36(6/5)^{h-2}.                 \tag{3}
\]
In fact the product ratio is \(16(3/2)^h(4/5)^{h-2}\). If either side has at most ten high vertices, use it on the branch side. Then \(b\le36(6/5)^8-5<150\). Otherwise use a side with at least as many high vertices as the other as the branch side. It has \(h\ge11,\ E_A\ge2\), so (2) gives \(b\le259+2-110-2=149\). In either case \(a=b\le149\).

These inequalities are necessary at the indicated comparison. They do not exhaust the remaining finite orders or exclude larger E. The [controls](check_even_star_spread.py) and [receipt](check_even_star_spread.txt) test the masks and local losses, the cross-witness partitions in the clique argument and the integer profiles when E is four. They do not construct an actual extremal graph.
