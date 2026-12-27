# A joint charge for supplying owners and second witnesses

**Written theorem with finite certificates, 27 December 2026.** Suppose a nonempty finite simple graph of minimum degree at least three with no dyadic simple cycle exists. Minimize order $n$ and then edge count $e$ over this unrestricted class. Write $\rho$ for the cycle rank of the cubic subgraph. With $\varepsilon$ indicating a free high vertex and $j$ the number of extra double deletions defined below, we have
$$
 \boxed{8(114n-61e)\ge106\rho+82j+624\varepsilon,\qquad
        e/n\le 114/61=1.868852459\ldots .} \tag{1}
$$
This improves on both $157/84$ and $329/176$. It leaves the conjecture open.

Two different reasons a high vertex is hard to remove can be counted together. A candidate blocked by a previously deleted double owner has already spent one of its two exterior contacts. It cannot supply two missing marks elsewhere. Also, equality in an exposure count would make the unmarked sites exactly the odd-degree vertices of a certain graph. This prevents a loss of five sites in the critical tree case.

## 1. Conventions

Use the assignment in [SecondWitness](../review/SecondWitness.md), minimizing first the number of double owners and then the number of double owners with $T=\rho_i=0$. Use the binary choices on the clean singles as in [Clean](Clean.md). On mixed groups the eight-edge budget need only include the ordinary choices in [ZeroLayer](../ZeroLayer.md). In particular the four-terminal configuration used in Section 6 of SecondWitness is an **additional** choice if needed there. The second-witness comparison and all the transfer estimates can now be used in this same assignment.

Here are the definitions for the summation. The [whole-component construction](../WholeComponents.md) has $h$ independent high vertices, of degree at least four. All other vertices are cubic. Cubic vertices with $i$ high neighbors form $L_i$ for $i=0,1,2$. The components induced on all cubic vertices are assigned to owners having at most two contacts outside the assigned component. Each owner has one or two components making up its group. A double owner has two contacts in each, and none elsewhere. A high vertex owning no component is free. Their count is $t$, with $\varepsilon=\mathbf1_{t>0}$. For $h=0$ take $j=\varepsilon=0$. Then $e=3n/2$ and $\rho\le3n/2$ give (1), so assume $h>0$.

Use these local variables, with a subscript $i$ when necessary.

* A group has double indicator $w$ and cycle rank $\rho_i$ on its cubic vertices. It has $a$ zeros in $L_0$. The remaining cubic vertices are sites. A site is marked if it meets a free vertex or the group owner. Write $X$ for the number of unmarked sites, and $d$ for the number meeting both, capped at two.
* In the graph on the sites use the base triple count $K$ and the extra weight $u$ through zeros, using an assignment maximizing $u$ as in [PhaseTree](../incidence/PhaseTree.md). The sum of remainders modulo three on whole components having no zero is $r$. Write $k=u+L$ with $L$ the number of pieces touching zeros of remainder one plus twice the number of zeros receiving no assignment.
* For a double let $b_v$ count the owner's contacts at $L_2$. Use the charge $\delta=\delta_x+\delta_y$ of WholeComponents, where $\delta_x=(2-b_v)_+$. Put $\beta=(b_v-2)_+$. All three charges and $\beta$ vanish at singles. In particular $\beta+\delta_x\le\delta\le 2w$.
* Write $M$ for the maximum marked packet weight and $f,g$ for the four- and eight-edge budgets on free vertices with the owner options as above. Put
$$
\begin{aligned}
 \nu&=M-K-u+X,\\
 C&=2-K-u+X+f+g-d,\qquad D=1+C+2\delta-r,\\
 T&=8C+4+d+2w+10\delta-6r+6k-a-X .
\end{aligned}
$$
Here $0\le\nu\le C$, and $D,T$ are nonnegative. Also $r\le\min(4,2-w+2\delta)$.

Keep the nonnegative differences
$$
\begin{aligned}
 x&=2h-|L_2|,\quad E_x=x-\sum\delta_x,\quad
 E_y=2h-\sum(K+u+\delta_y),\quad E=E_x+E_y,\\
 U&=x+\sum(d-X-2w),\qquad F=2t-\sum f,\qquad B=2t-\sum g .
