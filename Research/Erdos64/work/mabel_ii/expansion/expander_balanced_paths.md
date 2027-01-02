# A compact physical support from partial matchings between large sets

2 January 2027 UTC. We use only a matching of k paths, even if the two prescribed sets each have far more than k terminals. The number of rounds will cost order \(h/k\) up to logarithms. This is a finite graph construction. There is no order guard or dyadic assumption.

## 1. Statement

Let A be h different sites in a finite graph X. Use \(c_0=10^{-6}\) and \(L=\lceil\log_2(2h)\rceil\). Take \(k,D\ge1\), k integral. Suppose for every two disjoint subsets of A, each of size at least \(c_0 h\), there are k vertex-disjoint paths in X between them with total length at most \(kD\). Internal visits at other terminals are allowed. At sufficiently large h there is a physical subgraph P containing A with
\[
             |P|\ll hD L^2,\qquad
                 w(P)=1+\operatorname{tw}(P)\gtrsim k/L^2.      \tag{1}
\]
In fact retain \(O(hL^2/k)\) such families. Every partition of A into two parts of size at least \(h/4\) is crossed by at least \(3h/16\) of their endpoint pairs, counting repetitions.

We give the selection argument. Ordinary coordinate mixing can give positive energy almost entirely on an exceptional small set, for which a competing matching is not assumed. We use a trace potential with a diagonal cap throughout. All steps below act on the Euclidean space perpendicular to the constant vector in \(\mathbb R^h\). Accordingly a matrix extended to all h coordinates has zero row and column sums. Spectral logarithms and positive definiteness refer only to that perpendicular space.
## 2. A separated pair of large sets

Let W be positive semidefinite of trace one with \(W_{ii}\le4/h\). Write it as the Gram matrix of \(u_1,\ldots,u_h\). These vectors sum to zero. Some two disjoint index sets of size at least \(c_0h\) each have
\[
                        \|u_i-u_j\|^2\ge 1/(64hL)                \tag{2}
\]
at all cross pairs.

For independent fair signs e on the ambient coordinates put \(p_i=\langle e,u_i\rangle\). The variable \(Q=\sum p_i^2\) has mean one and second moment at most three, by \(\mathbb E p_i^4\le 3\|u_i\|^4\) and Cauchy–Schwarz. Thus \(Q\ge1/2\) with probability at least \(1/12\), by bounding the expectation on that event by the square root of three times its probability. Also \(\mathbb E\sum p_i^4\le12/h\). We may have simultaneously
\[
      Q\ge1/2,\qquad \sum p_i^4\le384/h,\qquad
        (p_i-p_j)^2\le16L\|u_i-u_j\|^2\quad\text{for every pair}.
\]
Indeed the two additional failure probabilities are at most \(1/32\) and \(2h^2e^{-8L}\), using the sign tail estimate from \(\cosh x\le\exp(x^2/2)\).

Subtract a median m from all \(p_i\). This does not decrease Q since their mean was zero. We have \(h|m|^4\le2\sum p_i^4\), hence
\(\sum(p_i-m)^4\le9216/h\). The indices at absolute distance at least \(1/(2\sqrt h)\) from m contribute at least \(1/4\) to the centered square sum. By Cauchy–Schwarz there are at least \(h/(16\cdot9216)\) such indices. Take the larger strict side of this list against the opposite closed median side. This gives (2).
## 3. Increasing the minimum over matrix weights

Use \(\mathcal C\) for the admissible W of §2, and for the cumulative endpoint Laplacian S use
\[
                 \Phi(S)=\min_{W\in\mathcal C}
                    \{\operatorname{tr}(WS)+\operatorname{tr}(W\log W)\},
\]
with \(0\log0=0\). A minimizer W exists by compactness and is positive definite on the working space. Indeed the uniform matrix \(I/(h-1)\) has diagonal \(1/h\) in h coordinates. Mixing a singular minimizer slightly with it changes the linear term and the contributions of the nonzero eigenvalues by \(O(t)\) at mixing weight t, but introduces a negative term of order \(t\ln(1/t)\) from the zero eigenvalues.

