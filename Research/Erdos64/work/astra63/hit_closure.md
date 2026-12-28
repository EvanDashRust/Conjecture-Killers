# Arbitrary masks via lower hit requirements

Use [packet closure](packet_closure.md) with its same fixed partial bound and soundness assumptions. We can permit an exceptional state of a very different kind from a prescribed automaton-recognizable subset. A state can allow **arbitrary choices of the intermediate prices**, with each occurrence satisfying a quantified family of hit requirements. It is possible to check the universal transitions below without monadic quantifiers over sets or any bound on the number of possible words.

## Label data

For a residual label let \(\theta\) run over a domain in first-order arithmetic with addition and powers of two. For given parameters specify a finite domain \(D_\theta\subseteq [2,\infty)\), a nonempty index family \(I_\theta\) and sets \(W_{\theta i}\subseteq D_\theta\) for \(i\in I_\theta\), all by such formulas. Require every W nonempty. The physical assertion is that the true charged menu X hits **every** W. Equivalently there is a set V in the domain hitting them all and contained in X. There need be no regularity assumption on V. A prescribed lower set is the case of one singleton challenge per element.

For each state supply an allowed lower order \(\nu(\theta)\), for example the maximum of the minima of its nonempty W sets. It can be just two. A mandatory top point permits using that top. An additional true maximum bound can also be carried as an explicitly justified parameter; a top point in the price set alone does not imply this bound.

Keep the pair requirement: any two independently eligible sets V have a sum with interval excess at least P. This must follow from a proof for the proposed label class, not from testing the sums of the maximal allowed sets. Here is an explicit class with an unconditional pair proof.

### A finite description with infinitely many hole patterns

Fix \(g\ge1\). For \(2\le a\le b\), require \(b-a\ge g\), \(2(b-2a)\ge P\). On \([a,b]\) require every price in \([a,a+g]\) and \([b-g,b]\), and at least one price in every length-g integer subinterval, meaning \(g+1\) consecutive integers. These are singleton and window challenges. Extra requirements, such as a hit on specified powers, are allowed when verified.

Take two such sets. In the set of larger width every successive gap is at most \(g+1\). Adding either full fringe of the set of smaller width gives a full interval, because the translates abut or overlap. Those two resulting intervals overlap since the larger width dominates the smaller. Thus **every** pair sum fills \([a_1+a_2,b_1+b_2]\). The excess is at least P, and this gives the full interval needed in the packet test. The physical price set need have no long consecutive interval itself. A certified high fringe point b allows \(\nu=b\), even when the true maximum is larger.

For this class there is no need to discard excess in the pairing. Every paired occurrence contributes a full interval given by its two extrema. One may use the looser aggregation (1) of [packet closure](packet_closure.md), or carry the sum A of the charged minima and sum Y of the upper endpoints, requiring \(Y\ge2A+pP\) for p pairs. Keep the original occurrence counts separately. This overestimates the compatible tuples but it includes every actual one.

## Eliminating the remaining unknown set

As in the packet proof, there is at most one unpaired residual V in the whole transition. All other through choices after grouping have finite numerical descriptions. For a fixed tuple of these numerical data, every simple circuit not using V is tested directly. Each circuit using it has a lower price set of the form \(V+S\), where the integer addends S, including all join adjustments, are given by the arithmetic formulas. Exclude from \(D_\theta\) the values v with \(v+s\) dyadic for some \(s\in S\), over all those circuits. Denote the union of excluded values by F. At a top closing use its own return set for S, with the same meaning.

There is an admissible choice of V avoiding F **if and only if**
\[
                    D_\theta-F\text{ hits every }W_{\theta i}.          \tag{1}
\]
Necessity follows by inclusion and sufficiency by taking that largest set itself. At the root this immediately tests the absence of all potential misses. A potential miss need not be a physical graph.

For an output-body transition its guaranteed charged prices have the form
\[
                             C\ \cup\ (V+T),                         \tag{2}
\]
where C uses routes avoiding the unpaired occurrence and T uses routes through it with just its price omitted. An empty C or T is permitted. All sets F,C,T are definable by finite arithmetic formulas as in [automatic closure](automatic_closure.md). They may be considered on integers by representing signed differences using equalities over nonnegative numbers.

Suppose we require a hit in some output set W. For a violation of that obligation it is necessary that \(C\cap W=\varnothing\), and V must avoid the further set
\[
          H(W)=\{v\in D_\theta:\exists t\in T,\ v+t\in W\}.
\]
These conditions are sufficient for a numerical violation precisely when (1) holds with F replaced by \(F\cup H(W)\). Thus we can check universally that every surviving V gives a specified new residual state by allowing any one of its output challenges to be violated. An interval state uses singleton challenges on the required interval. For a physical representative chain the singleton challenges ask (2) to contain every true charged price of that chain. Its order must fit the earlier charge, using \(\nu(\theta)\) for the unknown residual if needed.

There is a finite disjunction extension. Choose a fixed number of candidate output certificates, including their parameter tuples or replacement words, **before** quantifying over V. To defeat all of them simultaneously choose a violated challenge in each. Test C against all, and replace F by \(F\cup\bigcup H(W)\) in (1). These are finite first-order formulas regardless of the number of input or output challenge indices. A successful test ensures that for every eligible actual V some certificate in the chosen list works. This is only a sufficient selection rule if the witnesses could otherwise depend without bound on V. The disjunction can include any legal options after their other numerical preconditions have been checked.

The test uses that V appears at most **once in each individual traversal**, and that after grouping it is the only remaining unknown set. It is not valid to replace two independent unknown sets by their maxima when the conditions directly ask their sum to avoid a point. No such move is used here. The same marked-slot proof, physical normalization and final contradiction apply without any further use of V.
