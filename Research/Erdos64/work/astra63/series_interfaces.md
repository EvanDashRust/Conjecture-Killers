# Moving a paid join to a different block interface

This gives a finite descent test on a **selected** cyclic support. It can pass a paid unit from one part of that support to a remote articulation in the graph with a series class removed. The paths involved need not form a single subdivided link. This extends the path-by-path suppression in [Vivian 292, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/40578961ee125cbc6bdd5eebba06a8f88525bb0b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-292.md). The local order and edge counts are unchanged by reassembly. Strictness comes from selecting a proper support in the actual host.

## The test

Use a finite simple 2-connected logical graph D. Each edge e carries a serial list of \(k_e\) connected ordinary pieces with two different bivalent terminals and all other sites full. Use \(t_e\) unit edges in the string, all other joins being identifications. A string without pieces is a nonempty path of \(t_e\) steps. Additional subdivisions are allowed in the input. The realization is simple with private interiors and is dyadic-free. The actual charged slots of [the rigid decomposition](rigid_connector_budget.md) qualify. One can also include a selected physical return of price \(\rho\) between marker ends as an edge with \(k=0,t=\rho\), provided it is simple and misses the rest except at its ends. Never pay one for a merely virtual marker.

Group the edges of D into **series classes** by equality of their membership in simple circuits of D, as in [the cubic decomposition](cut_branching.md). Here D can have arbitrary degrees. For a class C let
\[
        k_C=\sum_{e\in C} k_e,\qquad t_C=\sum_{e\in C} t_e,
        \qquad b_C=\#\{\text{cyclic blocks of }D-C\}.
\]
Delete the edges of C, keeping all vertices. Count blocks on three or more sites, excluding isolated sites. The following is the criterion:
\[
                     \mathcal B(D)=\sum_C(t_C-k_C-b_C)_+ .        \tag{1}
\]

**Finite theorem.** There is a reassembly of the chosen lists with the original order and edge count, still simple and dyadic-free, with precisely \(\mathcal B(D)\) bivalents and all other sites full. It preserves every crossing circuit's entire price set and has no new crossing circuit. In particular a support of order below N, or of order N and strictly smaller edge count than the genuine one-defect minimum H, must satisfy
\[
                               \mathcal B(D)\ge2.                 \tag{2}
\]
The one-circuit case of (1) reads \((t-k)_+\). Thus a single spare there permits \(t\le k+1\).

## One class, including its remote articulations

Write r for the number of edges in C. The components of \(D-C\), joined by the edges of C, form a ring of r nodes. Allow a loop when \(r=1\) and a digon when \(r=2\). To check this, contracting the components gives a connected graph without bridges. Any circuit in it lifts to D using the connecting paths in the separate components, and so would have to use every edge of C. Therefore the contracted graph is just one circuit. Every edge outside C lies on a cycle avoiding C: otherwise its cycle-membership functional would imply that of a chosen edge of C, so the two nonzero binary linear functionals on the even edge sets would be equal. The implication extends from cycles by decomposing any even set into edge-disjoint circuits. Thus each component left by deleting C is bridgeless.

Assume D is not a single cycle. Each nontrivial component of \(D-C\) has two distinct contacts with C and is a chain of cyclic blocks between them. The two contacts cannot be equal since that would separate the component from the rest at one vertex of D. Every cutvertex must separate the two contacts into two different components, with no other component, for the same reason. Neither contact is a cutvertex of its component. Isolated sites are precisely the bivalent sites of D whose two edges are in C. Indeed a circuit containing any edge of C uses all of C, so an isolated site cannot have three edges of C. Conversely at a bivalent the two incident edges are in the same series class.

Let \(\beta_C\) count these isolated sites. Write \(q_C\) for the total number of articulations **within** the remaining nontrivial components. Hence
\[
                       b_C=r-\beta_C+q_C.                        \tag{3}
\]
Ordinary suppression uses only the \(r-\beta_C\) joining positions between branches. Each extra position in (3) can instead be exposed at an articulation.

