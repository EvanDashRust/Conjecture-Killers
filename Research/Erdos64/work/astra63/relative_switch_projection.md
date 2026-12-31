# An effective projection for many proportional changes on tree turns

31 December 2026 UTC. Written finite proof. The broad idea of comparing both endpoint degrees with all interior degrees comes from [the stationary three-port proof](StationaryTripodProjection.md). Here the links can land at different contacts of arbitrary trees. The local step is to choose smaller rooted parts of these trees before sampling, so turns between almost all pairs of retained contacts have approximately additive lengths.

## 1. Scope

Let D be a finite simple graph. At each site v there is a tree \(T_v\) of diameter at most R in unit edges, with contacts \(x_{ve}\) for the incident edges e. Contacts may repeat. Each edge e costs an integer \(c_e\in[1,R]\). For each simple circuit C write
\[
           s(C)=\sum_{e\in C}c_e+
           \sum_{v\in C}\operatorname{dist}_{T_v}(x_{ve},x_{vf}),
\]
where e and f in the latter sum are the two incidences of C at v. Suppose for a fixed positive integer B and fixed \(\delta=1\) or 2 that
\[
        s(C)+\delta j,\qquad 0\le j\le\lfloor s(C)/B\rfloor      \tag{1}
\]
miss all dyadics at least four. It suffices that each price here is realized by a genuine simple cycle in a dyadic-free physical graph. The assertion is about circuits meeting a tree at most once.

Assume \(|D|\le N_3\), the order of a smallest dyadic-free graph of minimum degree three, allowing infinity. Here and below \(|D|\) is the number of vertices. Then
\[
                   |E(D)|\le F(B,R)|D|,\qquad
         \log_2 F(B,R)= O_B(\log(2R)\log\log(4R)).             \tag{2}
\]
All constants in F are effective, including in B. We give them below. The same growth bound without the order hypothesis follows by using an absolute linear edge bound instead of 2-degeneracy in the last projection, with the resulting dependence on that bound. We do not need the latter generalization.

The fixed ratio in (1) matters. One change per edge alone with arbitrary prices up to R would give \(B\) growing with R and would not justify the assertion for fixed B. A useful source of (1) at fixed B is to group many small switches in a high-girth graph, retaining all switches on the internal tree paths as well as those on the edges between trees. This application is given at the end.

## 2. Sampling paths with large endpoint degrees

We first prove a lemma about a simple graph J. Its order is a, edge count m and its degrees are \(d(v)\). At a vertex of J some unordered pairs of incident edges are declared forbidden as interior turns. Fix an integer \(H\ge4\) and put
\[
 \gamma=2^{-H(16+8\lceil\log_2 H\rceil)},\quad
 \varepsilon=\gamma/(128H),\quad
 \lambda=\gamma/64,\quad \pi=\gamma/(10^4H^2),\quad
 D_0=\left\lceil10^5 H^2/(\gamma\lambda\pi)\right\rceil.
\]
Suppose J is nonempty of minimum degree at least \(D_0\) and every incidence has at most \(\varepsilon d(v)\) forbidden partners. For every even k in \([4,H]\) there is a set \(Z\subsetneq V(J)\) and more than \(2|Z|\) simple k-edge paths between **different** Z vertices with pairwise disjoint interiors outside Z and no forbidden internal turn. Their endpoints may be repeated in different paths, and there is no test on a turn joining two paths at such an endpoint.

### A large probability of endpoint dominance

Use the stationary random walk with vertex law \(\mu(v)=d(v)/(2m)\) and a uniform neighbor at each step. It is reversible. A walk is good if both endpoint degrees dominate every internal degree, allowing equality. Take A to be the set of sites with at least a quarter of their neighbors of degree at most their own. The average of this last fraction under the stationary law is at least \(1/2\) by reversal, so \(\mu(A)\ge1/3\).

For any \(S\subset A\) of mass t, two independent steps from a stationary middle vertex to S vertices of at least the middle degree both succeed with probability at least \(t^2/16\) by reversal and averaging the squares. This describes a good two-step walk with both ends in S. For good walks of any even length l denote by \(f_l(t)\) a positive nondecreasing lower bound for this event when \(t>0\), starting with \(f_2(t)=t^2/16\).

