# Large individual minimum and large internal logical circumference in the compulsory raw failures

31 December 2026 UTC. This combines [proportional failures](proportional_failures.md) with [directional costs](directional_cost_runs.md) and the small odd-prefix bound. It concerns the same unbounded-ratio denial, with all real comparisons strictly below the one-defect minimum N. There is no fixed width assumption.

## 1. Result

Suppose \(R/K\to\infty\), with K and R the largest sums of true slot minima and maxima on a logical circuit. On the [half branch](half_branch.md) keep its \(n=\Theta(R)\) plain sites. At \(\Omega(R)\) of them use the true opposing caps, with actual minimum d and maximum p, and uninterrupted run size h. As in [square root runs](square_root_runs.md), h counts all plain positions in the run, irrespective of the retention. Simultaneously
\[
          h/\sqrt R\to\infty,\qquad d=o(h),\qquad
          d h\gtrsim R,\qquad p=O(K).                         \tag{1}
\]

Write the actual cap as \(u+\sum_j X_j\), with u unit edges and ordinary raw menus of minima \(e_j\) and maxima \(q_j\). In each kept cap one can select a nonempty list of these genuine raws with
\[
 \begin{gathered}
          \sum_{\rm selected} e_j\gtrsim d,\qquad
          e_j \gtrsim d q_j/p,\qquad
          e_j \gtrsim R/K\to\infty,                            \tag{2}\\
          q_j \ge h/16,\qquad L_j\gtrsim q_j,\qquad
          b-(2-\eta)a<1-\eta(e_j+1)
                     \quad([a,b]_{\mathbb Z}\subseteq X_j).    \tag{3}
 \end{gathered}
\]
Here \(L_j\) is the largest marker-free **logical** circumference in the derivation rooted at the individual raw, increased to three. The parameter \(\eta>0\) and implied positive coefficients are fixed. The quantifiers over all intervals in (3) apply to every selected body. One may take all the selected bodies pairwise vertex-disjoint. Consequently the total of their individual logical circumferences is
\[
                              \omega(R^{3/2}).
\]
In particular their total physical order is at least this large. The counting is over separate bodies, not on one physical circuit.

Moreover each selected raw has a prescribed parity \(\sigma_j\), possibly different at different raws, with
\[
               |\{x\in X_j:x\le y,\ x\equiv\sigma_j\bmod2\}|
                    =o(y)\qquad(e_j\le y\le h/32).             \tag{4}
\]
Consequently its physical graph itself has \(\Omega(e_j)\) mutually disjoint paths of length \(\Omega(R/K)\) grouped in disjoint strips of distance levels from one pole. This last conclusion specifies their geometric directions, not just the number of disjoint sections of any long path.

## 2. Small maxima pay negligible cost

