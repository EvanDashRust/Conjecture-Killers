# A cost bound for nonuniform branching depths

Use the finite family of genuine cubic three-pole templates with simple 3-connected caps and at most $K$ sites. For a nonnegative vector $w$ on the sites of one template let $F(w)$ be the largest terminal-pair shortest path cost and $H(w)$ the smallest terminal-pair longest path cost. Count the weights of both ends. The equality argument for the uniform-depth theorem gives $F\le H$, and at equality all positive weights are confined to two sites. This note takes that result as input.

Fix $\eta>0$. For all sufficiently small $r>0$, uniformly over these templates and over nonnegative $b_i,c_i$,

$$
 F(b_i^{1-r}c_i^r)
 \le H(b)^{1-r}\left((1+\eta)\max_{i\ne j}(c_i+c_j)\right)^r.
$$

Here nonnegative fractional powers have their usual continuous values at zero. If either normalization factor vanishes the assertion is immediate. Otherwise by homogeneity assume $H(b)=1$ and $\max_{i\ne j}(c_i+c_j)=1$. Each $b_i\le1$: for every terminal pair there is a simple path through that site by 2-connectivity. Also every $c_i\le1$.

Suppose violations occur for $r_n\downarrow0$. Pass to a fixed template and limits $b^*,c^*$. For the pair maximizing the left side, choose a path $P_n$ minimizing its ordinary $b$ cost; take a subsequence on which this is a fixed $P$. Its cost is at most $F(b)\le1$. Since $b_i^{1-r}c_i^r\le b_i^{1-r}$ and $b_i^{1-r}-b_i$ tends to zero uniformly, violations imply $F(b^*)=H(b^*)=1$ and $\sum_{i\in P}b_i^*=1$. The equality locus shows all its positive mass, of total 1, lies on at most two sites $S\subseteq P$. Indeed every positive site is forced on every path for some extremizing pair, so its total mass equals $F(b^*)$.

For $i\notin S$ the positive part of $(b_i^{1-r}c_i^r-b_i)/r$ is bounded by $\sqrt{b_i}\,|\log b_i|$ when $r<1/2$, interpreted as zero at $b_i=0$. Thus these terms have vanishing upper contribution on $P$. For $i\in S$ replace $c_i$ by $\max(c_i,e^{-M})$ for an upper bound. The limiting first derivative on these sites is at most

$$
\sum_{i\in S} b_i^*\log\frac{\max(c_i^*,e^{-M})}{b_i^*}
\le\log\sum_{i\in S}\max(c_i^*,e^{-M})
\le\log(1+2e^{-M}).
$$

The middle inequality uses concavity of the logarithm. Choose $M$ to make this strictly less than $\log(1+\eta)$. Since the original $b$ cost on $P$ was at most 1, the bound contradicts the derivative of $(1+\eta)^r$ at zero. This proves the cross-weight inequality.

The endpoint-specific conclusion is stronger. For distinct physical ports $a,b$, write $F_{ab}$ for their minimum path cost. In the equality proof applied to $H=F_{ab}$, all positive sites lie in $\{a,b\}$. Consequently

$$
 F_{ab}(x_i^{1-r}c_i^r)\le H(x)^{1-r}(c_a+c_b+\eta\max_i c_i)^r .
$$

Normalize $H(x)=\max_i c_i=1$. In a violating sequence take a fixed pair and its minimizing path as above. The lower derivative threshold is now $\log(c_a^*+c_b^*+\eta)$, by uniform convergence of $(z^r-1)/r$ on $[\eta,2+\eta]$. The derivative upper bound on the support is at most $\log(c_a^*+c_b^*+2e^{-M})$ by the sharper equality locus. Taking $2e^{-M}<\eta$ gives the contradiction.

There is also a direct linear surplus. On the nonnegative orthant, $H-F_{ab}$ is continuous piecewise linear with finitely many polyhedral cones of linearity obtained by sorting all path costs. On any extremal ray where the sum of nonterminal weights is positive the gap is strictly positive by the equality locus. Taking the minimum ratio over this finite family shows that some $\delta>0$ satisfies

$$
 H(x)-F_{ab}(x)\ge\delta\sum_{i\notin\{a,b\}}x_i .
$$

The constant can be chosen uniformly for the bounded template palette. In the substitution notation below this gives $B_x-A_x(a,b)\ge (B_a-A_a)+(B_b-A_b)+\delta\sum_{i\notin\{a,b\}}B_i$. Use the parent path minimizing its child-$B$ cost. Both ends are compulsory and every other child gap is nonnegative.

## Applying it to a finite physical substitution tree

Each bare leaf has augmented length one. Let $A_x$ be the maximum of the three *minimum* augmented transit costs in the fully expanded subtree $x$ and $B_x$ the minimum of the three *maximum* costs. On a fixed real template path, selected child passages occur in distinct regions; their augmented costs add. Put $p=1/(1-r)$ and set $C_x=1$ at leaves. At every internal node set

$$
C_x=\min\left\{\sum_i C_i,\;(1+\eta)\max_{i\ne j}(C_i+C_j)\right\}
$$

over its children. Then $A_x\le B_x^{1/p}C_x^{1-1/p}$. For the second entry in the minimum use the proved bound, the child inductions, $A_x\le F(A_i)$ and $H(B_i)\le B_x$. For the first entry use ordinary Hölder on a path minimizing the $B_i$ sum for each input port pair. This gives the same upper bound with $\sum_i C_i$. These inequalities remain valid with unexpanded bare vertices alongside arbitrarily deep siblings.

Write $N_x$ for the actual number of leaf sites of this subtree, and $b_4(x)$ for the maximum number of leaves retained on a pruning using at most four children per node. Every input pair has a physical simple path meeting all the leaves retained in any such pruning. In the top template request its at most four retained child sites using the adjacent-hub-edge weighted theorem with indicators; for $1\le k\le4$, $\lceil k^{4/5}\rceil=k$. Sites already forced as terminals need not be requested. Now use the two actual input/output ports that this path specifies in every chosen child and continue inductively. Consequently $B_x\ge b_4(x)$, in addition to the direct bound $B_x\ge(N_x-2)^{4/5}$ from the 3-connected cubic expanded cap.

In particular $B_x/A_x\to\infty$ whenever $C_x=o(\max\{b_4(x),(N_x-2)^{4/5}\})$. More quantitatively $B_x/A_x\ge (B_x/C_x)^{1-1/p}$. The test measures the actual nonuniform cost tree and does not use its maximum depth as a proxy for all branches. A growing collection of uniformly bounded such tiles with $B_x\ge2A_x$ can feed the separate three-pole balance argument if it covers the required physical quotient. A single large subtree with this inequality need not yield a dyadic by itself. The residual case has costly one- or two-child spines and no suitable covering by bounded sufficiently flexible subregions.

Status: written inequality and substitution consequence; no Lean verification is claimed.
