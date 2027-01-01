# Guarded path packing by finite backward induction

1 January 2027 UTC. This transfers [the finite circumference input](radial_uniform_power.md) to all disjoint paths in a two-connected test. It is the local step for [the arbitrary-order result](radial_uniform_all.md). It uses no supremum over bad exponents, no assumption of a growing universal comparison minimum and no global linear-omission theorem. The original geometric proofs of [cycle packing](../../astra63/polynomial_cycle_packing.md), [path cuts](../../astra63/path_packing_cuts.md), [block projection](../../astra63/block_path_power.md) and [path packing](../../astra63/block_path_packing.md) are the dependencies here.

## 1. Finite class and result

Work with a hereditary class of simple dyadic-free graphs. Assume these uniform inputs within the class.

1. There is no one-defect subgraph. On ordinary two-connected blocks with two bivalent contacts and full other sites use the unit, cardinality and charged slope tests of [the local chain calculation](radial_uniform_all.md#2-a-chain-interval-with-one-block-of-error).
2. On each connected graph of order v with z sites below degree three and each pair of distinct terminals of distance d, some true integer interval of terminal prices has signed excess \(E\ge c d-C(z+v^{2/3})\), where excess of \([a,b]\) is \(b-2a\).
3. For every fixed \(0<\epsilon\le1,\ C_0\ge1\) take a fixed power saving in circumference when the graph has at most \(C_0 v^{1-\epsilon}\) vertices below degree three. The exponent and coefficient may depend on both parameters.

For an initial graph of order w with \(w^2<N\) these hypotheses on the class of **all its subgraphs** follow from the cited ordinary inputs, [metric (2)](radial_uniform_metric.md#1-two-finite-metric-conclusions) with one pair and no deleted sites, and [circumference (1)](radial_uniform_power.md#1-uniform-conclusion). The constants are the same at every initial w. There are no new degree comparisons on graphs with artificial edges in this transfer. The conclusion for the abstract class has the same constants regardless of how these finite inputs are obtained.

Write u for the current graph order. Fix \(0<\epsilon,\sigma\le1,\ C_0\ge1\), with low count at most \(C_0 u^{1-\epsilon}\). Then for some fixed \(\eta>0\),

* every packing of vertex-disjoint cycles of length at least \(u^\sigma\) covers \(O(u^{1-\eta})\) sites, without a connectivity assumption,
* in a 2-connected graph the same is true of any packing of vertex-disjoint paths with at least \(u^\sigma\) vertices apiece.

Consequently any \(O(u^{1-\sigma})\) disjoint paths of arbitrary lengths in such a block cover \(O(u^{1-\eta'})\) vertices, by cutting at \(u^{\sigma/2}\). We prove both steps for fixed parameters. A restriction to u sufficiently large below always means a threshold from the preceding uniform coefficients and strict exponent inequalities.

## 2. Cycles with a finite loss allowance

We may take \(0<\sigma<1\). Decrease the low-site exponent to \(\mu=\min(\epsilon,\sigma/100)\). Put \(\tau=\sigma/10\) and list the successive exponents from \(\sigma\), replacing a by \(\min(1,(1+\tau/2)a)\) until reaching one. Prove the cycle statement backwards, at each step for every fixed coefficient \(C_0\) at the same \(\mu\). At one it follows from circumference.

Suppose the next exponent b has already been proved and take a packing at exponent a covering at least \(u^{1-\kappa}\) sites. Choose the positive fixed \(\kappa\) below. Optimize the sum of lengths minus \(M/4\) per cycle, with \(M=\lceil u^a\rceil\) and all cycles of length at least M allowed. The optimizer covers at least three quarters of the former count. If \(\kappa\) is below the known saving at b with coefficient \(C_0\), cycles shorter than \(u^b\) cover at least half of \(u^{1-\kappa}\) sites for large u.

Use [the two connector counts and bit cuts](../../astra63/polynomial_cycle_packing.md#3-small-to-small-connectors). Bins have \(\lfloor M/(400\log u)\rfloor\) sites apart from a final remainder. One random bin per small cycle gives a forest of retained connectors between them, since a circuit uses complementary arcs to save a cycle fee. For connectors to larger cycles, space selected bins on each such cycle with at least two intervening bins. A circuit using r small cycles, \(r\le5\log u\), would remove at most \(2r\lfloor M/(400\log u)\rfloor<M/4\) edges and reduce the count by at least one. Even with multiple bins on one large cycle, the remaining segments with the chosen disjoint paths form actual cycles of length at least M, at most r cycles in all. This is an improvement of a *packing*. The resulting elementary girth count and Menger give a separator S of size
\[
        O(u^{1-a+2(b-a)}\log^3 u)=O(u^{1-\sigma/2})
\]
such that no component off S meets two different small cycles. These tests do not require a degree or order comparison.

Take a dyadic class \([D,2D)\) among the small cycles with h members and \(hD\ge u^{1-2\kappa}\). Use \(q=\max(1,\lfloor h u^{-\tau}\rfloor),\ \pi=q/h\ge u^{-\tau}/2\). Sample a q-subset and keep the **induced** graph on S and the components meeting them. By the two first-moment tests in [the sampling argument](../../astra63/polynomial_cycle_packing.md#6-sampling-the-private-pieces), some sample has order v and low count \(z'\) satisfying
\[
    \pi u^{1-2\kappa}\le qD\le v\le |S|+4\pi u\le 5\pi u,\qquad
                  z'\le |S|+4\pi C_0u^{1-\mu}.
\]
The selected cycles remain intact, and all losses off S are old low sites. Put \(C_1=10(1+C_0)\). Choose
\[
 \kappa<\tfrac1{100}\min(\tau\mu,\eta_b(C_0),\eta_b(C_1),
                                \eta_{\rm circ}(\mu/2,C_1)).
\]
Here \(\eta_b\) denotes the already proved exponent at b. In particular \(v\ge u^{1-\tau-3\kappa}\), \(|S|=o(v^{1-\mu})\), and \(qD\ge vu^{-2\kappa}/5\). For \(q=1\), \(z'\le C_1 v^{1-\mu/2}\) since \(\pi u^{1-\mu}\le(\pi u)^{1-\mu}\) and \(2\kappa< (1-\tau-3\kappa)\mu/2\). The retained cycle contradicts the circumference exponent. For \(q>1\) use \(\pi\le u^{-\tau}\), hence
\[
            \pi u^{1-\mu}\le u^{-\tau\mu+2\kappa}v^{1-\mu}.
\]
Then \(z'\le C_1 v^{1-\mu}\) and \(u^a\ge v^b\) eventually by \(b(1-\tau)<a\). This contradicts the exponent at b. The resulting saving \(\kappa\) at a is fixed. This is a finite induction inside the hereditary class.

## 3. One path in a two-connected graph

Use the order-free projection of [block paths, §2](../../astra63/block_path_power.md#2-local-projection). If P is a simple path, \(b\le2\operatorname{circ}(G)+1\) bags suffice along the shortest bag path between its ends. There are actual subgraphs \(F_i\) of orders \(u_i\), low counts \(z_i\), for which
\[
   \sum u_i=O(u),\quad \sum z_i=O(z+b),\qquad
            |E(P)|\le\tfrac52\sum_i\operatorname{circ}(F_i).
\]
In that projection the path weight assigned to a central skeleton link counts only its assigned physical edges. Each representative of a formal direction lies in the true short window, whose incoming and outgoing omissions are at at most four sites. The ten-cycle path cover is applied on the **original** simple rigid skeleton and each selected cycle is lifted with its positive-weight traversals unchanged. No circumference input is imposed on a skeleton. Panels with a stationary adhesion site keep that actual site.

Take \(\lambda=\min(\epsilon,\eta_{\rm circ}(\epsilon,C_0),1/2)\). Bad windows with \(z_i>u_i^{1-\lambda/2}\) have order sum \(O(u^{1-\lambda/2})\). In the others apply the circumference row at the fixed parameters \((\lambda/2,1)\), with exponent \(\xi\le1\). Concavity gives \(O(b^\xi u^{1-\xi})\). Thus there is a single-path exponent \(\eta_1(\epsilon,C_0)>0\).

We will also use the aggregate form. For a family of \(O(u^{1-\lambda})\) actual blocks of total order \(O(u)\), summed low counts \(O(u^{1-\lambda})\), the sum of the respective single-path maxima is \(O(u^{1-\psi})\), where one can take
\[
               \psi=\min(\lambda/2,\lambda\eta_1(\lambda/2,1)).
\]
Use the same bad-order cut followed by concavity. There is no claim of joint physical feasibility between these separate upper bounds.

## 4. Explicit capacity cuts for equal rows

Let \(0<a<1,\ T=\lceil u^a\rceil\), and \(k\le u/T\) disjoint T-vertex paths (rows). Let \(\eta_c\) be the cycle packing exponent at threshold \(a/2\) from §2. Put
\[
             \chi=\min(a/8,\eta_c/8),\qquad \chi'=\chi/4 .
\]
The following finite versions of the two cuts suffice.

First, m disjoint links between different rows, missing all rows internally, satisfy \(m\le u^{1-\chi}\) for large u. Otherwise \(D=\lfloor m/(10k)\rfloor\gg u^{a-\chi}\). Thin greedily to endpoint spacings D, retaining at least \(m/(4D)\ge5k/2\) links. The multigraph on rows has maximum degree \(\le1+T/D\). Remove vertex-disjoint simple circuits, parallel pairs allowed, until what remains is a forest. At least a constant times \(kD/T\) rows were used by the degree bound. Lifting uses each row interval once, producing disjoint genuine cycles of length at least D with total length
\[
                  \Omega(kD^2/T)=\Omega(m^2/(kT))
                                         =\Omega(u^{1-2\chi}).
\]
This contradicts \(\eta_c>2\chi\). Binary Menger cuts as in [the first separation](../../astra63/path_packing_cuts.md#2-first-separation) therefore give a set S of size \(O(u^{1-\chi}\log(2u))\) with every component off S meeting at most one row. Write \(A_i\) for the union of components meeting row i.

Next use the [single network with a local and global copy per label](../../astra63/path_packing_cuts.md#4-one-flow-with-local-and-global-copies-of-the-labels). Each ordinary vertex and each row-label copy has capacity one, each global S label has capacity T. A flow of size above \(u^{1-\chi'}\) gives this many disjoint physical starts, private outside S, at most one per row-label pair and at most T endings at a label. Drop the at most \(|S|\) contacts to the source's own row. A random half of the rows keeps a fixed fraction with starts there and labels off all kept rows. Write m for the number kept and again take \(D=\lfloor m/(10k)\rfloor\). Keep alternating D-bands on each chosen row so at least half its contacts remain. Each band is a color of multiplicity at most D.

The [local-color lemma](../../astra63/path_packing_cuts.md#3-local-colors) gives disjoint cycles in this simple bipartite graph until at most \(Dk+|S|\le m/5\) records remain. Its proof uses only a finite alternating-path argument on an auxiliary graph, with no one-defect test on that graph. At least \(\Omega(m/T)\) rows are used since each visited row and each visited label cost at most T edges. The cycles lift through distinct bands and **one visit** per used label. Their lengths are at least D and the sum is \(\Omega(mD/T)=\Omega(u^{1-2\chi'})\), again impossible. Thus the minimum cut gives \(H\subset S,\ X_i\subset A_i,\ Y_i\subset S\), allowing equality of sets, with
\[
             T|H|+\sum_i(|X_i|+|Y_i|)\le u^{1-\chi'} .             \tag{3}
\]
Each component of \(G[A_i-X_i]\) meeting row i sees only itself and \(H\cup X_i\cup Y_i\), by the source of the uncut network. Neither bit separation nor this cut assumes that G remains 2-connected after any deletion.

## 5. Paying all nonshared visits in sampled subgraphs

Assume G is 2-connected. Consider genuine sampled subgraphs \(F_j\), order sum \(O(u)\), marked sites \(Z_j\) including every missing G incidence, original low site present and path end in the sample. Require all sites common to samples to be marked in each. Suppose
\[
                \sum_j |Z_j|=O(u^{1-\lambda}),\qquad 0<\lambda\le\epsilon.
\]
Use a disjoint collection of nontrivial paths, each assigned to just one sample. Only components containing a path matter.

In each incidence tree on block centers and real sites keep the minimal subtree spanning its marks. Every block center occurs, since an omitted leaf side would be unmarked and full except at one attachment. This contradicts 2-connectivity of G by using the other marked end outside that side, or directly the one-defect test on the full side and its sole attachment after pruning a leaf attachment. Leaves are real marked sites. Split at marks, real branching sites and all retained real neighbors of branching centers. By the sum of branching degrees this leaves \(O(\sum |Z_j|)\) chains of degree-two centers, with private full interiors. Branching blocks have total low count \(O(\sum|Z_j|)\) by their retained degrees. Each path projects to the unique incidence-tree path of its ends and uses every visited chain from end to end. It cannot make an excursion returning to a sole attachment.

Call a center shared when at least two paths use its block. A shared center must branch. If k paths were assigned across the samples, the total number of visits to shared centers is at most \(2k\). Indeed the path versus shared-center incidence graph is a forest. A cycle would give a nonempty closed trail using edge-disjoint subpaths of the original block forest, since an incidence-edge use requires visiting its real site. These are the [actual visit rules](../../astra63/block_path_packing.md#2-accounting-inside-an-actual-subgraph).

Unshared branching blocks are paid by §3, as are all one-block chain regions, counting bridges directly. The remaining chain regions can share only ends even across samples, because their internal real sites are unmarked. They cannot share an edge between their ends, since a direct edge between the two ends of a multi-block chain would cross an internal articulation. Each has an exterior bypass in G. Two internally disjoint paths between its ends exist by 2-connectivity, and any one visiting its interior must follow it across a designated internal articulation. Thus at least one avoids it entirely.

For each such region R write \(p_R\) for its maximum price and \(U_R\) for one or the largest single nonbridge block price there, whichever is larger. Every one of those blocks is strictly in the local class and has its two contacts bivalent. Use [the direct chain interpolation](radial_uniform_all.md#2-a-chain-interval-with-one-block-of-error) to get \(c p_R\le (E_R)_++C U_R\). The sum of \(U_R\) is \(O(u^{1-\psi})\) by §3, using one attaining block per region. Apply [the finite common forest](radial_uniform_all.md#3-a-common-forest-with-a-load-cutoff) with all actual exterior bypasses and no load cutoff, since all subgraphs in this graph satisfy row 2 of §1. Thus
\[
                  \sum_R (E_R)_+
                    \ll z+(u^2 h)^{1/3}=O(u^{1-\lambda/3}),
\]
where \(h=O(u^{1-\lambda})\) is the region count. This proof replaces the global linear-omission call in [the sampled charge](../../astra63/block_path_packing.md#3-a-family-of-sampled-graphs). There is no application of a packing theorem on these sampled components in order to prove the packing theorem itself. The sum of all nonshared visits costs \(O(u^{1-\psi_0})\) with \(\psi_0=\min(\psi,\lambda/3)\).

## 6. Path descent with a finite list of exponents

Start at \(\sigma\), replacing a by \(b=(1+\sigma/8)a\) until reaching \(4/5\) or larger. For \(a\ge4/5\) prove the statement directly. Otherwise suppose the statement at b has already been proved for **every** fixed positive low-count exponent and coefficient. At the current a take the cycle and cut constants of §4 computed just for this a and the current low-count constants. Put \(\lambda=\min(\epsilon,\chi',a/2)\), and take \(\psi_0\) of §5. Choose
\[
      0<\kappa<\tfrac1{100}\min\{\psi_0,\lambda,a^2,
                                      a\eta_b(\lambda/2,1)\},
\]
omitting the last entry at \(a\ge4/5\). These choices are finite before the graph is given. If \(a\ge1\), §3 already suffices.

Suppose a packing with each path of at least \(u^a\) sites covers at least \(u^{1-\kappa}\) sites. Subdivide to T-rows, discarding final short remainders, keeping at least half. Thus \(u^{1-a-\kappa}/4\le k\le u^{1-a}\). Obtain (3) in G and put
\[
 U_i=X_i\cup Y_i\cup(S\cap P_i)
                 \cup\!\!\bigcup_{\substack{K\text{ component of }G[A_i-X_i]\\
                                             K\cap P_i\ne\varnothing}} K .
\]
Each contains its row. Their summed orders are \(O(u)\) by disjointness off S and (3). Discard at most a quarter of the rows to have \(|U_i|\ll u^{a+\kappa}\). In batches of size \(\max(1,\lfloor u^{1-5a/4}\rfloor)\), form the actual induced graph on H and the selected \(U_i\). There are \(O(u^{a/4})\) batches. Mark H throughout and all the indicated boundary sets, row ends, \(S\cap P_i\) and original low sites present. The copies of H cost \(O(u^{1-3a/4})\), the other marks \(O(u^{1-\lambda})\) in total. Indeed any repeated site is in S, and repeated S copies not in H are counted by their individual memberships in the displayed sets. Every unmarked site keeps its entire G star. Thus §5 applies.

The retained rows cover \(\Omega(u^{1-\kappa})\) edges. At \(a\ge4/5\) each batch has just one row and §5 is already a contradiction. Otherwise the shared blocks with more than \(v^{1-\lambda/2}\) low sites at order v cost \(O(u^{1-\lambda/2})\) in all. The number of remaining shared-block visits is at most \(2k\). Discard visits shorter than \(c_1 u^{a-\kappa}\), with \(c_1>0\) sufficiently small. At least a constant times \(u^{1-\kappa}\) edges remain. Each used block has
\[
              c_1u^{a-\kappa}\le v\ll u^{1-a/4+\kappa}.
\]
But \(b(1-a/4)\le a-a^2/8\), and \(b<1\), so \(v^b<c_1u^{a-\kappa}\) eventually. Within each block the retained visits are vertex-disjoint. Apply the assertion at b to that actual block at the **fixed** degree parameters \((\lambda/2,1)\). There are at most \(2k\) contributing blocks, of total order \(O(u)\). Concavity gives total coverage
\[
               O(k^{\eta_b}u^{1-\eta_b})=O(u^{1-a\eta_b}),
\]
a contradiction. No universal comparison takes place at a sampled order beyond the original w. This proves both path formulations of §1.
