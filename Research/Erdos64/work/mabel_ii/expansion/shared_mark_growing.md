# A computable diverging modulus at the common-return test

1 January 2027 UTC. This uses the [component reduction](shared_mark_groups.md), [computable prescribed-site bound](shared_mark_effective.md), [leaf score](shared_mark_scores.md) and [weighted finite transfer](shared_mark_finite.md). Its purpose is to separate dependence on the modulus from the other costs of [the expansion-ratio argument](block_ratio.md). The growth function is only algorithmic. No useful numerical sizes are expected from these cutoffs.

## 1. Quantitative one-anchor obstruction

Let X be 2-connected, simple, dyadic-free with order \(u\le2N\) and d sites of degree below three. For each integer \(h\ge2\) there is a computable integer \(T_h\) with the following property. If
\[
                   u\ge T_h,\qquad d+|Y|\le u/T_h
\]
and some list of components of \(X-Y\) has total order between \(u/8\) and \(u/3\), designate **any one** exterior neighbor x in each component W as anchor. Then in at least one W there is a second actual exterior neighbor v for which the x-to-v simple paths with nonempty interior entirely in W represent every residue modulo h.

Here is a prescription for \(T_h\). Use
\[
        B=(h-2)b_{h-2},\qquad k=20(h+B+1),\qquad A=B_k
\]
from [the leaf bound](shared_mark_scores.md#3-actual-open-shores) and [the prescribed-site recurrence](shared_mark_effective.md#3-recurrence-and-growing-count). Run [the finite path search](shared_mark_finite.md#2-a-terminating-finite-search) at this B and \(\eta=1/(16A)\). Increase the returned R to at least \(16A\). Put
\[
        b=10^4 R,\qquad L=1+\lceil\log_2(b+2)\rceil,\qquad
        T_h=10^6 R L .
\]
Take increasing majorants, including \(T_h\ge2^{2^h}\) if desired.

Suppose the claim fails. Put \(y=|Y|\), let d count the original low sites and let m count the listed components. In the induced graph F on those components and Y let Z consist of Y and all original low sites there. Its order n satisfies \(u/8\le n\le u/3+y<N\). Every unmarked connected set with at most two exterior neighbors in F lies in a single W and has its true X stars. It is an actual shore. By the [one-anchor argument](shared_mark_groups.md#2-one-component-and-its-true-two-contact-sets) its through menu misses a residue. Thus its order is at most B by the leaf score. This verifies the bounded-contact premise of the finite path search.

The number of components satisfies
\[
              m\le d+u/b+2yL
\]
by the single-fold power count on components of order at most b without a low site. All these comparisons have order at most \(b+1<N\). The [subgraphs through the exceptional sites](shared_mark_groups.md#4-paying-for-all-exceptional-paths-only-once), with their two formal ends removed, are covered by \(p\le 2m+d\) disjoint physical paths. Our constants give
\[
  |Z|+2p\le (1+8L)y+7d+4u/b\le u/(8R)\le n/R .
\]
The weighted finite transfer therefore bounds the deleted path mass by \(\eta n\). Mark those sites as well. Every path off this enlarged set has at most k of the prescribed minimal-shore sites by [the finite torso argument](shared_mark_torso.md). Hence (2) of [the prescribed-site theorem](shared_mark_depth.md#1-statement) gives
\[
                         n\le A(1+n/R+\eta n)<n .
\]
This proves the assertion at fixed h with an effective dependence on h. Only the computational prescriptions, not any evaluations of their outputs, have been used.

## 2. Variable h on a stable graph

Use the graph and notation of [the block-ratio transfer §§2–4](block_ratio.md#2-what-the-arithmetic-gives-when-the-mark-ratio-is-bounded), with \(t\to\infty,\ k_0=u/t,\ L_0=\lceil\log_2(2u)\rceil\), d the original low count, \(q=|Q|\), \(|U|=O(tq)\) and stable modulus H. Here \(k_0\) is unrelated to the prescribed-site threshold k in §1. Retain the following as separate hypotheses from the return construction.

* \(qL_0=o(k_0),\ t=o(u)\), the initial \(O(t)\)-cost suppression query at one or two groups and a possible exterior site, with admissible powers whose consecutive exponents include at least \(\lfloor\log_2 L_0\rfloor\) consecutive choices above the two-part of H when \(H\le\lfloor\log_2 L_0\rfloor\). Use its actual endpoint and path residue law. A factor \(L_0^2\) in the interval ratio suffices when the endpoints have the indicated room for the initial costs.
* The individual fold and bounded-spoke comparison with their stated costs. For \(H\le\lfloor\log_2 L_0\rfloor\), deletion of \(O(qL_0+qH^2+d)\) anchors leaves at most one anchor per surviving component in the working graph. This is exactly the count in [§3 there](block_ratio.md#3-paying-for-the-anchors-without-a-path-exponent). The bounded-spoke test itself is finite. The \(H^2\) counts the possible ordered residue pairs of position and spoke price modulo H. Repetition uses a period of powers of length at most H after removing the two-part. No constant in that count has to be chosen after fixing H.

Assume \(d=o(u)\). Define
\[
      r=\frac{u}{1+d+tq+qL_0},\qquad
      f(r)=\max\big(\{1\}\cup
           \{j\ge2:T_j\le r^{1/4},\ j\le r^{1/8}\}\big).
\]
Then, eventually,
\[
                    \boxed{H>\min\{f(r),\lfloor\log_2 L_0\rfloor\}.}    \tag{3}
\]
Both terms tend to infinity when \(r\to\infty\), as here. This is a computable **function**. Eventual order thresholds from the separate return estimates have not been made effective.

To prove (3), suppose instead \(H=h\) at most the indicated minimum on a subsequence. The stable modulus has an odd factor by the preliminary arithmetic. Remove the anchor exceptions just described together with Q and U in X. Their total number b' is \(O(uh^2/r)\). The number of surviving components is \(O(d+\sqrt{u(1+b')})\). In fact in the count of §1 use \(b=\max(2,\lfloor\sqrt{u/(1+b')}\rfloor)\), which costs \(O(\sqrt{u(1+b')})\) for the large and the projected components together, since \(\log(2+b)=O(b)\). The power projections are at order below N and the folds use at most \(b+1<N\) vertices for all large u. Thus all anchors A, counting also those removed, satisfy
\[
             d+|Y|=d+|A\cup Q\cup U|=O(uh/\sqrt r)=o(u/r^{1/4})
                              \le u/T_h
\]
eventually. In the last comparison use \(h\le r^{1/8}\) and \(T_h\le r^{1/4}\). Also \(u\ge T_h\).

By [the actual label argument](shared_mark_groups.md#5-application-to-a-bounded-stable-modulus), after removing groups seeing implicit losses and at most q exceptional groups, all remaining one-anchor-to-label menus miss some residue. The total removed order is \(O(tq)=o(u)\). This part is uniform in h, since a menu of all residues can supply whatever correction is needed for a single middle power. The surviving components have individual order at most \(8t=o(u)\). Stop a greedy list when it first reaches \(u/8\). Its order is at most \(u/3\) eventually, in contradiction with §1. This proves (3).

When the separate damaged-service and stopping calculation gives \(d\ge\lambda H k_0/128\) above its fixed starting modulus, (3) supplies a growing lower bound on \(d/k_0\). The statement is conditional on the indicated quantitative working-graph and return tests, including the costs of reaching a stopped trial. A fixed set of missing residues at individual true shores alone would not imply (3).

[The parameter checks](shared_weighted_check.py) include 700 integer rows for the transfer in §1 and the [receipt](shared_weighted_check.txt). [The separate checks](shared_mark_rate_check.py) and [receipt](shared_mark_rate_check.txt) cover the rooted ear separators, damage accounting and the optional ball-program inputs. They do not execute either effective threshold search.
