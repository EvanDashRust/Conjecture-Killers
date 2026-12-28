# A positive fraction of far exit directions or missing chain intervals

Use [two-level gates](two_level_gates.md), [the count and cut transfer](refined_exits.md) and [the whole-circuit-width version](refined_price_shortcut.md). We make a separate choice \(R=10^8,\ D\ge L,\ G>10^6(2R+2)D\). There is no smaller-body availability assumption in the following alternative.

At levels \(i=0,1,2\) count \(T_i\) actual contacts with multiplicity in the indicated exterior components. Given the contact tree at any level, charge as follows.

1. For a central block with at least three directions in the subtree on real contacts alone, charge its **real** direction count if any pair of those incidence sites has intrinsic distance greater than D in this block.
2. For a genuine nonbare chain that does not offer any interval \([\ell,2\ell+1]\) on its actual complete through menu, charge two. It is also safe to charge two when availability is left unknown. A chain with a failed complete test must contain an ordinary nonbridge two-terminal constituent failing the two-lead singleton test, by the three-unit reserve of every passing constituent.

Remove those charged block nodes from the incidence trees before trimming. Use all other cuts and the low-hull refinement as specified in the cited proofs, including the exclusion from use of augmented central nodes with only two genuine directions. Denote the sums of the charges above by \(B_i\), and \(B=B_0+B_1+B_2\). Then
\[
                  T_0+T_1\le 1\,400\,000 B,\qquad
                  T_0+T_1+T_2\le1\,401\,000 B .
\]
The objects at positive levels depend on the earlier cuts and hulls. The statement concerns this actual bounded-depth construction. A flagged far block is omitted before opening the next level. It is enough for (1) to test pairs of real directions. A missing ordinary-constituent test cannot be inferred solely from failed availability on a particular pair in a branching region.

## Account

Use \(T=T_0+T_1\) and let \(e_i\) include all depth and charged deletions, counting their incidences once. At a node on the subtree joining the real leaves, each off-subtree direction contains a formal leaf and these directions are disjoint over all such nodes. Thus the total number of these extra directions over both the removed two-real-direction central nodes and the charged central nodes is at most \(p_i\). The number of removed two-real-direction centers is at most \(p_i\). This gives
\[
\begin{split}
  e_i&\le20(T_i+p_i)/R+3p_i+B_i,\qquad p_{i+1}\le5(e_i+p_i),\\
  e_0&\le20T/R+B_0,\qquad p_1\le100T/R+5B_0,\\
  e_1&\le321T/R+16B_0+B_1,\qquad p_2\le2105T/R+105B_0+5B_1 .
\end{split}
\]
All surviving paths between true leaves use the required short distances and actual intervals. In a surviving active block containing a real contact of the current base the mandatory contact is still accessible, since its leaf is adjacent to that block. The gate argument and the three-power contradiction therefore apply. At the last stage
\[
 T_2\le 2 e_2\le40(T_2+p_2)/R+6p_2+2B_2
       \quad\Longrightarrow\quad T_2\le7p_2+3B_2 .
\]
Drop all those last regions. The counts of surviving links and marks, with no width deletion, satisfy
\[
            m\ge T/2-500T/R-18B,\qquad z\le2+20000T/R+850B .
\]
Here \(m\ge T/2-e_0-e_1\) by the forest count, and \(z\le2+5(e_0+p_0)+5(e_1+p_1)+T_2\).

The master graph remains the physical X with **only retained** nonbare chains collapsed for topology. A charged central block can contain more than one contact. Its incidences are all marked on deletion. In the master-graph cut argument a cut entirely inside such a block cannot enclose a retained link end away from the base. Indeed every exit of the block still reaches a real contact outside the block, or is a contact itself, or reaches its inherited boundary label in the child case. Its interior had no selected child material. The rest of the cut proof requires no short distances on the removed parts. If the original base has only two vertices every exterior tree has only two actual contacts and is a chain. Each such chain is necessarily charged by the adjacency test, and the estimate follows immediately.

The estimate \(m\le596z\) from the whole-circuit-width comparison now gives
\[
               (1/2-11920500/R)T\le1192+506618 B .
\]
If B is zero, all losses vanish by integrality as before, and the two-mark contradiction applies. Otherwise \(B\ge2\), and the displayed bound gives \(T\le 1\,400\,000 B\). Since \(T_2\le14735T/R+735B\), the second bound follows too.

When all ordinary singletons used in this construction pass, no missing-chain charge is needed. With \(A=10^6(2R+2)\), \(G>AL\), and \(D=\lceil G/A\rceil-1\), the result gives a positive fraction of real direction incidences on blocks having a genuine pair of exits at distance at least \(G/A\). A direction count does not assert disjointness or a positive proportion of distinct site names.