For even i,j for which these bounds hold, put
\[
             f_{i+j}(t)=t f_i(t/4) f_j(t/4)/32 .
\]
Indeed at \(v\in S\) let \(p_i(v)\) be the probability of a good i-step walk from v to a site in S of at least its degree. Fewer than \(t/4\) in measure of S have \(p_i(v)<f_i(t/4)/4\). Otherwise on that subset alone, by symmetry between its two ends the walk mass directed to the higher-degree end, ties allowed, is at least \(f_i(t/4)/2\), impossible by integration. The analogous test holds for j. At a middle point of the remaining mass at least \(t/2\), use independent successful walks of lengths i,j and reverse the first. Each half has all its interior degrees bounded by the midpoint degree, and both outer ends dominate it. This proves the bound.

With balanced splits of l into even parts this gives
\[
              f_{2q}(t)\ \ge\
             2^{-q(4+7\lceil\log_2 q\rceil)} t^{3q-1}.
\]
In fact the new base-two loss beyond the two subproblems is \(6q+1\le7q\), with at most \(\lceil\log_2 q\rceil\) levels above the initial pairs. Thus a walk of the chosen length k is good with probability at least \(\gamma\).

### Rerouting after a single sampling of endpoint sites

The chance of revisiting a vertex is at most \(H^2/D_0\) by a stepwise union bound. The chance of a forbidden interior turn is at most \(H\varepsilon\). At the first interior vertex require at least a \(\lambda\) fraction of its neighbors to have degree at least the first endpoint's degree. The failure probability is at most \(\lambda\) by reversal and the upper quantile bound with ties. Impose the corresponding test at the last interior vertex too. The remaining good walks have mass at least \(\gamma/2\).

Separate them according to the interval \([2^j,2^{j+1})\) containing the smaller endpoint degree. With \(Y_j=\{v:d(v)\ge2^j\}\) we have \(\sum_{j\ge0}2^j|Y_j|\le4m\). Thus a class of mass p at some j has
\[
                  p\ge\gamma 2^j |Y_j|/(8m).
\]
Every internal degree there is less than \(2^{j+1}\). At each of the two interior vertices adjacent to the ends, at least \((\lambda-\varepsilon)d(v)\) alternatives are in \(Y_j\) and are compatible with the next internal edge of the path.

Sample each member of \(Y_j\) independently at probability \(\pi\) to form Z. A path of this class has a sampled interior vertex with probability at most \(H\pi\). Each of its two lists of alternatives has expected sampled count at least \((\lambda-\varepsilon)D_0\pi\). The variance of each count is at most the mean, so the chance of fewer than two samples in either list is at most \(8/((\lambda-\varepsilon)D_0\pi)\) by a union bound. The total chance of failure is below \(1/8\). Thus some choice has \(|Z|\le4\pi|Y_j|\) and surviving path mass at least \(p/2\), by Markov's inequality on the two losses. On each surviving path replace the two end steps by steps to two distinct sampled choices. They meet no interior vertex since the interiors miss Z. Every turn is still admissible.

Take a maximal family of these rerouted paths with disjoint interiors. If there were at most \(2|Z|\) paths, their interiors would cover at most \(2H|Z|\) vertices. Each surviving original walk must hit this union internally by maximality. By the degree bound at internal positions and stationarity, its total available mass therefore satisfies
\[
         p/2\le H(2H|Z|)2^{j+1}/(2m)
                      \le8H^2\pi 2^j|Y_j|/m,
\]
contradicting the lower bound on p. There is a surviving interior vertex off Z, so Z is proper. This proves the lemma.


## 3. Concentrating the turn lengths

Put \(k_0=1024B,\ H=4k_0,\ \eta=1/(256B)\), and take the constants of §2 at this H. Take R a positive integer, rounding up if necessary. Let
\[
 \begin{split}
 M&=2+\left\lceil\log_{1+\eta}(3R)\right\rceil,\qquad
 \rho=1/(100M),\quad \tau=\rho\varepsilon,\quad \sigma=\tau/(100M),\\
 s_0&=3+\left\lceil\log_{1/(1-\eta/2)}(2R)\right\rceil,\qquad
 \xi=1/(16s_0),\\
 K&=(3+\lceil1/(\sigma\xi)\rceil)^{s_0},\qquad
 F(B,R)=4MK^2D_0 .
 \end{split}                                                   \tag{3}
\]
All logarithm ceilings in (3) can be computed by integer comparisons of powers of rationals. For fixed B, \(s_0,M=O_B(\log(2R))\) and \(1/(\sigma\xi)=O_B(\log^3(2R))\), giving the asserted growth.

