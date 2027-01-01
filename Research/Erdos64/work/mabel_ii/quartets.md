# Exactly how many triples can be prescribed

1 January 2027 UTC. Finite strengthening of the [Lovász start](path_packing.md#the-prescribed-edge-fact). We count triples first and then pack *prescriptions*. For a separate theorem that pays for the outside edges use [integral cycle packing](transversal.md).

## 1. All individual triples

Let F be m edges in a finite simple 3-connected graph G. A triple is admissible if some **one** simple cycle contains it. By [Yu and Zickfeld, Lemma 2.1](https://yu.math.gatech.edu/Papers/hajos6.pdf#page=4) for independent edges, and by deleting a common endpoint for two adjacent edges as in the cited start, the only inadmissible triples are stars and three-edge cuts. A nonstar three-edge cut must have distinct endpoints. Thus the exact number of obstructions is
\[
                \sum_v\binom{d_F(v)}3+
           \#\{\text{three-edge cuts in F with both shores nonsingleton}\}.
\]

For \(m\ge3\), the total number of **cuts** in F is at most
\[
              B(m)=\begin{cases}
                   m-2,&3\mid m,\\
                   m-3,&3\nmid m .
                   \end{cases}                                 \tag{1}
\]
Both cases are attained even when F is a perfect matching in a simple cubic 3-connected graph. In particular a matching has at least \(\binom m3-B(m)\) admissible triples. For a specified pair of independent edges at most one third edge is forbidden by a cut. For four matching edges at least three triples work.

### The cuts

Contract the connected components after deleting F. Drop loops, retaining parallel edges, to get a connected graph J with s nonloop edges. If more than one vertex survives, J is 3-edge-connected. Its three-edge cuts correspond exactly to the cuts being counted. We give the induction since the two shores need not remain large in this quotient.

Two cuts of size three cannot cross with all four corners nonempty. Write the corners cyclically as \(A,B,C,D\), the shores defining the cuts as \(A\cup B,B\cup C\). The sum of the two cut sizes is \(|\partial A|+|\partial C|+2e(B,D)=6\), and similarly interchanging the opposite pairs. Thus both diagonals vanish and each corner has cut size three. The four side multiplicities alternate, and the cut of \(A\cup B\) is even, a contradiction.

Let b count the cuts of J. We claim \(s-2-b\ge0\), with equality possible only when \(3\mid s\). If some cut has both shores nonsingleton, contract each shore in turn and drop loops. These two smaller graphs have sizes \(s_1+s_2=s+3\), and remain 3-edge-connected. Every other cut survives in exactly one of the two, by the noncrossing assertion, and the chosen one survives in both. Conversely their cuts lift. Thus \(b=b_1+b_2-1\) and \(s-2-b\) adds exactly. The equality condition is preserved since \(3\mid s_1,s_2\) implies \(3\mid s\).

In the base case of two vertices the only possible cut of size three uses all three edges. Otherwise, with all cuts trivial, b is the number of degree-three vertices. At \(s>6\), \(b\le2s/3<s-2\). At \(s\le6\) and at least three vertices, one has either three vertices and \(s=5,6\), or four and \(s=6\). At \(s=5\) the degree sum permits at most two degree-three vertices. This proves the claim. If \(s<m\) the stronger bound \(b\le m-3\) holds directly, also covering a one-vertex quotient with no cuts.

### Sharpness

For \(m=3j\), start with three parallel edges on two vertices and repeatedly replace a cubic vertex by a triangle, one old incidence at each corner. This operation adds three edges and three cuts. Indeed the old three-edge boundary now has a triangle on that side, the three new singletons are available, and the cut induction proves equality. It preserves 3-edge-connectivity since either the triangle is intact in a proposed cut of size at most two, or two triangle edges cross, leaving all old incidences uncut. The rest is connected after deleting the former cubic vertex by edge connectivity, so the latter is impossible. For \(m=3j+2\), start instead with a triangle of side multiplicities \(1,2,2\), of degrees \(3,3,4\), with exactly two cuts, and perform the same cubic replacements.

To realize either J in a simple cubic host, replace each vertex of J by a cycle of its degree, with one incidence of J at each site. Take all connecting edges as F. This is a perfect matching and the desired quotient is J. The host is simple. Deleting at most one site per expanded cycle loses at most two connecting edges, leaving the pieces connected. For two deletions on one cycle use the connectivity of J minus that vertex. Its degree is at most four, so two remaining components would require at least six edges to the deleted vertex. Each surviving site of the affected cycle can still use its own external link.

For \(m=3j+1\) expand one vertex of the cubic realization for \(3j\) into a triangle, and keep its former matching incidence at one corner. Match the other two corners by their common edge. The operation preserves 3-connectivity by the triangle argument of [the capped ladder](obstructions.md#1-a-matching-of-rungs-can-have-zero-lp-value-in-an-opened-atom). The new matching edge is a loop in the quotient since the other two triangle edges still join the three corners. All previous cuts persist. This attains (1).

## 2. Packing prescriptions with arbitrary degrees

Write \(D=\max_v d_F(v)\). For \(m\ge4\), the maximum number of disjoint admissible triples as **subsets of F** is exactly
\[
                     \min(\lfloor m/3\rfloor,m-D).              \tag{2}
\]
The fractional optimum for this triple hypergraph is
\[
                     \min(m/3,m-D)                             \tag{3}
\]
except at \(m=4\) with a forbidden cut and no forbidden star, when it is one. An edge here has unit capacity only as a **prescribed** edge. The witnessing cycles can use other designated edges or the same outside edge. These optima must not be substituted into a cycle LP with those extra capacities.

### Integer proof

No admissible triple lies entirely at a maximum star. If \(m-D<q=\lfloor m/3\rfloor\), give each nonstar edge two separate star edges. There are enough, and every resulting triple is admissible by adjacency. For the other case we first take \(m=3q\), \(D\le2q\). At \(q=2\) and \(D=4\) use two pairs from that star. At \(D=3\), prescribe two star edges and one chosen outside edge. The remaining triple consists of the other two outside edges and one of the three star edges. With the two outside edges fixed, at most one of the three possibilities is a cut and at most one is a star by simplicity. Thus both triples can be made admissible. At \(D\le2\) the ten partitions of six into triples cannot all be obstructed by at most four cuts.

For \(q\ge3\), at most one vertex has degree above \(2q-2\), unless \(q=3\) and two have degree five. Indeed two degrees sum to at most \(3q+1\). In the exception take their common edge and one more from each star. Both degrees drop to at most four and all others were at most two since the union of the two stars was all nine. With just one high vertex take two of its edges and one other. With none take any admissible triple, available by the quartet bound. The induction applies to the remainder.

If \(m=3q+1\) or \(3q+2\) and \(q\ge2\), at most one degree exceeds \(2q\), by the same degree sum. Drop the one or two excess edges from this star first, then any others necessary to reach \(3q\). The hypothesis \(m-D\ge q\) guarantees that the number of needed deletions suffices. For \(q=1\) simply take an admissible triple when not all edges meet a single site. This proves (2).

### Fractional proof

Large stars with \(m-D<m/3\) can use the same assignment of two star edges to each other edge. At \(3\mid m\) the integer argument suffices. If \(m=3q+r,\ r\in\{1,2\},\ q\ge2,\ D\le2q\), average the integer solutions on all \(3q\)-subsets and multiply by \(m/(3q)\), giving exact saturation.

The extra case \(m=3q+2,\ D=2q+1,\ q\ge1\) has \(q+1\) outside edges. Choose one admissible triple with one star and two outside edges, available as in the \(D=3\) argument above, and give it weight \(1/3\). Pay the remaining star capacities in pairs. Their total is exactly twice the remaining outside capacity, and no one exceeds half their total. To realize these fractional pairs, arrange the residual star capacities in successive intervals of one circle of that total length and pair antipodal points. No positive-measure self-pair occurs. Use one half-circle as the parameter and assign its length in successive intervals of the residual outside capacities. Each triple so prescribed is admissible.

At \(m=5,\ D\le2\) at most two triples are forbidden. View triples as complements of pairs. A five-cycle of pairs avoiding the at most two forbidden pairs exists since of the twelve unoriented five-cycles in the complete graph each pair occupies six, and any two pairs occur together in at least one. Give the five complement triples weight \(1/3\) each. Finally at \(m=4,\ D\le2\), if there is a forbidden cut the other triples all require the opposite fourth edge. Otherwise give all four triples weight \(1/3\). This proves (3).
