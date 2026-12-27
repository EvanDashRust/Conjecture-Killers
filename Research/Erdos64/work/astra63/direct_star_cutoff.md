# Direct finite extraction with no degree cutoff or ball program

This gives a shorter route to the [effective embedded bound](effective_embedded_loss.md). Its finite reduction uses the explicit stable modulus budget, including the physical routing, and the bounded-spoke argument. Only the termination of the outer search uses the old [embedded theorem](embedded_loss.md). In particular **no numerical solution of the ball programs is needed for this route to M**. The ball programs still apply to hitting sets and sparse cuts of unrestricted degree.

## Statement

Use a finite nonempty simple dyadic-free graph X. Mark an arbitrary set Z containing the sites of degree below three. For a set W define
\[
 D(W)=(W\cap Z)\cup\{v\in W:N_X(v)\not\subseteq W\},\qquad c(W)=|D(W)|.
\]
A site in W is charged once if it loses any incidence, regardless of degree. For an integer \(s\ge128\), set
\[
  \theta=s^{-5},\quad B=s^2,\quad K=2^{s^{10}},\quad
  g(t)=\theta t+f(t),\qquad f(t)=\frac{t}{s\log_2(2t)}.
\]
Suppose there is no one-defect witness of order at most \(B+3\). A one-defect witness has the degree and avoidance conditions of [the finite reduction](terminal_comparison.md#exact-reduction). This is a **global finite test** with correspondingly smaller local support tests possible as below.

Then every inclusion-minimal nonempty W with \(c(W)\le g(|W|)\) has order at most K. In particular if \(|Z|\le\theta |X|\), such a W exists with
\[
              |D(W)|\le 2|W|/s,\qquad |W|\le K.
\]
The graph on W is induced. Every site outside \(D(W)\) retains its whole original X star. Z need not be avoided. If X has the three-neighbor condition off Z it is inherited on W off \(D(W)\). No bound on \(\Delta(X)\) is used.

The distinction from [ordinary threshold extraction](uniform_core_gap.md) matters. On a union of three pieces a label with three retained contacts may still be charged for a **single** missing edge elsewhere. We retain more repetitions and pay for that label in full. Compare [Vivian 282](https://github.com/EvanDashRust/Conjecture-Killers/blob/13ebd74b99c8b1d77cf1c02d58c77d87e179ffb9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-282.md) for explicit varying strictness with truncated degree, and [283](https://github.com/EvanDashRust/Conjecture-Killers/blob/a4c3323e4aea36e48238e7338bfb3b672f11a190/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-283.md) for separator regions retaining their boundary labels.

## Proper tests at the actual stars

Let \(n=|W|>K\), \(L=\lceil\log_2(2n)\rceil\), \(R=100s(L+2)\), \(\ell=\log_2 R\). Then
\[
 s\le L^{1/10},\qquad L\ge2^{70},\qquad
 R>2^{71},\qquad \ell\le 2\log_2 L,\qquad n\ge2^{L-2}>R^{1000}.
\]
For \(1\le u\le n/2\) sites U with \(y\le u/2\) outside neighbors in \(X[W]\), the two proper-set tests give
\[
   2y>g(u+y)+g(n-u)-g(n)
             \ge u\log_2(4/3)/(s L^2).
\]
Indeed only the y sites can add charges in the split into U with its neighbors and the complement of U. This is the expansion calculation in [the bounded-degree variant](closed_region_cutoff.md#expansion-and-the-affected-pieces). Hence the expansion is at least \(R^{-2}\).

Use [stable expansion](stable_expander.md), [the two-round skeleton](trunc_skeleton.md), [prescribed anchors](prescribed_anchors.md) and the [explicit size ledger](explicit_core_cutoff.md#making-sufficiently-large-in-the-stable-inputs-explicit). There are \(q\le R^{325}\) deleted sites Q, and a simple 3-connected skeleton with \(a\) anchors. The stable modulus H must have an odd factor, since otherwise the single-slot return and a prescribed path give a dyadic as in the explicit proof. No path of power length, including one or two, joins two distinct anchors in the retained graph E. Each skeleton link therefore uses a distinct nonempty private piece. Use all off-anchor pieces, including the attachments as in the skeleton proof. Each has at most two exterior anchors and order at most \(20R^2\).

For a piece P write \(p=|P|,\ d=|P\cap D(W)|\), \(x_P=d-\theta p\). Set aside Q and every piece with a site seeing two members of Q. The latter pieces occupy at most \(20R^2\binom q2\) sites by square exclusion. Every remaining piece sees a set \(Q_P\subseteq Q\) of size at most p. For any family I of remaining pieces, take their union together with **every** neighboring anchor and Q label, calling the result V. If \(t=\sum_I p\), then
\[
 t\le |V|\le t+2|I|+q,\qquad
 c(V)\le\sum_I(d+2)+\left|\bigcup_I Q_P\right|.                  \tag{1}
\]
Every formerly uncharged interior site keeps its entire star. No claim that an included outside label is uncharged is needed.

### The number of copies pays for all their boundary labels

Put \(h=\lceil\sqrt L\rceil>B\).

1. For \(B<p<h\), set aside pieces with \(x_P+3\le p/(s\log_2(2p^2))\). There cannot be p of one size with the same \(Q_P\). Otherwise in (1) the Q cost is at most p and
\[
                c(V)\le\sum_{P\in I}(d_P+3)\le g(p^2)\le g(|V|).
\]
Here the last extra unit per piece pays the entire common label set even when different members of I have different damage counts. The size is at most \(p^2+3p<n\), impossible. Thus these exceptions have volume at most \(h^3(1+q)^h\), with logarithm below \(L/4\) since \(3\log_2 h+h(1+325\ell)\le 1400\sqrt L\log_2 L<L/4\).
2. For \(p\ge h\), set aside pieces with \(x_P+2\le p/(1000s\ell)\). If there were \(R^{400}\), take that many. In (1) we have \(t\ge R^{400}\), \(|V|\le R^{404}<n\), \(q\le t/(1000s\ell)\). Hence
\[
          c(V)\le\theta t+t/(500s\ell)<g(|V|),
\]
since \(\log_2(2|V|)\le405\ell\). The volume in this exception is at most \(20R^{402}\).

The total e set aside, including Q, is less than \(2^{L/2}\) by these bounds. Among the other pieces, call those with \(p\le B,\ d=0\) good. Each of the remaining bad pieces satisfies
\[
                         x_P\ge\tfrac12+p/(2000s^2\ell).             \tag{2}
\]
For \(p\le B\), \(d\ge1\) gives \(x_P\ge1-s^{-3}\), and the second term is at most \(1/(2000\ell)\). For \(B<p<h\), use \(p/(s\log_2(2p^2))\ge s/\log_2(2s^4)>4\), with the ratios increasing above the indicated endpoints. Since \(\log_2(2p^2)\le2\ell\), use one eighth of this ratio for the order term and the other seven eighths for \(3+1/2\). For \(p\ge h\), use \(\sqrt L/(2000s\ell)>5/2\).

## From these charges to an exact cycle

Write \(U_0=a+\text{good volume}+e\), and j for the number of bad pieces. The sum of \(x_P\) over bad pieces is at most \(f(n)+\theta U_0\), since no vertex outside them contributes less than \(-\theta\). By (2)
\[
       n\le U_0+2000s^2\ell\big(f(n)+\theta U_0\big),
       \qquad j\le2\big(f(n)+\theta U_0\big).
\]
Since \(f(n)\le n/(s(L-1))\) and \(2000s\ell/(L-1)<1/2\), we get \(U_0\ge n/(5000s^2\ell)\).

Every good piece has full original degrees at all interior sites. With the external contacts included they have degree at least three. Two different labels at a single site give a price-two path. Otherwise fold all contact edges to a fresh center, keeping the piece. With zero or one such edge the piece itself violates the small comparison. With more, the comparison forces a dyadic through the center and thus a physical power passage between distinct exterior sites. Its price is at most \(B+1\). At least one end belongs to Q by the anchor congruence. For a fixed power the pairs are distinct and square-free by doubling or quadrupling the price through private interiors. Thus the number of pairs is at most \(a+q^2\), by counting first the pairs within Q and then charging neighbors beyond the first at each anchor to distinct pairs in Q.

Set \(C_0=1+B\lfloor\log_2(B+1)\rfloor\le s^3\). Consequently
\[
 U_0\le C_0(a+q^2)+e,\quad U_0\le2C_0 a,\quad
 a\ge n/(10000s^5\ell)>R^{998}.
\]
Here \(C_0q^2+e<U_0/1000\) from the preceding lower bound and \(n\ge2^{L-2}\). Also
\[
             j/a\le 20000s^4\ell/(L-1)+4/s^2<1/1000,
             \qquad e/a<1/1000 .
\]
These estimates use \(s\le L^{1/10}\) and \(\ell\le2\log_2 L\). The largest values of the resulting decreasing error bounds occur at \(L=2^{70}\), or at \(s=128\) for the inverse powers of s.

We detail the remaining dependence on s. The [matching argument](uniform_core_gap.md#check-that-the-remaining-transfer-has-enough-sites) gives a matching of good links of size at least \(a/(24R^2)>R^{995}\). Indeed a nongood link costs a private piece, so if less than a quarter of the anchors are covered, there is a clean unmatched half, rounded down, whose neighbors all lie at matching ends. Use skeleton expansion \(1/(4R^2)\). A through price at most \(B+1\) bounds \(H\le2(B+1)\).

Fold Q alone on each matched slot. At most \((B+3)q^2\) slots are lost to dyadics since the two Q ends and price cannot repeat on distinct slots, which are disjoint including both poles. All remaining slots satisfy [the bounded spoke lemma](bounded_spoke.md) with the comparison through \(B+3\). This uses the actual degree condition at interior sites before folding and no edge at the poles beyond the slot. A spoke must end at a real label in Q, excluding \(q=0\). There are at most \(4q(B+3)^3\) records for the label, two pole potentials, passage length, position and spoke price. Since \(B+3\le L\), the remaining matching supplies more than \(R^{10}\) occurrences of one record.

Use [two compatible links](trunc_skeleton.md#choosing-two-links) and [the actual common label](outside_residues.md#two-slots-and-an-actual-shared-label). The outside return has cost at most \(3(B+3)\) and yields required cycle residue \(2a'\) modulo H where \(a'\) is a power spoke price and \(2a'\ge2^{v_2(H)}\). The two slot interiors cost at most \(2B\) excluded sites on the other route. Even after one further deletion the surviving anchors remain connected and are too numerous for a component of order at most half by expansion. The first power in the geometric sequence \(2a'2^{ij}\), where i is the order of two modulo the odd part of H and \(j\ge0\), at least \(R^{40}+3(B+3)\), is at most
\[
            2^{2(B+1)}\big(R^{40}+3(B+3)\big)<n/R^{14}.
\]
The strict bound uses \(2B+3+54\ell<L-2\). The endpoint congruence and the stable interval give a simple physical closure at that power, a contradiction.

This argument uses no large-order test on the original ambient host. For a local variant it suffices that no such small one-defect witness embeds after one deletion in X. One may specify one original site to avoid in the support of a failed comparison. Omit the piece containing it internally, if any, in the first fold and the one incident matched link if it is a pole in the second fold. These cost at most \(20R^2\) extra exceptional vertices and one link, harmless in the displayed bounds. Deleting the one auxiliary fold site or its merger leaves a physical subgraph by [the spoke audit](uniform_core_review.md#a-localized-form-of-the-comparison).

[Arithmetic checker](check_direct_star.py) and [receipt](check_direct_star.txt). Run `python -B check_direct_star.py` with assertions enabled. The checks concern the integer budgets and unequal inherited charges. The monotonicity arguments and the graphs remain written mathematics.

## Removing the inner program from the M search

Here is a separate terminating prescription for the embedded coefficient at \(|X|\le N\). Run \(s=128,129,\ldots\), with the explicit K above. At each s ask if any finite nonempty simple dyadic-free R of order \(r\le K\) has a set D with

* \(1\le |D|\le 2r/s\), and minimum degree at least three away from D,
* every nonempty set off D with at least three other sites in R has at least three exterior neighbors there,
* no one-defect witness **anywhere** of order strictly less than r.

These are finite predicates with **no degree restriction** on R. They can be checked by finite graphs and vertex subsets. The last test only checks orders below the candidate's order. A one-defect witness encountered along the way would itself give a negative answer. At the first empty round return
\[
                               A_*=s^5.
\]
The old [embedded bound](embedded_loss.md) with unevaluated constant A proves termination. Every candidate has \(r\le N\), hence \(r\le A(1+|D|)\le4Ar/s\) by the nonempty damage condition. Therefore the test is empty at every \(s>4A\).

To verify a returned round, take X with the three-neighbor condition off Z and \(n=|X|\le N\). Then
\[
                             n\le A_*(1+|Z|).                      \tag{3}
\]
Suppose otherwise. For \(n> s^5\) the low sites belong to Z by the singleton test. Add one arbitrary site if Z is empty to form a nonempty \(Z'\). Since \(n>s^5(1+|Z|)\), the small comparison through \(s^2+3\) is available and \(|Z'|<\theta n\). Extract W using \(Z'\). It has nonempty \(D(W)\). Otherwise W misses the nonempty \(Z'\), is closed under adjacency, and induces a strictly smaller graph of minimum degree at least three, impossible. Its three-neighbor condition is inherited and \(|W|\le n\le N\). Thus W passes the predicate, a contradiction. In particular equality \(|W|=N\) is allowed because the last row is strict.

As before, a finite M would satisfy \(M\le3A_*\) by [the two-defect completion](minimal_cap.md), and the tie-broken no-bivalent branch of N satisfies \(N\le A_*\) by [serial reassembly](serial_reassembly.md#the-branch-without-a-bivalent-vertex). The value of s at the first empty round is unknown. Even this shorter prescription involves very large finite enumerations. **The proof gives no evaluated upper bound, no exclusion through that bound, and no upper bound on N with one genuine defect.** There is no inference from an algorithm deciding M to one deciding N when M is finite.
