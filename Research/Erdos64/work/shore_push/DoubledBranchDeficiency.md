# The deficiency of a physical two-step comparison in a cubic graph

Let a comparison be a finite graph represented by distinct physical branch vertices \(X\) and by two-edge paths with pairwise distinct interior sites outside \(X\), in a finite simple cubic host \(G\). Let \(q\) be the sum over branch sites of three minus the represented degree. A simple cycle of length \(d\) in the comparison lifts to one simple physical cycle of length \(2d\). This notion includes suppressing the tree leaves in a coherent decycling partition, and any enlarged or changed branch set that still uses private two-edge paths. The coherence theorem guarantees a partition with one tree and at most one edge outside it. [Nedela, Seifrtová and Škoviera](https://doi.org/10.1016/j.disc.2024.114039)

Let \(A\) be the adjacency matrix over \(\mathbb F_2\). In an exact comparison \(A1_X\) is the parity vector of the targets of the \(q\) unused branch incidences. Indeed every used middle site receives exactly two used incidences, and all other sites receive none. In particular its Hamming weight is at most \(q\). Each original edge with both ends in \(X\) already costs two lost incidences.

For an arbitrary nonempty \(X\), the minimum possible total omitted degree when no lower bound is imposed on individual comparison degrees is

$$
 2|E(G[X])|+\big|\{v\notin X:\ |N(v)\cap X|\ {\rm is\ odd}\}\big|.
$$

For each nonbranch site retain any largest even subset of its incidences to \(X\). It has size zero or two, and different middles are private. Square-freeness makes the resulting comparison simple. In particular a nonempty *independent* kernel support is exactly a physical completely cubic comparison in a square-free host. A nonempty independent inverse preimage of one coordinate vector gives a genuine one-defect comparison. Its two copies joined by a single edge at the deficient sites form a simple cubic graph. This completion has strictly smaller order than \(G\): an independent set in a cubic graph has size at most half the order, and equality forces every edge across the two sides. In the equality case the preimage would have syndrome equal to the whole complementary side, not a single site. A cycle in the bridge completion is confined to one copy and lifts exactly. The same strict order bound in the zero-defect case is immediate without doubling the comparison's order. For a square-free cubic bipartite graph one of the two alternatives always works: use a kernel vector supported in one color if the square biadjacency matrix is singular, and otherwise use a one-column inverse in the opposite color. Scope is a descent from the given host to a smaller graph, conditional on the indicated physical criterion.

## Reproducible finite obstruction

The graph in [the certificate](doubled_branch_control.json) has 256 sites. Its edges are the cycle \(0,1,\ldots,255,0\) and the listed perfect matching. The [checker](doubled_branch_control.py) verifies simplicity, cubicity, girth at least 9, and absence of nontrivial edge cuts of size at most three. Such a cut would meet the Hamiltonian cycle twice and its smaller side would be a cyclic interval. Every interval of size \(2,\ldots,128\) has boundary at least four. The Hamiltonian cycle itself is a physical dyadic.

The binary adjacency has rank 256. For every syndrome of weight 1, 2 or 3 compute its unique preimage. After discarding supports of size below three (a simple comparison of minimum degree two needs at least three sites), the minimum numbers of *Hamiltonian* edges internal to the preimage are respectively 34, 21 and 16. The only discarded syndromes are the 256 neighborhood vectors of the singletons. The zero syndrome has only the empty preimage. Thus there is no private two-step simple comparison of minimum degree at least two and total deficiency at most three anywhere in this graph. This conclusion quantifies over all its coherent partitions and over every possible choice of extra branch sites.

Replay with \(\texttt{python work/shore_push/doubled_branch_control.py}\). Generation uses \(\texttt{--generate}\) with first successful seed 1, but the replay uses no randomness and multiplies every computed inverse column by the original adjacency before using it.

## A linear deficit for every branch set, at arbitrarily large fixed girth

There exists an absolute \(\epsilon>0\) such that for every fixed \(g\) there are arbitrarily large cyclically 4-edge-connected simple cubic graphs of girth greater than \(g\) where *every nonempty* private two-step comparison has \(q>\epsilon |X|\). These hosts can simultaneously be required to contain a physical cycle of any fixed dyadic length \(D>g\). The proof uses the cubic configuration model on even \(n\), where stubs are uniformly perfectly paired.

Write \(x=|X|\), \(u=3x-q\) for the chosen incidences from branch sites, and \(m=u/2\) for the number of intermediate vertices; an odd \(u\) is impossible. The expected number of choices having these data is at most

$$
 {n!\over x!m!(n-x-m)!}{3x\choose q}3^m\,u!\,
 {(3n-2u-1)!!\over(3n-1)!!}.
$$

Choose the two disjoint vertex sets, the \(q\) omitted stubs of \(X\), the two stubs at each middle, and the bijection between the two sets of \(u\) remaining participating stubs. Pair the others freely. No individual degree assumption on \(X\) is needed.

At \(q=0\), put \(\lambda=x/n\le2/5\). Stirling's formula gives the exponential rate

$$
 f(\lambda)=\tfrac12\lambda\log\lambda+\tfrac32\lambda\log2
 -(1-\tfrac52\lambda)\log(1-\tfrac52\lambda)
 +\tfrac32(1-2\lambda)\log(1-2\lambda).
$$

It is strictly negative for \(0<\lambda\le2/5\). Indeed for \(t=\lambda/(1-2\lambda)\),
\(2f'(\lambda)=\log(8t(1-t/2)^5)\). The quantity in this logarithm is unimodal with maximum at \(t=1/3\), and is below one at \(t=1/2\). Thus all its stationary points for \(f\) satisfy \(\lambda<1/4\). At one of those points

$$
 f=f-\lambda f'=\tfrac32\log(1-2\lambda)-\log(1-\tfrac52\lambda)<0.
$$

For \(0<\lambda\le1/4\) this last strict inequality follows on squaring from \(1-23\lambda/4+8\lambda^2>0\). Near zero the \(\lambda\log\lambda/2\) term dominates. Past the last stationary point the function decreases, and its value at \(2/5\) is negative. For any fixed \(\alpha>0\), the full expected-count rate is a continuous function of \((\lambda,q/n)\) on its feasible compact domain, with \(0\log0=0\); the Stirling errors are uniformly \(O(\log n/n)\). Thus on \(\lambda\ge\alpha\) a sufficiently small positive \(\epsilon\) keeps the rate strictly negative uniformly for \(0\le q\le\epsilon x\), also accounting for the small possible expansion of the feasible endpoint beyond \(2/5\). The polynomial number of \((x,q)\) choices does not affect this conclusion.

For small \(x\), the subgraph comprising the \(v=x+m\) selected sites and the \(u\) used edges has \(u/v=(6-2q/x)/(5-q/x)>1.1\) for \(q/x\le1/10\). With probability tending to one no set of \(v\le3\alpha n\) sites has \(h=\lceil1.1v\rceil\) internal edges, for sufficiently small fixed \(\alpha\). To see this, mark \(2h\) of the \(3v\) stubs, pair them, and use the uniform pairing probability. The union bound is at most

$$
 {n\choose v}{3v\choose 2h}(2h-1)!!\,(3n-2h)^{-h}
 \ \le\ [C(v/n)^{0.1}]^v
$$

with an absolute constant \(C\); impossible \(2h>3v\) terms vanish. Choose \(3\alpha\) so the bracket is at most \(1/2\), then sum, using convergence to zero for each fixed \(v\) and a geometric tail. This finishes the uniform linear-deficit statement with probability tending to one.

To obtain the advertised primitive controls, take a fixed girth cutoff at least five. The counts of fixed short cycles of each length in the configuration model, including loops and double edges, are asymptotically independent Poisson variables with positive finite means. Thus simplicity, girth greater than the cutoff, and a \(D\)-cycle have joint probability bounded below, for a chosen fixed \(D\) larger than the cutoff. Equivalently one can include the desired dyadic above both the requested girth and five; for a smaller prescribed \(D>g\), enforce girth only through \(g\), and use triangle-freeness whenever \(D\ge4\). [Bollobás's pairing theorem, stated in Wormald, Theorem 2.6](https://users.monash.edu/~nwormald/papers/regsurvey.pdf#page=8)

Cuts of size at most three with smaller side \(v\ge5\) and \(v\le3\alpha n\) contradict the same small-set sparsity, since the internal edge count is at least \((3v-3)/2>1.1v\). Sizes 2, 3 and 4 also have boundary at least four in a simple triangle-free cubic graph, by counting internal edges. For \(3\alpha n\le v\le n/2\), summing over subsets of size \(v=\lambda n\) and at most three crossing stubs gives exponential rate \(-\frac12[-\lambda\log\lambda-(1-\lambda)\log(1-\lambda)]<0\) uniformly. Indeed split the pairing into its two internal pairings and the bounded number of cross pairs; their choices have only a polynomial prefactor. This also excludes disconnected components. These high-probability conditions preserve the positive-probability short-cycle requirements. Consequently even a sublinear total deficiency in a private exact-doubling comparison cannot follow from coherence, cyclic connectivity and exclusion of any fixed initial segment of dyadic lengths.

An independent zero-defect family is available in every girth. Take the finite-dimensional associative algebra over \(\mathbb F_2\) with noncommuting variables \(x,y,z\), missing every monomial having adjacent equal letters and every monomial longer than \(L\). Its positive-degree ideal \(I\) is nilpotent. The subgroup of the finite 2-group \(1+I\) generated by \(1+x,1+y,1+z\) has three distinct involutory generators and no nontrivial reduced relation of length at most \(L\): the top-degree monomial of such a product survives. Its cubic Cayley graph has girth \(>L\) and cyclic connectivity equal to its girth. Adjacency acts on the binary group algebra as right multiplication by the sum of the three generators, a unit since its augmentation is one. For completeness the augmentation ideal of the group algebra of a finite 2-group is nilpotent: quotient by a central involution \(z_0\), use induction in the smaller group algebra, and lift through the square-zero ideal generated by \(1+z_0\). The binary adjacency is nonsingular, precluding a cubic two-step comparison. Two generator colors themselves give a simple dyadic cycle, the Cayley cycle of the dihedral subgroup of the two involutions. [Nedela and Škoviera on cubic vertex-transitive graphs](https://dml.cz/bitstream/handle/10338.dmlcz/132921/MathSlov_45-1995-5_3.pdf)

The obstruction concerns an exact physical private subdivision. Turn-dependent routes that interact only in mutually exclusive traversals, or routes with different lengths on different edges, require separate arguments. The host graphs in both constructions contain dyadic cycles.
