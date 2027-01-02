# Many separate small punctures near a long compact cycle

2 January 2027 UTC. This localizes the exception in the [root forest proof](expander_root_forest.md). We need only particular deletions near the measured cycle. A fixed power failure of the degree-times-diameter comparison yields linearly many disjoint initial regions witnessing a polynomial angular distance. No short-distance hypothesis after arbitrary subpower deletions is used.

## 1. Result

Take X simple, 2-connected and dyadic-free, of order \(n\le 2N\), under the strict numerical comparison. Assume the bounded private, bisection, edit, donor and price inputs of [the cycle comparison](expander_puncture_width.md#2-true-degree-at-the-roots), with \(z=n^{o(1)}\) original sites below degree three. Put \(\Delta=\Delta(X)\). Let C be a simple cycle of length m and X-diameter d with
\[
                   m\ge (1+\Delta)d\,n^\epsilon                \tag{1}
\]
for some fixed \(\epsilon>0\). Then for some fixed \(a>0\), at sufficiently large order there are \(\Omega(m)\) pairwise disjoint, nonempty **connected** sets \(Y_i\) of order \(O(\ln(2n))\), all within X-distance \(O(\ln(2n))\) of C, such that

* in \(X-Y_i\) two sites adjacent to \(Y_i\) have finite distance at least \(n^a\),
* one can orient the corresponding geodesic from one such site \(p_i\) so that the closed balls of radius \(\lfloor n^a/10\rfloor\) about \(p_i\), measured in the respective deletions, are mutually disjoint as real sets and each misses every other \(Y_j\).

In particular with [the additive distance input](radial_distance_damage.md#1-result), at least \(\Omega(m)\) **different** sites within that logarithmic neighborhood of C have X-degree at least \(n^{a-o(1)}\). This last estimate uses only \(O(\ln(2n))\) actual deleted sites per test and the subpower original low count. Under the stronger hypotheses on [near-linear last menus](radial_time_menus.md), §5 below and the [summed result](expander_separate_turns.md) yield many more receivers inside genuine private pieces.

## 2. Running just the necessary short tests

The [prefix flow and assignment](expander_root_forest.md#2-short-disjoint-approaches) never used the short-distance hypothesis. The immediate linear private-window case there is excluded by [the bounded-span comparison](expander_shared_trees.md#5-short-spans-when-the-trees-are-rooted-on-c). Retain \(\Omega(m)\) indices, with the original notation. Thus \(P_i\) is a path from \(x_i\in C\) to a contact \(a_i\) of \(W_i\), with its other contact \(b_i\). It has length \(O(\ln(2n))\) and \(W_i\) has bounded order and two consecutive through options. The sets \(V(P_i)\cup W_i\) are connected and disjoint. Use T for the union of C and all prefixes. Each \(D_i\) includes \(P_i\) and the components off T touching only \(P_i\), and its exits are on the portal set \(J_i\subseteq P_i\), which contains \(x_i\). Keep **all** these indices in T during the tests.

Set a threshold \(R\) growing faster than \(\ln^2(2n)\). Test these particular connections at one index.

1. In the private case \(W_i\subset D_i\), for each \(v\in P_i\) ask whether in \(X-(W_i\cup\{v\})\) a surviving contact is within R of \(J_i-\{v\}\). If all these tests pass, use [the same two-fan construction](expander_root_forest.md#4-if-the-opposite-side-is-private-to-this-prefix) to obtain a traversal from \(x_i\) to a different \(q_i\in J_i\), at costs \(O(R\ln(2n))\). Require also that its exit can reach \(T-P_i\), off \(W_i\) and avoiding \(P_i-\{q_i\}\), through cost R.
2. In the other case require \(b_i\) to reach \(T-P_i\) off \(W_i\cup P_i\) at price through R. A trivial path is allowed.

All these tests have finite paths by the original geometric argument. At some fixed \(\gamma>0\), with \(R=n^\gamma\), at least half the retained indices have a failure for all sufficiently large n. Otherwise pass to a subsequence with \(\gamma\downarrow0\) slowly enough to permit all the logarithmic inequalities. On the linear list of successes [the two-color selection](expander_root_forest.md#6-common-suffixes-without-changing-the-chosen-two-contacts) applies verbatim. Terminal names without an index in the successful sublist may simply be colored black. This gives the common suffix forest with subpower paths, hence the [degree-diameter comparison](expander_puncture_width.md#2-true-degree-at-the-roots) by the same pruning and price tests. This contradicts (1). We may decrease the fixed exponent at any later step.

## 3. If a single site traps the two approaches

Suppose the first private test fails at v. Use \(Y_i=\{v\}\). Write \(p_i\) for the neighbor of v on the way toward \(a_i\) along \(P_i\) if \(v\ne a_i\). At \(v=a_i\) use the first step from that contact on a proper traversal of \(W_i\) toward \(b_i\). Thus in the deletion of v, \(p_i\) is within \(O(\ln(2n))\) of a surviving contact. In this same deletion its distance to \(J_i-\{v\}\) is greater than \(R-O(\ln(2n))\). Indeed a shorter connection would also give one from a surviving contact at cost at most R. On its last exit from \(W_i\), if it uses the open part, start anew at that surviving contact. The resulting path avoids the open set as required in the failed test.

Take as the other neighbor the previous P site toward \(x_i\) if \(v\ne x_i\), and a neighbor on C otherwise. In the former case it still reaches the portal \(x_i\) along that prefix at logarithmic cost. In the latter case leaving \(D_i\) requires a surviving portal before this C site. Thus the two designated neighbors have distance greater than \(R-O(\ln(2n))\) in \(X-v\), finite by 2-connectivity. The initial ball of radius \(R/10\) about \(p_i\) there lies inside \(D_i\). Each such private part misses every \(P_j\) and every \(W_j\) at another index, since the latter sees \(a_j\) and is off T.

## 4. Other failed exits

In each remaining failure use \(Y_i=V(P_i)\cup W_i\), with the paths from the successful first test used to define \(q_i\) if needed. At a private failed exit choose \(p_i\) as the first outside neighbor on any permitted continuation from \(q_i\) off \(D_i\). Its distance to \(T-P_i\) after deleting \(Y_i\) is finite and at least \(R-1\) by the failed test. At a failed exit in case 2 take \(p_i=b_i\). It also sees \(Y_i\), and has distance greater than R from \(T-P_i\) there. In both cases any P prefix reached at a different index can continue to C. The rest of C after removing \(x_i\) stays connected. Hence a C neighbor of \(x_i\) is another neighbor of \(Y_i\) at finite distance at least \(R-1\).

The initial ball of radius \(R/10\) at \(p_i\) in \(X-Y_i\) misses T, and misses \(W_j\) at every other index since a hit would reach \(a_j\) in a further bounded number of steps. Thus it misses each other deletion. If balls with two such indices meet, both routes to their meeting site survive in the first deletion. Use that meeting and the other orientation back to \(p_j\), then go through \(Y_j\) along its short connections to \(x_j\in T-P_i\). This contradicts the lower distance to \(T-P_i\). We can keep just the larger of the two kinds of failure in §§3–4 without testing intersections across kinds. This proves the result with \(a=\gamma/2\).

In either kind the two sites have logarithmic X-distance. Equation (1) of [the additive bound](radial_distance_damage.md#1-result) at a fixed power below a forces \(\Omega(n^a)\) low sites in the corresponding deletion. All but \(n^{o(1)}\) were previously full, so some site of \(Y_i\) sees at least \(\Omega(n^a/\ln(2n))\) of them. The \(Y_i\) are disjoint. This locates different high sites, with no assumption that their entire neighbor sets are disjoint.

## 5. A shorter trial in each protected region

Keep a single larger kind of failure as above. Let \(D=\lfloor n^a/1000\rfloor\), with \(a\) as in §1. Put
\[
   B_i(t)=\{v:d_{X-Y_i}(p_i,v)\le tD\},\qquad
                         H_i=Y_i\cup B_i(20).
\]
The \(H_i\) are disjoint and connected in X. In the long angular geodesic from \(p_i\), take the site at displacement \(\lfloor D/2\rfloor\). By [the centered-subarc bound](angle_cluster.md#1-hypotheses-and-the-first-hit-test) it sees \(Y_i\) by a true path through cost \(10(T+1)=n^{o(1)}\). Stop just before first contact at a true neighbor \(q_i'\). A shortest path \(P_i'\) from \(p_i\) to \(q_i'\) off \(Y_i\) then has length
\[
               D/2+O(T+1)\in[D/3,D].
\]
In particular the closed neighborhood of this new path through its own length in the deletion lies in \(B_i(2)\).

At each fixed k the [angular transversal](angle_cluster.md#3-many-actual-adjustable-approaches-into-the-labels) now provides \(\Omega_k(D)\) different final neighbors seeing \(Y_i\), with short k-adjustable supports that are private on a sublist of \(D n^{-o(1)}\) entries off \(Y_i\). Every such short support off \(Y_i\) lies in \(B_i(2)\), since its order is subpower and it meets \(P_i'\). Thus even the **different neighbors** in this version can be charged without repetition across all tests.

[Finite controls](expander_private_turns_check.py) and [receipt](expander_private_turns_check.txt) exercise the individual failures and the subsequent summed charges.
