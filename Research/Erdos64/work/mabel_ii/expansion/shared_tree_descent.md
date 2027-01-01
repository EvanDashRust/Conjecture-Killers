# From excess weighted width to one expanding physical region

1 January 2027 UTC. This is the **lower** implication complementary to the [bag moment](shared_tree_moment.md). It starts directly with a weighted width witness on an arbitrary collection of physical subgraphs. It uses neither a bound on expansion nor the full-star partition. The only exclusion used in the descent is the one-defect comparison at small orders. In particular no power saving on path packings, no adaptive arithmetic, and no numerical constants in any expansion upper bound enter this extraction.

## 1. Statement

Let \(1/2<a<1,\ 2<p<1/(1-a)\) be fixed. Let X be simple dyadic-free of order \(n\le 2N\), with at most one vertex of degree below three, for a one-defect cutoff N as in [the expansion proof](expander_half.md). For any fixed threshold \(m_0\), one of the following holds with constants depending on \(a,p\) and, in the first line, also \(m_0\).

* X admits a tree decomposition with \(\sum_B |B|^p\le C_{a,p,m_0} n\).
* There is an induced graph G in X on \(m>m_0\) sites, with at most \(m^{1-\tau}\) sites below degree three, a 2-connected block of order at least \(m/R\), and
\[
                   \alpha(G)\ge m^{-a}+d(G)/(Jm),              \tag{1}
\]
where \(d(G)\) counts its actual sites below degree three. The constants \(R,J,\tau>0\) are fixed **independently of \(m_0\)**.

