# Two linked clusters at bounded longest-path ratio and degeneracy

31 December 2026 UTC. Finite graph argument. The starting point is the cluster splitting in [Julia Chuzhoy, Improved Bounds for the Excluded Grid Theorem, Theorem 6.3 and §7](https://arxiv.org/pdf/1602.02629). That statement assumes bounded **maximum** degree and keeps additional prescribed terminal subsets. Here we need only two large well-linked sets facing one another, with no prescribed subsets. We use vertex separations throughout, a longest-path bound to control the initial boundary size, and low **internal** degree at only one step. We give the proof since replacing the degree parameter in the cited result by degeneracy without a new argument would be unjustified.

## 1. Statement and terminology

Fix \(a,C>0\) and a nonnegative integer d. For sufficiently large n, let G be any d-degenerate graph with maximum simple path length at most \(Cn\) and treewidth at least \(an\). Then there are disjoint vertex sets X,Y and a matching of \(\Omega_{a,C,d}(n)\) edges between them such that the respective tip sets are node-well-linked in \(G[X]\) and \(G[Y]\). In particular their pairings are actually aligned by the edges of the matching. Graph order and maximum degree are unrestricted.

A separation \((P,Q)\) consists of two vertex subsets covering the current graph, with no edge between their open sides \(P-Q,Q-P\). Its order is \(|P\cap Q|\). For a site set T call c a separation bound when, in every such separation,
\[
               \min\{|T\cap P|,|T\cap Q|\}\le c|P\cap Q|.         \tag{1}
\]
We use **closed** sides in (1). It is hereditary on T at fixed graph. In particular (1) with \(c=1\) implies node-well-linkedness. Indeed a cut of order less than k separating two disjoint k-sets would make a separation with both closed sides carrying at least k terminals. This assertion includes cuts at the terminals themselves. Use vertex Menger.

### Getting a large set with a fixed bound

We recall the elementary reduction. If some T of order m has no cut of size less than \(\epsilon m\) leaving every component with at most \(2m/3\) of T, then a subset \(T'\) of size at least \(m/2\) has some fixed separation bound depending only on \(\epsilon\). Otherwise repeatedly split a current set W larger than \(m/2\) using a separation violating (1) at a sufficiently large constant c. Partition W by the two open sides, setting aside all separator sites. These sites are added to a common cut. Keep splitting either part above \(m/2\). At each split the smaller open side has more than \((c-1)\) times the separator size, and no terminal is charged to a smaller side twice. Test always in the original graph, even after previous payments. The total cut is at most \(m/(c-1)\) and all final components have at most \(m/2\) surviving terminals, a contradiction.

Take \(m=\lfloor an/2\rfloor\) and \(\epsilon=1/10\). In a graph with treewidth at least \(an\) there must be an m-set missing such a small balanced cut. Otherwise construct a tree decomposition with bags of size at most \(m+m/10\). In a subproblem with a prescribed boundary of size at most m, pad that boundary to m sites arbitrarily or use the entire subproblem as one bag if smaller. Balance the padded set using the asserted cut, restricted to the current graph, which is allowed since a cut of the whole graph also balances these sites in a subgraph. Put the padded set and the separator together in one bag. For each component after deleting the separator use as child problem the component with the separator restored, and as boundary the old padded sites there and the separator. This has size at most \(2m/3+m/10\). Each child has strictly fewer vertices, since it misses at least one padded site. The child root bags contain their required boundaries. The bags cover every edge and the appearances of each vertex are connected. This contradicts the width lower bound.

Thus choose a set T of size \(t=\Theta(n)\) with a fixed bound c in G, \(c\ge1\). Pass to a spanning subgraph H edge-minimal subject to this same bound. Degeneracy and the path upper bound persist. All intermediate subgraphs below are induced **in H**, which may have isolated sites. At the end adding back edges within either side can only help connectivity.

## 2. Finding a small but internally linked boundary

For any vertex subset S write
\[
   \Gamma(S)=(S\cap T)\ \cup\
         \{v\in S:\text{v has an H-neighbor outside S}\}.
\]
For \(U\subset S\) all sites of \(\Gamma(S)\cap U\) belong to \(\Gamma(U)\). For a separation of \(H[S]\) with open sides A,B and separator Z,
\[
  \Gamma(A\cup Z)\subseteq(\Gamma(S)\cap(A\cup Z))\cup Z.
\]
Set \(c_0=\max(100,c)\) and choose a fixed \(\rho>0\) so small that \((c+1)\rho<1/100\). We will obtain Y with
\[
       \rho t/4\le |\Gamma(Y)|\le\rho t,
       \qquad \Gamma(Y)\text{ has a fixed separation bound in }H[Y].       \tag{2}
\]

Start at an inclusion-minimal \(S_0\) with \(|\Gamma(S_0)|\ge\rho t/4\) and bound \(c_0\) there. The entire graph qualifies. Its boundary count is \(O_{a,C,c}(t)\) by an ordinary search. In any graph of longest path length p and a set of g sites with bound \(c_0\), run depth-first search until half the designated sites have been seen. The stack has size at most \(p+1\) and separates finished from unseen sites. Thus \(\lfloor g/2\rfloor\le(c_0+1)(p+1)\). This is where the path bound controls even an enormous initial cluster.

Consider any subsequent \(S\subseteq S_0\) carrying \(g=|\Gamma(S)|>\rho t\) sites. There is a separation of \(H[S]\) with both open sides containing at least \(g/5\) of them and with order at most \(g/10\). Here is the proof.

If no such separation exists, delete **one vertex of degree at most d within \(H[S]\)**, which exists by degeneracy. Begin with the remaining U. Its current boundary has size at most \(g+d\). While \(\Gamma(U)\) fails (1) in \(H[U]\) at \(c_0\), split at a violating separation of order w and keep the larger open side by current boundary count, together with the separator. The smaller open side loses more than \((c_0-1)w\) boundary sites and the retained side gains at most w new ones. Thus the total separator cost is at most \((g+d)/(c_0-2)\), and the total number of boundary sites ever added beyond the old ones is at most \(d+(g+d)/(c_0-2)\). These estimates include a possible zero-order step since it loses a positive number of boundary sites.

The original \(\Gamma(S)\) count retained in U cannot drop below \(g/2\). At a first such crossing the new U still has at least \(g/4\) of the immediately preceding boundary by the larger-side rule. At least
\[
                  g/4-d-2(g+d)/(c_0-2)-1>g/5
\]
of the original boundary are in U even after excluding the initial deletion and the union of all separators. Outside U at least \(g/2\) original boundary sites have been lost, of which at most \(1+(g+d)/(c_0-2)\) are on that union of cuts. The initial deletion and the separators together separate these two sets in \(H[S]\), at cost below \(g/10\), impossible. The initial one-site deletion alone could not have made this crossing for large g. Therefore the final U is a **proper** subset of \(S_0\) with at least \(\rho t/4\) boundary sites and with bound \(c_0\), contrary to minimality. This proves the asserted separation.

### Retaining linkedness after a minimum balanced separation

Suppose now \(\Gamma(S)\) has bound h in \(H[S]\). Use a minimum-order separation with the two open \(g/5\) tests, writing Z for the separator and A,B for the open sides, A carrying at least as much boundary as B. Write \(z=|Z|\le g/10\). Use \(U=A\cup Z\) next. Its new boundary size lies between \(0.45g\) and \(0.9g\). We claim its bound is at most \(\max(110,2h+2)\).

Consider an internal separation in U with separator W, \(w=|W|\), and open sides P,Q. If \(w\ge g/100\) the claim is immediate. Otherwise arrange that \(A\cap P\) carries at most as much original boundary as \(A\cap Q\). Then \(A\cap Q\) carries at least \((0.45g-w)/2>g/5\). The two sides \(A\cap Q\) and \(B\cup P\) are separated in \(H[S]\) by
\[
                         W\cup(Z\cap Q).
\]
They still meet both balance tests, so \(z\le w+|Z\cap Q|\), hence \(|Z\cap P|\le w\). The subset \(A\cap P\) is separated from the rest in \(H[S]\) by \(W\cup(Z\cap P)\), of size at most \(2w\). Since \(A\cap P\) carries at most half of the original boundary, (1) implies \(|\Gamma(S)\cap A\cap P|\le2hw\). Now the new boundary in \(P\cup W\) has size at most \(2hw+w+w\), proving the claim on closed sides.

Repeat at U until its boundary size is at most \(\rho t\). The number of steps is bounded in terms of the fixed constants by the initial DFS bound and the contraction factor \(0.9\). The last lower bound \(0.45g\) keeps the final size at least \(\rho t/4\), and a constant separation bound \(h_*\) remains. This proves (2). The constants here need not be efficient.

## 3. The internal boundary reaches the exterior terminals

Write \(\Gamma=\Gamma(Y)\), \(g=|\Gamma|\). There is no separation \((A,B)\) of H of order \(z<g/(10h_*)\) with \(T\subseteq B\) and \(|(A-B)\cap\Gamma|\ge g/2\).

Suppose otherwise, choosing the open side \(M=A-B\) inclusion-minimal among these possibilities. There is an edge e with both ends in M. If not, \(\lfloor g/4\rfloor\) sites of \(\Gamma\cap M\) would be an independent set with all their neighbors in the separator, contradicting (1) at \(h_*\) in \(H[Y]\). By edge-minimality of H, removing e gives a separation \((P,Q)\) of order r violating (1) for T at c. The two ends x,y of e are in opposite open sides, say \(x\in P-Q,\ y\in Q-P\). Both miss T. Hence \((P,Q\cup\{x\})\) is a separation of H of order \(r+1\) with the same closed T counts as before.

For two graph separations, the opposite corners obtained by intersection on the first side and union on the second, and conversely, are separations. The sum of their orders equals the sum of the original orders by the identity \(|P\cap Q|=|P|+|Q|-|V(H)|\). Apply this to the restored separation and \((A,B)\). The corner with first side \(P\cup A\) has second side \((Q\cup\{x\})\cap B\). Its two closed T counts are at least the old ones in P and Q, since all of T is in B. Thus its order is at least \(r+1\) by (1) for H and the strict violation at r. The opposite corner with first side \(P\cap A\) therefore has order at most z. Its second side contains T and its open first side is strictly inside M. By minimality this open first side contains fewer than \(g/2\) of \(\Gamma\). Its second closed side thus contains more than \(g/2\), so the first closed side contains at most \(h_* z\) by (1) restricted to \(H[Y]\).

Reverse the roles and restore the other separation by including y in P. This bounds \(|Q\cap A\cap\Gamma|\) by the same \(h_* z\). The two first closed corners together cover A. This gives \(|\Gamma\cap M|\le2h_*z<g/2\), a contradiction.

### Keeping exterior linked terminals and finding the matching

Put \(X=V(H)-Y\). The set \(T-X\) has at most \(g\le\rho t\) sites. Some subset \(T_X\subset T\cap X\) of linear order has fixed separation bound \(c_X\) in \(H[X]\). Indeed, if there were a cut of size at most \(\rho t\) balancing \(T\cap X\) at two thirds there, adding all of \(\Gamma\) separates the exterior components also in H. For large t the remaining exterior demand exceeds \(0.9t\) and no exterior component has more than \(2t/3\). Combine components to get two sides of at least \(t/5\) each. Take a single component of that size if possible and otherwise accumulate to that size. A separator of size at most \(2\rho t\) is impossible by (1) for T. Use the elementary extraction of §1 in the exterior.

There are linearly many vertex-disjoint paths from \(\Gamma\) to \(T_X\) in H. Otherwise a cut of \(o(t)\) sites separating them exists on a subsequence. On its side containing \(\Gamma\) the T count is \(o(t)\) by (1), since the opposite side contains all of \(T_X\). Add the T sites on the first side to the cut. This gives precisely the forbidden separation of this section, since \(g=\Theta(t)\). This contradiction also gives a fixed positive proportional count by subsequence. Stop each disjoint path from \(T_X\) at its first Y hit. That last site belongs to \(\Gamma\), and the last edges form a matching across X,Y.

Its Y tips have bound \(h_*\) in \(H[Y]\) by restriction. Its X tips have bound \(c_X+2\) in \(H[X]\). To see this, each X tip has its own path to a different \(T_X\) site inside X, possibly trivial, and these paths are disjoint. In a separation of order w at most w paths are hit. All other tips are on the same open side as their assigned terminal. Thus the smaller closed-side estimate transfers, even allowing the extra w slack indicated here.

## 4. Common thinning of the matched tips

Here is a simultaneous argument without any degree bound. Suppose each of two equal N-site lists has a fixed common bound h on its respective graph, the lists in bijection. For N sufficiently large they have corresponding sublists of order at least \(N/(20h)\), both with bound one on their own graphs.

On either side call a separation small on its first side if the first closed side contains fewer than \(N/2\) original list sites. Require a selected set U to have at most the order of the separation on every such first side. Start empty. At size \(s\le N/(10h)\), the obstruction to adding a new list site is containment in a tight first side, one where its present U count is exactly the order. Each tight side has order at most s and contains at most hs original list sites. All these tight first sides together contain at most hs such sites. Indeed the intersection and union corners of two tight sides still have fewer than \(N/2\) original sites on their first sides since \(2hs<N/2\). The U counts and orders have equal sums across these corner operations. The U bounds on the two new first sides must therefore both be equalities. Thus the union is again a tight first side, and finite iteration proves the bound.

Avoid all such names on the two sides, together with those already chosen, at total cost at most \(2hs+s<N\). Select one corresponding pair and continue. For either final sublist U the imposed condition implies (1) at one. Indeed for a separator of order below \(|U|\), (1) on the old list puts fewer than \(N/2\) sites on some closed side, and there the imposed bound applies. Larger orders are automatic. This proves the assertion and, applied to the matching of §3, the theorem of §1.

All arguments used only the indicated degree and simple-path hypotheses together with the elementary axioms on vertex separations and Menger's theorem. No passage from edge capacities to vertex capacities by an unbounded degree factor is needed.

[Finite controls](check_two_linked_clusters.py) and [output](check_two_linked_clusters.txt) cover the separation corners, the edge-removal restoration, tight unions, small minimal graphs and sampled integer budgets. They do not formalize the asymptotic selection proof.