Let N be a new endpoint matching Laplacian, so \(0\le N\le2I\). We claim
\[
      \Phi(S+N)-\Phi(S)\ \ge\
                          \frac{1-e^{-2}}2\operatorname{tr}(WN). \tag{3}
\]
For any \(W'\in\mathcal C\), first-order minimization on the segment from W to \(W'\) gives
\[
          \operatorname{tr}((W'-W)(S+\log W+I))\ge0 .
\]
For the derivative, expand log in its power series about a sufficiently large scalar matrix. On a small neighborhood of W the scaled argument of that series has norm strictly below one. Differentiating traces of powers uses cyclic invariance. Thus the derivative of the trace function has precisely the scalar derivative inside the trace.

It follows that the change evaluated at \(W'\) instead of W is at least
\[
      \operatorname{tr}(W'N)+
                       \operatorname{tr}(W'(\log W'-\log W)).
\]
Put \(f(t)=\operatorname{tr}\exp(\log W-tN)\). The displayed expression is at least \(-\ln f(1)\). Indeed take \(B=\exp(\log W-N)/f(1)\). In eigenbases of \(W'\) and B, the quantity \(\operatorname{tr}(W'(\log W'-\log B))\) is the sum of \(x_i\ln(x_i/y_j)\) weighted by the squared inner products between their unit eigenvectors.
Here \(x_i,y_j\) are the corresponding eigenvalues. Replace each term by its lower bound \(x_i-y_j\), valid also at zero, to get zero because all row and column sums of the weights are one.

Finally, writing \(H=\log W-tN\),
\[
 \begin{split}
      f'(t)&=-\operatorname{tr}(Ne^H),\\
      f''(t)&=\int_0^1 \operatorname{tr}(N e^{uH}N e^{(1-u)H})\,du
                          \le\operatorname{tr}(N^2e^H)\le -2f'(t).
 \end{split}
\]
The integral derivative follows by expanding exponentials. The coefficient for \(H^i N H^j\) after integrating is \(1/(i+j+1)!\), as in differentiation of the series. In an eigenbasis of H each squared entry of N in the integral is multiplied by the average of \(e^{u\lambda_i+(1-u)\lambda_j}\), bounded by \((e^{\lambda_i}+e^{\lambda_j})/2\). The last inequality uses \(N^2\le2N\). Consequently \(-f'(t)\ge e^{-2t}\operatorname{tr}(NW)\) and \(-\ln f(1)\ge1-f(1)\) gives (3) by integration, including for \(W'\) the next minimizer.

## 4. The physical cost

At each step take the matching of path endpoints provided for the sets of §2 with the current minimizing W. By (2) its trace against W is at least \(k/(64hL)\). Initially \(\Phi(0)=-\ln(h-1)\) by the uniform matrix and ordinary convexity on its spectrum. Thus (3) gives \(\Phi(S)\ge1\) after \(O(hL^2/k)\) steps.

For a set B of b indices with \(h/4\le b\le3h/4\), take the unit vector proportional to the centered indicator of B. Its outer product belongs to \(\mathcal C\), with entropy term zero. Its trace against S is \(h/(b(h-b))\) times the number of crossing endpoint pairs. This proves the asserted crossing count.
Take P on all the actual paths and A, of order \(O(hDL^2)\). A centroid bag of a tree decomposition with one unit of weight at each terminal leaves components with at most \(h/2\) terminals each. If at least \(h/4\) terminals are deleted we are done. Otherwise take a union of remaining components containing between \(h/4\) and \(h/2\) terminals. Every crossing path between these terminals and their complement hits the bag. There are at least \(3h/16\) such paths counted with repetitions, yet a bag site meets at most one per round. This proves the width bound in (1). One can pass to the induced subgraph on the same sites without losing the bound.

The subset size threshold \(c_0h\) in §1 is essential to the present proof. No small-side paths, perfect matchings, or a priori routing among balanced *partitions only* were assumed. The upper bound on total length can also be replaced by an arbitrary common upper bound B on total support size per round, giving order \(h+O(BhL^2/k)\).
