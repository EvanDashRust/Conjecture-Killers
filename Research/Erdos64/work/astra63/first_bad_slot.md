# A finite first-failure test for fixed self-consistency

Use the [fixed-data regional implication](regional_rounds.md) at a single choice of \(J\ge1\) and \(0<\delta<\gamma\), with \(\gamma\le1\) a charged detour margin from [physical bodies](general_pole_geometry.md). Assume rational parameters for effective tests. Let \(N\) be the one-defect minimum, possibly infinite. A body is a finite simple 2-connected dyadic-free two-terminal graph of order **strictly below N**, with bivalent terminals and all other degrees at least three. The unrestricted minimum is a different parameter.

Suppose the regional test returned \(B\ge4\), so every rigid body whose actual outgoing slots pass the test below has at most B logical skeleton vertices. Set
\[
          \Lambda=J(1+1/\delta),\qquad H=\lceil 1+2\Lambda B\rceil .
\]
The catalogue \(J_B\) of [the whole-body search](general_pole_bound.md) is unnecessary for the feedback test. There is a direct finite criterion through terminal price H. It is an equivalence for **all words** of the admissible ordinary body spectra. Requiring this larger class is a sufficient condition for the intended use on unknown actual slot occurrences.

## Predicate and the two checks

Write \(X(P)=1+L(P)\) for the charged terminal menu and \(m(P)=\max X(P)\). It has a unit difference and \(m(P)-2\min X(P)\ge\gamma m(P)\). For a nonempty integer interval \([a,b]\) put \(e([a,b])=b-2a\). A physical price set of maximum p passes if \(p\le J\), or if it contains an interval of excess at least \(\delta p\). For a nonempty word of ordinary spectra use
\[
               Y=1+\sum_i X_i,\qquad p=\max Y=1+\sum_i m_i .
\]
This is the two outer unit leads and all internal unit joins. A choice of z identifications gives \(Y-z\). Passing at Y implies passing at \(Y-z\), since excess increases by z while the maximum drops by z. The bare unit edge passes automatically.

Use the following finite checks.

1. Every body with \(m\le H\) passes the singleton test on \(1+X\).
2. Make the remaining sums using just the same catalogue, allowing repetitions. It suffices to check words with at least two terms satisfying
\[
\begin{split}
    &\sum_{i:\ m_i+1>J}(m_i+1)<J/\delta,\\
    &\#\{i:\ m_i+1\le J\}<k_0,\qquad
       k_0=\left\lceil\frac{(1+\gamma)(r+1)}{\gamma-\delta}\right\rceil ,
       \qquad r=\lceil J\rceil.
\end{split}                                                        \tag{1}
\]
Only the latter check needs the numerical value of the margin. Alternatively compute the minimum of the charged margins on the **small terms alone**. Any certified \(\gamma>\delta\) valid just on those terms suffices there. An empty small list needs no check of (1) since any sum of passing large terms passes.

These are tests of menus of true graphs, including arbitrary degrees. The second check has fewer than \(1/\delta\) large terms, each of maximum less than \(J/\delta\), and \(O_{\gamma,\delta}(J)\) small ones. The respective bounds do not involve B. A word can be checked by repeated finite sumsets or one exact path sum per child. There is no test of a logical edge given an invented price.

## Proof that the checks suffice

First suppose all terms are in the catalogue through H and satisfy the singleton test. Call an index large if \(m_i+1>J\), and small otherwise. A large term's interval in \(X_i\) has excess at least \(1+\delta(m_i+1)\) and width at least that large. If their total width is at least J, add every small term at its two extreme prices. Its width is below J, so the two translates overlap or abut and their union is an interval. Thus the small term contributes its full charged margin to the excess, all large terms contribute their own interval excesses, and the shift by one costs just one. The result passes. Thus a failing word requires the first inequality of (1), which also covers the absence of large terms.

Now suppose the number k of small terms is at least \(k_0\). Reserve the r smallest small maxima, of total R, and take a unit pair \(\{a_i,a_i+1\}\) on each. Their sum contains an interval of width r and excess at least \(-R\). Add the other small terms at their extrema as above. For \(S=\sum_{\rm small} m_i\) the total small contribution to excess is at least \(\gamma(S-R)-R\). Since \(S\ge k,\ R\le r S/k\),
\[
 (\gamma-\delta)S\ge(1+\gamma)(r+1)S/k
                 \ge(1+\gamma)(R+1).
\]
The small terms alone therefore contribute at least \(\delta S+1+\delta\). The large terms contribute \(1+\delta(m_i+1)\) each, and the shift by one still leaves enough. This proves full closure for words in the catalogue.

If any word of arbitrary admissible bodies now fails, choose a failure minimizing the largest physical **body order** in the word. Every immediate ordinary child of each of these bodies has smaller order. Hence every outgoing slot of that body passes, by the word test at smaller order, downward translation, and the physical decomposition. This is a minimality statement for the constituent orders, including if the word has several equal largest terms. It does not charge the order of an artificial graph made by adding copies.

