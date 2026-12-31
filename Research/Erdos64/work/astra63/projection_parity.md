# Pair selection and parity in the rounded-demand comparison

31 December 2026 UTC. This uses the forest of actual two-edge links in [Vivian 657](https://github.com/EvanDashRust/Conjecture-Killers/blob/c079da41/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-657.md). The comparison is [the first violation](rounded_demand.md) of \(c(G)\ge3\), where \(c(G)=2n-m-o/2\). No density bound here is applied to an ordinary opening or to the unrestricted order minimum.

## 1. A cut obstruction at the high even sites

Use G of minimum order P, then minimum size, in that comparison. Write O for the o odd vertices, X for the x odd-odd edges, F for the forest on O with a link for each bivalent, and k for its number of components including isolates. Let H be the set of high even sites, \(h=|H|\), and
\[
             z_A=\sum_{v\in A}(d_G(v)-4)/2,\qquad z=z_H
                        \qquad(A\subseteq H).
\]
We prove the following necessary conditions, in particular excluding the simultaneous smallness of k, z and x:
\[
        x\ge2,\qquad 6k+10z+6x\ge o+10,\qquad
        m\le \frac{29n}{16}-\frac{75}{32}.                    \tag{1}
\]
Choose one pair of neighbors of each vertex of H to give a new link on O. Write \(\beta\) for the least number of even sites obtainable on O with these links and all of F. For disjoint \(A,B\subseteq H\) take components of the incidence graph of \(H-(A\cup B)\) with O, including isolated O sites. Count by \(q(A,B)\) those components where the total number of **incidences from B and endpoints of X** at the O sites is odd. Then
\[
 \boxed{\quad o/2-2k-2z-x+4\ \le\ \beta
       =\max_{A\cap B=\varnothing}
            \big(q(A,B)-2|A|-2z_A-2|B|\big) .\quad}              \tag{2}
\]

## 2. Graph comparisons

The first violation has \(c(G)=2\), no adjacent even sites and at least two bivalents. It has \(o\ge4\) by square exclusion at those bivalents. F has no cycle: deleting the bivalents on such a cycle keeps the old degree parities and decreases size twice as fast as order, leaving \(c=2\) at a smaller order. The number of bivalents is \(o-k\). The degree sums give
\[
               h=3o/4-1-z-x/2,\qquad
                      4n=11o-4k-4-4z-2x .                    \tag{3}
\]

In fact **no single edge deletion can make G bipartite**. Suppose J is bipartite, obtained by removing zero or one edge. We have \(c(J)\le4\). If the removed edge is not odd-odd then \(c(J)\le3\). To see the general obstruction without a degree assumption on that removed edge, use the following observation for bipartite J on P sites with \(c(J)\le4\).

If it has leaves or isolates, prune them. The value c does not increase. A nonempty cyclic core survives since \(P\ge6\), and at order at least seven a forest already has \(c>4\). At order six, a bipartite square-free graph with six sites and at most one edge removed from G would need a cycle as well, since \(m=2P-2-o/2\ge P+1\) at \(P\ge6\). For a smaller surviving core at least three bivalents exist by \(c\ge3\); two in the same part can be joined, decreasing c by two and producing only odd new cycles. This is impossible below P.

If J already has minimum degree at least two, there is a bivalent v. Indeed \(c=2\) if no edge was removed, and otherwise \(c\ge3\) by edge minimality. Some site in the opposite part is not adjacent to v, since otherwise another site in v's part would share at least two neighbors with v. Such another site exists by minimum degree two. Identify v with this opposite nonneighbor. There is no common neighbor, and the even degree of v makes c decrease by two. Every new cycle has odd length, since it opens to a path between opposite parts. Again this is impossible below P. In particular \(x\ge2\), since removing X leaves a bipartite graph.

Now project onto O by the choices defining \(\beta\). Square exclusion gives a simple graph. Every projected simple cycle lifts with doubled length through distinct even sites, since at **each** we chose only one pair. The projection is dyadic-free and has order between four and \(P-1\). With \(o-k+h\) edges and \(o-\beta\) odd sites, it has c at least three. By (3) this is exactly the first inequality of (2).

## 3. Calculating the best simultaneous choice

Here is the exact calculation by [the Tutte–Berge formula](https://www.cs.mcgill.ca/~ytamit/files/proof-tutte-berge.pdf#page=1). Use one port for each H-to-O incidence. For each \(i\in O\) make a clique of its ports, adding one dummy to that clique when \(1+\deg_F(i)\) is odd. Empty groups can be omitted. For each \(v\in H\) make \(d_G(v)-2\) new independent vertices, called selectors, each adjacent to all the ports of v. Use no other edges.

A maximum matching can be taken to cover every selector. If one is exposed, a port at that v not paired to a selector exists. Exchange its matching edge for the selector incidence, or extend the matching if that port is free. These adjustments never expose a covered selector. Exactly two ports at v are left for the O cliques. They give its chosen pair in the projection. Each clique leaves one exposed vertex exactly when its remaining order is odd, equivalently when the final projected degree at that O site is even. Thus \(\beta\) equals the minimum number of exposed vertices in this auxiliary matching problem.

Maximize the number of odd components after deleting a set W minus \(|W|\), and among maximizers minimize \(|W|\). Restoring any deleted vertex with neighbors in at most two surviving components cannot decrease the objective: at most one odd component is lost net, even when joining two odd components.

* No dummy is deleted because its surviving clique is connected when nonempty.
* At each v, if some selector survives then every selector survives. A missing selector would see at most the one component containing the remaining ports of v.
* If some port at v survives, any other port there can see only its O clique and at most one further component through the selectors at v. Thus no port there is deleted.

Consequently W deletes all selectors at some sites A, all ports at disjoint sites B, and nothing else. The selectors left at B are isolated and count \(d_G(v)-2\) odd components per such v. The net costs after subtracting \(|W|\) are therefore \(2|A|+2z_A+2|B|\).

In a remaining incidence component the intact sites of H contribute \(2d_G(v)-2\) vertices apiece, an even number. The other contributions modulo two are the dummies and the port incidences at A. Their total is the parity of endpoints of X and incidences from B in that component. Indeed for \(i\in O\),
\[
     1+\deg_F(i)+\deg_A(i)
       \equiv \deg_X(i)+\deg_B(i)+\deg_{H-(A\cup B)}(i)\pmod2 .
\]
The final term sums to an even number on each component. An empty O clique with no dummy makes no odd contribution. This proves the formula by Tutte–Berge; every indicated choice of A,B also realizes the displayed objective. Here a parity statement at an O vertex uses **all** original incidences of that vertex.

## 4. Consequences

Take a maximizing pair and write \(j=|A|+|B|\). The incidences defining q give
\[
               \beta\le2x+2j+2z.                                \tag{4}
\]
For another bound let a nontrivial component of the remaining incidence graph use t sites of O and l high even sites of total excess e, measured as in §1. It has \(4l+2e\) edges, since every incidence to O survives there. As an actual subgraph, it is smaller than G (the bivalents are absent) and has order at least five. Hence
\[
                     3\le c\le 2t-2l-2e,\qquad t-1\ge l+e.
\]
Summing gives a bound on **all** components, including isolated sites, of \(o-(h-j)-(z-z_A-z_B)\). Therefore
\[
         \beta\le o-h-z-j-z_A+z_B
                   \le o/4+1+x/2-j+z.                           \tag{5}
\]
Eliminating j in (4),(5) gives
\[
                    \frac32\beta\le o/4+1+3x/2+2z .
\]
With (2), \(6k+10z+6x\ge o+10\). In particular \(4k+4z+2x\ge(o+10)/3\). Substitute into (3) to obtain \(12n\le32o-22\), hence the last part of (1) by \(m=2n-2-o/2\).

The stronger information is (2): whenever the right side of its lower bound is large, one actual cut of the high even sites has to create many odd components *after paying* for those sites. The proof supplies no contradiction if a sufficiently large odd-odd edge set or many components of F already make that lower bound small.

The [finite tests](check_projection_parity.py) and [receipt](check_projection_parity.txt) compare the objective with literal simultaneous pair choices and check the numerical implications. These are controls for the matching reduction. They do not establish existence or nonexistence of the proposed minimum.