\end{aligned}
$$
Each of $E_x,E_y,U,F,B$ is at least $2\varepsilon$. Put $\Gamma=43n-23e,\ \Lambda=15n-8e$. The following are the accounts of PhaseTree, [NearTree, equation (5)](../incidence/NearTree.md#2-changing-the-incidence-count) and [Transfer, equation (2)](Transfer.md#1-inputs-and-notation):
$$
\begin{aligned}
 2\Gamma&=12\rho+10E+7U+8F+8B+\sum T,\\
 2\Lambda&=2\rho+4E+3U+2F+2B+\sum(a+X-d+4w+2D+2k),\\
 \sum(C-a-\delta)&=x+E-U-F-B-2\rho .
\end{aligned}\tag{2}
$$

## 2. Counting the blocked contacts only once

Use the exceptional set $\mathcal R$ of [Transfer, Section 2](Transfer.md#2-the-groups-at-equality). It contains all groups of positive cost $T$ or positive rank $\rho_i$, and the $j$ extra acyclic doubles of cost zero with an additional deletion saving at length four. Outside this set write $L_*,H,N,J,Z$ for the counts in [SupplierShift](../projection/SupplierShift.md). Thus $L_*$ includes DAAD, all the five-site words and VAAVVAAV, $H$ comprises the eight- and eleven-site words with one dual, $N$ the seventeen-site word. The remaining doubles are the clean $J$ and the mixed $Z$. Let $S=L_*+H+N$. By [SecondWitness, Section 7](../review/SecondWitness.md#7-simultaneous-deletions),
$$
 J+Z\le E+B+\sum_{\mathcal R}\beta . \tag{3}
$$
Indeed the $j$ extra deletions have already been excluded here, and $\beta=0$ on every double with $T=\rho_i=0$.

For a group of $\mathcal R$ retain the variables $p_i,\eta_i,h_i$ in SupplierShift. To avoid confusion with the global high count write $h_i$ as $h'_i$. Thus $p_i$ counts the obstructing $L_2$ sites of a double deletion, including any used by its extra spoke. At a clean single of cost one and $r=2$ set $\eta_i=X$. For every other group set $\eta_i=0$. Among exceptional singles let $A_0,W,G_0,G_1$ be as in SupplierShift Section 2. The respective values of $h'_i$ are $-2,1,0,4$, and at doubles $h'_i=0$. In particular $h'_i\le4-4w$. At the indicated clean singles $h'_i\le1$.

We sharpen the combined estimate of [SupplierShift, Sections 4–5](../projection/SupplierShift.md#4-simultaneous-requests) to
$$
 6S\le18E_x+90(E_y-j)+24F+\sum_{\mathcal R}
             \big(12p_i+3(h'_i+X_i-\eta_i)\big).                   \tag{4}
$$
Use its candidates $R=R_0+R_1$ and let $b$ count just the candidates discarded for adjacency to a blocking site, after discarding the AAVVA owners with too few $L_2$ contacts. Then $b\le\sum p_i$ and the same conflict graph argument gives
$$
 R\le E_x+5(E_y-j)+b .
$$
In the independent promotion test each of these $b$ candidates has already spent one exterior contact on the obstructing $L_2$ site. That site is in a double group. It is distinct from all X sites of $H,N$, which are in $L_1$. The candidate can therefore supply at most **one** of those sites. With the count $m_1$ from the request test we have
$$
\begin{aligned}
 H+N &\le4F+2R-b+m_1+2G_1,\\
 2(L_*+A_0-R_0)+m_1&\le\sum_{\mathcal R}(X_i-\eta_i),\qquad m_1\le W .
\end{aligned}
$$
The second line concerns noncandidates, so it remains valid unchanged. Add twice the first line to the second, using $R_0\le R$ and $\sum h'_i=-2A_0+W+4G_1$. The resulting bound on $2S$ includes $6R-2b$. Substitute the bound on $R$, then multiply by three. This proves (4).

The projection choices used in (3) and (4) may differ. Each comparison bounds a numerical expression in the original assignment. The extra charge $j$ is used in the candidate count (4) only. In (3) the corresponding groups are omitted, and any baseline changes to the other doubles on deleting free witnesses pay the full cost $\sum\beta$. No family of paths at one length needs to avoid the paths at another length.

## 3. Parity in the exposure estimate

For a mixed single we claim
$$
 X\le 3\nu+2+k,\qquad X=3\nu+2+k\ \Longrightarrow\ X\text{ is even}.       \tag{5}
$$
The first inequality is [ForestChains, equation (3)](../projection/ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions). Here are details including its equality case.

Let $s$ count the sites of this component. Work only in the component, using degrees within it. A cycle must contain a zero, since a cycle on sites would exhaust the cubic neighbors of its vertices. Delete a zero on a cycle repeatedly until the graph is a forest. The number deleted is at most $\rho_i$. In the remaining forest choose a hitting set of at most $M$ vertices for all paths on three vertices with marked ends. Indeed root the forest, take a path whose top vertex has greatest depth, and record that top as a hit. Every other path meeting this path contains that top, since its own top is no deeper. Discard all hit paths and iterate. The chosen paths are pairwise disjoint and each is a marked packet of weight one.

Let $Y$ consist of the hits and previously deleted zeros. Outside $Y$ no vertex has more than one marked neighbor outside $Y$. Count the sum of degrees of marked vertices, first counting incidences from marks outside $Y$ and then from marks in $Y$. With $N_{\rm out}(v)$ the marked neighbors outside $Y$, we obtain
$$
\begin{aligned}
 2(s-X)-(a+2-2\rho_i)
 &\le \sum_{v\ \mathrm{marked}}\deg(v)\\
 &\le s+a+\sum_{v\in Y}
  \left(|N_{\rm out}(v)|-1+\mathbf1_{v\ \rm marked}\deg(v)\right)\\
 &\le s+a+3M+2\rho_i .
\end{aligned}
$$
The first inequality uses the $a+2-2\rho_i$ sites of degree one. The last uses the fact that marks have degree at most two, and every zero is unmarked. Substitute $s=3K+2a+2u-L$ to get (5)'s inequality.

At equality all degree-one sites must be marked. Every hit in the forest is a mark of degree two with **both** neighbors marked outside $Y$. A zero deleted on a cycle has all three neighbors marked outside $Y$. Every vertex outside $Y$ has exactly one marked neighbor outside $Y$.

Now induce on the blanks, the $a$ zeros and $X$ unmarked sites. A deleted zero is isolated in this induced graph. No other blank meets $Y$, since all neighbors of $Y$ are marked. Thus each remaining zero has induced degree two and each unmarked site induced degree one. The handshaking identity gives the parity conclusion. In particular at $\nu\le C=1,\ k=0$ we have $X\le4$.

## 4. Local costs

For $i\in\mathcal R$ put
$$
 z_i=-2a+3d+2w+14C+10\delta+8-8r+8k+
          \delta_x+4\beta+12p_i+3(h'_i-\eta_i) .
$$
Let $j_i$ indicate membership among the $j$ extra doubles. We claim
$$
                    z_i\le12T_i+18\rho_i+8j_i .                    \tag{6}
$$
We give the full list of local bounds used to prove this. The [Lean arithmetic](Blend.lean) verifies the integer implications including all cases. In addition to Section 1 we have, by [Transfer, equations (8)–(9)](Transfer.md#5-local-allowance-for-an-exceptional-group),
$$
\begin{aligned}
 X&\le3C+2+2w-r+k,\\
 32C+34k&\le7T+36+17d+2w-70\delta+34r .
\end{aligned}\tag{7}
$$
The first bound improves by three when $d=0$ because then $\nu\le C-1$.

**Cost zero.** These are the groups counted by $j$ or of positive rank. By Transfer Section 5 and the clean remainder calculation, $p_i=k=\beta=\delta_x=0,\ C\le1$. A double has $C=0$. A single has $a=d=0$, being a clean cycle. This gives $z_i\le18$. The $j$ groups have $w=1,\delta=0,r=1$, so $z_i\le8$.

**Singles of positive cost.** At $r>0$ we have $a=k=0$ and $r\le1+C$. At $T=1$ a mixed single is excluded by [SeparatePacking](../incidence/SeparatePacking.md). A clean single has $D=0$ by $T\ge2D$, hence $r=1+C$. If $C=0$ the formula for $T$ would give $T=d-2-X\le0$. Thus $r=2,C=1,X=d-1$, and $h'_i-\eta_i\le1-X$. Directly $z_i\le12$.

At $T=2,r=0,C=1,k=0$, the equality $X=5$ is impossible by (5) on a mixed single. On a clean single it would contradict $X=10+d$ and (7). At $T=2,r=0,C=2$ we have $k=0,\ a+X=18+d$, hence the group is mixed by (7). Here $d\ge1$. In [IntervalCuts, Section 2](../review/IntervalCuts.md#2-the-tree-score-two-units-from-equality) the deficit-six table at 19 blanks and $d=1$ gives $p\ge5$, where $p$ is the maximum number of disjoint seven-vertex paths with marked ends in the chosen spanning tree. The same holds at 20 blanks and $d=2$. This table applies at every rank. The eight-edge owner promotion yields $p\le g+2\le C+d+2-\nu$, so $\nu\le d-1$. By (5) we obtain $X\le3d-1$.

These are all the small inputs needed at singles. In particular (7) gives, by eliminating $a$,
$$
 z_i\le 4C+16+d+2r-2k+2T .
$$
At $T\ge3$ use (7) again, and at $r>0$ also $a=k=0$, to give (6). The numerical proofs are named `depthSix` and `single`.

**Doubles of positive cost.** Use $\delta_x+\beta\le\delta$, $h'_i=\eta_i=0$ and
$$
\begin{aligned}
 p_i>0&\ \Longrightarrow\ \delta\ge1,\quad p_i\le2+\delta-\delta_x-d,\\
 r\ge2&\ \Longrightarrow\ p_i\le2,\\
 r\ge2,\ \delta=1,\ d\ge1&\ \Longrightarrow\ p_i\le1,\\
 \delta>0,\ T\le2&\ \Longrightarrow\ T=2,\quad\delta=1,\quad r=2,\quad d\ge1 .
\end{aligned}\tag{8}
$$
These are [Transfer, equation (4)](Transfer.md#3-low-owners-need-two-outside-contacts) and [SupplierShift, equations (3)–(4)](../projection/SupplierShift.md#3-which-contacts-can-obstruct-a-deletion). They remain valid for positive rank. In a group of rank zero use in addition [IntervalCuts, equation (1)](../review/IntervalCuts.md),
$$
 a+X-d+4+2(D+k)+4\beta\le7T .
$$
With (7) these give $z_i\le12T+18\rho_i$. The integer proof first separates $\delta=0$, next $T\le2$, then $r\ge2$ from $r\le1$ to apply the appropriate bound in (8). The remaining split at $d=0$ uses the improved exposure inequality. This finishes (6).

## 5. Summation

In four times the second identity of (2), add $6(C-a-\delta)+7(d-X-2w)$ per group to the local summand. By the third identity of (2) and the formula for $U$, the total added locally is $-x+6E+U-6F-6B-12\rho$. Compensate for it in the global terms. The result is
$$
\begin{aligned}
 8\Lambda&=20\rho+10E+11U+14F+14B+x+\sum Q_i,\\
 Q_i&=-2a-3X+3d+2w+14C+10\delta+8-8r+8k .
\end{aligned}
$$
By the table of [Transfer, Section 2](Transfer.md#2-the-groups-at-equality), $Q_i$ is six on every group in $S$, two on groups in $J$, and four on groups in $Z$. On the others the term $-3X$ will cancel the $3X$ of (4). Substitute $x=E_x+\sum_{\mathcal R}\delta_x$, bound $2J+4Z$ by four times (3), and use (4). We obtain
$$
\begin{aligned}
 8\Lambda
 &\le20\rho+33E_x+104E_y-90j+11U+38F+18B+\sum_{\mathcal R}z_i\\
 &\le38\rho+33E_x+104E_y-82j+11U+38F+18B+12\sum T .
\end{aligned}
$$
Subtract this inequality from twelve times the first identity of (2). Then
$$
\begin{aligned}
 8(114n-61e)&=24\Gamma-8\Lambda\\
 &\ge106\rho+82j+87E_x+16E_y+73U+58F+78B\\
 &\ge106\rho+82j+624\varepsilon .
\end{aligned}
$$
This proves (1).

There is always an additive saving. When $h>0$ the two-edge projection gives $x\ge2$, so $2t=\sum(a+2w)+x-2\rho$ implies $\rho\ge1$ if $t=0$. When $h=0$ cubicity suffices. Thus the integer bound
$$
                           61e+14\le114n
$$
holds in all cases. With a free high vertex the saving increases to at least 78.

## Scope and replay

The eight numerical statements in [Blend.lean](Blend.lean) are conditional on graph estimates and classification data. The proof uses the indicated tree and path certificates. The graph-level Lean proof of $17/9$ is independent.

~~~sh
cd ../Lean
lean ../parity/Blend.lean | diff -u ../parity/Blend.log -
~~~
