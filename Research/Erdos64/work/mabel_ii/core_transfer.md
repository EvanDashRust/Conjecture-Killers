# Localization with asymptotically no added deficit

1 January 2027 UTC. Use [the stable escape theorem](stable_escape.md) and the preorder windows of [polynomial localization](../astra63/polynomial_localization.md). We obtain a nearly lossless estimate on expanding 2-connected regions and a polynomial localization bound at **arbitrary degree** for the truncated deficit or the full star count. Earlier results include [truncated deficit cores](../astra63/trunc_review.md), [least star pieces](../astra63/bounded_star_piece.md), [an explicit fixed cutoff](../astra63/explicit_core_cutoff.md) and [Pass 448](https://github.com/EvanDashRust/Conjecture-Killers/blob/23e2fb4634a41d56525c4abc58d3be07bde18943/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-448.md). The statements here use their own order and size hypotheses. The constants in this proof are unevaluated.

## 1. The cover

Take the data of [stable escape §1](stable_escape.md#1-statement) with \(d=o(n)\), and use the subgraph E, skeleton T, modulus H and anchor exception set Z there. Let \(X=G\) be that 2-connected graph. For a set S write
\[
                     z(S)=\sum_{v\in S}(3-d_{X[S]}(v))_+ .
\]
There is a cover by actual induced vertex sets \(S_i\), each of size at most \(2R^{336}\), with
\[
 \begin{split}
        n\le\sum |S_i|&\le n+O(d/H+n/R^9),\\
        \sum z(S_i)&\le d+O(d/H+n/R^9)=(1+o(1))d .               \tag{1}
 \end{split}
\]
Intersections are allowed. More precisely, all but \(O(d/H+n/R^9)\) sites appear exactly once with their full X stars. The number of occurrences of all the other sites is \(O(d/H+n/R^9)\). Consequently for any fixed marks and an ambient graph containing X as an induced subgraph, counting a site once if marked, originally low, or missing any ambient incidence, the total new count is at most the old count plus this same order of error.

**Proof.** Recall \(B=20R^2+4\). Put \(F=Q\cup Z\), so \(|F|=O(R^{327})\). In \(T-Z\) remove all the expensive **edges** of [stable escape §6](stable_escape.md#6-a-matching-charged-to-the-original-graph). Their count j is at most \(d/(c_0H)\) since their open interiors are disjoint. Every remaining simple path has \(O(B/H)\) steps. Form the depth-first forest as there. Place each expensive interior on a separate chain, ignoring its two endpoint incidences for now. All other link interiors are chains below the deepest surviving endpoint, or separate if neither survives. Treat the hanging groups at individual anchors in the same way. The height is \(O(B)\). Outside of the ignored incidences all edges off F have ancestor-related ends.

Partition the preorder of this forest into windows of \(R^{336}\) sites, allowing a short last window. To each window add all of F, all ancestors of its first site, and both anchors of each expensive interior meeting the window. Use the actual induced graph on the resulting set. Each expensive chain is contiguous and shorter than a window, so meets at most two. An individual set has order at most \(R^{336}+O(R^{327}+B+j_i)\), where \(j_i\) is the number of those chains hitting that window. For this last term, even if expensive interiors are short, every such chain has at least \(c_0H\) vertices. Apart from at most two partial chains we have \(j_i\le R^{336}/(c_0H)+2\). Since \(H\to\infty\), the required individual order bound follows.

An earlier neighbor outside a window, off F and away from the ignored incidences, must be an ancestor of the first site, by the preorder interval of descendants. A site in the window with such a later neighbor must be an ancestor of its last site. Count the latter sites, all added sites, their original window occurrences if present, and the window occurrences of all anchors of expensive links. This covers all repetitions and every possible lost star, with at most
\[
                   O\big(j+(1+n/R^{336})(R^{327}+B)\big)
                           =O(d/H+n/R^9)
\]
occurrences. Every other site costs exactly its old amount. Each exceptional occurrence costs at most three. This proves (1), since [stable escape (1)](stable_escape.md#1-statement) gives \(d\gtrsim H n/R^2\). The accounting in this proof tests no path in a quotient.

## 2. A moving scale at the full order comparison

Let X now be an arbitrary dyadic-free graph of order at most \(2N-1\) for the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction). No connectivity or degree assumption on X is needed. Use either of the following counts on induced sets.

* For \(b(S)=z(S)\) use the truncated deficit within \(X[S]\).
* For \(b(S)\) the star count, count each site of S once if originally below degree three in X, explicitly marked, or missing at least one X neighbor from S. The explicit marks are arbitrary.

Fix \(0<\kappa\le1/4,\ p\ge1\) and allow **any** \(\lambda\ge1\). Put \(f(s)=\kappa/(\lambda(1+\ln s)^p)\). Every inclusion-minimal nonempty U with
\[
                            b(U)\le |U| f(|U|)
\]
has order
\[
              \boxed{\quad |U|\le C_{\kappa,p}
                         \lambda^{500}(1+\ln\lambda)^{500(p+1)}.\quad}   \tag{2}
\]
In particular one may use a power \(500+\varepsilon\) with the corresponding fixed constant. At fixed \(\lambda\) this applies to the actual truncated-degree test in [Pass 740](https://github.com/EvanDashRust/Conjecture-Killers/blob/d564f22f6337eb3e2d3ecaedc6571cee2f8f66a9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-740.md). This is a bound on the selected **minimal set** alone.

**Proof.** Put \(u=|U|\), \(K=X[U]\). We show there cannot be a sequence with
\[
                   u\to\infty,\qquad
             \lambda(1+\ln u)^{p+1}=o(u^{1/500}).                    \tag{3}
\]
By the two overlapping sets in [donor access §2](donor_access.md#2-persistence-of-the-central-block), K has vertex expansion at least
\[
                   \alpha_0=c_{\kappa,p}/(\lambda(1+\ln u)^{p+1}).
\]
For the star count the repeated exterior sites cost at most two each in that proof and all fixed losses stay charged to their original sites.

Remove all maximal sets of order at most half with at most one outside neighbor, as in the same argument. Each W has order at most \(1/\alpha_0\) and precisely one outside neighbor x. Each W contains at least one site of degree below three in K. Otherwise keep its incidences and x, pruning x if a leaf. By (3) this nonempty one-defect comparison has order at most \(1+1/\alpha_0<N\). Write \(b_U(W)\) for the initial contribution of sites of W to \(b(U)\). We have
\[
              |W| f(1+1/\alpha_0)< b(W\cup\{x\})
                        \le b_U(W)+3\le4 b_U(W).
\]
Thus the disjoint removed groups together have size at most
\[
             4u\, f(u)/f(1+1/\alpha_0)
                          \le 4u(1/500+o(1))^p<u/10 .                 \tag{4}
\]
The large block G that remains is induced, has order \(n>0.9u\), and inherits expansion at least \(\alpha_0/2\) by enlarging sets with their attached groups. The restored counts satisfy
\[
                              d\le b(G)\le b(U)=o(n),                \tag{5}
\]
writing \(b(G)\) for its vertex set and d for its bivalent count. In fact only the attachment vertex of a removed group can gain a loss, and it costs at most one since G is 2-connected. Each group has already paid at least one, and the groups are disjoint. This works for both counts.

Take \(R=\lfloor(u/2)^{1/1000}\rfloor\). Then \(R^{1000}\le n\) and \(\alpha_0/2\ge R^{-2}\) eventually by (3). The cover in §1 gives sets of size at most \(2R^{336}<u\), total size at least n and summed losses at most \(b(U)+o(d)\) with the original ambient convention. But by strict minimality
\[
             \sum_i b(S_i)> n f(2R^{336})
                    \ge (0.9-o(1))(1000/336)^p\,u f(u).
\]
The coefficient exceeds one. This proves the contradiction.

Therefore \(u^{1/500}\le C\lambda(1+\ln u)^{p+1}\) with C depending only on the fixed data. First absorbing the logarithmic factor into \(O(u^{1/1000})\) gives \(\ln u=O(1+\ln\lambda)\), and substitution gives (2).

At any **fixed** \(p>0\) below one the same conclusion holds with some larger power depending on p. In (3) replace \(1/500\) by \(2/a\) and use \(R=\lfloor(u/2)^{1/a}\rfloor\), choosing \(a\ge1000\) so that \(4(2/a)^p<1/10\) and \(0.9(a/336)^p>1\). The other inequalities are unchanged.

## 3. A direct power profile

For either count and \(0<\gamma<1/500\) fixed, take \(f(s)=\kappa s^{-\gamma}/\lambda\). Then every such minimal set satisfies
\[
                         u=O_{\gamma,\kappa}
                               \left(\lambda^{1/(1/500-\gamma)}\right).
\]
Indeed a contrary sequence has \(1/f(u)=o(u^{1/500})\), and the same overlap proof gives expansion at least \(c_\gamma f(u)\). The removed fraction in (4) tends to zero. The large block has \(d\le u f(u)=o(u)\), but \(d/(\alpha n)\) bounded for its inherited rate. This contradicts [stable escape](stable_escape.md#1-statement) directly, without windows.

For the star count, repeated marking as in [least exposed sets §5](../astra63/bounded_star_piece.md#5-a-packing-consequence-that-allows-repeated-exterior-vertices) now uses sizes polynomial in the chosen inverse tolerance. Each selected unexposed interior has all its original stars in its chosen set. Such interiors are disjoint and nonadjacent and can share exterior labels. The truncated deficit count by itself does not certify those stars. Neither alternative identifies the size of a first witness or proves that all such small regions can be eliminated.

## 4. Sharper dependence by the short return construction

Under the same order and degree assumptions as §2, for \(p\ge1\) and **every fixed** \(\epsilon>0\), (2) improves to
\[
                    \boxed{\quad u=O_{\kappa,p,\epsilon}
                                   (\lambda^{7+\epsilon}).\quad}       \tag{6}
\]
This estimate uses the new [short routing](short_routing.md) and [wide escape](wide_escape.md) proofs. The separate proof above records what follows with the earlier long-path theorem alone.

Indeed consider a contrary sequence \(u\to\infty\) with \(\lambda\le u^{1/(7+\epsilon)}\). Choose
\[
                     1/(7+\epsilon)<\nu<1/7,\qquad
                     7\nu<\rho<1,\qquad t=u^\nu.
\]
The overlap argument in §2 now gives expansion \(\alpha_0>2/t\). The removed groups there have order at most t and total order at most \(4u(\nu+o(1))^p\). This is less than \(0.7u\), so the large block G has order \(\Omega(u)\). The estimates on that block and (5) still hold. Its expansion is at least \(1/t\) and the conditions of wide escape hold, including \(t^7\ln^{10}(2n)=o(n)\).

Fix a sufficiently large h. Use the output with \(H>h\), which exists eventually. Employ the windows of [the physical separator proof §2](seventh_separator.md#2-a-decomposition-at-an-expanding-node), of target size \(\lceil u^\rho\rceil\) instead. Reattach **all** groups removed from K to reach G before making these windows. For each, use a fresh chain hung below its sole surviving attachment site, or a separate chain when the latter is in the common exceptional set. This adds \(O(t)\) to the height. There are no edges to another such group. Place the new chains as ordinary individual sites in the preorder, visiting the old forest with its old order of children before the new ones. An old indivisible link chain still occurs consecutively since no attached branch is visited before its last site. All old high-degree anchors retain their actual incidence tests.

The number j of charged links is at most \(2C_0 d/H\), with \(C_0\) absolute. The total number of exceptional occurrences in the cover of **K** is at most
\[
         2j+O_h\big((1+u^{1-\rho})t^6\ln^6(2u)\big).
\]
The second term is \(o(uf(u))\), since \(\rho>7\nu\) and \(f(u)\gg 1/t\). Each exceptional occurrence costs at most three. Every other occurrence retains its old star and costs its old amount. The sets cover u sites in total or more, each of size at most \(3u^\rho<u\) eventually. Consequently, using (5),
\[
      (\rho^{-p}-o(1))u f(u)
          \le\sum_i b(S_i)
          \le b(U)+12 C_0 b(U)/h+o(u f(u)).
\]
Choosing h so that \(1+12C_0/h<\rho^{-p}\) is the contradiction. This use of the arbitrary fixed cutoff occurs before the asymptotic threshold. It does not require a rate at which H grows.

For the power profile of §3 take \(0<\gamma<1/7\) instead. Its stronger conclusion is
\[
                u=O_{\gamma,\kappa}
                \big((\lambda\ln^2(2\lambda))^{1/(1/7-\gamma)}\big).
\]
Otherwise \(1/f(u)=o(u^{1/7}/\ln^2(2u))\) on a subsequence. Equivalently one can first disprove such a subsequence by repeating §3 with wide escape, obtaining \(u^{1/7-\gamma}\le C\lambda\ln^2(2u)\), then invert as in §2. As before this is a minimal-region estimate.
