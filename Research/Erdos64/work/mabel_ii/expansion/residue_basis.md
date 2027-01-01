# Prescribing the length residues of a whole cycle basis

1 January 2027 UTC. This is a simultaneous version of [individual adjustable returns](shared_all_edges.md). A single protected region can serve a whole **linear span**. Two internally independent regions in the same 2-connected graph remove the remaining local obstruction. All basis elements produced are simple physical cycles. Linear operations occur in the proof of independence and are never used as cycles to which one assigns a length.

## 1. Consequences at the two order minima

Use the ordinary minimum n or the one-defect minimum N, with actual host order u. Fix positive integers \(h,r,J\). In the following all thresholds can depend on these fixed integers, never on an increasing sequence of moduli. Use the written [packing inputs](shared_all_edges.md#2-a-seed-that-works-even-when-the-prescribed-edge-is-internal) for sufficiently large u.

Suppose first the minimum G is 2-connected. Write \(R=|E(G)|-u+1\). Prescribe R arbitrary pairs of integers \((m_i,a_i)\), where \(1\le m_i\le h\). Call a specification even if it forces even parity, i.e. \(m_i\) and \(a_i\) are both even. Then **unless all specifications are even**, G has a binary cycle basis consisting of real simple cycles \(C_1,\ldots,C_R\) with
\[
                         |C_i|\equiv a_i\pmod {m_i}.              \tag{1}
\]
If every specification is even, one may use any \(R-1\) of them for a basis of the even-length subspace. The loss is necessary since the hypotheses below already produce odd cycles. At a cutvertex minimum there are two lobes of order N. One needs at least two specifications not forcing even parity for the full conclusion. One may then assign one to each lobe and distribute the others arbitrarily subject to the two ranks.

Each chosen \(C_i\) has **r actual independent increases by one and r actual independent decreases by one** on \(2r\) disjoint private bodies of the same type with true maximum at least J. Thus its whole interval \([|C_i|-r,|C_i|+r]\) consists of genuine cycle lengths with the same exterior. One may in addition reserve further such bodies by increasing r. Different basis cycles need not be vertex-disjoint. We assert independence of the chosen vectors at (1), not after arbitrary changes.

Write \(s_i\) for the order of the supporting subgraph including all those alternatives. For any fixed \(w>0\) and any comparison simple-cycle basis \(\mathcal B\), the choices can be made with
\[
                    \boxed{\sum_i s_i^w
                     \le C_{h,r,J,w}\sum_{B\in\mathcal B}|B|^{1+w}.} \tag{2}
\]
One ordered set of bounds works simultaneously for all fixed powers, as shown below. Under the [uniform path transfer](radial_uniform_all.md) and [basis moment theorem](expander_basis_moment.md), one can in particular take \(\sum s_i^w=O_{h,r,J,w}(u)\) for any \(w<1/(1-\delta)\), where \(\delta>0\) is the all-scale path exponent. The residue/independence assertion itself needs no path power. A positive fraction of these separately flexible basis directions occurs at bounded support for any fixed data. Neither (1) nor (2) guarantees intersection of any interval with a power of two.

## 2. A finite spanning calculation

Let H be any finite 2-connected simple graph. Suppose there are two vertex-disjoint 2-connected subgraphs \(V_1,V_2\). In each \(V_i\) suppose there is a proper private two-terminal region \(U_i\), with no outside incidence at an interior site even in H, and a return between its ports inside \(V_i\) missing its edges and open interior. Its terminal route admits
\[
                               b=2r+2h+2
\]
separate unit choices on disjoint bodies as in §1. Fix the two choices on each, in increasing order, and everything else on that terminal route. In particular the passage gives a base vector \(P_i^0\) and binary differences \(\Delta_{ij}\) of the two options. These are edge vectors, the differences are even subgraphs, and their length parities are odd. Use \(\pi\) for the binary sum of the edge coordinates, so \(\pi(\Delta_{ij})=1\). A choice with q longer variants has true price \(|P_i^0|+q\). Each variation meets the fixed exterior only in the prescribed contacts.

For **one** modulus \(1\le m\le h\) and residue a, use all cycles consisting of the chosen passage of one \(U_i\) and any simple exterior return, with \(r\le q\le b-r\) and cycle length \(a\bmod m\). Write L for their binary span. Work modulo L. For a fixed exterior we have all choices of a fixed cardinality \(q\in[r,r+m-1]\) giving the desired residue. Interchanging two single choices at this cardinality proves
\[
                  [\Delta_{ij}]=[\Delta_{ik}]=:\beta_i
\]
for every j,k. Indeed \(1\le q<b\), and all these choices retain r increases and r decreases. Also \(q+m\le b-r\). The two counts show that \(m\beta_i=0\), so \(\beta_i=0\) when m is odd.

Every simple cycle D missing the edges and open interior of \(U_i\) satisfies
\[
                                 [D]=\pi(D)\beta_i.              \tag{3}
\]
Indeed link the two ports disjointly to distinct first contacts on D. A pair of such paths exists by 2-connectivity, including zero length at a port on D. Neither path can use the open part of \(U_i\) since its only other exit is the starting port of the other path. Use each arc of D between the contacts with these same approaches, giving two exterior returns. Close each with the base passage modified at an allowed q for that return. Their sum as vectors is D plus the sum of the toggle differences used. For m even the parity of the summed two q's equals \(\pi(D)\) by the common target residue. For m odd each difference already vanishes in the quotient. This proves (3), including for all even edge sets in the indicated exterior by decomposition.

Apply (3) with index 2 to an odd difference \(\Delta_{1j}\), which is wholly outside \(U_2\). Thus \(\beta_1=\beta_2=\beta\). If m is even and a odd, one of the prescribed cycles wholly inside \(V_1\) is odd and has class zero. By (3) with index 2 this implies \(\beta=0\). Hence a nonzero class is possible only in the even specification.

It remains to consider any cycle crossing \(U_1\) on a different traversal. It uses just one transit between its ports. Change that transit to any of the residue-achieving variants for this exterior. The binary difference is an even set wholly in \(U_1\), so is handled by (3) with index 2. In the even case its parity equals the parity of the original cycle, while otherwise \(\beta=0\). Cycles wholly in \(U_1\) were already handled by index 2. Every other cycle satisfies (3) with index 1. Consequently
\[
        L=\begin{cases}
                  \mathcal C(H)&\text{for a specification not forcing even parity},\\
                  \ker(\pi|_{\mathcal C(H)})&\text{for an even specification}.
           \end{cases}                                          \tag{4}
\]
Here \(\mathcal C\) is the binary cycle space. The supporting order in (4) is at most \(|V(H)|\) provided all alternatives are inside H. In particular it is enough for a subgraph H to contain one complete region carrying the two \(V_i,U_i\) systems, with all indicated private variations. No hypothesis that a general circuit through two prescribed edges admits a third prescribed position is used.

## 3. A supply of bounded regions

For brevity call a 2-connected subgraph W with both systems of §2 a seed, also requiring its own two ports with all nonport stars full in the ambient graph. We only use a collection of order at most D for fixed D. Here is the exact dependence on the [physical section theorem](../section_packing.md#1-statement). Choose \(J'\) sufficiently large that every ordinary body of maximum through price at least \(J'\) has a proper private region with b simultaneous copies of an ordinary body of maximum price at least J on a terminal passage of that region, as in [the repeated-section theorem](../repeated_sections.md#1-terminal-and-internal-versions), clearing its two ports. This uses the internal and terminal versions **inside the same proper region**. A 2-connected body supplies an exterior return inside it, since that proper region has a nonport and a mixed cycle with an exterior edge exists. The unit pairs follow from [the passage test](../../astra63/spare_unit.md).

Now use the packing theorem at \(J',3\). Any resulting W contains at least two disjoint such large bodies \(V_1,V_2\) with full interior stars. They supply the \(U_i\)'s, with privacy in G. Take D to be this packing's order bound. The packing coefficient is denoted by A. All sufficiently large minima in the 2-connected case have a seed, since \(u/N\le2\) and at most one original site needs marking. The same argument applies to either lobe of a cutvertex minimum. These constants, and the threshold for this supply, can be very large. For the dependency on path coverage in the arbitrary-order formulation see [the weak-path alternative](shared_all_edges.md).

For the moment calculation define \(g_e\) on physical edges as the minimum total cycle length to reach e from any edge of any such seed along a chain of cycles, consecutive cycles overlapping on edges. Give seed edges distance zero. These values are finite in the 2-connected case. The connected union of the starting seed and the cycles of a shortest such chain is 2-connected, by shared edges, and has order at most \(D+g_e\). By [the edge distance calculation](shared_all_edges.md#4-charging-the-frontier-of-long-distances), with the new parameters \(J',3,A,D\) for the seeds, for every comparison basis and \(w>0\),
\[
                    \sum_e g_e^w\ll_{A,w}\sum_{B\in\mathcal B}|B|^{1+w}.  \tag{5}
\]
Indeed the distant graph cannot contain any eligible seed away from its marked sites, by our use of **all** eligible W in defining distance. Thus the same contraction in that calculation holds. No radius bound on seed-free subgraphs is being invoked.

## 4. A common rank bound at every support budget

For \(t\ge1\) keep the members of \(\mathcal B\) of length at most t that have at least one edge with \(g_e\le t\). Put
\[
            E(t)=\#\{e:g_e>t\}+\sum_{B\in\mathcal B,\ |B|>t}|B|.
\]
The set of edges of **all** unkept members has size at most \(E(t)\). The number of such members is also at most \(E(t)\) by independence. Each kept member B lies in a genuine 2-connected union \(H_B\) of order at most \(D+2t\), by appending B to the chain for its selected edge. Any two such unions whose B's share an edge have a 2-connected union of order at most \(2D+4t\).

The graph on \(\mathcal B\) joining cycles sharing edges is connected. Indeed a nontrivial partition into groups having disjoint edge sets would force every simple cycle to split as even sets on those groups. A cycle meeting two groups contradicts this. Such a cycle exists by 2-connectivity, and all edges are covered by the basis. Consequently the overlap graph on kept members has at most \(1+E(t)\) components. If not all are kept, each component touches an edge of an unkept member and different components touch different such edges.

For each specification consider the family of eligible flexible cycles with support order at most \(2D+4t\), including both allowed signs as alternatives for the appropriate unit changes. In the unrestricted parity case (4) spans each kept B using \(H_B\) by itself. In the even case (4) spans all even members in \(H_B\). If neighboring kept members use different seeds, any one odd cycle in each of their \(H_B\)'s represents the **same** class modulo this span by applying (4) in their union. Each \(H_B\) contains an odd cycle by the unit choices. Thus there is a loss of at most one binary dimension per kept component, including when some kept cycles are even. All specifications therefore give rank at least
\[
                            R-2 E(t)-1.                           \tag{6}
\]
For \(E(t)=0\) a specification not requiring even parity has full rank. This calculation does not require a bounded number of basis cycles at any edge or vertex.

## 5. One representative for every prescription

If there is a specification not forcing even parity, place one such last. Let \(t_*\) be the integer maximum of 1, the \(g_e\)'s and the basis lengths. For positions \(1\le j<R\) take \(t_j\) to be the least positive integer t with \(R-2E(t)-1\ge j\). Take \(t_R=t_*\) if a full basis is requested. In the all-even case use only the first \(R-1\) positions. At position j use the candidate family from §4 at \(t_j\). Its rank is at least j, including the final position by the sharper statement there. Simply pick in this order, at each step using a vector outside the span of the preceding \(j-1\). Each chosen representative is one actual cycle of the requested residue. In the all-even case their span is the full even subspace because the seed contains an odd cycle. Undo the temporary reordering. This proves the desired simultaneous choices.

For real \(t\ge1\), the number of selected thresholds above t is at most \(3E(t)\). For \(E(t)\ge1\) this is immediate from (6) and the integrality of all weights. For \(E(t)=0\) all thresholds have been reached. Integrate against \(w t^{w-1}\,dt\) and use (5). Since \(s_i\le2D+4t_i\), we obtain
\[
              \sum_i s_i^w
              \ll_{D,w} R + \sum_e g_e^w+
                               \sum_{B\in\mathcal B}|B|^{1+w}.
\]
This proves (2), with the same choices usable throughout. When there are two lobes take their direct sum. Every simple cycle lies in a single lobe, so ranks and comparison-basis moments add, and parity must not be forced even throughout either lobe.

## 6. Relation to weak separation

Let \(\psi\) be any nonzero binary linear functional on the physical cycle space of a 2-connected minimum. For each prescribed \(m,a\) not forcing even parity, some adjustable cycle of that residue has \(\psi=1\), by taking the specification at every position. For an even specification this still holds unless \(\psi\) is length parity itself. In particular the conclusion applies to [a cut incidence test](radial_uniform_cut.md) whenever it is nonzero and satisfies the indicated parity proviso. When the test vanishes on the entire cycle spaces of the adjustable pieces the whole length window carries that same test value. One sufficient condition is that the test annihilates all simple cycles up to the largest body order used for those changes.

The bound (6) also gives a common lower rank of these witnessing vectors on every collection of tests with specified span dimension, by projection. If that dimension exceeds \(2E(t)+1\), the projected span is nonzero already at support order \(2D+4t\). No claim is made that an arbitrarily specified vector in a multidimensional projection is realized on one cycle. A residue and a fixed-length neighborhood still need not meet a dyadic.

## 7. Checks

Run `python -B check_residue_basis.py` with NetworkX. [The checks](check_residue_basis.py) build 2-connected graphs with two disjoint families of private binary choices, enumerate genuine supporting cycles and their variants, and compute the binary ranks before and after the prescribed residue restrictions. Greedy selection uses actual representatives for mixed specifications. [Receipt](check_residue_basis.txt). These fixtures test the rank calculation in §2, with no dyadic exclusion required. They do not check the external supply or moment estimates by enumeration.