Each such body's rigid skeleton has order at most B, and a parallel node uses a dipole. Every real edge is on a circuit in the opened skeleton. For a rigid atom its logical graph is 2-degenerate by the one-defect comparison on restoring complete slots. Every circuit has mean maximum price at most \(\Lambda\) by the actual interval test and independence of physical slot choices. Take a uniform even edge set and decompose into circuits. Each edge occurs with probability one half by toggling a circuit through that edge. Thus the sum of **all** slot maxima is at most \(\Lambda\) times the number of real edges, hence at most \(2\Lambda B\). In the dipole take its two alternatives together, which form a true physical circuit by simplicity and 2-connectivity. A terminal path in the body projects to a simple logical route and costs at most this same sum. Consequently \(m\le H\) for every term. This contradicts closure through H.

Necessity of the two checks for universal word closure is immediate. Thus a failure at any order already has a witness of one of the two displayed finite types. One may also take the constituent bodies of a first failure to have **only passing outgoing slots**, recursively at every node, if one wishes to reduce the candidate generation.

## An effective order bound and direct recognition of a witness

A crude physical order bound for a body of maximum **uncharged** terminal price b is
\[
                         U(b)=2\cdot3^{4b^2+1}.
\]
Its circumference is at most \(2b\) by linking both terminals to a cycle at distinct contacts. The [vine bound](vine_triples.md) gives maximum simple path length at most \(4b^2\). Put both terminals in S. There are at most \(2|S|\) connected components outside any current S. Indeed in the graph retaining the components with all contacts to S, omitting edges within S, each open vertex has degree at least three. By physical 2-degeneracy a contact in S has degree at most two. Peel it and every component using it, at most two. The remaining components still have full incidence. No component misses S by connectivity. Now take a depth-first forest outside the initial S. Adding each entire successive level to S at most triples its size because incomparable branches have no edges and each remaining component has one exposed root. This proves the displayed bound. The [earlier price-to-order bound](maximizing_routes.md#at-the-actual-minimum) may of course replace it.

Thus through H one may enumerate physical bodies through \(U(H-1)\), with the exact bivalent incidences, no dyadic and the comparison check excluding a one-defect witness through the candidate's order. This gives precisely the admissible catalogue through H without knowing N. If an actual one-defect witness is encountered, it already decides the original conjecture negatively by [the wedge construction](terminal_comparison.md#exact-reduction).

There is a further finite test with actual output. For a failed word through the displayed bounds, realize the chain of disjoint bodies, with an ordinary edge or identification at each internal join, and add a fresh vertex q with one edge to each end terminal. These are simple graphs. Each internal join receives the required degree. The outer two terminals become cubic and q is bivalent. All cycles within children were old. Any other cycle uses q and has price in exactly \(Y-z\), with the true number \(0\le z\le k-1\) of internal identifications. If **any** of these sets misses the dyadics entirely, the construction gives a one-defect witness. This implication does not require the new graph to be below N. A failure of the interval test can still have a dyadic at **every** such shift and therefore need not decide anything.

For k separate terms the same construction works in any order. If one also tests other joining patterns, avoid claiming a dyadic-free witness from a nonsimple graph at a zero-cost return.

## What passing implies at the actual minimum

Suppose both checks pass. In the genuine-defect case the block chain in \(H_N-q\) of an order-minimum \(H_N\) consists of actual bodies of order less than N, with ordinary edges or shared vertices at the successive joins as in [serial reassembly](serial_reassembly.md). Both end neighbors of q are bivalent in the chain. Thus the entire set of cycle prices through q is **exactly** the corresponding \(Y-z\). No member is a dyadic, so its maximum is at most J. Indeed a passing interval of positive excess at these physical cycle lengths would contain a dyadic. In particular the sum of the block maxima \(b_i\) is at most \(\lfloor J\rfloor-2\). It follows, when that right hand side is at least one, that
\[
                      N\le1+U(\lfloor J\rfloor-2).
\]
Here \(U\) is superadditive on positive integers, and the formula simply overcounts shared vertices. A nonpositive bound on the sum would exclude this branch outright. This result uses just the cutoff J after the feedback checks, with no \(J_B\) in the returned order.

In the other case the actual minimum is [simple 3-connected cubic](serial_reassembly.md#the-branch-without-a-bivalent-vertex). Delete any vertex x and mark its three neighbors. At every other vertex all physical stars are intact and all slots bare. Every nonempty unmarked subset has three outside neighbors since it had none at x. The resulting region has order \(N-1<N\). For a regional round returning \(B=60s^5\) its three marks would be admissible for the extraction if \(N-1\ge B\). Thus \(N\le B\) in this branch, using just this same round. It would be invalid to use the full order N in the strict comparison test. If N is finite the unrestricted minimum satisfies \(N\le m_{\rm unrestricted}\le2N-1\).

For the feedback arithmetic alone there is no need to know the numerical value of a global multiplicative margin. At integral \(J\ge3\), for example, the [three-edge bound](full_third.md) gives \(m_i-2\min X_i\ge2\), so \(\gamma=2/J,\ \delta=1/J\) work for the small terms, which have \(m_i<J\). The regional search must of course use that same fixed choice of \(\delta\). The first part allows arbitrary rational data when a stronger small-term bound is available.

## Precise remaining issue

A family with no favorable J still can present a genuine first failure at each J with every child skeleton satisfying the fixed data. The output H controls the **location** of one such failure if one exists. The proof neither supplies a successful universal J nor executes the finite tests. It uses the critical all-words test as a sufficient condition. Requiring all words irrespective of the available order or the external surroundings may be stronger than what is needed in an actual graph.