At any such articulation x for C, choose any \(e\in C\). Then e is a bridge of \(D-x\). Indeed the two directions of the block chain at x are now connected only round the rest of the ring, which uses every edge of C. Each side of this bridge has at least two incident edges from x, from the corresponding cyclic block at x. On an original circuit, e is used exactly when that circuit visits x between the two different sides. To see this, a circuit avoiding x cannot use that bridge, while a circuit visiting x is otherwise a simple path in \(D-x\).

## Simultaneous splitting

At each x choose any subset of its available articulations, one per chosen class, with one bridge witness apiece as above. Contract the components after deleting these witnesses from \(D-x\). The result is a tree, because all the chosen edges are bridges there. Put an incidence label at the appropriate tree site for **each** old edge meeting x, using its other endpoint. Replace x by this tree, attaching its old edges at the corresponding sites. When no witness is chosen this is just the old vertex.

Every new tree site has degree at least three counting attached edges. A leaf receives at least two labels by the two-sided property. A degree-two site with no label would make the two neighboring witness edges give identical bipartitions of the incidences at x. They would then belong to the same original series class by the circuit test, contrary to the choice. These replacements occur only at vertices originally of degree at least four. All can be made simultaneously. An old edge keeps its identity while both its attachment sites may change.

Each original simple circuit lifts using the unique local tree paths. Every inserted tree edge is used exactly with its witness edge. No other simple circuit appears. Indeed projecting a circuit produces an even set of original edges. Decompose it into edge-disjoint original circuits. Their lifts are edge-disjoint, since a shared tree edge would require sharing its witness. The lift of an even set is unique by parity on each tree, so these lifts together give the circuit we started with. It cannot consist of several nonempty circuits. This proves the assertion, also when many high vertices split.

Choose for class C exactly
\[
               q'_C=\min\{q_C,(t_C-k_C-r+\beta_C)_+\}
\]
of its articulations. After this splitting suppress all old bivalent vertices. The links in a class remain in that class: two edges meeting at a bivalent occur together, and each added edge has the membership of its witness. There are now
\[
                              m_C=r-\beta_C+q'_C
\]
links for C. They have distinct ends individually. Indeed after splitting any two edges still occur on a common circuit, using their witnesses if necessary. A loop after suppression would be incompatible with any other link, and the original graph has cycle rank at least two. Distinct links may have the same two ends.

## Spending the charges

Distribute the \(k_C\) pieces among the \(m_C\) links, at least one in each until all links or all pieces have been used. Each empty link needs an ordinary unit. This is affordable since \(k_C+t_C\ge m_C\). Initially every edge had a piece or a step. Additional split positions were chosen only from positive excess of t over k plus the previous number of links. Over the links there are \(k_C+m_C\) possible joining positions with unit capacity, including the one position in a link without pieces.

Use \(t_C\) units in total, first filling any empty links and then any remaining joining positions as needed. If any units remain, put them as extra subdivisions in paid joins. This creates exactly
\[
                        (t_C-k_C-m_C)_+=(t_C-k_C-b_C)_+
\]
bivalents. All sites at contacts to pieces or at true branches have degree at least three. In particular identifications join different ends, and a paid step to a piece supplies the third incidence at its terminal.

Every cycle crossing the new pieces projects to one simple circuit of the suppressed graph, allowing digons. It uses either the whole list of C and all its paid units or none, for each C. Conversely every original crossing circuit has the same total list of pieces and the same total ordinary charge in the new realization. Actual independent choices of path lengths give the same lengths in both directions. A duplicated physical edge would require a digon with two price-one options. Its corresponding original simple cycle would then have length two, impossible. Internal cycles are unchanged.

If V is the sum of the individual piece orders, k the total piece count and t the total number of paid steps, the order of the original realization is
\[
                       |V(D)|-|E(D)|+V-k+t .
\]
Each vertex split adds one vertex and one edge per selected witness, and each ordinary suppression removes one of each. The count is unchanged. Physical edge count is the sum of all piece sizes plus t, also unchanged.

For a single cycle put all k pieces around one ring with the original total t units. Here \(k+t\ge3\) by the original logical cycle. With no pieces retain that ordinary cycle. With one piece we have at least two connecting edges and hence no loop or duplication. With two pieces at least one connecting edge prevents a duplicated terminal pair. This gives the stated bivalent count and finishes (1)–(2).

