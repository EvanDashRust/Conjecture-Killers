# Bounding every hierarchy of bounded cubic atoms

**Written theorem under the specified earlier results.** Fix \(B\ge4\). A finite simple dyadic-free 2-connected two-port body P, cubic except at its two bivalent ports, has **computably bounded order** if

* its order is less than the [one-defect minimum](terminal_comparison.md) N, and
* in its [cubic decomposition](cut_branching.md#decomposition-and-connectivity) rooted at the added port marker, every simple 3-connected atom has order at most B.

There is **no bound on the branching rank** or on the number of members in any series class in these hypotheses. The marker is virtual and may be parallel to a physical edge. It is never used as a length in a physical cycle test. We give a bounded-comparison transfer and a packing statement at both finite minima below. The searches are unevaluated.

## Inputs and the interval step

Use the charged price \(X=1+L\) of the [bounded-atom density estimate](atom_density.md), with \(M=\max X\) at the root. Its maximizing route forest is a tree for a single pole. The [chain bound](atom_clock.md) gives maximum depth \(o(M)\) in this tree for \(M\to\infty\). It uses the [three-reflection argument](atom_rail.md). We need two further properties of the pieces.

1. There is a fixed \(\gamma>0\) such that for every charged set of an actual rooted subtree
\[
                         \max X-2\min X\ge\gamma\max X .           \tag{1}
\]
This uses [the multiplicative detour theorem](ordinary_margin.md), with its [review and conditional dependencies](ordinary_review.md), together with [the additive margin](detour_margin.md). Indeed for true extrema b,d the former gives \(b-2d\ge c b\) for some \(c>0\). Charging one loses just one in this difference. At bounded b use \(b-2d\ge2\). Every application is to an actual full pole below N.
2. Independent sums of charged sets, each of maximum at most W, contain the full interval from the sum of minima plus \(C_B W\) to the sum of maxima minus \(C_B W\), by [the unequal size sum lemma](atom_clock.md#many-terms-of-unequal-sizes). Increase \(C_B\) to a positive integer. The lemma needs the uniform cardinality estimate and the difference gcd condition. We will realize the sums on a **fixed upper route**.

Take an arbitrary sequence with \(M\to\infty\). For a fixed small \(\epsilon>0\) retain only the maximizing tree nodes with charged maximum \(>\epsilon M\). This is an initial rooted part by (2) of [the route proof](atom_density.md#routes-and-layers). The retained leaves have disjoint subtrees, so their maxima sum to at most M and there are at most \(1/\epsilon\) such leaves. Hence there are \(o(M)\) retained nodes by the depth bound, covering the retained tree by paths to its leaves. No bound on the number of their selected children is needed.

The fringe consists of the first unretained children in the maximizing tree. By substituting all retained skeleton routes we have
\[
            M=q+\sum_{\rm fringe}m_i,\qquad
            q=\sum_{\rm retained}(1+\ell_v)=o(M),\qquad
            m_i\le\epsilon M .
\]
Here \(\ell_v\le B\) is the number of slots on the fixed route at v. At a retained vertex with no selected children its entire contribution is the constant \(1+\ell_v\). We obtain the actual prices \(q+\sum X_i\) in the root's charged set. Each fringe occurrence lies in a separate body on the chosen route. In a series we include each actual connecting edge once, and in a slot we choose one simple passage. Thus the lifted path stays simple through all successive choices. None of the other routes of any retained atom is needed.

The two properties above give an integer interval with upper endpoint at least \(M-C_B\lceil\epsilon M\rceil\) and upper minus twice lower at least
\[
          \gamma\sum_{\rm fringe}m_i-q-3C_B\lceil\epsilon M\rceil .
\]
First choose \(\epsilon<\gamma/(12 C_B)\), then take M large. In particular this interval is nonempty and has excess at least \(\gamma M/2\). This holds uniformly for sufficiently large M by contradiction sequences. The conclusion uses full integer intervals. A large number of prices considered separately would not give this step.

## Closing on the top atom

Suppose body orders are unbounded. Then M is unbounded by the elementary arity and depth argument of the density proof. In the top atom, for each slot except the virtual marker the prices are one plus a sum of child charged sets, or just one. A slot with diverging maximum has an interval of prices whose upper endpoint exceeds twice the lower by an amount tending to infinity. Here are the details.

Use the previous interval result for children with charged maximum above a fixed sufficiently large cutoff. These contribute linearly in their maxima to the excess, by independent addition. Children of smaller maximum have bounded ranges with both parities and a step of one or two. When their number k is large their sum has a full interval with excess at least \(k-O(1)\), by [the bounded sum calculation](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) and the one-unit charged margin. When k is bounded, use fixed prices and incur just bounded cost. Adding one for the slot loses one. In particular the excess tends to infinity if the slot maximum diverges.

There are boundedly many slots. Pass to a subsequence fixing the top atom and distinguishing those with bounded maximum from those with maximum tending to infinity. At least one diverges by (2) of the route proof. That slot lies on a circuit avoiding the marker since the atom is 3-edge-connected before opening. This includes a pair of parallel edges for a dipole. For each diverging slot on the circuit use its interval. Use fixed prices at the other slots. The sum is an integer interval of physical cycle lengths with upper endpoint at least twice its lower endpoint. In particular it contains a dyadic. Even in a dipole two bare parallel edges would contradict physical simplicity. This proves the order bound.

## Verification scope

[The finite replay](check_atom_clock.py) with [receipt](check_atom_clock.txt) enumerates cubic graphs on 4, 6 and 8 sites with neighbors of site zero fixed at 1, 2 and 3. It checks 3-connectivity by all two-site deletions. For those surviving, it enumerates all simple cycles and checks even cycles through pairs of edges, the incompatible edge cut, and the step conclusion when the two-edge deletion is free of squares and octagons. It also verifies the integer reflection count on small sets, the three-center colors and the cap offsets. Run with Python 3.10 or later, assertions enabled. These are tests of local identities and cases. They do not verify the entire geometric chain or the older comparison inputs.

## Computing an order cutoff without a numerical slope

For integer B test successive exact rooted heights, starting at zero for a leaf atom. Keep the physical bodies of that height with atom orders at most B, requiring simplicity, 2-connectivity, the prescribed degrees, dyadic avoidance and **no one-defect witness anywhere through the order of that body**. This last test is finite by enumerating graphs and puts the body strictly below N. It passes to all rooted child bodies. We describe an effective enumeration bound at each height so no numerical value of \(\gamma\) is necessary.

The following count works more generally at a node with atom order at most A whose immediate children have order at most J, \(J\ge4\), and satisfy the difference and detour tests of [unbounded strings](unbounded_strings.md#statement). Write
\[
     Q_J=64(J+1)^3,\qquad W_J=2(JQ_J+1)+Q_J,\qquad
     V(A,J)=\lceil A(1+3JW_J/2)\rceil .
\]
Open the parent edge. Every surviving edge is on a cycle, and all are bare or bounded-constituent strings. The [circuit estimate](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) is valid here, including on a parallel pair. It only uses the individual menu tests and physical dyadic exclusion. Average over the uniform even edge set, in which every edge has probability one half by toggling its cycle. There are at most \(3A/2\) edges. The total number of children is at most \(3AW_J/2\), and \(V(A,J)\) bounds the order, even when there are many children on a single slot.

At height zero use B itself. For each new height take J to be at least four and at least the largest order so far, and test bodies through \(V(B,J)\). The child tests used for this upper bound hold by their strict order condition, [terminal comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) and [the detour margin](detour_margin.md). Stop at the first empty height. A taller body would have a descendant of the missing exact height. The proved uniform order bound implies termination since all atom vertices are distinct physical sites. Let \(P_B\ge4\) be the largest order returned, using four as a floor. The algorithm is a termination proof only.

There is even a finite global comparison license for bodies of **arbitrary order** with this atom bound. Let
\[
                              H_B=V(B,P_B)+1 .
\]
If \(N>H_B\), then the same \(P_B\) bound holds without assuming \(|P|<N\). Otherwise take a lowest violating node. All its children have order at most \(P_B\) and pass the constituent tests by the global cutoff. Thus its order is at most \(V(B,P_B)<N\), so the result of the search applies there, a contradiction. This is an actual smaller-comparison argument conditional on the stated inequality at the fixed threshold.

## What the finite minima must contain

Use [the anchored proof](anchored_application.md) with the following replacement for its rank packing. At either the one-defect minimum N or the unrestricted minimum m let n be the applicable order, k the number of distinct vertices of degree at least four there. For every specified \(B\ge4\) there are computable constants \(D_B^*,F_B^*\) such that
\[
                          n\le F_B^*(1+k+v_B).                    \tag{2}
\]
Here \(v_B\) is the maximum number of disjoint physical simple 2-connected cubic-except-two-port bodies with all sites cubic in the host and order at most \(D_B^*\), whose marker completion has **root atom order greater than B**, all proper descendant atoms having order at most B. Thus branching into ever deeper networks of bounded simple atoms does not serve as a separate alternative. The bounds are not uniform as B increases.

Use \(P_B,H_B\) above. With these comparisons available, a lowest atom exceeding B is simple and all its child sides have order at most \(P_B\). Omit the incoming marker. [The effective skeleton coefficient](effective_strings.md#3-effective-coefficient-for-unbounded-strings) at \(P_B\) with one omission bounds the order of this atom by \(2D_{P_B}\) in that note's notation, once N exceeds its fixed comparison threshold. Its whole body therefore has order bounded by
\[
                  D_B^*=\max\{P_B,V(2D_{P_B},P_B)\}.
\]
This step uses 3-connectivity of the **logical** simple atom, with no claim that the virtual edge can be used to close physically.

Put the complete supports of a maximal packing in Z in [the finite reduction](anchored_application.md#the-finite-reduction). In any trimmed passage each 2-connected block has order at most \(D_B^*\). Indeed a proper descendant atom of order above B would give a lowest such descendant. Its body avoids the two outer ports because both are in the root atom. Thus it lies wholly off Z and all its vertices are cubic in the ambient graph, contrary to maximality. With only the root possibly above B the stated bound now follows, allowing the original two ports to belong to Z. Use \(b=D_B^*\) as the constituent bound for the remaining anchored proof, including the fixed comparison thresholds at this b. At m use [the separate transfer](unrestricted_anchor.md) with the same substitutions, doubling the fixed-order thresholds for the one-defect tests. Absorb all smaller orders in the coefficient. This proves (2) at a single finite minimum, without postulating multiple global minima.

What remains is control of distinct high sites or of large simple atoms with real expanded slots. A large simple atom in (2) is not a large physical 3-connected subgraph with all its stars present. The slots may hide bounded or very large regions of their own. The [one-defect terminal target](terminal_comparison.md#exact-reduction) and the small finite comparison alternatives are still open. No proof in Lean or evaluated global certificate is claimed.
