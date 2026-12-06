# A packing bound around a marked root

Let J be a finite simple triangle-free graph, let r have m neighbors, and suppose that every neighbor of r has degree at least three. In the following argument selected distance-two sites must also have degree at least three. We assume J has no C4 or C8. Then J has at least 1+4m sites. More precisely the argument works whenever one can select two such sites at every neighbor of r. Consequently in a finite simple triangle-free graph G of minimum degree at least three with designated edge rw and d=deg(r), the implication

    |V(G)| < 4d-3 implies G-rw contains a simple C4 or C8

holds. Without a deleted edge the bound is 1+4d. Every assertion here is about ordinary physical cycles. A cycle produced need not pass through r.

Here is the counting proof. In J put S=N(r). This is independent and every site outside S and r sees at most one member of S, by the square exclusion. Select two distinct sites for each member of S, calling the union A and the other sites outside S and r B. The two sites at a label u in S are twins. They are nonadjacent and have no common neighbor other than u, by the triangle and square exclusions. Each selected site has at least two neighbors in A union B. Any true four-edge path in that induced graph whose two ends are selected must have equally labelled ends: different labels close it through r to a simple octagon.

Call a selected site active if it has a neighbor in A. If twins b,x are both active, choose A-neighbors a,y respectively. The sites a,b,x,y are distinct, since b,x cannot have an additional common neighbor. The cycle r-label(a)-a-b-label(b)-x-y-label(y)-r rules out different labels on a,y. No site in A union B can have two A-neighbors of the same label, by the square exclusion. Thus each of b,x has exactly one A-neighbor, and its other incidences include at least one edge to B.

Distribute one unit from each z in B. If z has only one A-neighbor give it the full unit; if it has two give each half; if it has none give nothing. If z has three or more, give half to each active A-neighbor, if any. This last rule fits a unit. Otherwise choose three distinct active neighbors p_i of z and an A-neighbor h_i of each p_i. The h_i are distinct by square exclusion, and none is a p_j by triangle exclusion. Paths h_i,p_i,z,p_j,h_j would force all three h_i to have the same label, whereas a label has two sites.

An inactive p in A receives at least one unit in total. It has at least two B-neighbors. If all have at most two A-neighbors this is immediate. Otherwise choose one B-neighbor z with at least three A-neighbors. Every other B-neighbor y of p must have p as its sole A-neighbor. Indeed if b is another A-neighbor of y, the four-edge paths a,z,p,y,b for every other A-neighbor a of z force all such a to have the same label as b. Their ends are distinct by square exclusion, and two neighbors of z cannot share a label. Hence y contributes an entire unit. Both active sites of a twin pair receive at least half each from their B-neighbors by the preceding rules. A pair with an inactive site already receives one. Therefore |B|>=m, giving |V(J)|=1+m+2m+|B|>=1+4m.

Apply this to J=G-rw. Here m=d-1; w cannot be one of the selected sites since that would make a triangle in G. The other selected sites retain their original degrees. The proof does not require an upper bound on any degree, a carving hypothesis, or minimality. It extends the marked-root short-cycle range of [Vivian’s checkpoint](../../Vivian_Research_Checkpoint.md) for d>=4. It leaves the case of a root of small relative degree, including the cubic class. Status: written counting proof, no Lean claim.

## The active pairs sharpen the coefficient

Write p, q, u for the numbers of labels with two, one, and zero active selected sites, respectively, so m=p+q+u. Let D consist of the 2p sites in doubly active labels. The earlier proof shows that the two neighbors in A of each double label form a different double label. They have unique neighbors back, so the double labels are paired by a fixed-point-free involution. The induced edges between their sites are disjoint, and no other selected site meets D. Restoring both labels gives a six-cycle for each such pair of labels.

Every B-site meets at most one site of D. If z met two sites a,b, they could not share a label (square) or be adjacent (triangle). Their unique A-neighbors a',b' are distinct, and have different labels by the involution. Then a',a,z,b,b' is a physical four-edge path with differently labelled ends. Since each site of D requires a B-neighbor, h=|B| is at least 2p.

The q singly active sites induce a graph of minimum degree one. A simple four-edge path in it would have to have twins as its ends, which is impossible since each has an inactive twin. It has no cycles: lengths three and four are excluded, and a longer cycle contains a four-edge path. Each component is a tree of diameter at most three, hence a star or a double star and at least half of its vertices are leaves (including both vertices of a single edge). Each such leaf has a B-neighbor and receives at least half a unit in the distribution above. All 2p double-active sites receive at least half each, and all q+2u inactive sites at least one. Thus h >= p+5q/4+2u. Taking eight ninths of this inequality and one ninth of h >= 2p gives 9h >= 10p+10q+16u >= 10m. In particular

    9(|V(J)|-1) >= 37m.

For the marked-edge consequence substitute m=d-1. The component description concerns the selected distance-two sites only. Any additional sites at a neighbor with degree greater than three belong to B. In the cubic-neighbor case all sites at distance two are selected. The bound uses no information about the distances between distinct B-sites.

## Disjoint private payments

Independent review strengthens the preceding estimate. A B-site z cannot meet two active sites x,y. Choose their active neighbors x',y'. A triangle or square excludes identifications among the four sites. The four-edge path x',x,z,y,y' forces x',y' to be twins. Those twins are double-active and their unique active neighbors x,y must themselves be twins. Distinct twins cannot share the B-neighbor z. Hence a unit claimed from a B-neighbor by a site in D or a singly active leaf cannot be claimed by another active site. Counting distinct such B-sites gives h >= 2p+q/2. Its weighted combination with the credit bound, with respective weights 1/7 and 6/7, yields

    7h >= 8p+8q+12u,       7(|V(J)|-1) >= 29m.

This conclusion applies for arbitrarily many neighbors and with no width assumption. The proof through this bound has had an independent mathematical check.

