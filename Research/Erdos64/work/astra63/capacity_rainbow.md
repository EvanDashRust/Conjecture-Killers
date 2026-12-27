# Tight capacity with subcubic branches

This consolidates the binary cases of [three bipartizing edges](https://github.com/EvanDashRust/Conjecture-Killers/blob/44748a3f513f69bc74d1970479f7d0352e53efd3/Research/Erdos64/work/structural/2026-11-29_three_bipartizing_edges.md) into a single quotient, with no inverse or singular case split. The strict inequality includes arbitrary middle degrees subject only to a suitable trim. It is used to handle the zero-high case of [the simultaneous star test](capacity_stars.md).

Let G be finite simple dyadic-free of order m, with no smaller unrestricted counterexample. Any dyadic-free comparison graph of order at most m has the same no-smaller-witness property for its own order. Hence [weighted capacity](linear_pocket.md) and its [free branch license](capacity_stars.md#physical-license-for-a-free-branch) apply throughout the following argument.

Take disjoint sets of a branches and c middles in G and any physical incidences between them. Suppose \(a\ge2\). If **some** trimming of the middle degrees to at most three leaves all branch degrees at most three, preserving each middle's degree up to that cap, then
\[
                           m_2+2m_{\ge3}\le 2a-3.             \tag{1}
\]
Indeed suppose equality holds in the former bound \(2a-2\). After that trimming discard all middles with fewer than two contacts, updating c. Every branch has degree at least two. Otherwise deleting a branch of degree at most one reduces the weighted count by at most one and violates the old bound. Let l count bivalent branches. Then
\[
                   m_2=6-2l,\quad m_3=a+l-4,\quad c=a+2-l .
\]
These follow from \(2m_2+3m_3=3a-l\). In particular \(0\le l\le3\). At least one branch is cubic. Otherwise \(a=l\in\{2,3\}\), and in either case two middles share two branches, a physical square.

Work in \(\mathbb F_2^c\) modulo the incidence vectors of **only the cubic branches**. These vectors are independent. A dependence selects cubic branches hitting each middle zero or twice, giving the forbidden projection. The quotient has dimension \(c-(a-l)=2\). Use the images of the c coordinate vectors to color the middles.

No color is zero. Otherwise a selection of cubic branches has odd count at just the corresponding middle, and discarding one selected incidence there gives an impossible projection with at most one bivalent. A bivalent branch cannot meet two equal colors, since its incidence vector would be a sum of cubic ones and selecting that branch too would give an even system with only one bivalent. Thus every cubic branch sees the three different nonzero colors, and every bivalent sees two different ones.

Write \(k_i\) for the number of bivalent middles of color i, and \(r_i\) for the number of bivalent branches missing i. For any two colors i,j, keep their middle sites as the new vertices. Each old branch seeing both contributes one edge joining its unique i,j contacts. Different edges use different physical branches as their private middles. A duplicate gives a physical square. The resulting graph is bipartite and dyadic-free by exact doubling, and it has at least one edge by the cubic branch above. Its total truncated deficit is
\[
                         k_i+k_j+r_i+r_j .                   \tag{2}
\]
A middle loses one incidence for each neighboring bivalent branch missing the other color. Counts in (2) therefore remain exact even when such a loss hits an already deficient vertex.

Every dyadic-free bipartite graph of order at most m with at least one edge must have total deficit at least four. Indeed if the part orders are x,y and the respective total deficits are u,v, apply weighted capacity in both directions. The two left sides are at least \(2x-u,2y-v\), since a middle of degree zero contributes zero rather than minus one. Adding the inequalities gives the result. This step is another exact physical descent, with its own private middle roles and order check.

Summing (2) over all three pairs gives \(2(m_2+l)=12-2l\). Thus \(l>0\) is impossible. For \(l=0\) all three pairs must be tight and \(k_i=2\) for every i. Every projected graph in (2) then has exactly two bivalents on each side and all other sites cubic. The two orientations are tight by summing their inequalities, contradicting the already proved \(l>0\) case on such a graph. This is a finite argument with one further application, with no recursive assumption of (1) at l zero. It proves (1).

In particular no bipartite graph of minimum degree two and total deficit four in G can have one side entirely subcubic. Each side must then have at least one vertex of degree at least four. The conclusion applies to arbitrary bipartite subgraphs, not just to the exterior of a specific one-defect root.