## Exact optimality for the same circuit data

The formula is sharp even allowing a different graph with the same following data. Replace every ordinary piece of a trial by a formal edge. Require a 2-connected loopless formal graph with the same series classes as D up to relabelling, the same circuits as subsets of classes, and exactly \(k_C\) named pieces and \(t_C\) ordinary edges in each corresponding class. Allow parallel formal edges. Keep the ordinary degree convention at an installed bivalent terminal.

The number \(b_C\) is determined by these data. When there are other classes, form the graph on them joining two if they occur on a common circuit avoiding C. Its components count the cyclic blocks in \(D-C\), since every surviving edge lies on a circuit there and any two edges in one such block lie on a common circuit. When there are no other classes the number is zero. This same argument permits cyclic blocks that are formal digons.

In a trial, after deleting class C there are at most \(b_C\) nontrivial components. Its ring structure therefore breaks the class into at most \(b_C\) paths between components, with interior sites having formal degree two. A path with t ordinary and k named edges has at least \((t-k-1)_+\) consecutive ordinary pairs, hence this many actual bivalents. Distinct classes charge different sites. Summing proves the lower bound (1); the single-ring case uses at least \((t-k)_+\) consecutive ordinary pairs cyclically. Thus no other scheme with precisely these circuit data can use fewer bivalents.

In particular if a trial in [the rank obstruction](intact_rank.md) has equality of cycle ranks and equality in the even-set charge comparison on a 2-connected support U, the edge-test argument there identifies precisely these data with D taken as U. Every edge test occurs on both sides and the correspondence of circuit supports holds in both directions. This gives a way to use (1) on the equality cases, without assuming that two arbitrarily different graphs have the same circuits.

## A marker and the number of actual interfaces

For the class \(C_*\) containing a physical return of price \(\rho\), write \(t_*^0\) for its total t excluding that return. If the sum A of the other terms in (1) is at most one, then a proper support at the one-defect minimum must satisfy
\[
                      \rho\ge k_*+b_*+2-A-t_*^0.               \tag{4}
\]
This uses an actual path and its actual support, so the check is separate for each return. For the two-edge return through q, define \(z_C=\sum_{e\in C\setminus\{e_*\}}(k_e+1-t_e)\) on the real slots. Then (1) reads
\[
           \sum_C\big(\beta_C+\mathbf1_{e_*\in C}-z_C-q_C\big)_+
                 \ge2                                         \tag{5}
\]
on every proper 2-connected support of the root cap which is not a single circuit. A single-circuit support uses (2) directly. Formula (5) uses the original 3-connected cap opened only for computing the true price at its marker. A nonpositive slot can now pay a bivalent anywhere in its entire class. The term \(q_C\) adds the separate possibility of using a new interface at a high articulation.

## A restriction on the actual exterior of a deleted side

This one-step version does not require a rigid node. Let P be any genuine dyadic-free comparison of order below N with bivalents q,w and every other vertex full. It can also have order N and strictly fewer edges than the selected minimum. Write s,t for the neighbors of q. There cannot be a vertex x different from q,s,t such that the components of \(P-\{q,x\}\) can be put into two sides, one containing s and the other t, **each receiving at least two edges from x**.

Indeed remove q, insert st, split x into two copies according to those two sides and join the copies by an edge. There was no st edge by separation. Each copy of x is full, s and t retain their old degrees, and w is the only bivalent. A cycle using any connection between the two sides uses both new edges. Restore the path through q and identify the two copies of x on this cycle. It stays simple and its length is unchanged. All other cycles already existed on a single side. The new graph has the order and size of P and is a forbidden one-defect comparison.

