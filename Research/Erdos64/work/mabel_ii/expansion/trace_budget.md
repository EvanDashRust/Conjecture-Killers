# Measuring cycle generators only on the charged edges

2 January 2027 UTC. This gives lower certificates for arbitrary subgraphs of a physical minimum, including disconnected supports and genuine high-degree boundaries. The central point is to ask for a **single** obstruction to short generation at each test. A common representative is then charged only for its cyclic edges in the tests. The proof does not multiply by the number of vertices on a long cycle, nor does it need one common basis optimal for all tests.

## 1. A simultaneous inequality

Let X be finite, simple, 2-connected and dyadic-free of order \(n\le 2N\) with z sites below degree three, under the numerical one-defect test. Use the [connected quotient support bound](expander_quotient_support.md#1-the-support-bound) with the [guarded path and signed assumptions](radial_uniform_turn.md#1-parameters-and-statement). Put
\[
        p=1/(1-\delta),\quad q=1+p>2,\quad b=1-1/q.
\]
With the trivial path estimate the same support comparison gives the version \(q=2,\ b=1/2\), under the remaining assumptions there.

For a nonnegative weight w on the edges, let
\[
                t(w)=\min_{\mathcal B}\max_{C\in\mathcal B}
                                    \sum_{e\in C}w(e),
\]
the minimum over bases of the whole binary cycle space by true simple cycles. In particular write \(t(U)\) for indicator weights of any edge set U. Terminal cuts are not required here. For any list of h such weights satisfying \(\sum_i w_i(e)\le1\) for each physical edge e,
\[
             \boxed{\displaystyle
               \sum_i t(w_i)\ll z+n^{1/q}
                                \{h\ln(2+n/h)\}^b.}             \tag{1}
\]
The empty list costs zero. In particular one can take disjoint arbitrary U, or sets containing all incidences at different sites by using a factor one half. The statement applies separately to every sublist.

For each proposed value \(t_i=t(w_i)>0\), the cycles with \(w_i(C)<t_i\) span a proper subspace. Choose a nonzero linear functional vanishing on that subspace. Take one smallest connected representative H of the joint image of these functionals, of rank at most h. The support bound controls the number m of edges of H on some H cycle by the right side of (1), since \(x\ln(2+n/x)\) increases. For each i some simple H cycle has nonzero value at its chosen coordinate, by decomposition of a binary preimage. Its \(w_i\)-cost is at least \(t_i\). All its edges are cyclic in H. Hence \(\sum_i t_i\le m\) by the edge loads. This proves (1).

## 2. The entire list at doubling ranks

Let \(\lambda_j(w)\) be the j-th greatest cycle price in a minimum-total-w basis of X by simple cycles, padded with zeroes. At any threshold, a minimum basis contains a basis of the span below that threshold, by exchange. Thus the lists are well defined, \(\lambda_1=t\). Put
\[
                              \Lambda(w)=\sum_{a\ge0}
                                                     \lambda_{2^a}(w).
\]
There is a common bound
\[
        \boxed{\displaystyle
               \sum_i\Lambda(w_i)\ll z+n^{1/q}
                                      \{h\ln(2+n/h)\}^b .}      \tag{2}
\]
In general choose any positive integer rank \(j_i\) at each test, with \(J=\sum_i j_i\). Then
\[
        \sum_i\frac{j_i\lambda_{j_i}(w_i)}{\ln(2j_i)}
                 \ll z+n^{1/q}\{J\ln(2+n/J)\}^b.                \tag{3}
\]
To show (3), for each nonzero threshold choose \(j_i\) independent coordinates vanishing on all cycles strictly below it. Take the representative H of their joint image, of rank at most J. For an individual i take **inside H** a smallest connected subgraph \(H_i\) spanning the image of its \(j_i\) coordinates alone.
Its cycle rank is exactly \(j_i\), by deleting a circuit edge and toggling any possible kernel vector containing it, as in the original minimality proof. Every simple cycle there therefore costs at least \(\lambda_{j_i}(w_i)\) in its own weight.

We give the weighted detail of the [girth estimate](expander_sparse_prices.md#2-girth-in-terms-of-rank). In any graph of rank j, total weight W on cyclic edges, a simple cycle costs \(O((W/j)\ln(2j))\). Delete bridges and isolated sites. With at least \(j/2\) remaining components this follows by taking a least-weight component. With fewer, suppress degree-two strings representing each by an edge of its total weight, including a separate loop site on a pure cycle. This leaves at most \(3j\) edges by excess degree. For \(W>0\) replace each weighted edge of weight a by \(\max(1,\lceil ja/W\rceil)\) edges, distributing its weight equally. This is an auxiliary count only. There are now at most \(4j\) edges, with rank j and fewer than \(j/2\) components, hence minimum degree at least two and average degree at least \(2+1/4\). A loop or digon suffices, or the [ordinary entropy bound](basis_moment.md#3-localizing-the-girth-estimate) gives a cycle of \(O(\ln(2j))\) edges. It uses whole subdivided edges and lifts to one true circuit at the stated price. At \(W=0\) the conclusion is immediate.

Apply this to each \(H_i\). Its cyclic edges are cyclic in H. Summing W thus costs at most m, the cyclic edge count of H, proving (3). For (2) fix \(j_i=j=2^a\), multiply (3) by \(\ln(2j)/j\), and use \(\ln(2+n/(hj))\le\ln(2+n/h)\). Sum over a. Both \(\sum_a(1+a)2^{-a}\) and \(\sum_a(1+a)2^{-a/q}\) converge.

## 3. Tail and moments on physical edge sets

Take disjoint \(U_i\subseteq E(X)\). Assume \(z\le1\) and \(|E(X)|\ll n\), as at the two 2-connected minima. For \(R\ge1\), (2) gives
\[
                 \boxed{\#\{i:\Lambda(U_i)\ge R\}
                         \ll n R^{-q}\ln^{q-1}(2R).}             \tag{4}
\]
Indeed apply it to just the counted indices of number h. When \(h\ge n/R^q\) the logarithm in (2) is \(O(\ln(2R))\). Divide by \(h^b\) and use \(1/(1-b)=q\), the other case being immediate. Nonempty sets number \(O(n)\), so at each fixed \(0<s<q\)
\[
                              \sum_i\Lambda(U_i)^s\ll_s n .       \tag{5}
\]
In particular if h disjoint open components each require even one parity test with no paying cycle using fewer than R edges of that component with its true incidences, then \(n\gtrsim hR^q/\ln^{q-1}(2R)\). The requirement is on the **trace cost**, allowing any number of extra edges outside. A conclusion from h expensive ambient cycles without this local proviso would be incorrect.

## 4. Fractional tests with a price for each edge

For the same hypotheses, every growing threshold R has an assignment \(b_e\ge0\) to the actual edges such that
\[
            \sum_e b_e \ll n R^{-q}\ln^{2q-1}(2R),\qquad
                     \sum_{e\in U} b_e\ge1
                              \quad\text{whenever }\Lambda(U)\ge R.   \tag{6}
\]
No assignment is needed to an individual ordering of the generators. The same holds at bounded \(R\ge1\) by taking unit prices with a larger coefficient.

By finite LP duality it suffices to prove the bound for the total weight h of any fractional family of such U, with total load at most one on each edge. We may assume \(h\ge1\) if any U exists, by considering an optimum and taking a single test. Then \(h\le |E(X)|\). Independently sample \(r=\lfloor h\rfloor\) sets with replacement using probabilities proportional to their weights. Write \(L_e\) for the sampled count at e. It is binomial with mean at most one, and
\[
              \mathbb E(L_e\,2^{L_e-1})\le \exp(1).
\]
Consequently for \(a=\lceil 4\log_2(2+n/r)\rceil\),
\[
              \mathbb E\sum_{L_e>a} L_e
                               \le |E(X)|\exp(1)\,2^{-a}\ll r.
\]
Fix a sample giving this last total \(O(r)\). At each rank j the joint representative used in (3) has m cyclic edges, and the sum of W over the sampled tests costs at most \(am+O(r)\), including repeated tests. Thus the summation for (2) gives
\[
             rR\ll a\{1+n^{1/q}(r\ln(2+n/r))^b\}+r.
\]
As \(r\ll n\), the 1 and r charges are absorbed. For \(r\ge n/R^q\) the logarithms and a are \(O(\ln(2R))\). This proves (6) by the same inversion as in §3. A feasible solution of (6) must pay each test in full even when many tests share a vertex or have different label systems. This does not imply a physical deletion set of the same size by rounding individual edges.

One can save a divisor \((\ln\ln(16+R))^q\) in (6). In the same argument put \(L=\ln(2+n/r)\), and take \(a=\lceil C L/\ln(2+L)\rceil\) at a sufficiently large absolute C. For integer \(a\ge1\) we have \(\mathbb E[L_e{\bf1}_{L_e>a}]\le1/a!\) by the falling factorial moment of order \(a+1\). The last half of the factors gives \(a!\ge (a/2)^{a/2}\) at \(a\ge2\), so \(a!\ge\exp(L)\) for a suitable absolute C. The bad total is still \(O(r)\) on some sample. Monotonicity of \(L/\ln(2+L)\) gives the stated saving, also when \(r<n/R^q\). The price assignment is existential.

A weaker fractional moment without a threshold already follows from [the original basis tail](expander_basis_moment.md#1-statements). For each \(1\le s<q\), the price of the j-th generator in a minimum basis under the indicator of U is no greater than the j-th greatest price under this indicator on any given ambient basis. A dyadic summation or Hölder bounds the s-th power of its doubling-rank sum by \(C_s\sum_C|C\cap U|^s\), for that one ambient basis. Charge each e in C its share \(|C|^{s-1}\). This explains why the new comparison uses the joint representative to improve the **tail** at the actual power, rather than only proving a moment below it.

## 5. Finite verification

[Reproduction script](trace_check.py) and [receipt](trace_check.txt) cover 810 joint minimal representatives (493 with dependent coordinates), 1,998 restricted tests, 518 fractional single-rank tests, binomial moment calculations and [13,392 real incidence crossings](trace_turns.md#4-when-the-initial-distance-is-itself-paid). These use exact binary elimination or rational weights on small graphs, with no appeal to a sampled asymptotic inequality.
