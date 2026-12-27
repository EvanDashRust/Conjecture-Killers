# A linear deficit alternative for the original logarithmic qualification

This is a proposed strengthening of the written truncated-core transfer. It uses its stable modulus, skeleton, cycle interval, direct spoke and prescribed-anchor arguments. The comparison threshold stays at **2811**. The order threshold below is absolute and unevaluated. It concerns actual finite physical qualifying subsets in arbitrary host graphs, without requiring a growing comparison minimum.

For a nonempty finite simple graph X write
\[
 b_X(S)=\sum_{v\in S}(3-\deg_{X[S]}v)_+,\qquad
 f(s)=\frac{s}{100\log_2(2s)}.
\]
Call S qualifying when nonempty and \(b_X(S)\le f(|S|)\). Inclusion-minimality is taken within S. The threshold refers to internal degrees, even if X has high degrees.

## Statement

Assume there is no dyadic-free graph of order at most 2811, minimum degree at least two, with at most one bivalent. Equivalently leave existence of one as an alternative to all conclusions. There are an absolute integer K and an absolute \(a>0\) such that, for every finite dyadic-free X:

1. If \(b_X(V(X))\le a|X|+\tfrac12 f(|X|)\), some inclusion-minimal qualifying subset of X has order at most K.
2. Let r be the maximum number of pairwise **edge-disjoint subgraphs**, each of order at most K, each qualifying for its own internal degrees, and with no proper nonempty qualifying subset in that subgraph. Then
   \[
                     b_X(V(X))+6Kr>a|X|+\tfrac12 f(|X|).
   \]
   Each can be required to use at most three edges per vertex on average when edges are counted just once, i.e. \(|E|\le3|V|\). Every site of ambient degree at most three occurs in at most one such subgraph. The vertex sets qualify in the original X, although a set minimal in a selected subgraph may have a smaller qualifying subset in X.
3. If \(\Delta(X)\le D\), one can instead use the maximum v of disjoint **vertex sets** of order at most K qualifying in X, and obtain
   \[
                          b_X(V(X))+K(D+a)v \ge a|X|.
   \]
   More generally the same estimate holds with \(DvK\) replaced by the number of actual edges crossing out of the selected maximal union. Empty residuals are allowed.

In particular an actual least one-defect graph of order \(N>2811\) supplies a physical core of order at most K for \(aN\ge1\), and a linear edge-disjoint packing as soon as \(aN\ge2\). The latter cores can overlap only at high sites. A least unrestricted graph above 5621 meets the small comparison test by the usual two-copy argument and has zero deficit. These implications involve K and a from the proof, with no numerical assertion about their values. A qualifying subset can have several bivalent sites. Neither a smaller one-defect obstruction nor a finite ceiling on N follows.

## The uniform threshold

For every \(0\le t\le10^{-9}\) set
\[
                   g_t(s)=\max\{f(s), f(s)/2+t s\}.
\]
There is a single K such that every nonempty minimal set for \(b\le g_t\) in any finite dyadic-free graph has order at most K, for every such t. The uniformity in t is essential. We prove this by explicitly tracking the new terms in the stable-core argument rather than applying the original transfer to a different qualification rule.

Take a minimal set, write J for its induced graph, \(n=|J|\), \(L=\lceil\log_2(2n)\rceil\), \(R=200L\), and suppose n arbitrarily large, allowing t to vary with n. The minimum degree is at least two by deleting a leaf or isolate, since the threshold changes by less than one. If \(g_t(n)=f(n)\), minimality already implies that J is minimal for f. The original truncated transfer suffices in that case. Otherwise
\[
                         b(J)-tn\le f(n)/2.                       \tag{1}
\]
One can also just use \(b(J)-tn\le f(n)\) in both cases.

