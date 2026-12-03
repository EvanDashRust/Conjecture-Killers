# Independent-set reductions in a smallest unrestricted counterexample

The proof in `../structural/2026-11-28_independent_expansion.md` works in a finite simple graph G of least order among all counterexamples. Among ties take one of minimum size, so that structural results requiring edge minimality also apply. Whenever a pair of reductions creates another smaller cubic dyadic-free graph, this is also a smaller unrestricted counterexample. The cubic case separately uses least order among cubic counterexamples.

Each reduction only passes to a graph whose uniform dyadic subdivision occurs in its predecessor. Such embeddings compose because branch vertices are excluded from all edge interiors. A repeated pair of endpoints gives a 4-cycle in the predecessor, lifting at every scale. The inequality in the unit-syndrome termination uses the original order N throughout, since the disjoint row and column sets together use no more than N vertices. In the balanced two-deficit case with parts of size s, the codimension-two case requiring recursion uses s−2 columns, s rows, and creates new parts of size ((s−2)+2)/3=s/3. The recursion therefore decreases even though the allowed subdivision exponent increases. The small cases s=2 and s=3 and each deficit partition modulo 3 in the cited proof check out.

For an independent set I of size at least two, let h(I) be the minimum size of a subset T of I so that every external vertex has at most three neighbors in I\T. Write N(I) for the ordinary neighborhood. Then

    |N(I)| + h(I) ≥ |I| + 3.

Indeed, if I\T contains two or more vertices, choose any three neighbors of each. Each row then has degree at most three, so the codimension-two argument gives that its used rows outnumber its columns by at least three. Otherwise h(I)≥|I|−1, and the combined neighbors of two members of I number at least five since a 4-cycle is forbidden. This establishes the inequality for every independent I. The simpler sufficient cost upper bound is h(I)≤Σ_r (|N(r)∩I|−3)_+.

In a vertex- and edge-minimal unrestricted counterexample, no two high-degree vertices are adjacent, and each cubic vertex has a cubic neighbor, hence at most two high neighbors. This is [Ducoffe–Dumitru Lemma 3.2](https://arxiv.org/html/2609.28594v1). The exact cost above can be calculated by an ordinary capacitated matching. Let U be the external vertices with d_I(r)>3 and put k_r=d_I(r)−3. On U use one edge for every vertex of I neighboring two members of U, and define ν_k as the maximum number of edges selectable with at most k_r incidences at each r. Then

    h(I) = Σ_{r∈U} k_r − ν_k.

Each of the k_r required deletions can be charged to a different deleted neighbor of r. The columns charged twice give a matching with capacities k_r, since each such column touches at most two rows in U. This proves the lower bound. Conversely, delete the columns of any maximum capacitated matching, and for each row fill the deficit using unused neighbors. A row with positive remaining demand has at least that many unused neighbors. The number of deletions is at most the claimed bound, with any incidental extra coverage helping. For a graph with maximum degree four, all k_r are one, and ν_k is its usual matching number.

For a bipartite graph of maximum degree four in this minimal class, take the entire color class of size m+d as I. Suppose this class has a degree-four vertices and the other class of size m has b degree-four vertices. Degree counting gives b=a+3d. Write M_b,M_a for the auxiliary graphs on the degree-four vertices from each class. Then

    b−ν(M_b) ≥ d+3,      a−ν(M_a) ≥ 3−d.

In particular balanced sides with a=b≤2 are impossible, and if a=b=3 then no pair of high vertices has a common neighbor. These are restrictions on a least unrestricted counterexample. They do not establish the conjecture for a whole noncubic family, since the descent from this family can be cubic and nonbipartite.

## Three odd-cycle deletions cannot suffice

In any cubic graph a bipartition with a and b within-part edges and class sizes n and m satisfies 3(n−m)=2(a−b), hence a≡b (mod 3). Set a≤b. When a+b≤3, the pairs allowed are (0,0), (1,1) and (0,3). Omit the at most 2a endpoints of same-class edges in the first part. Every remaining vertex has all three neighbors across, in a set of size at most m. The cost m−n+2a=(4a+2b)/3 is at most two for every allowed pair. This contradicts the codimension-two lemma in a least cubic counterexample (whose order exceeds 48, so at least two columns remain). Thus deleting three or fewer edges cannot make this graph bipartite. The same conclusion holds for deletion of at most three vertices: sequentially color deleted vertices back into any 2-coloring of the remaining graph, putting each opposite a majority of its previously colored neighbors. At most one monochromatic edge is charged to each vertex, as the maximum degree is three.
