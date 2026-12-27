# Strict multiplicative sparsity for every ordinary dyadic projection

**Conditional theorem, 27 December 2026.** Mabel's embedded vertex-boundary estimate implies a linear gap below two for **every** dyadic-free graph smaller than the one-defect minimum. The deduction also applies below the unrestricted minimum with a factor of two in the constant. It has no degree hypothesis. It therefore forbids either of Alice's ordinary projections from coming arbitrarily close to its elementary density ceiling within this comparison range.

The reduction from the boundary estimate is finite. [ProjectionGap.lean](ProjectionGap.lean) verifies it on ordered arcs, including the separation argument, the choice of a forward-closed set and the exponential recovery of omitted sites. The external theorem and its underlying limit arguments have not been formalized here. Its coefficient is computable under the cited written dependencies and **has not been evaluated**. The resulting strict improvements to numerical bounds are symbolic.

## 1. A directed reduction

Take a finite acyclic digraph with a rank increasing strictly along every arc. Its underlying graph has no parallel edges. Let $D$ be a nonempty set of $d$ vertices. Suppose that every vertex outside $D$ has two distinct successors, meaning heads of outgoing arcs. We assume two estimates.

* For every set $B$, at most $2|B|$ vertices outside $B$ have two distinct successors in $B$.
* Let $A$ be a positive integer. For every induced subgraph on $S$ with marks $Z\subseteq S$, suppose that whenever every nonempty $W\subseteq S-Z$ has at least three distinct neighbors in $S-W$, one has $|S|\le A(1+|Z|)$.

Then the total order $v$ satisfies
$$
 \boxed{v\le C_* d,\qquad C_*=3^A(2A(A+1)+1).} \tag{1}
$$

A set $S$ is forward closed if it contains every successor of each of its vertices. A root set $R\subseteq S$ must contain all vertices having no predecessor in $S$ and any further vertices. For every forward-closed set with roots $R$ we have
$$
                  |S|\le A(1+d+|R|).                            \tag{2}
$$
Indeed mark $(D\cap S)\cup R$. For any nonempty unmarked $W\subseteq S$, a latest vertex of $W$ has two different successors in $S$ later than all of $W$. An earliest vertex has a predecessor in $S$ earlier than all of $W$. These are three different exterior neighbors. This proves (2).

Choose a forward-closed set of maximum order admitting roots $R$ with
$$
                         (A+1)|R|\le |S|.
$$
The empty set is eligible. By (2), $|R|\le A(1+d)$ and $|S|\le A(A+1)(1+d)$. In particular $|S\cup D|\le(2A(A+1)+1)d$.

For each vertex $x$ let $C_x$ consist of the vertices reachable from $x$ by following arcs, including $x$. For $x\notin S$ we have $c(x)=|C_x-S|\le A$. Otherwise $S\cup C_x$ with roots $R\cup\{x\}$ is an eligible larger set. If $x\to y$ with $x\notin S$, then $c(y)<c(x)$ by strict rank increase.

Start with $S\cup D$ and repeatedly add all vertices with two successors already present. After $i$ rounds every vertex with $c(x)\le i$ is present. At $i=0$ these all belong to $S$. At the next round the two successors are present by the strict decrease, unless the vertex is already in $S\cup D$. No round more than triples the order. After $A$ rounds the whole graph is present, proving (1).

## 2. Applying the two estimates

Let $N$ denote the least order of a nonempty finite simple graph of minimum degree at least two with at most one bivalent and no simple cycle of power-of-two length. Let $m$ denote the unrestricted minimum with minimum degree three. Infinity is allowed. If either is finite, both are finite, and $N\le m\le2N-1$. For the last inequality, in the presence of one bivalent identify it between two disjoint copies. All cycles stay in one copy.