Consequently any sequence violating the linear bag moment at a fixed p gives a single growing induced region with \(d=o(m)\), \(d=O(\alpha m)\) and a linearly large block. Sufficient lower certificates include [the pair tests](shared_tree_moment.md#3-pair-prices-and-the-lower-test) with weighted ratio divided by n tending to infinity. In particular for any \(a>1/2\) in the stated range a family of \(\Omega(n/H^2)\) width-H tests with pair congestion \(H^{o(1)}\) and \(H\to\infty\) suffices. No test needs to be induced or have small internal damage. At the [strict exponent](expander_subquadratic_escape.md) such a sequence is impossible under the indicated upper inputs. This identifies a sufficient lower-side criterion, without asserting that the criterion always holds.

The same descent itself holds throughout \(0<a<1,\ 1<p<1/(1-a)\). When \(p<2\), use vertex congestion to test the first line. Give x price \(\sum_{B\ni x}|B|^{p-1}\). Any width-w witness with a bag intersecting it in at least w sites pays \(w^p\), and the sum of prices is exactly the bag moment. Thus for \(a<1/2\), a packing of disjoint width-H subgraphs of size \(\Omega(n/H^{2-\epsilon_0})\) in **number**, at \(H\to\infty\), suffices when \(2-\epsilon_0<p<1/(1-a)\). This version can use the [sub-half block-ratio test](block_ratio.md) without the strict exponent.

## 2. A single stage down to order s

Choose
\[
  \rho=1-p(1-a),\qquad \epsilon=\tau=\rho/(8p),\qquad
  J=\lceil 8/\epsilon\rceil.
\]
Use an integer R sufficiently large depending only on \(a,p\), specified in §3. Start on a graph induced in X of order \(M\le Rs\) carrying h marks including all low sites. Assume s sufficiently large depending on \(R,a,p,m_0\). A stage uses the following rules at current order m with b marks, covering all actual low sites. The private sites have all their original incidences.

1. If \(m\le s\), retain this leaf for the next stage.
2. If \(m>s\) and \(b\ge m^{1-\tau}\), **finish** this leaf now by taking its whole graph as a bag. It will not be a node of any later stage.
3. Otherwise put \(\theta=m^{-a}+b/(Jm)\). If \(\alpha\ge\theta\) and a block has order at least \(m/R\), we have the asserted graph with \(m>m_0\). At large s a block that large is 2-connected.
4. If \(\alpha\ge\theta\) and all blocks are smaller, take a central block with all its single-joint groups of size at most \(m/2\). Each group actually has size at most \(1/\theta\le m^a\le s-1\) and contains at least one mark. Use that block as one child and each group with its joint as another child. Mark the joints on both sides. The children have order at most s and at most \(3b\) total marks.
5. In the rest choose a side of size \(0<x\le m/2\) with exterior y satisfying \(y<\theta x\le x/4\). Retain the side with its exterior and retain its complement as two induced children. Mark the exterior on both sides and keep all old marks wherever present. Orders are \(x+y,m-x\), and the total mark count is at most \(b+2y\). Recurse within this stage.

To justify step 4, the graph is connected. At any cutvertex all but one component off it have combined order at most \(1/\theta\). Indeed if none exceeded \(m/2\), each would have order at most \(1/\theta=o(m)\) and a union of order between \(1/\theta\) and \(2/\theta\) contradicts expansion. In the block tree orient each cutvertex towards its unique large side. From a block follow an incident cutvertex directed away from the block, if one exists. The walk cannot backtrack, hence a terminal block exists. The groups off it at its different cutvertices are the small unions just bounded. An unmarked group with its joint has all stars full except possibly at that joint. If the joint is a leaf, prune it and leave at most its old neighbor bivalent. Otherwise the joint itself is at least bivalent. Both cases contradict the strict one-defect cutoff at order \(m^a+1<N\), using \(m\le n\le2N\) and m large. This proves step 4, including for unbounded degrees.

Here is the mark bill when no graph has been returned. Let \(W(m)=(m/s)^\epsilon\) for \(m>s\) and \(W(m)=1/4\) otherwise. Step 4 does not increase the sum of \(Wb\). In a weak split both child weights are at most \(W(m)(1-\epsilon x/(2m))\). Indeed both orders are at most \(m-x/2\), and the drop to \(1/4\) handles a child already below s. The old marks save at least \(W(m)\epsilon bx/(2m)\), absorbing the \(2W(m)bx/(Jm)\) term from the new marks. The increase is at most \(2 R^\epsilon x s^{-a}\).

The sum of x over weak splits is at most \(2M^2/s\le2RM\). For a weak split,
\[
           m^2-(x+y)^2-(m-x)^2
                    \ge 2mx-\tfrac{41}{16}x^2 \ge mx/2 .
\]
Stop this calculation at the other rules, since none of them has a further weak split below it in this stage. Therefore for the total L of marks on all leaves including finished leaves,
\[
                    L\le4 R^\epsilon h+16R^{1+\epsilon} M s^{-a}.
                                                                    \tag{2}
\]
Let Y be the union of the names marked on these leaves. It contains every starting mark. Any repeated vertex is marked everywhere it occurs and every unmarked vertex occurs exactly once with its star. Use Y as the stage bag attached to all its leaves, even the finished ones. The first bag at each continuing child contains all that child's marks. Edges and connected occurrences are thus covered as in [the original bag construction](shared_tree_moment.md#2-recursing-at-externally-chosen-scales). Omit empty leaves or carry a small graph directly as needed.

## 3. The cost of finished leaves

Writing \(l=M-h\) and increasing the fixed lower cutoff on s so \(16R s^{-a}\le1\), (2) gives
\[
                  L\le5R^\epsilon h+16R^{1+\epsilon} l s^{-a}.
\]
At one stage over all current nodes let E count their summed \(h^p\), and \(E'\) the summed \(b^p\) on the leaves retained to continue. The private counts satisfy \(\sum l\le n,\ l\le Rs\). Hence
\[
 \begin{aligned}
    \sum L^p &\le Q E+C_R n s^{-\rho},\\
          Q&=2^{p-1}5^p R^{\epsilon p},\qquad
                 C_R=2^{p-1}(16R^{1+\epsilon})^p R^{p-1}.
 \end{aligned}
\]
Take R so large that \(Q\le R^{\rho/2}/2\). We have \(E'\le\sum L^p\), and all the Y bags have summed p-th powers at most \(\sum L^p\). At a finished leaf \(m\le Rs,\ b\ge m^{1-\tau}\), so \(m^p\le(Rs)^{p\tau} b^p\). Thus the cost of **all** bags made in this stage is at most
\[
                 (1+(Rs)^{p\tau})\sum L^p .                    \tag{3}
\]

Fix a sufficiently large integer S for the cutoffs above. If \(n\le S\) take one bag. Otherwise take \(j_0\) least with \(S R^{j_0}\ge n\). Use stages with targets \(s=S R^{j_0-j}\) for \(j=1,\ldots,j_0\). Initially \(E\le1\). The geometric recurrence gives
\[
                   \sum L^p\le Q^j+2C_R n s^{-\rho}.
\]
In (3) the second term is summable at cost \(O_{a,p}(n)\) since \(p\tau<\rho\). The first terms cost \(O_{a,p}(n)\) too, since \(Q\le R^{\rho/2}/2,\ p\tau=\rho/8\) and \(0<\rho<1\). Finally take every remaining leaf as one bag of order at most S. Leaves with a private site are at most n in number. Leaves with only marks may be dropped, since all their sites are already together in their parent Y bag. This last cost is \(O_{a,p,m_0}(n)\), proving the assertion.

Changing \(m_0\) affects S and the final coefficient but never R or J. Taking successively larger \(m_0\) along violations of a uniform linear bag cost gives the asserted growing sequence by diagonal selection. No order comparison was used on a quotient, and every low count in (1) is measured on the induced graph returned at step 3.

The [finite controls](shared_tree_descent_check.py) and [receipt](shared_tree_descent_check.txt) check the decrease and accounting inequalities at representative exponents. The separate [physical controls](shared_tree_moment_check.py) test the bag and label operations.