### A partition at one vertex

Partition all but at most \(1/16\) of the incidences at v into at most K groups. Each group G has its own root o in \(T_v\), with \(l_{ve}=\operatorname{dist}(o,x_{ve})\) for \(e\in G\). Except for at most \(\sigma |G|\) partners f per incidence e in G, we require that the two paths from o to the contacts have a common prefix of length at most
\[
                       \eta\min(l_{ve},l_{vf}).
\]
Call pairs violating this test forbidden at this stage. The partition is of incidence lists, so contacts at one common vertex can be counted with multiplicity. If they are all the root itself no pair is forbidden.

Start at any root with a working upper bound r, initially R, on the remaining depths. At \(r<1\) all contacts have depth zero, giving one group. Otherwise continue on the shallow part of depths at most \(r/2\) at this same root with the new bound \(r/2\). For the deeper list, divide according to the vertex at distance \(\lfloor\eta r/2\rfloor+1\) along the root path. While such a part holds more than a \(\sigma\) fraction of the current deeper list and that list has at least a \(\xi\) fraction of the initial deeper list, peel the entire part and continue on it at its indicated vertex as new root. The new depth bound is at most \((1-\eta/2)r\). Discard a final deeper list of size less than a \(\xi\) fraction of its initial size. Otherwise that final list forms one group: distinct parts on it share at most \(\eta r/2\) edges, and each part costs at most a \(\sigma\) fraction. Empty lists require no action.

There are at most \(1/(\sigma\xi)\) peeled parts at any call, and every recursion decreases the depth bound by the specified ratio. This gives the claimed group count and a total discarded fraction at most \(s_0\xi\). The different groups at a site need not use disjoint subtrees. We will retain **one** group there.

### Choosing groups in a simple graph

Write \(a=|D|,\ m=|E(D)|\) and suppose \(m>F(B,R)a\). Drop every edge with a discarded incidence. At least \(7m/8\) edges remain. At each vertex index its groups by distinct numbers from 1 to K, padding with empty groups. Independently choose one index uniformly at each vertex, retaining edges with both groups chosen. For a retained e at v consider its originally forbidden partners still present. Drop e if at either end this count exceeds \(\tau |G|/K\), where G is the chosen original group at that end.

Conditionally on e being retained at both ends, the expected number of its remaining forbidden partners at v is at most \(\sigma |G|/K\). Indeed every other edge there goes to a different neighbor by simplicity, and its index there is still uniform. The conditional chance of dropping e in this step is at most \(2\sigma/\tau\).

For \(e=vw\) put \(w_e=l_{ve}+c_e+l_{we}\) using the two chosen roots. All these charges are in \([1,3R]\). Choose uniformly one of M intervals of ratio \(1+\eta\) covering this range, assigning each value to exactly one interval in advance. Retain only edges with charge in the chosen interval. If \(\delta=2\), also give independent fair bits to the vertices and retain only edges with \(w_e\) of parity equal to the sum of the two bits. This guarantees even baseline length on every circuit in the retained graph, as all shared prefixes subtract an even number. If \(\delta=1\) omit this bit test.

The expected number of remaining edges is at least
\[
                   (7/8-2\sigma/\tau)m/(2MK^2).
\]
Peel sites while their remaining degree is below either \(D_0\) or \(\rho |G|/K\), using the original size of their chosen group G. The expected cost is at most \(aD_0+2\rho m/K^2\), strictly less than the preceding lower bound by (3). Thus some outcome leaves a nonempty graph J. Each retained incidence now has at most \(\varepsilon\) times its final degree in forbidden partners. All its charges are in a common interval \([w,(1+\eta)w]\), \(w\ge1\).

## 4. A single power for all projected circuits