The second input of Section 1 follows for all dyadic-free graphs of order at most $N$ from [Astra's embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f1302e921d0a97c62ba8e690c351d1c9e2ef66d/Research/Erdos64/work/astra63/embedded_loss.md). Its condition only tests sets with at least three sites outside. We use the stronger premise that every nonempty unmarked set has three outside neighbors. One can take $A=s^5$ from the first empty round of [direct finite extraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f1302e921d0a97c62ba8e690c351d1c9e2ef66d/Research/Erdos64/work/astra63/direct_star_cutoff.md#removing-the-inner-program-from-the-m-search), whose termination depends on that embedded result. This note uses this input as stated and does not claim an independent verification of its external dependencies.

Take a nonempty dyadic-free graph $X$ on $v<m$ vertices with $e_X$ edges. Orient by any degeneracy ordering with all outdegrees at most two. Such an ordering exists since otherwise a nonempty subgraph of minimum degree at least three would contradict $m$. Let $D$ contain exactly the vertices of outdegree below two. It contains the final vertex and
$$
                  |D|\le \sum_x(2-d^+(x))=2v-e_X .
$$
For the first input, each vertex outside $B$ with two successors in $B$ supplies one length-two route. Repeated pairs would give a square. A simple dyadic on $B$ would lift to twice its length on distinct vertices using the distinct outside centers. The graph of pairs thus also has a degeneracy ordering with forward degree at most two, so contributes at most $2|B|$ edges. The argument applies to every induced subgraph.

By (1) we obtain
$$
  v\le C_*(2v-e_X)\quad(v\le N,\ v<m).                           \tag{3}
$$
Even if $N<v<m$, take a final segment of $\lceil v/2\rceil$ vertices in the ordering. Its order is at most $N$ and its outdegrees are unchanged. The sum of $2-d^+$ on this segment is at most the full sum. This gives
$$
                    v\le2C_*(2v-e_X)\qquad(v<m).                  \tag{4}
$$
If both minima are infinite, (3) holds for every finite simple dyadic-free graph.

In an unrestricted minimum with independent high vertices, $4h\le2(n-h)$ by the cubic contact bound. Every ordinary private-path projection on a subset of the high vertices has order at most $h\le n/3<N$ and satisfies (3). For example Alice's two- and four-edge projections separately satisfy
$$
                         x\ge h/C_*,\qquad y\ge h/C_* .
$$
The projections may use different routes, each with its own single power-of-two price. The argument gives no such conclusion directly for a **weighted** collection of labels with multiple alternative pairs. Its count must correspond to actual simultaneously realized private paths.

## 3. Converting unused capacity to an edge bound

Use the notation of [Blend](../parity/Blend.md). Suppose first $h>0$. Let $w$ be the number of double owners, and delete the $k$ double owners having fewer than two contacts in $L_2$ from the ordinary two-edge projection on the high vertices. Each such vertex has degree $b_v$ there. The resulting graph on $h-k$ vertices has deficiency $2(h-k)-e'$ at most $x-\sum(2-b_v)_+=E_x$, with the sum over double owners. Indeed at most the sum of the deleted degrees is lost. Thus
$$
                          h-k\le C_* E_x.                          \tag{5}
$$
This holds also if the projection is empty.

With $a$ the total number of zeros, $t$ the number of free high vertices, $q=2n-e$ and $\rho$ the cubic cycle rank, we have $2q=2h+a+x$, $2t=a+x+2w-2\rho$. Since $t+w\le h$ and $k\le w$,
$$
                   q=h+t-w+\rho\le2(h-k)+\rho\le2C_* E_x+\rho.  \tag{6}
$$
Consequently the intermediate estimate of [Blend, Section 5](../parity/Blend.md#5-summation) gives
$$
 \begin{aligned}
 16C_*(114n-61e)&\ge 2C_*(106\rho+87E_x)\ge87q,\\
 (976C_*-87)e&\le(1824C_*-174)n .
 \end{aligned}
$$
This is strictly stronger than the multiplicative coefficient $114/61$. Under [SevenGamma, Section 5](../incidence/SevenGamma.md#5-combining-the-accounts), the same calculation gives
$$
 \begin{aligned}
 4C_*(299n-160e)&\ge 2C_*(58\rho+55E_x)\ge55q,\\
 (640C_*-55)e&\le(1196C_*-110)n.
 \end{aligned}
$$
The resulting ratio is $299/160-1155/[160(640C_*-55)]$. If $h=0$, cubicity directly implies both displayed multiplicative bounds. The numerical improvements are likely far smaller than the additive savings at any accessible order. Their purpose is to rule out asymptotic saturation of the ordinary projections under the embedded loss input.

With the input from [SupplierColors, Section 4](SupplierColors.md#4-remaining-local-costs) one gets
$$
 \begin{aligned}
 4C_*(327n-175e)&\ge 2C_*(70\rho+63E_x)\ge63q,\\
 (700C_*-63)e&\le(1308C_*-126)n.
 \end{aligned}
$$
This lowers $327/175$ by $1449/[175(700C_*-63)]$. Cubicity again suffices at $h=0$.

## Verification

The Lean theorem `OrderedArcs.gap` proves (1) for an arbitrary finite ordered relation satisfying the two stated hypotheses and the two-successor condition. `owner`, `conversionBlend`, `conversion` and `conversionColors` verify the indicated arithmetic in Section 3. The graph interpretation of the hypotheses, the embedded loss result and the other campaign bounds are written inputs. Replay from this directory with the campaign's Lean environment ready.

~~~sh
cd ../Lean
lake env lean ../projection/ProjectionGap.lean | diff -u ../projection/ProjectionGap.log -
~~~