For a set of x vertices with \(1\le x\le n/2\) and y exterior neighbors, only \(y\le x/2\) requires proof of expansion. The strict proper tests on the set with its neighbors and on its complement give
\[
 6y\ge b(S\cup N(S))+b(V(J)\setminus S)-b(J)
  > g_t(x+y)+g_t(n-x)-g_t(n)
  \ge\frac{x\log_2(4/3)}{200L^2}.
\]
Use the same branch of the maximum that attains \(g_t(n)\) for all three values. Its linear contribution is nonnegative, and the logarithmic term is the original expansion inequality, at worst halved. Thus the written stable theorem applies uniformly. Use its E, omitted Q of order \(q\le R^{325}\), skeleton T with \(A=|V(T)|\) anchors, and modulus H. As in the original transfer, H has a nontrivial odd factor by the cycle interval. All paths in E between distinct anchors have lengths divisible by \(H/\gcd(H,2)\), so in particular no power path joins them. Every T link has nonempty interior.

## Count bad pieces by excess, not by their volume

Use the same off-anchor pieces as in the truncated argument. Each has order \(s_i\le20R^2\), and at most two distinct exterior neighbors in E, both anchors. Put \(d_i=\#\{v\in P_i:\deg_J(v)=2\}\), and
\[
                              x_i=d_i-t s_i .
\]
Set aside the pieces with a site having multiple Q neighbors, at a total cost at most \(20R^2\binom q2\) sites by square exclusion. All other pieces see at most \(s_i\) labels in Q. For every collection I of these pieces take their union, all their Q labels, and precisely those neighboring anchors with at least two contacts into the union. For the resulting physical induced set U, writing \(s=\sum_{i\in I}s_i\),
\[
            s\le |U|\le s+2|I|+q,\qquad
            b(U)\le \sum_{i\in I}(d_i+2)+3q .                   \tag{2}
\]
The Q charge vanishes for three pieces with identical Q set. This uses the actual \(d_i\) rather than charging three per damaged site. A lost edge to an omitted anchor or inclusion of an anchor with two or more contacts costs at most one per distinct neighboring anchor.

Classify the remaining pieces as follows.

* The good pieces have \(s_i\le2808\) and \(d_i=0\). The other pieces of this size have \(x_i\ge1-2808t>1/2\).
* For \(2809\le s_i<\lceil\sqrt L\rceil\) set aside the light pieces \(d_i+2\le g_t(3s_i)/3\). By (2) no three have the same size and Q set since \(g_t\) is increasing at these orders. Total volume set aside here is \(2^{o(L)}\), uniformly in t. For every other piece in this range \(d_i\ge1\) since \(f(3\cdot2809)>6\). Up to \(s_i\le20000\) this implies \(x_i>1/2\). Above 20000 use
  \[
          x_i>\frac{s_i}{200\log_2(6s_i)}-2
               \ge\frac{s_i}{400\log_2(6s_i)} .
  \]
  The last inequality holds at 20000 and then by monotonicity of \(s/\log_2(6s)\).
* For \(s_i\ge\lceil\sqrt L\rceil\) set aside those with \(x_i+2\le s_i/(200000\log_2 L)\). If there were \(L^{400}\) such pieces, choose that many. In (2) one has \(|U|\le L^{403}\) eventually and \(3q=o(s/\log L)\). Hence \(b(U)\le t s+2s/(200000\log_2 L)<g_t(|U|)\), by \(g_t(|U|)\ge t |U|+f(|U|)/2\). This contradicts proper minimality. The set-aside volume is polynomial in L. For all other pieces the lower bound \(x_i>s_i/(200000\log_2 L)-2\) applies.

Together the site count E₀ set aside, including Q, is \(o(n/L)\). Every remaining piece which is not good is called bad. Uniformly for large n it satisfies
\[
                x_i\ge1/2,\qquad x_i\ge s_i/(400000\log_2 L).   \tag{3}
\]
Let G be the total good volume, and put \(U_0=A+G+E_0\). Equation (1), or its weaker version, now gives
\[
 \sum_{\text{bad }i}x_i\le f(n)+tU_0,\qquad
 n\le U_0+400000\log_2 L\,[f(n)+tU_0].                           \tag{4}
\]
Indeed every site outside the bad pieces costs at least \(-t\) in the sum of excesses. In particular \(U_0=\Omega(n/\log L)\), uniformly in t. This does not assert that bad pieces have vanishing volume.

## Why enough links are good

Each good piece gives a path of power length \(2\le p\le2809\) between distinct anchors or Q labels, internal to that piece. Use a site with two exterior contacts directly or the original fold, with the comparison through 2809. At least one end is in Q by divisibility between anchors. At any fixed p the graph of such pairs has no loops, multiple edges or squares, since equal-price private paths lift a double or square to a dyadic. Thus at most \(\binom q2\) pairs lie within Q, and at most \(A+\binom q2\) cross from Q to anchors. For the latter sum the anchor degrees using \(d\le1+\binom d2\), and observe that no unordered Q pair is counted twice. There are eleven possible powers. Consequently
\[
             G\le30888(A+q^2),\qquad
             U_0\le30889A+o(n/L).
\]
By (4) we have \(A=\Omega(n/\log L)\) and \(U_0\le31000 A\) eventually. The **number** of bad pieces, by (3)–(4), is at most
\[
                 2 f(n)+2tU_0\le (62000\cdot10^{-9}+o(1))A .
\]
Even after counting all set-aside pieces, fewer than \(A/100\) links are nongood. A maximal matching of good links therefore has size \(\Omega(A/R^2)\) by skeleton expansion, exactly as in the earlier transfer. This is more than enough for the polynomial record count, the \(R^{10}\) reuse and the majority test.

Specifically discard the matched slots where folding Q alone creates a dyadic. There are \(O(q^2)\), since even their roots are private and a repeated label pair and price gives a physical dyadic. A remaining slot gives \(H\le5618\) by its through price. Apply the direct spoke lemma at \(s=2808\) under the order-2811 comparison. Its record of the real label, pole potentials, through price, start position and spoke cost has \(O(q)\) possibilities. If \(q=0\) the required spoke itself is impossible. Otherwise some record has more than \(R^{10}\) matched instances. The two-link deletion lemma and the actual shared-label return in the original proof now apply. Removing both interiors and one further site leaves all surviving anchors in one component, which has more than half the order by expansion and \(A=\Omega(n/\log L)\). The fixed modulus bound supplies the dyadic in the required residue exactly as before. This proves the uniform assertion. It uses the cited written steps, without a new audit of the full routing dependency.

## Returning to the exact old rule

Choose K above the uniform cutoff and set
\[
                 a=\min\{10^{-9},1/(200\log_2(2K))\}.
\]
For \(1\le s\le K\), \(g_a(s)=f(s)\) exactly. For any X satisfying the premise of part 1, take a minimal set under \(g_a\). Its order is at most K, so it is also minimal under the original f. This avoids rounding or a choice of a depending on X.

For part 2, while a small qualifying subset remains in the current edge-deleted graph, retain such a set of order at most K. Select at each site three incident edges or all if fewer. The union preserves its truncated degrees and uses at most \(3K\) edges. Select a minimal qualifying subset in that selected subgraph, record its induced edges within the selected subgraph and delete just these edges from the working graph. All minimal qualifying sets have minimum degree two. Indeed a singleton or pair cannot qualify, and deleting a leaf or isolate saves at least one unit whereas \(f(s)-f(s-1)<1\). Thus each step deletes edges. It raises the full-graph deficit by at most \(6K\). At termination part 1 applies contrapositively on the same nonempty vertex set. This proves the claimed inequality. Two edge-disjoint subgraphs cannot use a common vertex of ambient degree at most three.

For part 3 remove a maximal union of disjoint small qualifying sets from X. The remaining vertex set has order at least \(|X|-Kv\). Each crossing edge costs at most one added deficit. Apply part 1 to the induced remainder if nonempty, using \(D K v\) as an upper bound on the crossing count. This proves part 3 including the empty case. No upper bound on arbitrary high-degree edge losses is used in part 2.
