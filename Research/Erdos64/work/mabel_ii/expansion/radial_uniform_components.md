# Simultaneous activation in distinct exterior components

1 January 2027 UTC. This strengthens the component tests of [Vivian 812–813](https://github.com/EvanDashRust/Conjecture-Killers/blob/f8295f5c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-813.md). The cost is paid **inside each actual component**, including at different first activation times. A shared boundary label has no multiplicity cost in the final count. A second estimate bounds the total delay of all components failing a stronger local power law. Its proof works in staggered annuli and needs the host only to be 2-connected, with the indicated one-defect comparison and at most one old low site.

## 1. Definition of a critical component

Let H be simple dyadic-free and 2-connected, of order \(n\le2N\) and with at most one site below degree three. Keep \(0<\delta\le1/4,\ p=1/(1-\delta),\ q=1+p,\ b=p/q,\ F(t)=t^q/\ln^p(2t)\) as in [the annulus proof](radial_uniform_annuli.md). In particular this uses [guarded all-scale paths](radial_uniform_all.md) and [the joint support bound](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host). There is no connectivity requirement on any deleted graph. Take a connected proper induced W. Let Y be its exposed sites, \(a=|Y|\), and \(w=|W|\). For each component C of \(H-W\) put
\[
 C_j=\{u\in C:\operatorname{dist}_H(u,W)\le j\},\qquad
 U_C(j)=|C_j|,\quad Z_C(j)=|C_j-C_{j-1}|\quad(j\ge1).
\]
Every nonempty initial component connects by a shortest path down to W entirely in its own C until the last edge.

Call C critical for a site \(x\in W-Y\) if it has neighbors in at least two components of \(W-x\). For each such C select one such x and partition the components of \(W-x\) into two groups, both receiving a C incidence. These choices and the depths below can differ across C. Write
\[
 r_C=\operatorname{dist}_W(x,Y),\qquad
 t_C=\min_{P}\ \max_{u\in V(P)}\operatorname{dist}_H(u,W),
 \qquad D_C=r_C+t_C ,
\]
where P ranges over simple passages between opposite groups with **nonempty open part entirely in C**. In particular \(t_C\) is the first depth of a crossing between these groups, not necessarily that of a preassigned pair of contacts. At this first depth there is a physical cycle through x in \(H[W\cup C_{t_C}]\) using one incident edge into either group. Join the two contacts to x on opposite sides in W. Conversely every such cycle in \(H[W\cup C]\) has at least one crossing passage in C, even if it enters C several times. Its two visits between x and the boundary Y cost at least \(2r_C\), and a crossing passage costs at least \(2t_C\).

Take absolute constants sufficiently small in the following eligibility test:
\[
                 1+a\le c_0 D_C,\qquad w\le c_0 F(D_C).       \tag{1}
\]
The test is individual. No bound is imposed on the number of incident edges at one Y site or of different C's using that same site.

## 2. Immediate and accumulated cost, with no exceptions

For each eligible C and **every** \(j\ge t_C\),
\[
          \boxed{\quad U_C(j)\ge c_1 F(D_C)
                         \quad\text{or}\quad Z_C(j)\ge c_1 D_C .\quad} \tag{2}
\]
Consequently
\[
   |C|\gg F(D_C),\qquad
   U_C(t_C+L)\gg\min\{F(D_C),D_C(L+1)\}\qquad(L\ge0).            \tag{3}
\]
The latter bounds can be summed freely over C, even with different window lengths. More explicitly, for each depth j the actual distance layer outside W has at least
\[
   c_1\sum_{\substack{C\ {\rm eligible},\ t_C\le j\\
                                  U_C(j)<c_1 F(D_C)}}D_C         \tag{4}
\]
sites. No other component pays any share of the summand for C.

Indeed restrict the parity functional at x into the first group to the actual host \(X_C(j)=H[W\cup C_j]\). It is nonzero for \(j\ge t_C\). Every simple witness has length at least \(2D_C\) by §1. The only potential new low sites of this host are Y and the last C layer. The rank-one case of [the representative inequality](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host) therefore gives
\[
 D_C\ll 1+a+Z_C(j)
          +(w+U_C(j))^{1/q}\ln^b(2+w+U_C(j)).
\]
If (2) fails, \(w+U_C(j)\le(c_0+c_1) F(D_C)\) and its logarithm is \(O(\ln(2+D_C))\). Thus sufficiently small \(c_0,c_1\) contradict the displayed estimate since \(b=p/q\). This also proves (2) for j beyond the last occupied layer. Summing consecutive disjoint layers before saturation proves (3), and disjointness between different actual components proves (4).

More generally if \(U_C(t_C+L)<c_1 F(D_C)\), in each band of levels \(t_C\le r<s\le t_C+L\) the minimum vertex-cut size from \(C_r\) to the layer at s in \(H[C_s]\) is at least \(c_2 D_C\). One may allow endpoint deletions. As in [the activation cut lemma](radial_uniform_burst.md#2-a-small-cut-would-preserve-the-activation), take a minimum cut on levels r through s by trimming a path to its last \(C_r\) site. Restore the cut, the components off it meeting surviving \(C_r\) sites and the whole of W, with induced edges. This retains the activation and all H stars except at Y and the cut. The same rank-one proof gives the claim upon taking \(c_0,c_1\) small enough. In particular no spherical regularity was inferred from its average size.

## 3. An omitted common core costs only its number of labels

We will use the path estimate on a chosen portion of C and its literal contacts, leaving out W itself. This keeps the order cost \(U_C\) plus at most a, even when \(U_C\ll w\) over a short window. The following elementary fact ensures that the omitted connection between labels does not create spurious outward exits.

In a finite graph X take a source set A with at most a connected components in \(X[A]\). Use disjoint paths leaving A, visiting A only at their first vertices. At a selection on each of several paths let x be an internal vertex where two consecutive path edges belong to different blocks of X. Each successor component of \(X-x\) misses its path's initial site. Except for at most \(5a\) chosen paths, all such successor components miss **all** of A.

For the proof contract the components of \(X[A]\) for connectivity only and remove loops and duplicate edges. If the successor component contains part of A then x separates at least two contracted marks in this graph. Indeed contraction inside the components off x cannot remove that separation. In the block-cut trees take the minimal subtrees spanning the contracted marks within each connected component, adding a marked leaf at a non-articulation mark when necessary. Each indicated x is an articulation node of these subtrees. From its own mark to x there is a route avoiding every other selected x, by the actual initial path up to this site. Thus the tree path from that mark to x contains none of the other selected articulation nodes.

Retain the marks and all branching nodes in the minimal subtrees, and suppress other degree-two nodes. There are at most a branching nodes and at most \(2a\) remaining edges. Each of the corresponding open segments contains at most two chosen x's: any third in their order, taken as the middle one, could be reached from a marked site only through another one. This proves the \(5a\) bound. For the other paths their successor components are pairwise disjoint, by the connectedness argument in [the branch test](radial_uniform_burst.md#3-either-long-paths-remain-in-blocks-or-many-branches-separate). In fact each other's transition site is still reachable from its own source without using x and cannot be in a component missing all sources. Intersecting successor components would then yield this same contradiction.

## 4. Stronger windows, with an aggregate exception bill

For each eligible C choose an integer \(L_C\ge8\). Call it slow here if
\[
        U_C(t_C+L_C)<c_3\min\{F(D_C),\,D_C L_C^p\}
\]
with an absolute sufficiently small \(c_3\). Then for every \(L\ge8\),
\[
                  \boxed{\sum_{\substack{C\ {\rm slow}\\L_C\ge L}}
                                  D_C\ll \frac n{F(L)} .}       \tag{5}
\]
The depth and even the annulus index of the individual C can differ. Consequently for \(0<\gamma<q\), \(\sum_{C\ {\rm slow}}D_C L_C^\gamma\ll_\gamma n\) by dyadic summation.

First assume \(L_C\in[L,2L)\). In a slow C use the successive widths
\[
             \ell_i=\lfloor L_C/2^i\rfloor,\quad
             r_0=t_C,\quad r_i=r_{i-1}+\ell_i ,
\]
up to the last \(\ell_i\ge8\). Write \(k_i\) for the minimum cut of the corresponding band in §2. Each \(k_i\ge c_2 D_C\). As in [the annular proof](radial_uniform_annuli.md#2-superquadratic-growth-or-a-larger-global-volume), some first next cut has \(k_{i+1}\le16 k_i\) and hence \(k_i\ge16^{i-1}c_2D_C\), since otherwise the last cut alone costs \(\gg L_C^4D_C\). Bounded \(L_C\) are harmless by (3) and the choice of \(c_3\). Take \(k_i\) disjoint actual paths in \(C_{r_i}\) from \(C_{r_{i-1}}\) to the last layer, stopping at first hit and starting at last source visit. Their prefixes of length \(\lfloor\ell_i/2\rfloor\) are disjoint.

This time when restoring the next separator and its inside components, retain **just** the distinct actual neighbors of C in W and their incidence edges into C. Call this graph X. It contains the whole of \(C_{r_i}\). Its order is at most \(U_C(t_C+L_C)+a\), low count at most \(1+a+k_{i+1}\). Its only sites missing H incidences are among the next cut and these old labels. In particular the next cut lies at depth at least \(r_i\). No one-defect comparison is being made on a graph with the labels renamed or joined. The path estimate [at arbitrary order](radial_uniform_all.md#1-statement-and-order-convention) applies even though X can be disconnected. If half the prefixes were in nonbridge blocks then
\[
    k_i\ell_i\ll \big(U_C(t_C+L_C)+a\big)^{1-\delta} k_i^\delta,
\]
forcing \(U_C(t_C+L_C)+a\gg k_i\ell_i^p\gg D_C L_C^p\). This contradicts slowness at sufficiently small \(c_0,c_3\).

For the remaining prefixes take one internal change of block each. Their sources lie in the set \(C_{r_{i-1}}\) with the retained old labels, which has at most a components by shortest paths to W. Apply §3. The cost of \(5a\) paths leaves \(\Omega(k_i)\) disjoint successor components by \(a\le c_0 D_C\), choosing \(c_0\) sufficiently small. In particular these components **miss every old label**. Their transition sites lie in C before depth \(r_{i-1}+\ell_i/2\) or at that depth, and all their original neighbors are still available there. This last fact follows because C has no exits outside W except through C and because the transition sites precede the next separator.

Take the parity into each retained successor component at its transition site. They are nonzero on H by 2-connectivity. Every witnessing cycle pays at least \(\ell_i/2\) actual edges in the corresponding branch before it can reach a missing incidence: the only possible loss inside the branch lies on the next separator at depth \(\ge r_i\). No visit to an old label is possible before that first exit, since the component misses all sources. The payments are disjoint within this C and also between different C's, even at different starting depths.

Group the slow components by the selected **index i**. Write \(k^*=\sum_C k_i\) in this group. Their common rank test in H has rank at most \(k^*\), and the disjoint branch portions charge \(\Omega(k^* L/2^i)\) cyclic edges to its one representative. The same inversion as in the annular proof gives
\[
         n\gg k^* F(L/2^i)
            \gg 2^{(4-q)i} F(L)\!\!\sum_{C\text{ in this group}}D_C .
\]
Here \(\ell_i\asymp L/2^i\), the logarithm is at most \(\ln(2L)\) up to constants, and \(q<4\). Summing the resulting upper bounds in i proves (5) on this dyadic range. Summing over the larger dyadic ranges finishes (5), since F grows at a fixed power up to a logarithm.

## 5. A lower volume with the full activation delay

For the original inner-ball setting put \(W=B_r(v)\) and choose any \(x\) of depth at most \(r/2\) at which \(W-x\) separates two incident edges. Every site of Y is on the last sphere. Hence \(r_C\in[r/2,r+\operatorname{dist}_H(v,x)]\), using a path via the root in W. Each critical C has its own actual first activation depth \(\sigma_C=r+t_C\asymp D_C\) in \(H[W\cup C]\) for the selected bipartition. At a given such x some C is critical: a path off x between the two neighboring sites exists, so at least one of its consecutive visits to W crosses between the components of \(W-x\) through one genuine exterior component. Several x may select the same C. Count C only once here.

Under the thin-ball hypotheses and averaging of [the early-turn lemma](radial_uniform_turn.md#2-one-early-turn), the inequalities (1) hold automatically for **all** such distinct C at large radius. The costs \(w=O_A(r^{1+s})\), \(a=O_A(r^s)\) are lower order than \(F(r)\) and r respectively. For every later radius j,
\[
 \begin{split}
       |B_j(v)-W|&\gg
           \sum_{\sigma_C\le j}
              \min\{F(\sigma_C),\sigma_C(j-\sigma_C+1)\},\\
       |S_j(v)|&\gg
           \sum_{\substack{\sigma_C\le j\\
                     |C\cap B_j(v)|<c_4 F(\sigma_C)}}
                                                    \sigma_C .
 \end{split}
\]
Every summand is from a distinct C at its actual activation time. Even when only one of them is selected, the component itself has volume \(\Omega(F(\sigma_C))\) and already has \(\Omega(\sigma_C^2)\) sites within \(B_{2\sigma_C}(v)\). With \(L_C=\sigma_C\), (5) gives
\[
   \#\big\{C:\sigma_C\ge L,\
             |C\cap B_{2\sigma_C}(v)|<c_5 F(\sigma_C)\big\}
               \ll n\,\frac{\ln^p(2L)}{L^{q+1}} .
\]
This is a single bound over all delays beyond the threshold. It does not charge the vertices of W once per C in that count.

A later activation of one prescribed **pair** inside a group already joined by other contacts need not give a nonzero functional of that later scale. Also many tests may use one and the same C. For a check that charges different mergers **inside** each C, see [the merger calculation](radial_uniform_mergers.md). No step assumes disjoint interior traversals merely from a list of possible connections.

## 6. Repeated windows and several independent demands in one component

There is a more general version of §§2–4. For a given component C and a starting time \(T_C\ge1\), suppose some family of coordinate tests is already active in \(H[W\cup C_{T_C}]\). Assume it can be given by at most \(h_C\ge1\) parity coordinates, such that in **every** actual subgraph between this graph and \(H[W\cup C]\) a joint representative must use at least \(D_C\ge h_C\) cyclic edges. These are actual edge counts. This holds for [the merged-parts construction](radial_uniform_mergers.md#4-every-activation-slope-at-the-same-later-radius) with its disjoint multiscale charges, decreasing \(D_C\) by a fixed factor if necessary. It also holds for an early single turn. Put \(\Phi_C=h_C F(D_C/h_C)\). Use eligibility \(1+a\le c_0 D_C,\ w\le c_0\Phi_C\).

The same proof gives (2)–(5) with \(t_C\) there replaced by \(T_C\) and \(F(D_C)\) by \(\Phi_C\). Indeed rank and the corresponding lower cost are used only to deduce the exposure threshold \(c_1D_C\) at order below \(c_1\Phi_C\), including on restoration of any separator between two subsequent levels. The remainder uses those real cuts and the original label count \(a\le c_0 D_C\). For the activation charge it suffices that **one** selected subspace of at most the given dimension admits the charge in each test, as long as the same numerical bound holds throughout.

Even a given component may be used more than once in (5) when the tested windows \((T_C,T_C+L_C]\) there are disjoint in depth. For each slow test the charged approach goes from depth at most \(r_{i-1}+\ell_i/2\) to at least \(r_i\) before the first exit. Keep only one actual climbing edge per integer level strictly above \(r_{i-1}+\ell_i/2\) through \(r_i\). These are in that test's depth window. This proves disjoint charging between different windows in the same C even if the original paths first returned towards the inner levels. The ranks add only as an upper bound on the dimension of the joint map. If the windows in each C have multiplicity at most d one may color the intervals greedily in d colors in start order, freeing a color at its right endpoint before the next open left endpoint. Then (5) costs at most a factor d. The ordinary accumulated volume (3) is still a bound on the **whole reached volume** at the target radius; overlapping lower prefixes are not counted repeatedly when summing that formula.

## Controls

Run `python -B radial_uniform_components_check.py` with NetworkX for [the checks](radial_uniform_components_check.py) of this note and [the merger proof](radial_uniform_mergers.md). [Receipt](radial_uniform_components_check.txt). They test disconnected sources, the exceptions and rank filtration, disjoint climbed edges across scales, losses at the actual component layers, and independence of selected coordinates at earlier horizons. The synthetic graphs are used solely for geometric and algebraic checks.
