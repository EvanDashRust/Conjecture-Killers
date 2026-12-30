# Quadratic interpolation at a tight two-free incidence

30 December 2026 UTC. Written finite argument. The order comparison used here is the [two-defect minimum](tight_two.md), denoted by M. It does not need M to equal the one-defect minimum N. All pairs in the projection have distinct physical middles. A change of labels in a polynomial is not a change of any physical edge.

## Statement

Take a bipartite incidence subgraph of a finite simple dyadic-free graph, with a branches A and b middles B. All branch degrees are at least two, and every middle has degree two or three. Use the exact and order conditions
\[
            \sum_{y\in B}(\deg y-1)=2a-4,\qquad a<M.
\]
One may instead assume the usual [strict projection budget](incidence_packing.md#the-projection-and-its-budget) \(\min(a,\lfloor(2b+2)/3\rfloor)<M\). At a maximum cut with three monochromatic edges of a least two-defect graph, with fewest edges second, these hypotheses hold in either orientation after any trimming of all high middles to triples, by [tight incidence](tight_two.md#application-to-a-maximum-cut-at-m).

Call the \(h\) branches of degree at least four high. Put
\[
                       D=4+\sum_{i\ {\rm high}}(d_i-2).
\]
Then
\[
                       a\le 1+D+\binom{D}{2}.                    \tag{1}
\]
In fact there is a common D-dimensional binary space of labels, and **the incidence function of each branch on all the middle labels is given by a quadratic polynomial in that space**. This includes a private additional label at each bivalent branch.

Suppose in addition that the high branches have pairwise disjoint neighborhoods and that \(h\ge2\). The middle labels from high branches span the space. Take any basis from them and let \(c_i\) count chosen labels at high branch i. Put \(b_*=|\{i:c_i\ge2\}|\). Then
\[
                       a\le 1+D+b_*+\sum_{i<j}c_i c_j .          \tag{2}
\]
The tests are local to the actual trimmed incidence graph. In particular the powers of two and cardinalities here have not been transferred from a logical skeleton.

## 1. The label space

A binary selection uses zero or two incident edges at each middle. Project every used middle to the single edge between its two selected branches. The projected graph is simple by square exclusion and any of its simple cycles lifts to a physical cycle of twice its length.

A selection in which every used branch is full except possibly f and g is impossible, with the sole possible nonempty exception of the single projected edge fg. Indeed if f,g themselves are leaves joined by that edge, delete that entire component and any remaining nonempty graph is full. Otherwise prune any leaves and then a newly created leaf if present. A leaf not touching the other exceptional branch costs at most one new bivalent. If it touches an exceptional bivalent, pruning the resulting leaf costs at most one new bivalent. Two leaves with the same originally full neighbor can leave it a leaf of degree one. Prune that too if necessary. A full vertex before pruning had at least three distinct neighbors, and in this last case it still has a third neighbor after losing both leaves. Thus unless the entire graph was a single edge, a nonempty graph of minimum degree at least two with at most two bivalents remains. Its used order is bounded by a and by \(\lfloor(2b+2)/3\rfloor\) after pruning, impossible. A single free branch never allows even the exceptional edge.

In the binary incidence space retain one coordinate per incidence. At each ordinary cubic branch divide by the line of the all-ones word. Make no quotient at any other branch. The resulting binary branch space V has dimension \(2a+\sum_{i\ {\rm high}}(d_i-2)\). The subspace T of even words on the middle stars maps **injectively** to V. Its kernel would project to a full graph by selecting ordinary cubic stars all or nothing and no other branches. In particular its image has dimension \(2a-4\).

Set \(W=V/T\), of dimension D. Each middle y has a label \(w_y\) in W, the common image of all its incidence unit vectors. At an ordinary cubic branch its three labels sum to zero. At a bivalent branch attach a formal third label equal to the sum of its two real ones. These formal labels are bookkeeping only, each incident to its own branch.

## 2. Interpolation and orthogonality on each star

At any branch i use the binary quadratic
\[
                   q_i(x)=\sum_j x_j+\sum_{j<k}x_jx_k ,
       \qquad B_i(u,v)=q_i(u+v)+q_i(u)+q_i(v).
\]
It excludes weights one and two. At a cubic branch the quadratic is constant on pairs of complementary words, so is well-defined on its quotient. Let \(w\in W\), choose any preimage \(x\in V\) and set
\[
            P_f(w)=\sum_{t\in T}\prod_{i\ne f}
                                    (1+q_i(x_i+t_i)) .
                                                                    \tag{3}
\]
All computations are over the binary field and \(t_i\) denotes the projection onto the branch space of i. Changing x by T only permutes the summation. Each \(P_f\) is a polynomial function of degree at most two. Indeed choose a linear section of W and parameterize T by \(2a-4\) independent bits. Summing over all T kills each monomial missing one of those bits. The total degree before summation was at most \(2a-2\). We also have \(P_f(0)=1\) by the one-free comparison.

Let \(j_i(u)\) denote the image of a single block word u at i. For \(i\ne f\) one has the exact evaluation
\[
 P_f(j_i(u))=
 \begin{cases}
      1+q_i(u), & i,f\text{ have no common middle},\\
      1+B_i(u,e), & i,f\text{ share a middle with unit e at i}.
 \end{cases}                                                     \tag{4}
\]
Indeed only the zero selection or a single edge between i and f can contribute, since the unshifted t has no deficient vertices except possibly i,f. In the second case there is exactly one such edge by square exclusion, and the two terms are \(1+q_i(u)\) and \(1+q_i(u+e)\). At \(i=f\) the polynomial is identically one on that block.

At a unit coordinate \(e'\) the value \(B_i(e',e)\) is zero for \(e'=e\) and one otherwise. Thus
\[
                              P_f(w_y)=\mathbf1_{f\sim y}
\]
at all real labels. At a formal third label of a bivalent i use its word of weight two in (4). Its polar evaluation against either incident unit is one, so again exactly the intended branch has value one.

The branch-by-label incidence matrix with the formal columns has independent rows. In any dependence the formal columns exclude the bivalent branches. Select all incidences at each remaining branch occurring in it. The real columns are then even since the chosen subset is a dependence, and every used branch is full. This gives the same forbidden projection. The \(P_f\)'s are consequently independent as functions. The number of squarefree binary monomials of degree at most two in D variables gives (1).

## 3. High coordinates

Here is a direct proof that the high labels span W under the extra hypotheses of (2). Let U be the direct sum of the unquotiented high branch spaces, of dimension \(D+2h-4\). A member in the kernel of \(U\to W\) corresponds to an actual selection with all other branches either zero or full. Choose two high branches as free. They share no middle, so every nonzero member of this kernel violates at least one of the \(h-2\) remaining high quadratics. If the kernel had dimension greater than \(2h-4\), the product of one plus these quadratics would sum to zero on the kernel by the degree argument. But its only contributing word is zero. The kernel thus has dimension exactly \(2h-4\) and the map is onto.

Use the stated high basis. By (4) the quadratic coefficients on **all pairs** inside one high block i are constant on that block. Indeed \(B_i\) equals one on each pair of different coordinate units there. For a linear combination \(P=\sum_f\lambda_f P_f\), this common coefficient is
\[
         P(0)+\sum_{y\sim i}P(w_y)+\mathbf1_{d_i\ {\rm even}}\lambda_i .
                                                                    \tag{5}
\]
For \(f\ne i\) the sum on its neighbors is precisely the bit recording one common middle with f. For \(f=i\) the sum is the parity of \(d_i\), giving coefficient zero as required. In particular there is at most one additional coefficient per block containing at least two basis members, giving (2). The sum in (5) can involve nonbasis labels, so it is not in general determined by only the linear part of P.

## 4. Arbitrary slack and a local estimate

Now allow any number of contacts at a branch, even zero, keeping middle degrees two or three and the same strict projection budget. Write
\[
          d=2a-\sum_{y\in B}(\deg y-1),\qquad
          D=d+\sum_{i:\,d_i\ge4}(d_i-2),\qquad
          H_r(s)=\sum_{j=0}^r\binom{s}{j}.
\]
Use zero for an empty sum. In this section d is the incidence parameter, not a distance. For branches of degree below three add enough private formal labels to complete a triple. Use a binary plane as their branch space with the three incidence positions given by the three different nonzero vectors. The one or two real incidences still span their full coordinate subspace, and real selection bits in that subspace are unchanged. The local quadratic is one on every nonzero plane element and zero at the origin. This includes the former bivalent case. Branch spaces at degree three or higher are unchanged.

The proof of (3),(4) applies. The zero state is still the only selection with one free branch, so \(P_f(0)=1\). Now its degree is at most \(d-2\), and the incidence indicator property still holds on every formal and real row, since two different nonzero plane vectors have polar value one. In particular d cannot be below two for any nonempty branch set. The same row independence gives
\[
                              a\le H_{d-2}(D).                  \tag{6}
\]
More locally, take any collection U of ordinary branches, and put \(r=|U|\). Let Y be the set of incident middle labels including the private formal ones, and set \(p=|Y|\), counting positions before any accidental coincidence of their values in W. Then
\[
                              r\le H_{d-2}(p-r).               \tag{7}
\]
Indeed every branch in U gives a relation of three labels summing to zero, and these relations are independent by the same projection proof. Thus their labels span a space of dimension at most \(p-r\). The restrictions of \(P_f,\ f\in U\) to this very space are independent by their evaluations there. This proves (7) without charging for any high branch anywhere else.

For instance at \(d=4\), each U has \(r\le1+(p-r)(p-r+1)/2\). Even when \(D\) is very large, a low-site system with only one more label than branches has at most two branches, and one with two more labels has at most four. Larger clean regions must pay an explicit square-root boundary.

The test survives arbitrary trimming of high middles when U is fixed before the trimming. For example suppose every branch in U starts with three incidences to middles of degree at least two. At each middle y with \(a_y\) such incidences, retain as many of those as possible in a trim to degree three (or keep both at a degree-two middle). This gives
\[
                 p=|N(U)|+\sum_y (a_y-3)_+ .
\]
Every lost U incidence here is replaced by one formal label. In particular no excess at a large middle not met four times by U is charged.

## 5. An explicit tradeoff at the actual minimum

Suppose a graph G attains finite M. Write m for the number of monochromatic edges in a maximum cut, and \(S=\sum_x(\deg_G(x)-3)_+\). Then
\[
                    M\le 2 H_{m-1}(m+1+2S)+m .                 \tag{8}
\]
In particular for any fixed m this is a finite polynomial upper bound in the actual high-degree excess, with degree at most \(m-1\). It improves the dependence on S in the earlier [star-space estimate](even_star_spread.md) when m is three and many sites have degree four. It is complementary to that estimate when most highs are odd.

To prove (8), take the crossing graph in both orientations. Let \(z_A,z_B\) be its total deficits below three on the two sides, with isolated sites counted as deficit three if present. We have \(z_A+z_B\le2+2m\) by inspecting the deleted incidences. At a maximum cut each site still has a neighbor. For the orientation with A as branches, discard middles of degree one and trim the rest to at most three. Then
\[
        d_A=2(a-b)+z_B,\qquad d_B=2(b-a)+z_A
\]
for part sizes a and b. Both sides have size less than M and are nonempty. Thus \(d_A,d_B\ge2\), so \(|a-b|\le m\). Choose the orientation with \(d_A\le m+1\). Its dimension \(D\le m+1+2S\) follows from \(d_i-2\le2(d_i-3)\) at each high branch and the fact that taking crossing edges and trimming only decrease degrees. Apply (6) there and use \(M\le2a+m\).

When \(m=3\) write \(D_A=4+\sum_{i\in A,\ \deg_G(i)\ge4}(\deg_G(i)-2)\), and define \(D_B\) analogously. Both orientations are tight by [the cut calculation](tight_two.md#application-to-a-maximum-cut-at-m). Thus one has the sharper statements
\[
         a\le1+D_A(D_A+1)/2,\qquad b\le1+D_B(D_B+1)/2 ,
\]
and the restricted bounds (2),(7) on either side. In particular if all high degrees are four and there are at most h such sites on one side then \(M\le 2+(4+2h)(5+2h)+2\), using the imbalance at most two. The argument requires no upper bound on any true physical price in a terminal menu.

These are finite restrictions. They do not force a maximum cut with bounded m, nor control S independently of M.

[Finite checks](check_quadratic_interpolation.py) use all labelled square- and octagon-free incidence systems with two through five branches and at least one middle of degree two or three, excluding all other middle degrees. They test the two-variable response, interpolation rank and degree directly, including private labels for low degrees. The [receipt](check_quadratic_interpolation.txt) is separate from the proof.