Take P to be the smallest power of two at least \((1+\eta)k_0 w\). Choose k the largest even integer with \((1+\eta)kw\le P\), so \(k_0\le k<2k_0\). Apply §2 and make an edge on Z per selected path. For a circuit of q projected edges, allowing a parallel pair, its q paths together form a simple circuit C of J with qk edges. Indeed each selected path is simple with interior outside Z, and these interiors are disjoint. There are no loops. In particular a pair of paths cannot share a step, since every step has an interior endpoint.

At an internal turn of such a path the baseline cost differs from the additive charge by twice the common prefix, at most \(2\eta\) times the sum of the two corresponding depths. At a Z vertex the prefix may be arbitrary, but both depths are at most \((1+\eta)w\). Thus
\[
         qkw(1-2\eta-2(1+\eta)/k)
                    \le s(C) \le qk(1+\eta)w \le qP.
\]
For the lower bound, internal losses are at most \(2\eta\) times the sum of the **actual** edge charges. Subtract endpoint losses as displayed and use the lower bound \(qkw\) on that sum. Since \(P<(k+2)(1+\eta)w\),
\[
             0\le qP-s(C)
                 \le qkw(3\eta+4(1+\eta)/k)
                 \le s(C)/(2B).
\]
This difference is even when \(\delta=2\). Also \(s(C)\ge2B\), so (1) attains the price qP. A parallel pair or a dyadic circuit on Z is impossible. Consequently the projection is simple and dyadic-free. Its order is strictly less than \(|D|\le N_3\), hence it has at most \(2|Z|\) edges, contrary to §2. This proves (2).

In the unrestricted-order variant with a given absolute edge coefficient \(C_*\ge2\), divide \(\pi\) in §2 by \(C_*\) and adjust \(D_0\) there accordingly. Replace the assumed maximum \(2|Z|\) in the last paragraph of §2 by \(C_*|Z|\). The same contradiction proves the larger-order version.


## 5. Consequence at large girth

Fix a positive integer \(R_0\). Consider a nonempty finite simple graph A of minimum degree three, with each vertex represented by a disjoint physical tree of diameter at most \(R_0\). Each edge has two physical routes of costs \(c_e,c_e+\delta\) between fixed contacts in those trees, \(1\le c_e\le R_0\), with a common \(\delta\in\{1,2\}\). The two routes of one edge may overlap. All supports for different edges are disjoint away from their contacts, the open routes avoid all trees, and no edge is used by different links. Assume \(|A|\le N_3\) and that every simple circuit expands, by these choices and tree turns, to a genuine dyadic-free simple cycle for each choice. Then A has girth at most \(8h+2\) where h is the first positive integer with
\[
                   2^{h-1}>F(2R_0,(8h+1)R_0).
\]
This is a computable function of \(R_0\) by (2).

Otherwise choose a maximal set of sites of A at mutual distance greater than \(2h\). Put each site with its nearest chosen center, resolving ties by a common priority order. The resulting parts have spanning trees of radius at most \(2h\) and each contains its whole radius-h ball, hence at least \(2^h\) sites by girth and minimum degree. No further internal edge or two edges between the same two parts are possible by the girth assumption. Contract the trees to obtain a simple D with at least \(|A|/2\) edges and at most \(2^{-h}|A|\) vertices.

Form the physical tree for each contracted part by taking its vertex trees and the lower-price path on each spanning-tree edge. Its diameter is at most \((8h+1)R_0\): a tree turn uses at most \(4h\) old edges and \(4h+1\) old vertex trees. On any simple circuit C of D the baseline length \(s(C)\) is the lower-price length on the corresponding simple circuit of A. All old edges on that circuit, **including the ones inside the new trees**, may be varied independently in the original representation. If there are t of them, \(s(C)\le2R_0t\). This gives (1) at \(B=2R_0\), contradicting (2). In particular this supplies a finite alternative to the large-girth, balanced-subdivision step in [bounded interval packing §6](bounded_interval_packing.md#6-an-adjustable-edge-on-every-crossing) in the minimum-order setting. It does not supply the preceding extraction of enough private flexible passages.


[The checker](check_relative_switch.py) and [receipt](check_relative_switch.txt) test stationary endpoint dominance through six steps on graphs up to five sites, the group partition with small sample parameters, and the common-power payment at selected values. These controls do not run a large-scale selection or verify the analytic proof mechanically.
