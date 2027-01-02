# A simultaneous long-distance obstruction around a compact support

2 January 2027 UTC. An individual long turn can be paid for by large external degrees. Here many disjoint turns require the full degree charge at one polynomial threshold. The terminal set need not have subpower diameter. We keep the loss for its actual diameter in the final use of the timed test.

## 1. Paying for longer returns on the linkage

Use the host and inputs of [the priced linkage](timed_prices.md#1-result-and-inputs). Let h be a parameter with \(n^\beta\le h\le n\) at fixed \(\beta>0\). Replace the subpower cross-distance hypothesis by
\[
                  \max_{a\in A,\,b\in B} d_X(a,b)\le h^\mu,
                         \qquad 0\le\mu<\epsilon\le1 .
\]
Use any real working subgraph G with b sites missing an X incidence. At marginal rank j, suppose
\[
             H\ge h^\epsilon,\qquad jH\le M h^{o(1)},
                       \qquad b=o(M),
\]
where \(M=M_j\) is the minimum sum of the path orders in G and H the corresponding marginal cost. Then the [priced conclusion](timed_prices.md#6-the-long-gates-left-after-repricing) still holds at **every** fixed \(0<\tau<\epsilon-\mu\). In particular
\[
             \sum_{\deg_G v\ge h^\tau}\deg_G v\ge M h^{-o(1)}.    \tag{1}
\]
All the path, private choice and long duration conditions there remain in force.
In [the time and ear proof](timed_prices.md#1-result-and-inputs) choose \(\sigma>0\) so that \(\theta=\epsilon-\mu-100\sigma>\max(\tau,6\sigma)\), measuring powers in h. There is no change to the arms, integral covers, updates, or the physical pricing of a window. The proof up to its (5) needs \(W/H=o(1)\) with power slack, as holds here. If the final arm count fails, it gives one trajectory of length \(P\ge h^{\epsilon-\sigma}\) with vanishing unserved fraction and windows through \(h^{\theta+o(1)}\). In [the comparison at first returns](edit_prices.md#2-one-path-with-a-cheap-return) the loss for clipping windows and touching their options is now at most
\[
                  O(h^\mu h^{\theta+o(1)})=o(P).
\]
Discard legs spanning less than \(h^{\epsilon-\mu-2\sigma}\) on the trajectory, costing at most \(h^{\epsilon-2\sigma}=o(P)\). When comparing selected intervals, also count the lengths of the corresponding return legs as unusable. Their **total** over the selected intervals is at most \(h^\mu=o(P)\). This last averaging is needed because a single return leg need not cost less than the stated span cutoff. Thus one remaining interval has negligible uncovered fraction and a return leg of negligible relative length, giving one simple cycle.

The same [long window test](edit_prices.md#1-a-test-on-a-cycle) now works with \(\chi=8\sigma\). The cycle after choosing the longest options has size at least \(h^{\epsilon-\mu-2\sigma}>h^{12\chi}\), and its covered windows have maximum through \(h^{\theta+o(1)}\), smaller than its size times \(h^{-10\chi}\). The densities and gcd condition are unchanged. The bisection and rank quantities are subpower also in h, so the tunable edit applies at this scale. This proves the required contradiction and gives (1).
## 2. Many private balls at a common deletion

Use the same X, scale h, and in addition the ambient geodesic bisection property at \(T=n^{o(1)}\). Fix
\[
           0<\lambda<\mu<\epsilon\le1,\qquad
                        0<\tau<\min(\mu,\epsilon-\mu).
\]
Let S be a set of X-diameter at most \(h^\lambda\). Delete a common set Z, with no assumption on its components, and for each index i delete an additional list \(E_i\subseteq S\). Assume
\[
          |Z|+\sum_i |E_i|\le h^{1+o(1)}.
\]
Suppose there are \(h^{1-o(1)}\) indices with the following data. In \(G_i=X-(Z\cup E_i)\) take a geodesic \(P_i\) between two sites of S, of length at least \(D\ge c h^\epsilon\) for fixed \(c>0\). Write \(u_i\) for the first site of that geodesic. Require the closed balls of radius \(\lfloor D/4\rfloor\) centered at \(u_i\), measured **in their own \(G_i\)**, to be disjoint as actual sets and to miss every \(E_j,\ j\ne i\). In particular this holds for disjoint such balls in one common deletion if every \(E_i\) is empty.

Then
\[
             \boxed{\sum_{\deg_X v\ge h^\tau}\deg_Xv
                              \ge h^{1+\mu-o(1)}.}              \tag{2}
\]
There is no comparable-distance requirement between different \(P_i\) in the deletions. The conclusion is on the original host.
Suppose (2) fails by a fixed power. By summing the degrees below the threshold separately, the number of X incidences at all sites of \(Z\cup\bigcup_iE_i\) is at most
\[
                 h^{1+\tau+o(1)}+h^{1+\mu-\eta}
\]
for some \(\eta>0\). Call an index far if its first \(\lfloor D/8\rfloor\) edges have a point of X-distance at least \(h^\mu/4\) from S. Each such index consumes \(\gtrsim h^\mu/(T+1)\) different incidences to Z.

Indeed any P point at X-distance greater than \(2h^\lambda+10(T+1)\) from S must be within \(10(T+1)\) of Z. Otherwise take \(2\lceil T\rceil+1\) P steps in each direction. These are available by the endpoint condition. The resulting subarc is geodesic in X, since a shorter path cannot touch either deletion. Compare with the return along both flanks and a shortest X path between the original endpoints. The short closure lies within \(h^\lambda\) of S, and the flanks cannot be within T of the central point since the approach would miss both deletions and violate geodesicity in \(G_i\). This contradicts bisection after erasing loops.

For a far index take points along that first portion at distances from S between \(h^\mu/8\) and \(h^\mu/4\), spaced by at least \(30(T+1)\) in those distances. There are \(\gtrsim h^\mu/(T+1)\) by unit changes of distance. Join each to a first Z site within \(10(T+1)\). All the open portions miss \(E_i\), and the last neighbors before Z are inside that index's specified ball. The neighbors are different by the spacing on one index and by disjoint balls across indices. This proves the charge and implies a power saving on the number of far indices.

Keep the other indices and work in \(G=X-(Z\cup\bigcup_i E_i)\). The initial portions ending at \(v_i=P_i[\lfloor D/8\rfloor]\) survive there by the ball hypothesis, giving \(h^{1-o(1)}\) disjoint paths. Between the sets of first and last sites all ambient distances are at most \(h^\mu\), by the non-far selection and the bound on S. But **every** cross distance in G is at least \(\lfloor D/8\rfloor\). This follows by the original geodesic property at equal index; at different indices a path of that price would already reach a different ball from the current center.

Use [the marginal selection](timed_completion.md#5-choice-of-rank) at half the feasible count. This gives \(j\ge h^{1-o(1)}\), \(M\ge j\lfloor D/8\rfloor\) and
\[
               jH\ll M\ln(2n),\qquad H\ge \lfloor D/8\rfloor .
\]
For the last comparison one may delete an entire path from a minimizing family of rank j. The number of G sites missing an X incidence is at most the above total degree count, \(o(M)\). In §1 use any exponent strictly between \(\mu+\tau\) and \(\epsilon\) for the marginal lower bound. Formula (1) gives high-degree mass at least \(h^{1+\epsilon-o(1)}\) in G and hence in X, impossible on the assumed sequence. This proves (2).

The same argument works when the stated cardinalities have fixed power slack and \(|Z|+\sum |E_i|\) is any size whose product with \(h^\tau\) is bounded by \(h^{1+\mu-\eta}\) for some fixed \(\eta>0\). The original tests can therefore have quite different exceptional lists. The same site cannot be used to pay for an ordinary neighbor in two different balls.