In particular on [deleting a whole side](terminal_coverage.md#deleting-a-whole-side) with the exact two remaining defects, no such separation can occur. Both choices of which remaining defect to call q are allowed. When P is 2-connected, each component off the proposed pair must see q and x, so there are at most two components. Thus any genuine such two-site cut at a high x has a **single actual edge** to at least one of its sides from x. That side is also behind a two-edge cut, one edge to each of x,q.

## A deletion rule in an unsaturated or saturated root

Take H at the genuine defect with X **the whole of** \(H-q\) a rigid node and \(G=R-st\). Let e be a real logical edge incident to v, and suppose either

* \(d_R(v)\ge4\), or
* another edge at v is a real nonpositive slot.

Then
\[
 G-e\text{ has no two distinct cyclic blocks sharing a site.}  \tag{6}
\]
Here it is important to apply (5) to \(D=R-e\), which is 2-connected by 3-connectivity of R. Dropping e gives a strict comparison even for a bare edge, since the edge count then drops. The marker still costs two. D has at most two bivalent sites, exactly the cubic ends of e in R. For each such end v its two other incident slots are in one class, since a circuit visits both or neither. In the second case, if v was cubic, that class already has one unit paid by a free join. Consequently the total positive budget in (5) before the articulation discounts is at most two.

For clarity about the last step, in the cubic second case charge that one zero to the v term first. The remaining two possible positive units are the marker and the other cubic end, in whatever classes they belong to. In the high first case no charge at v is necessary. In either case, if the marker class had even one available articulation, it would eliminate a still-required unit, leaving at most one. This is impossible. Finally \(D-e_*=G-e\) just restores the edges of \(C_*-\{e_*\}\) between consecutive components of \(D-C_*\). Those restored edges are bridges by series membership. Thus two cyclic blocks meeting at a site in \(G-e\) would indeed give an articulation counted by \(q_{C_*}\), proving (6).

Choose any two internally vertex-disjoint s,t paths in G. For each e satisfying one of the two conditions and missing both paths, \(G-e\) is **2-connected**. Otherwise (6) forces a bridge f there, so \(\{e,f\}\) is a two-edge cut of G. Such a cut must separate s and t by 3-edge-connectivity of R. Each of the two chosen paths uses one of its edges, impossible. In particular at each high v, at least \(d_R(v)-2\) incident edges can be deleted individually while retaining 2-connectivity of the opened graph. At an internal cubic v with one nonpositive slot and off both paths, both of the other incident edges have this property. This is an exact condition on the graph with the marker still **absent**.

## A strict control beyond path suppression

Use original sites \(x,y,z,A,B,C,r,s,t,u,v\). The edges are
\[
              xy,xz,xA,yA,xB,zB,yC,zC,rA,sB,tC,ru,rv,su,sv,tu,tv .
\]
Take \(rA\) as the marker of price two. Give \(xB\) signed charge zero and every other real edge charge one. This is a simple 3-connected cap. Its first quotient identifies x,B, creating a doubled link to z. The second quotient has **nine sites and thirteen edges**, two below simple saturation. Both quotients pass P and the [marker-preserving and weighted incidence tests](weighted_second_quotient.md). In the selected proper support on the first six sites, the two paths \(xAy\) and \(yCz\) each cost two; \(xBz\) costs one and the two direct links each cost one. The pathwise count is two. Remove the class \(yC,Cz\). The triangle at \(x,A,y\) and the triangle at \(x,B,z\) meet at x. Thus this class has two available block positions. Split x between these triangles, transferring one step from \(yCz\) to the split. The count is now one. This rules out the incidence and charge pattern independent of **all** true nonbare slot spectra.

The finite control checks all 1,459 proper 2-connected supports of this cap. None reaches one or zero by pathwise charges. Exactly the displayed support reaches one by (1). This tests the difference between the two rules only. It does not claim that the logical edges can otherwise be filled by full dyadic-free pieces.

## Replay

Run `python -B check_series_interfaces.py` and compare the [receipt](check_series_interfaces.txt). The [checker](check_series_interfaces.py) uses all subgraphs of the two fixture quotients for the incidence tests. It constructs the simultaneous splits on the fixture supports and additional small and generated graphs, including multiple split positions for one vertex and multiple articulations for the same class. It independently enumerates circuits after the splits and after suppression, verifies every list and its total paid charge, and checks the bivalent budget. The signatures concern formal prices and do not assert existence of dyadic-free physical fillers.
