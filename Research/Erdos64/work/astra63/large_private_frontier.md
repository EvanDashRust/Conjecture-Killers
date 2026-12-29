# Large private descendants forced by a weak genuine terminal interval

29 December 2026 UTC. This uses [the uncapped logical-distance theorem](uncapped_logical.md), [flattening selected occurrences](flattened_bodies.md) and the [explicit loss for sums of actual menus](route_trim.md#an-explicit-interval-loss). The price and order comparison is that of an ordinary 2-connected body below N. All occurrence counts refer to its actual fixed physical derivation. No rearrangement of its slots is used.

For a body Y write d and p for the minimum and maximum length of a simple path between the two bivalent terminals. Write
\[
       s(Y)=\max\{u-2l:[l,u]\text{ is an interval of actual terminal lengths}\}.
\]
A singleton is allowed, so \(s\ge-d\). By the [charged ordinary margin](general_pole_geometry.md#physical-bodies-and-decomposition) there is an absolute \(0<\gamma\le1\) with
\[
                            p-2d\ge1+\gamma(p+1).                \tag{1}
\]
Use any fixed \(\beta\ge2/\gamma\), and put
\[
                   \Phi(Y)=d-\beta s(Y),\qquad F(Y)=\Phi(Y)/p.
\]

**Theorem.** Fix \(\rho>0\) and \(0<\epsilon<1\). There is \(c_\rho>0\), depending also on the fixed \(\beta\), such that for all sufficiently large p, if \(F(Y)\ge\rho\), there are more than \(p^{1-\epsilon}\) pairwise incomparable proper occurrences Z in Y with
\[
                 p_Z>\frac{c_\rho p}{\log_2(2p)},\qquad
                                  F(Z)\ge\rho/2.                  \tag{2}
\]
The interiors of these bodies are mutually disjoint. Some of their poles can coincide. They are not asserted to occur simultaneously on one simple path.

Consequently, for every fixed \(R,K>0\), all sufficiently large bodies in **price** with \(p\le R d\) and order at most \(p^K\) have
\[
                              s(Y)>\frac{d}{2\beta}.             \tag{3}
\]
The same holds if the number of leaves in the whole derivation is at most \(p^K\), with no hypothesis on order. In particular, a growing failure of a raw interval \([l,2l+3]\) at bounded maximum-to-minimum ratio must have superpolynomial order and superpolynomially many leaves in p. This does not exclude growth of that size.

## 1. Every sparse exposure leaves a short route

An exposure is a rooted subtree containing Y, with only rigid selected leaves. The real 2-connected body at a selected node is opened into its skeleton with the marker absent. Any unexposed series gaps on its slots, including all original joins, are represented by single slots as in [the flattening lemma](flattened_bodies.md). The partially exposed logical graph is a subgraph of a finite simple 3-connected host with at most \(f+2\) damaged logical sites for f selected leaves, and its full expansion is exactly Y.

Whenever \(f\le p^{1-\epsilon}\), the **shortest logical terminal route** in the partial graph has length \(j=o(p)\), uniformly over the exposure and the body. Otherwise take a sequence with \(j\ge\eta p\) for some fixed \(\eta>0\). Then \(f+2=O_\eta(j^{1-\epsilon})\) and the physical maximum in this graph is precisely \(p=O_\eta(j)\), contradicting the uncapped theorem. The maximum is unchanged since a simple path between the original terminals uses every visited gap as a complete traversal and projects simply.

## 2. The interval cost on any one such route

In fact use any simple logical terminal route of j edges. Unpack all unexposed gaps into k actual raw bodies with minima \(d_i\), maxima \(p_i\) and surpluses \(s_i\). Count the remaining actual unit edges as u. The series join convention, including the two outside leads per gap, gives \(u\le j+k\). The raw bodies are proper descendants. Each chosen body can be traversed independently. A shared pole is met just once at its prescribed join. In particular
\[
                        d\le u+\sum_i d_i,\qquad
                        p\ge u+\sum_i p_i .                     \tag{4}
\]
For \(H\ge1\) integral, call indices with \(p_i\le H\) small and use S for them. Write T for all others. Simultaneous addition on S loses at most
\[
                     E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil)
\]
in total endpoint displacement from the sum of extrema. This uses true unit changes and the signed cardinality test, with no assumption on the widths of intervals before addition. On T use the separately best intervals. Adding the u unit edges contributes \(-u\) in surplus. Thus
\[
           s(Y)\ge \sum_{i\in S}(p_i-2d_i)-2E(H)
                                      +\sum_{i\in T}s_i-u.        \tag{5}
\]
The empty sum gives zero. The inequality holds even when the endpoint allowance is larger than the sum's entire width.

For each small body the charge including one unit join satisfies
\[
           d_i-\beta(p_i-2d_i)+(1+\beta)
              \le d_i+1-\beta\gamma(p_i+1)\le-p_i .
\]
Consequently
\[
 \boxed{\displaystyle
      \Phi(Y)\le
      \sum_{i\in T}\Phi(Y_i)-\sum_{i\in S}p_i
      +(1+\beta)(j+|T|)+2\beta E(H).}                            \tag{6}
\]
The right side still bounds \(\Phi(Y)\) if we add the nonnegative minimum slack \(u+\sum d_i-d\) to its left. On a **circuit** in the partial exposure the same calculation works with d replaced by the minimum lifted length on that circuit and s by the best surplus in its own simultaneous spectrum. Since the minimum is at least three and every price avoids the dyadics, any full interval there has surplus at most \(-3\). This circuit version does not imply either direction of (4) at the root terminals. Nor can results of several circuits be charged as a single simultaneous family.

## 3. Proof of the large descendant count

Take \(H=\lfloor c_\rho p/\log_2(2p)\rfloor\), with \(c_\rho\) sufficiently small that \(2\beta E(H)\le\rho p/8\) for large p. From (4), \(|T|\le p/H=O_\rho(\log(2p))\). By (6) on a shortest route of any exposure with \(f\le p^{1-\epsilon}\),
\[
                     \sum_{i\in T}F(Y_i)p_i\ge 3\rho p/4
\]
eventually. In particular the terms with \(F(Y_i)\ge\rho/2\) have total maximum at least \(\rho p/[4(1+\beta)]\), since \(F(Y_i)\le1+\beta\). At least one such term is present in a gap left unexposed.

Now select the root and all proper occurrences satisfying (2) anywhere in this physical derivation. Add the ancestors of the selected occurrences. The leaves of this finite subtree are pairwise incomparable. If some are parallel, extend each down one branch to a rigid node as in the flattening lemma, with **no increase in leaf count**. Were the original count at most \(p^{1-\epsilon}\), the resulting exposure would have to omit an occurrence satisfying (2), contrary to construction. Thus there are more than \(p^{1-\epsilon}\) original leaves, all proper occurrences as claimed. The proof applies even when there are many more qualifying occurrences along a single nested chain.

## 4. Iteration

Fix any positive integer r, independent of p. Apply (2) through r levels with \(\rho,\rho/2,\ldots,\rho/2^{r-1}\). There is no need for separately specified constants uniform in r. Every descendant maximum is at most p by its occurrence on an actual root route. Thus along every branch the prices after i steps are at least
\[
                    p\left(c_*/\log_2(2p)\right)^i,\qquad
     c_*=\min(1,c_\rho,c_{\rho/2},\ldots,c_{\rho/2^{r-1}})>0 .
\]
The right side tends to infinity at every fixed depth, so all subsequent invocations are licensed for large p. A maximum as large as \(p-1\) at the next step causes no problem. We do not bound the number of steps needed to reach small prices. Each step deliberately chooses **proper** occurrences.

This gives \(p^{r(1-\epsilon)-o(1)}\) or more pairwise incomparable occurrences of maximum \(p^{1-o(1)}\) or larger. Their open interiors are disjoint, by privacy at the first fork of any pair of occurrence addresses. Each has at least its own maximum minus one internal sites, by taking one realizing path. Each also has at least one distinct terminal leaf in the full occurrence tree. Taking r arbitrarily large proves the superpolynomial conclusions whenever \(F(Y)\ge\rho\) for a fixed \(\rho>0\). Failure of (3) with \(p\le Rd\) would give \(F(Y)\ge1/(2R)\), proving (3).

## 5. Tightness on an extremal sequence

There is stronger control if
\[
                    \mu=\limsup_{p_Y\to\infty} F(Y)>0 .
\]
Take any realizing sequence. For **every** simple route of logical length \(j=o(p)\) in any exposure of it, use \(H=\lfloor p/\log_2^2(2p)\rfloor\). The route need not be shortest. In particular such routes exist in every exposure of the size in Section 1. We have
\[
 \begin{aligned}
    \sum_{i\in T}p_i&=p-o(p),&
    \sum_{i\in S}p_i+u&=o(p),\\
    \sum_{i\in T}|F(Y_i)-\mu|p_i&=o(p),&
    \sum_{i\in T}d_i&=d+o(p),&
    \sum_{i\in T}s_i&=s(Y)+o(p).
 \end{aligned}                                                   \tag{7}
\]

Indeed \(E(H)=o(p)\) and \(F(Y_i)\le\mu+o(1)\) uniformly on T, since all their maxima diverge. Using (6) with the minimum slack retained, the difference from \(\mu p\) therefore pays the nonnegative terms
\[
        \mu(p-\sum_Tp_i),\quad
        \sum_T(\mu-F(Y_i))_+p_i,\quad
        \sum_Sp_i,\quad u+\sum_i d_i-d
\]
at total cost \(o(p)\). Here \(x_+=\max(0,x)\). Equation (4) and the definition of \(\Phi\) give the rest of (7). For each fixed \(\eta>0\), the proof in Section 3 consequently produces more than \(p^{1-\epsilon}\) incomparable occurrences with \(F(Y_i)\ge\mu-\eta\) above this same cutoff H. Both tolerances can decrease sufficiently slowly along the sequence.

One can also fix the other normalized coordinates. Among sequences with \(F\to\mu\), take one maximizing the limiting \(d/p=\xi\), which exists by compactness of the bounded ratios and diagonal selection. Then
\[
                    \sum_T |d_i/p_i-\xi|p_i=o(p)
\]
on the same routes. For each fixed positive tolerance, all sufficiently near-extremal descendants at sufficiently large prices have \(d_i/p_i\) at most \(\xi\) plus that tolerance by its definition. The rest have vanishing relative weight by (7), which also gives the limiting mean \(\xi\). This proves the assertion. The same follows for \(s_i/p_i\). The incomparability selection therefore retains all three ratios close to their limiting values. If a common price scale is needed, bin the selected maxima dyadically between H and p, losing a factor at most \(O(\log\log(4p))\).

No comparison in this note equates the minimum of a chosen route with the ambient terminal distance. The one-sided estimate in (4) is essential. The large count in (2) still leaves the question of forcing many of these occurrences into a common test. The argument is written and not formally certified.
