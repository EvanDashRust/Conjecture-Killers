# A nested hierarchy of large physical blocks through almost every vertex

2 January 2027 UTC. This is a lower extraction on **one actual graph**. The [single-scale refinement](full_mass_lower.md) can restart in every retained block without a growing penalty on the inherited contacts. We get a growing depth with a single summable error bound. The new observation is that if the inherited mark budget does not reset then the parent itself has already supplied the lower certificate. No partition theorem or expansion upper bound is needed for the dichotomy.

## 1. Physical statement and the returned alternative

Take a 2-connected physical minimum X of its own order n, either ordinary or one-defect. Use [the small-block estimate](opposing_blocks.md#1-a-volume-estimate-for-small-blocks) with its guarded serial arguments, applied always in X. At an ordinary cutvertex work on an actual minimum lobe of order N. The shared site may be an original mark. All graph orders below count real sites.

Fix
\[
        0<\gamma<\min(a,1/2),\quad a<1,\qquad
        \rho=1-\gamma,\quad t=(a-\gamma)/\rho,\qquad
                       0<\nu<\mu<t .
\]
For any sufficiently large threshold M up to n, one of the following holds with constants independent of M and n.

1. An induced 2-connected K of order \(v\ge M^\mu\), with d actual sites below degree three in K, has
\[
           \boxed{\alpha(K)\ge c v^{-a},\qquad
                     d\le C\alpha(K)v,\qquad d/v\le v^{-\nu}.}  \tag{1}
\]
2. There is a tree of nested induced 2-connected blocks starting with X. At a parent of order \(m\ge M\), every retained child of order v has actual marks covering all its intersections with other children, all occurrences of earlier marks, every missing X incidence and every original low site. With b the number of these child marks,
\[
 \boxed{\begin{gathered}
    m^\mu\le v\le m/4,\quad b/v\le m^{-\nu},\quad b\le v^{1-a},\\
    b\le C\alpha(K)v,\qquad
            \alpha(K)\ge c\,m^{-(a-\gamma)}v^{-\gamma}.
 \end{gathered}}                                                 \tag{2}
\]

The total child count plus total child marks at a parent is \(O(m^{1-\mu})\). For some \(\xi>0\), at least
\[
                              n-O(n M^{-\xi})                  \tag{3}
\]
different original vertices survive privately on a chain **all the way to the first child of order below M**. This includes the cost of all steps, not just a fixed number of levels. Each such chain has length greater than
\[
                          \frac{\ln(\ln n/\ln M)}{\ln(1/\mu)}
\]
in parent-child steps, since an order after j steps is at least \(n^{\mu^j}\). Its length is at most \(1+\log_4(n/M)\).

For \(a<1/2\), the first alternative with a growing threshold is excluded by [the ratio theorem](block_ratio.md#1-result) under its extra inputs. For \(a=A=1-1/(2+\eta)\), use [terminal retention](mass_terminals.md#2-lift-through-an-actual-block). Thus (2)–(3) are necessary at all sufficiently large thresholds under these inputs. With \(a=A\) choose \(\gamma<2a-1\), then \(1/2<\nu<\mu<t\). **Every child is larger than the square root of its own parent, with power room, and all child contacts together cost less than the square root of that parent.** Both hold through the stated growing depth. There is no assumption that a side chosen in one step is an order minimum for use at the next step.

## 2. One refinement from the parent itself

Start a parent at order m with \(b_0\le m^{1-a}\) marks (at the root at most one). Set
\[
                  R=m^t,\quad T=\lfloor m^\mu\rfloor,\quad
                    0<\epsilon<\gamma.
\]
Start [the refinement rules](full_mass_lower.md#2-refinement-with-exposure-paid-on-every-appearance) on the parent **itself**, omitting the initial full-star partition. Use the same weights and the same constant thresholds.
The initial charge is
\[
           O\left(m^{1-a}(m/T)^\epsilon\right)
                       \ll m R^{-\rho}T^{-\gamma}
\]
by \(R^\rho=m^{a-\gamma}\). The split and centroid proofs require only that a group with a single joint cannot be full off its joint in the original 2-connected X. In particular the starting graph can have order n. Every proper connected leaf has a mark by connectedness of X, regardless of the strict one-defect cutoff. A leaf equal to X cannot be a small stop, since \(\theta(m,b_0)m\ge m^{1-a}\). Keep it directly for the return test if encountered.

Thus the same counting over size bands, including all duplicates, gives total leaf mark occurrences
\[
               Z_m\ll m R^{-\rho} T^{-\gamma}
                 \ll m^{1-\mu-\omega},\qquad
                        \omega=\rho(t-\mu)>0.                   \tag{4}
\]
In particular this step produces at most \(m+Z_m\) sites counting repetitions (the parent has no initial repetitions). The proof does not charge the inherited list after deleting its neighbors. Every inherited mark present stays marked.

Discard whole leaves of order at most T, costing \(O(T Z_m)=O(m^{1-\omega})\) sites. The connected remaining leaves come in two types.

* A large centroid block finished at order above half the splitting node order is directly a candidate K. It has \(b\le C\alpha(K)v\) and the second lower bound in (2) by [the transfer](full_mass_lower.md#5-recovering-induced-blocks-without-an-additional-density-loss).
* A connected leaf finished with expansion times order below the fixed H has order \(O(m^t)\), hence **strictly below N** at all large n since \(m\le n\le2N-1\). It has \(O(1)\) marks. Keep every nonbridge block of order above T as a candidate K. Mark also its articulation sites, for a total on that block at most the leaf mark count. As before each joint pays from a different group. This gives both lower bounds using \(\alpha(K)\ge2/v\) and \(v=O(R)\).

The sum of orders of all these candidates is \(O(m)\): in a connected leaf the sum of \(|B|-1\) over all blocks, including bridges, is the order minus one. Thus the total number and total mark count of the candidates are \(O(m^{1-\mu})\) by (4) and the bounded charge per candidate in the second case. Discard any candidate with \(b/v>m^{-\nu}\) at cost \(O(m^{1-\mu+\nu})\). The remaining candidates have \(d\le b\le C\alpha(K)v,\ d/v\le v^{-\nu}\) at their **own** orders.

If \(v>m/4\), the lower bound in (2) is already at least \(c4^{-(a-\gamma)}v^{-a}\). And if \(b>v^{1-a}\), the defect-ratio bound with b implies \(\alpha(K)>v^{-a}/C\). Return (1) in either case, decreasing c there. All candidates had \(v>T\) so \(v\ge M^\mu\). In the absence of such a return keep every remaining block, marking the occurrences already specified. This establishes the reset \(b\le v^{1-a}\) without enlarging a coefficient on successive calls. The process now continues on every retained block of order at least M. The constants \(c,C\) are the same at every depth.

## 3. All levels of the loss estimate

The remaining charge is for the small blocks, bridges and joints of the second type of leaf. Do **not** apply the minimum-order volume argument separately at each parent. Instead take all parents anywhere in the tree in a common band \(l\le m<2l\), \(l\ge M\). They are incomparable since each retained step costs at least a factor four in order. Their private sites are disjoint in X, and their marked fractions are below half by the reset. Thus their total orders are at most \(2n\). This remains true when a parent has very few usable grandchildren.

The whole collection of second-type leaves from these parents meets the [strict small-block test](opposing_blocks.md#1-a-volume-estimate-for-small-blocks) in the **original** X.
Indeed all these leaves are connected and induced, each has strict order, and their intersections including those inherited from earlier ancestors remain marked on both sides. The sum of their marks before the block split is at most
\[
                       Z(l)=O(n l^{-\mu-\omega})
\]
by summation of (4). Use the common upper cutoff \(\lceil(2l)^\mu\rceil\) in the small-block estimate. The total volume of discarded nonbridge blocks in these leaves, together with all bridge and articulation occurrences and singleton leaves, is
\[
            O\left(n l^{-\omega}\ln(2l)
                  +n l^{-(\mu+\omega)/2}\sqrt{\ln(2l)}\right).
\]
For the second term use monotonicity in the total actual mark count. The assertion is void when the family is empty. We may also pay the marked sites in **every** candidate, including all the intersections, for \(O(n l^{-\mu})\) at this band by §2. Thus (3) follows by summing over \(l=2^j M\), using also the two discarded-order bounds in §2. For example one may take
\[
                      \xi=\tfrac13\min(\omega,\mu-\nu,\mu).
\]
An original root vertex outside all these paid sets follows a unique unmarked copy at every step. In particular no appeal to independent choices of a typical vertex in a nested subgraph is needed.

## 4. What the recursion still permits

At \(v=m^\lambda\) the lower expansion exponent given by (2) is
\[
                    \gamma+(a-\gamma)/\lambda.
\]
The difference from a is \((a-\gamma)(1/\lambda-1)\). With the ratio theorem the children are even \(o(m)\) uniformly as the parent order grows, since otherwise (2) supplies (1) with a smaller fixed coefficient. The exponent at the smallest allowed child may approach one as \(\mu\uparrow t\). Recursion gives a long sequence of opportunities to remove this deficit. It does not by itself force one value of \(\lambda\) or one lower bound contradicting the upper theorem.
