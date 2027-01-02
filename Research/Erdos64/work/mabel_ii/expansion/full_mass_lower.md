# Almost full coverage with a fixed expansion slope and bounded defect ratio

2 January 2027 UTC. This combines the coverage and ratio objectives of [opposing blocks](opposing_blocks.md) in the **same** selection. The earlier fixed-slope construction guarantees a possibly vanishing covered fraction. Here essentially every physical site belongs to a genuine induced 2-connected lower test. Each test controls its actual losses, including the loss of a single neighbor. A size gap remains.

## 1. The lower tests

Let X of order n be a 2-connected physical minimum in either the ordinary or the one-defect setting. The possible defect is one original mark. Use the [small-block volume estimate](opposing_blocks.md#1-a-volume-estimate-for-small-blocks) with its uniform detour, donor, and minimum-order inputs. Choose a partition exponent \(0<a<1\) for which a full-star partition at every size s costs \(O(n s^{-a})\) on X. Examples are any fixed \(a<1/2\) by [the local rate](expander_half.md), or
\[
                  a=A=1-1/(2+\eta)
\]
under [the extra terminal-majority inputs](mass_terminals.md#3-opposing-lower-criteria).

Fix
\[
           0<\gamma<\min(a,1/2),\qquad
           \rho=1-\gamma,\qquad J=\rho/(a-\gamma).
\]
Take \(R\to\infty,\ s=\lceil R^J\rceil,\ n\ge4s\). Choose
\[
             T=\left\lfloor R/\ln^3(2R)\right\rfloor .
\]
Then there are induced 2-connected blocks K with different interiors, meeting other blocks only at additionally marked sites, covering \(n-o(n)\) **different physical sites privately**. For each, writing \(v=|K|\) and d for the number of sites of K of actual degree below three,
\[
      \boxed{\begin{gathered}
       T<v\le s,\qquad
             \alpha(K)\ge c_\gamma R^{-\rho}v^{-\gamma},\\
        d\le C_\gamma\,\alpha(K)v,\qquad d/v\le R^{-1/2}.
      \end{gathered}}                                           \tag{1}
\]

Under [the ratio exclusion](block_ratio.md#1-result) at the specified exponent a, using [the retained terminals](mass_terminals.md#2-lift-through-an-actual-block) at A, in fact \(v=o(s)\) uniformly. Indeed a sequence with \(v\gtrsim s\) would have \(\alpha(K)v^a\gtrsim1\), contradicting (1) and the ratio exclusion. At an ordinary cutvertex one applies the result inside each genuine one-defect lobe, with n the lobe order. Since only the joint is shared, the private coverage transfers. All the regions are induced in the original host. Their internal degrees do not increase on this transfer.

The power gap between the size scales is precisely
\[
               J-1=(1-a)/(a-\gamma)
             \quad\longrightarrow\quad 1/(1+\eta)
                           \quad(a=A,\ \gamma\downarrow0).
\]
This improvement is in the **covered mass**, without closing that gap. Any fixed positive lower proportion of vertices forced outside all the tests in (1), including tests of order \(o(s)\), would suffice to contradict the selection. The constants in (1) do not depend on R or n.

## 2. Refinement with exposure paid on every appearance

Use the full-star partition at s. Take its closed groups, of orders at most s. Include singleton leaves for any deletion vertices left out. Mark all exterior occurrences and all original deletion vertices. The initial total order is at most \(n+B_0\) and the initial mark count at most \(B_0\ll n s^{-a}\), increasing the coefficient if necessary. A mark is permanent. Every unmarked vertex has all original X incidences present, and whenever a site occurs more than once all copies are marked. Every graph used below is induced.

At order \(m\le s\) let b count marked sites, choose \(0<\epsilon<\gamma\), \(c=\epsilon/16\), and set
\[
      \theta(m,b)= R^{-\rho}m^{-\gamma}+ cb/m,\qquad
      W(m)=
        \begin{cases}
           C(m/T)^\epsilon&m>T,\\
           1&m\le T .
        \end{cases}
\]
Take \(C\ge8/(1-2^{-\epsilon})\) and fix \(H\ge16\) so large that \((2/H)^\epsilon\le 1/C\). Charge \(W(m)b\) while active and b at a final leaf. First separate connected components at no cost increase and stop on order at most T.

If internal expansion is below \(\theta(m,b)\), choose a side with \(0<x\le m/2\) sites and \(y<\theta(m,b)x\) actual exterior neighbors in this graph. Use children consisting of this side with its exterior, and the complement of the side. Mark the exterior in both. They have sizes \(x+y,m-x\), each at most \(m-x/2\) since \(\theta<1/4\) at large R. Total marks are at most \(b+2y\), since even a high exterior vertex can only be duplicated once at this particular split. The child weights are at most
\[
                       W(m)(1-\epsilon x/(2m)).
\]
Thus the total increase in charge is at most
\[
                          2 W(m) R^{-\rho}m^{-\gamma}x.          \tag{2}
\]
This pays the term \(cbx/m\) in y from the decrease in inherited weight. The separator at the present split may contain earlier marks.

## 3. When the region expands

Suppose the current connected graph has expansion \(\alpha\ge\theta(m,b)\). When \(\alpha m<H\), finish it as one connected leaf. Then \(b<H/c\) and \(m<H^{1/\rho}R\). In §5 we use each of its nonbridge blocks above the lower size cutoff. We do not need the entire leaf to have a large block in this case.

Otherwise take a centroid of the incidence tree on blocks and all sites, putting unit weight on each site. It cannot be a site, since every component after its deletion would have order at most half and hence at most \(1/\alpha\le m/H\). Grouping up to the first total of at least \(m/4\) contradicts expansion at a single vertex. Thus a centroid block K exists.
Every nonempty union of the components hanging from one joint of K, excluding the joint, has order at most \(m/2\) by the centroid condition, hence at most \(1/\alpha\). At every used joint keep all these parts as **one group**. Each group contains an old mark. Otherwise all its sites keep their full stars in X, and that one joint would separate X, since K has another vertex. Groups are disjoint off their joints.

Pass the central block and each group with its joint as children, marking each such joint on both sides. The central child has at most b marks, paying any newly marked joint by a different group mark. All group children together have at most \(2b\) marks. Their orders are at most \(2m/H\). When \(v=|K|\le m/2\) continue with the central child as well. Its weight is at most \(2^{-\epsilon}W(m)\). When \(v>m/2\) finish K as a leaf of weight one. In either case the charge does not increase, since the other children have weights at most \(W(m)/C\) and
\[
                              2^{-\epsilon}+2/C<1 .
\]
When K is the entire graph this just ends the recursion. Every continuing child has smaller order, and all resulting groups retain the original full stars off their marks.

## 4. The cost over all scales

Write Z for the final **sum of marked occurrences**. At the beginning the potential is at most
\[
                  O(n s^{-a}(s/T)^\epsilon)
                       =O(n R^{-\rho}T^{-\gamma}),               \tag{3}
\]
by \(s^{a-\gamma}\ge R^\rho,\ T\le s\). The final total order is at most \(n+Z\), since every repeated site is marked. Count each active occurrence of a site by its descendant in a final leaf, following just one child where it is duplicated. Different occurrences at incomparable nodes give distinct leaf occurrences.

In the range \(2^j T<m\le2^{j+1}T\), the sum of x at splits of (2) is at most \(2(n+Z)\). Each site counted in x belongs only to the smaller-side child at that split, so its chosen descendant is forced into that child of order at most \(5m/8\), so this happens at most twice in the range on a root path.
Summing (2) over ranges now costs
\[
              O\left((n+Z) R^{-\rho} T^{-\gamma}
                         \sum_{j\ge0}2^{j(\epsilon-\gamma)}\right).
\]
Together with (3), absorption at large R gives
\[
                 \boxed{Z\ll n R^{-\rho}T^{-\gamma}
                                \ll n\ln^{3\gamma}(2R)/R.}      \tag{4}
\]
This is not a sum of degrees. All losses introduced by branching at cutvertices and all duplicated occurrences of separators are included.

## 5. Recovering induced blocks without an additional density loss

Every connected leaf has a mark, since its order is at most \(s<N\) and it would otherwise have minimum degree three. Apply the [small-block volume estimate](opposing_blocks.md#1-a-volume-estimate-for-small-blocks) to the whole family of connected leaves before splitting any others into blocks. The total order of nonbridge blocks through size T is
\[
                        O(ZT\ln(2T)+
                           n\sqrt{(Z/n)\ln(2+n/Z)})=o(n).
\]
Indeed the relative size of the first term is \(O(\ln^{3\gamma-2}(2R))\). The same proof bounds all block and joint occurrences by \(O(Z+n\sqrt{(Z/n)\ln(2+n/Z)})\). The count here is of blocks and incidences of **articulation** sites with blocks. To see this last conversion independently, in any connected graph with l blocks the sum of degrees at joint nodes in its block-cut tree is at most \(2(l-1)\). Thus all marked sites, all sites on bridges, and the singleton leaves cost \(o(n)\) actual positions in this calculation. The estimate uses minimization over new graphs in the serial part of the cited proof.

Take all nonbridge blocks above T. For leaves finished in §3 with \(\alpha m<H\), every such K has
\[
                   v\le H^{1/\rho}R,\qquad
                   \alpha(K)\ge 2/v,\qquad d(K)\le b<H/c .
\]
A joint exposed in such a block charges its own hanging group containing a mark, by 2-connectivity in X. Mark every joint at the block in addition to its own marks. The resulting count is still at most b, whether or not those sites actually lost degree. Thus the slope and ratio are as in (1), even using this larger count, and the relative bound follows from \(v>T\).

For the large central K finished directly at \(v>m/2\), the expansion transfers at rate \(\alpha/(1+\alpha)\). Indeed extend a test set of K by all hanging groups at its members. The exterior is the same in the parent graph. If the extension exceeds half the parent, take the opposite set excluding that exterior. It has at least the test size minus the exterior size since the initial K test used at most half K. Internal expansion in the parent yields the stated lower bound in either case. Since \(0<\theta(m,b)\le1\) we obtain
\[
                \alpha(K)\ge\tfrac12\theta(m,b)
                      \gtrsim_\gamma R^{-\rho}v^{-\gamma}+b/v .
\]
All its marked sites together number at most b. Discard any such K where its **own** marked count is greater than \(v R^{-1/2}\), costing at most \(Z R^{1/2}=o(n)\) sites by (4). These bounds establish (1), even replacing d by the final count covering exposures and intersections. Every retained block is induced because it is a whole block of an induced graph.

A sharper use of the final charge is that for **any fixed fraction** of the selected volume the inverse mark rate can be kept at least \(c R/\ln^3(2R)\) on all but that fraction. Indeed the marked count of all retained large central leaves sums to at most Z, and that of the bounded-mark leaves to at most \(O_\gamma(n/T)\), since each surviving block has order above T and the total block order is \(O(n)\). This bound includes all repeated contacts needed to regard the private parts as separate tests.

## 6. Both powers strictly on opposite sides of the square root

For any fixed \(1/2<a<1\) as in the stronger application choose \(0<\gamma<\min(1/2,2a-1)\) and
\[
                t=1/J=(a-\gamma)/(1-\gamma)>1/2,\qquad
                R=(n/8)^t .
\]
Then \(s=\lceil n/8\rceil\) is admissible for large n. For **every** fixed \(0<\xi<t-1/2\), after losing just \(o(n)\) more sites we can require
\[
 \boxed{\begin{gathered}
                   n^{1/2+\xi}<v=o(n),\qquad
             \alpha(K)\gtrsim_\gamma n^{-(a-\gamma)}v^{-\gamma},
               \qquad d(K)\ll_\gamma\alpha(K)v,\\
           \#\{K\}+\sum_K b_K \le n^{1/2-\xi},
               \qquad b_K/v\le n^{-1/2-\xi}.
 \end{gathered}}                                                \tag{5}
\]
Here \(b_K\) is the **actual charge covering all exposures and intersections**. Indeed \(T=n^{t-o(1)}\), and the total bill and number are \(O_\gamma(n/T)\). Blocks with \(b_K/v>n^{-1/2-\xi}\) thus have summed order \(O_\gamma(n^{3/2+\xi}/T)=o(n)\). An unmarked site of such a retained block has every ambient incidence inside it. Delete all the \(b_K\) names, once each. The remaining private portions of different blocks have no edges between them or to sites left completely uncovered. No connectivity of an individual private portion is needed.

In particular the reciprocal of the **relative** loss is now larger than \(\sqrt n\) in every selected block at once. The conditions of the original problem concern \(\alpha(K)\) at its **own** order v. There is no conclusion of an exponent below \(1/2\) in (5), since the factor \(n^{-(a-\gamma)}\) remains.

In terms of the user's original low-count test this already gives \(d\le v^{1/2-\xi}\) at **each** retained block, since \(v\le n\). This allows every fixed expansion exponent up to \(1/2\) in the low-count condition. The difficulty is the expansion inequality. Write \(v=n^\lambda\). The guaranteed exponent for the internal expansion as a power of v is
\[
                  \gamma+(a-\gamma)/\lambda .
\]
Its excess over the target \(1/2\) runs from above \(a-1/2\) at large sizes up to \(1/2+o(1)\) at the smallest allowed size. Relative to the stronger exclusion a, it is \((a-\gamma)(1/\lambda-1)\), positive until \(\lambda=1\). Even near one, the precise missing factor can be \((n/v)^{a-\gamma}\), which diverges at \(v=o(n)\). No exponent comparison should erase this factor.

There is a second simultaneous property of (5) in a 2-connected host, using one lobe at a time when necessary. Apply [the adjustable relation](adjustable_expansion.md#3-a-lower-bound-and-the-cost-to-project-it) at \(R'=\lceil n^{1/2-\delta/16}\rceil\). Divide the privately covered vertices into two unions of retained groups, each of linear size, putting the uncovered part off all names on either side, and use the deleted names as separator. This works because the groups cover \(n-o(n)\) sites and every group has order \(o(n)\). Every such division now permits at least \(n^{1/2+\delta/16}\) different pairs of disjoint adjustment supports, with a separate cycle of price at most \(R'\) per pair. The selected lists are private, while the same separator sites can carry many of the cycles. This price is smaller by a fixed power than **every** retained block order. The theorem does not assign independent routes to a whole contact tree.

[Finite controls](full_mass_check.py) test 4,282 induced-block comparisons, 17,705 split occurrences, 8,000 mark inequalities and 300 rational exponents, including the rate algebra in [adjustable expansion](adjustable_expansion.md#4-a-whole-tradeoff-in-fixed-powers). [Receipt](full_mass_check.txt). These cover exact finite geometry and accounting rather than the cited uniform analytic inputs.
