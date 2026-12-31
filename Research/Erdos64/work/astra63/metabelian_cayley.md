# A sharp bound of 32 for metabelian Cayley graphs

31 December 2026 UTC. Computer-assisted finite argument with independent integer certificates. No assumption on order, minimality, girth or maximum degree. All conclusions about counterexamples concern particular families. The unrestricted conjecture remains separate.

**Prior work.** [Andy Casafranca, 29 November 2026](https://doi.org/10.5281/zenodo.24641531) and [InfinitySpeed, 12 December 2026](https://doi.org/10.5281/zenodo.25130231) already report the sharp bound of 32 for metabelian Cayley graphs, with additional refinements. Casafranca also reports a result for solvable groups of derived length at most three. The two deposited abstracts were located after the calculation below. Their separate certificates have not been replayed here. This note gives an independent argument and local certificates.

**Theorem.** Every simple undirected Cayley graph of degree at least three on a metabelian group has a simple cycle of length 4, 8, 16 or 32. The bound is sharp even for finite connected cubic graphs. The proof of the upper bound works also for infinite groups.

Here metabelian means that the group has a normal abelian subgroup with abelian quotient, equivalently that its commutator subgroup is abelian. For context, [Burkhart, Theorem 1.1 and Corollary 1.4](https://arxiv.org/abs/2611.05060) prove Erdős–Gyárfás for finite odd-order groups and finite nilpotent groups. The lemma on lifting figure eights in that paper uses odd order. The following proof allows arbitrary torsion in an abelian voltage group, and uses no external theorem about Cayley graphs.

## 1. A finite list of local obstructions

Take a loopless multigraph B, with one orientation chosen per edge and an arbitrary label \(w_e\) in an abelian group A. The ordinary voltage lift has vertices \((v,h)\) and for each edge \(e:u\to v\) joins \((u,h)\) to \((v,h+w_e)\) for every h. A backward step subtracts \(w_e\). Require simplicity of the lift, so parallel edges cannot have coincident endpoints on any sheet. Connectivity and generation are unnecessary.

For \(d\ge2\) let \(P_d\) be two d-cycles with corresponding sites joined by single edges. Use a pair of parallel edges for a 2-cycle. Let \(M_d\) be the like construction on two rows of d vertices, with the closing edges going to the opposite row instead of their own. In particular \(M_2=K_4\). Write \(L_d\) for the open ladder with d rungs and rails of length \(d-1\), with no closing edges.

**Local lemma.** If B contains any of the following subgraphs, the lift contains one of the four required simple cycles.

* Three parallel edges, or a two-edge path with both edges doubled.
* \(K_4,\ P_2,\ P_3,\ P_4,\ M_3,\ M_4,\ L_5\).
* The graph on \(0,\ldots,6\) with edges at distances one and two, or the graph on \(0,\ldots,7\) with edges at distances one and four. Here distance means absolute difference of the indices.

All these are genuine subgraphs, without any edge subdivision. In particular the lemma covers every \(P_d,M_d\) for \(d\ge2\) by the open ladder at the larger values.

### Certificate for the local lemma

Use [the certificate file](abelian_circuit_witnesses.json) and [the independent replay](check_abelian_circuits.py). For a signed directed walk W, \(v(W)\) is the integer vector of forward counts minus backward counts in the listed edge orientations. Its voltage is \(\sum_e v(W)_e w_e\). Every relation in the certificate is an exact integer linear combination. No rank or finite-field inference is used.

At each node of a finite tree we know that a list of prior vectors evaluates to zero. The list starts empty. The node has a cyclically nonbacktracking closed walk W in the base, together with integer coefficients expressing \(v(W)\) as a linear combination of just those prior vectors. Hence it lifts to a closed walk from any starting sheet above its first vertex.

Consider all pairs of positions \(0\le i<j<|W|\) with the same base vertex. A repeated physical vertex implies that the segment between those positions evaluates to zero. Normalize the segment vector to have first nonzero entry positive. The verifier checks a child for every distinct such vector, adding that one relation on descent. There are no identically zero segment vectors at a node. If no pair repeats physically the walk lifts to a simple cycle of the required length, or is a two-edge closed walk using distinct edge labels, impossible by simplicity. Inducting up the tree proves the lemma. A positive-length segment can visit a base site many times. Only equality of actual sheets constitutes a collision.

The verifier checks the edge list of every named base independently up to edge ordering and orientations, then each closed walk, its length, lack of immediate reversals including at the cyclic join, coefficient identity and full list of collision branches. Edges of equal endpoints are separately indexed. [The receipt](check_abelian_circuits.txt) counts 621 nodes. The [search program](find_abelian_circuits.py) is optional. It found pairs of paths meeting in a quotient of a free abelian voltage group under known relations. No trust in its search, row reduction or choice of path pair is needed for replay.

## 2. Abelian base directions

The local argument proves a stronger covering statement. Form a base on an abelian group B using any of the following translation-invariant directions.

* A single matching joins b to \(b+t\) for a fixed nonzero element t of order two. Each undirected edge is taken once.
* A pair direction adds one edge from b to \(b+t\) for each b, ignoring orientation afterward, for a fixed nonzero t. At order two this gives two parallel edges between each such pair. Otherwise it gives the ordinary undirected direction with steps \(t,-t\).

Different directions may give parallel edges. Suppose the degree is at least three, counting multiplicity. Every simple voltage lift by any abelian group has a cycle of length 4, 8, 16 or 32.

If there are three matching directions, use just those. Three equal shifts give the triple edge. Two equal shifts and a third different one give \(P_2\) on the four sites in the subgroup of the two distinct shifts. Three distinct shifts span a binary space of dimension two or three. Its graph is respectively \(K_4\) or \(P_4\), the cube.

Otherwise choose a pair direction x and one other direction y. If \(y\notin\langle x\rangle\), the rows \(\langle x\rangle\) and \(y+\langle x\rangle\) are disjoint. Matching corresponding vertices by the y direction gives \(P_d\) at finite order \(d=\operatorname{ord}(x)\), or an \(L_5\) when the order is infinite. When y is a matching and \(y\in\langle x\rangle\), x has even order \(2d\) and y is its half-turn. For \(d=1\) there are three parallel edges. For \(d\ge2\) the two half-rows give \(M_d\).

Suppose that y too is a pair direction. The same argument after exchanging x,y leaves only \(\langle x\rangle=\langle y\rangle\). If \(y=\pm x\), take three consecutive sites with both edges doubled, or use the parallel edges when x has order two. Otherwise the common subgroup is finite cyclic of order d, and we can write \(y=t x\), reversing y if necessary, with \(2\le t\le d/2\) and \(\gcd(t,d)=1\). The following subgraphs use ordinary indices in that cyclic group.

* For \(t\ge5\), use the two rows \(0,\ldots,4\) and \(t,\ldots,t+4\), obtaining \(L_5\).
* For \(t=4\), use the eight-site graph of distances one and four.
* For \(t=3\), use \(0,\ldots,4\). The sites 1 and 3 have the three common neighbors 0, 2, 4, giving \(K_{2,3}\). It lies here as the graph on five sites at distances one and three. For this base, contract the three private two-edge paths formally to three parallel edges, adding each path's two oriented voltages. If the parallel lift has coincident edges, the original lift already has a square. Otherwise doubling a lifted cycle on three parallel edges gives a real cycle on the five-site graph. The triple-edge certificate uses only lengths 2, 4, 8 and 16, by the receipt, so after doubling the limit is still 32. Each two-edge incidence has a unique middle site in its lift and the three projected middle roles are distinct.
* For \(t=2\), d is odd. At five sites the base is complete, containing \(K_4\), and at seven or more sites we have the seven-site graph of distances one and two.

These cover all possibilities.

## 3. Metabelian groups

Take an inverse-closed generating set S of size at least three, without the identity, and write right generators multiplicatively. Fix \(A\lhd G\) abelian with abelian quotient. If all chosen generators are in A then the resulting group is abelian. Two generators that are neither equal nor inverse give a square by commutation.

If \(y\in S\cap A\) and \(x\in S\setminus A\), write \(z=xyx^{-1}\). Then \(z,y\) commute. When \(z=y^{\pm1}\), the four steps x, y, \(x^{-1}\), \(z^{-1}\) give a square. Otherwise take
\[
                     x\,y\,x^{-1}\,y\,x\,y^{-1}\,x^{-1}\,y^{-1}.
\]
This is a simple octagon. Its sites in A are \(1,z,zy,y\), and the sites in \(Ax\), after deleting their final x by right multiplication, are the same four. They are distinct by the exclusions, and the two cosets are disjoint.

In the remaining case all generators have nonzero images in the abelian quotient B. Use its cosets as base vertices. Pick one representative \(s_b\) for each coset and identify its sites as \(h s_b\), \(h\in A\). Right multiplication by a generator x updates h by adding
\[
                         s_b x s_{b+\bar x}^{-1}\in A
\]
in additive notation on A. Reversing an edge negates this element. Each involutory generator gives a matching direction in §2. Each distinct inverse pair gives a pair direction, including when its image is involutory. In that last case the two base edges represent distinct perfect matchings because the original generator is different from its inverse. Distinct generators with coincident images still use their true separate physical edges. The lift is simple by the ordinary Cayley definition, and §2 proves the theorem.

## 4. Sharpness

On triples \((a,i,f)\in\mathbb Z/65\times\mathbb Z/12\times\mathbb Z/2\) take the semidirect product
\[
           (a,i,f)(b,j,g)=(a+(-1)^f43^i b,\ i+j,\ f+g).
\]
Indeed 43 is a unit modulo 65 with \(43^{12}\equiv1\pmod{65}\). The first factor is normal abelian and the quotient is abelian. Use generators \(x=(0,1,0), x^{-1}, y=(1,0,1)\). This gives a simple cubic Cayley graph. It is connected since \(xyx^{-1}y=(42,0,0)\) generates the first factor and the generator images span the quotient.

The [direct checker](check_metabelian_sharpness.py) builds all 1,560 actual sites. By left translations every cycle length has a representative through the identity. The checker enumerates all simple paths from there of at most fifteen steps, testing adjacency back to the identity. Through length sixteen the only simple cycles have lengths 12 and 14. It also constructs a simple 32-cycle explicitly and checks its edges and vertices. The [receipt](check_metabelian_sharpness.txt) contains its full vertex list. Thus this model avoids the first three tests but is **not** a counterexample to Erdős–Gyárfás.

For verification with Python 3.10 or later, use `python -B check_abelian_circuits.py` and `python -B check_metabelian_sharpness.py` with assertions enabled. Both use only the standard library. These are finite checks supporting the written argument, without proof-assistant certification.

### Separate replay

The [Node.js replay](audit_metabelian.js) uses BigInt running prefixes and differences between earlier visits to the same base point, with all repeated collision tests retained until their vectors agree. It checks the 621-node tree against the required multigraph edge sets. Independently it recomputes the graph by group multiplication and tests pairs of simple paths of lengths 2, 4 and 8 from the identity for a common endpoint with disjoint interiors. Such a pair is exactly a simple cycle of twice that length through the identity. It also checks the 32-cycle recorded by the Python verifier. Run with Node 22 or later and compare to [its output](audit_metabelian.txt). The finite certificate is the same in both replays.