First choose the positive fraction of sites in the real-cap conclusion of [directional costs §3](directional_cost_runs.md#3-a-product-count-with-arbitrary-correlation). Take the exceptional fraction in [proportional failures](proportional_failures.md#1-statement) and its prefix estimate smaller than half this fraction. The other claims of (1) follow by square root runs, using the odd witness on the same cap. By [the entire low prefix bound](plain_parity_images.md#3-all-small-odd-prices), after \(o(R)\) further omissions each cap satisfies
\[
      \#\{x\in A:x\le y,\ x\text{ odd}\}=o(y)
              \quad(1\le y\le h/3),                            \tag{5}
\]
uniformly. Indeed the length of the parity block is at least \(2h-1\). The full prefix test that accompanies the proportional failure proof also gives some fixed \(\rho>0\) with
\[
                     |A\cap[1,y]|<(1/2-\rho)y
                         \quad(y\ge d)                         \tag{6}
\]
eventually since d tends uniformly to infinity.

We claim
\[
                            \sum_{q_j\le h/16} q_j=o(d).        \tag{7}
\]
If a fixed positive fraction of d were available, take terms until their summed maximum W first reaches \(\alpha d\) for some small fixed \(\alpha>0\). Thus \(W\le \alpha d+h/16\). Their actual sum has \(\Omega(W)\) entries of either prescribed parity by [linear parity counting](linear_raw_parity.md#1-theorem) and its serial argument. For clarity, the terms selected need not be consecutive. If a term carries a fixed fraction of W, vary its parity and fix the other minima. Otherwise reserve one term for a unit pair and use ordinary cardinality and integer addition on the others. In the latter case every different sum extends to the desired parity, with multiplicity at most two.

Set all other terms to their minima and restore the actual joins. The parity can be prescribed to give odd total prices. The result has \(\Omega(W)\) odd entries at most \(d+W\le h/3\), contradicting (5). This proves (7).

## 3. Selection and the local logical scale

Start with the charged list of [proportional failures §4](proportional_failures.md#4-paying-for-raw-failures-even-when-the-number-of-blocks-grows). It satisfies the interval exclusion (3) and its sum of \(e_j+1\) is at least \(c d\), c fixed and positive. Removing \(q_j\le h/16\) costs \(o(d)\) by (7). There are at most \(16p/h=o(d)\) remaining terms by (1). Hence their actual minima sum to at least \(c d/2\). Discard all \(e_j< c d q_j/(8p)\), costing at most \(c d/8\). This proves (2) by (1) and the lower bound on \(q_j\).

For the logical assertion, each of these raws has nonpositive maximal interval excess \(b-2a\) by (3), since \(e_j\to\infty\). It is therefore a qualified root on its **own** derivation. If \(L_j=o(q_j)\) along any sequence of them, [minimum prices](cardinality_prices.md) gives its own \(K_j=o(q_j)\), and [unclipped windows](unclipped_windows.md#1-scale-and-conclusion) gives cardinality at least \(q_j/2-o(q_j)\) on that menu. Its minimum translation in the cap is \(d-e_j=o(h)=o(q_j)\). Thus the cap violates (6) at \(y=q_j+d-e_j\). This proves the uniform lower bound \(L_j\gtrsim q_j\).

## 4. A sparse parity in each retained raw

For every term define \(\sigma_j\) as the parity of \(1-(d-e_j)\). Thus a price of this parity replacing just the j-th minimum gives an odd total. Any **odd number** of such replacements gives an odd total as well, by the same computation modulo two.

For every fixed \(\epsilon>0\), discard terms with some \(y_j\in[e_j,h/32]\) having at least \(\epsilon y_j\) prices of parity \(\sigma_j\) in \([1,y_j]\). They cost only \(o(d)\) in summed minima. Otherwise take a sublist until its summed witness height W reaches \(\alpha d\) for a small fixed \(\alpha>0\), so \(W\le\alpha d+h/32\). If the number of terms is even, drop one of least height, preserving at least half of W and leaving a positive odd count. Every retained witness height tends uniformly to infinity by (2). Integer addition thus gives \(\Omega_\epsilon(W)\) odd prices at most \(d+W\) on the cap, keeping every omitted term at minimum. This again violates (5). Taking \(\epsilon\) to zero sufficiently slowly proves (4) while preserving (2). The sum of the selected minima can still be bounded below by an absolute fixed fraction of d.

Within each chain keep one parity of the raw indices that preserves at least half the total selected minimum. Distinct remaining terms cannot share even a joint. The open opposing supports along a single row are disjoint before these selections. Each cap contributes at least one raw, and \(L_j\gtrsim h\) with \(h/\sqrt R\to\infty\), giving the summed logical claim.

Finally [prefix layer rank](prefix_layer_rank.md#1-a-local-statement) applies word for word to one prescribed parity, by choosing the reserved unit pair in §3 there to give that parity. Use \(H=h/32\) and the actual extrema \(e_j,q_j\) of the individual raw. The product parameter is
\[
                     e_j H/q_j\gtrsim d h/p\gtrsim R/K ,
\]
which diverges. Also \(H\le q_j\), \(e_j\le d=o(H)\). This gives the asserted distance strips with transverse paths, and yields \(|V(X_j)| q_j\gtrsim e_j^2h\) if \(V(X_j)\) denotes the physical vertex set. No parity is imposed on those transverse paths themselves.
