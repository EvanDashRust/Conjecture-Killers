# One nonmatching component per power in a private switch family

2 January 2027 UTC. Use [Vivian 924–927](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf987241f2e22b4bfd265f8480da5ce7d0c605d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-927.md). There are m cleaned arms \(s-v_i-b_i-y\), each with the extra contacts \(p_i-v_i,\ c_i-b_i\), all p,c sites different and off the internal arm sites and both hubs. In the following tests the graph is simple and dyadic-free. We only need the given geometry. Put F equal to the complement of all \(v_i,b_i,s,y\). An arm pair is the matching edge \(p_i c_i\) **in the constraint graph**, represented physically by \(p_i-v_i-b_i-c_i\) when requested.

## 1. A physical obstruction at one price

Call a path with ends among the p,c sites free at its ends if it misses s,y and the two-edge approaches of each end to its own hub meet it only at the end. The own hubs are s for a p end and y for a c end. In particular one can use any simple F path with port ends. Even if the path uses other intact arms it suffices to check these actual incidences.

Let D be a power of two with \(D\ge8\). Such a path of price \(D-4\) must have one end of each type. Otherwise the own-hub closure adds four, impossible. Two vertex-disjoint such paths of price \(D-4\) are impossible when their four own-hub approaches also miss both interiors. Indeed join the two p ends through s and the two c ends through y. The two closures use different internal sites **even if an index occurs in both**, since one uses its v and the other its b. This gives one simple cycle of price
\[
                             2(D-4)+4+4=2D.
\]
In particular all F paths of that price with port ends pairwise intersect, including their endpoints. They need not have a common site. One such path gives a transversal of at most \(D-3\) sites at this scale.

There is also a simultaneous physical transversal over all D. Take a maximal vertex-disjoint family among all the F paths indicated here, allowing the prices to vary. At most one per power occurs. Thus the union meets every such path and uses at most \(O(\ln n)\) disjoint paths in an n-site graph. In the true minimum, on the guarded disjoint-path bound, its order is \(O(n^{1-\delta}\ln^\delta(2n))\). The bare bound on path count has no order hypothesis.

## 2. The single-scale inequality graph

Fix \(T\ge4\) a power of two. Use any simple graph J on the actual ports, with each edge realized by a true path in F of price \(T-2\), internally off every port and with pairwise disjoint open interiors. A new same-hub assignment of its two ends would give a dyadic cycle, so these are genuine inequality constraints of Pass 927.

Every two-step path in J lifts to an F path of price \(2T-4\). Thus its ends have different types, by §1 at \(D=2T\). In particular degrees are at most two. Two **vertex-disjoint** two-step paths are impossible at the same D. Therefore at most one connected component of J contains two or more edges.

On each path the types obey \(t_{i+2}=1-t_i\). A path of four edges would have like ends and price \(4T-8\). The eight-edge closure of Pass 927 uses the two hubs and one unused original three-edge arm. This is valid for \(m\ge3\), since its two internal arm sites miss F and the extra arm need only avoid the two endpoint indices. This excludes that path. A cycle must have length divisible by four. We have proved that J consists of a matching and possibly **one** path of two or three edges or one four-cycle, the four-cycle being impossible at \(T=4\) by the direct lift.

The disjointness assertion in §1 for F paths did not assume a simultaneous assignment of the switch variables. The reduction of J does require the stated privacy of the actual representative paths.

## 3. Exact same-scale criterion including the old pairs

Let M be the matching of all the arm pairs. Mark the at most four vertices of the exceptional component B of J if it exists. Off B, edges of J and M alternate on paths or even circuits. An edge common to the two sets can be kept once; equivalently its two copies make a two-edge cycle of inequalities. Any path through the outside from one B site to another, with no B site internally, starts and ends with M and thus has odd length. A direct M edge inside B also has odd length.

Consequently the **whole** system of these inequalities has a two-coloring if and only if every such outside join has ends on opposite sides of the bipartition of B. In fact outside paths ending at only one marked site can always be colored from it. The other outside components are bipartite. If the test fails, one of these outside paths together with a two-edge path in B gives an actual minimal odd cycle of inequalities. If a join is a duplicate edge of B, treat it as a compatible one-step join. This covers the case of two disjoint joins requiring simultaneous compatibility, including on a four-cycle. The unique exception may be essential, as in Vivian's physical low-degree control.

## 4. An absolute bound on one alternating chain at fixed T

Take a simple alternating path with r edges of J and \(r-1\) intervening matching edges. Its vertices must be distinct as **ports**, including when the endpoints have a common index. Use the three-step old arm for each intervening matching edge. The resulting physical price is
\[
                         r(T-2)+3(r-1)=r(T+1)-3 .              \tag{1}
\]
Interior old arms have distinct indices and are disjoint from all F interiors. The endpoints' own arms have not been used. At \(r=T-1\) the price is \(T^2-4\). Thus two disjoint alternating paths of this many J edges are impossible by §1. Even when a matching edge joins an end of one to an end of the other, the two four-edge closures use distinct sites there.

Any simple chain with at least \(2(T-1)\) J edges would contain two such paths, separated by one unused M edge. The same holds in an alternating cycle of exactly \(2(T-1)\) J edges, by leaving out both connecting M edges. Hence
\[
              \boxed{\#\text{J edges in a simple alternating chain}
                                      \le 2T-3 .}              \tag{2}
\]
If J is a matching except for B, at most one outside alternating component can contain \(T-1\) J edges. A failing outside join in §3 uses at most \(2T-3\) J edges outside B. It follows that whenever the equal-scale system is infeasible, it contains an odd cycle of at most
\[
                             2(2T-3)+1+2=4T-3
\]
inequalities, and every obstruction uses the vertices of the one exceptional B. The bound depends on the **actual power**, and gives no uniform bound on T.

This result concerns selected binary inequalities only. The original full formula can include paths with shared interiors, mixed exponents, and compatible choices with three or four switched edges. A two-coloring of this subsystem does not certify a legal switch. The converse implication is an exact contradiction certificate for any subsystem satisfying the input conditions.

## 5. A smaller certificate in the **full** switch problem

Suppose two paths of the same price \(T-2\) in F, with ends among the ports, are vertex-disjoint. They may use other ports internally. Operate just the arms of the four endpoints, or any superset. Every assignment forces a power. In fact if either path's endpoints receive the same hub it closes to T. Otherwise each path gives an s,y passage of price T, and they close together to \(2T\). The changed edges do not meet the opposite path, and the two visits at each hub are distinct. This argument needs neither a spare arm nor an old degree assumption.

In particular at one power in §2, if J contains two disjoint edges then **at most four indices suffice** to force a dyadic in the actual comparison. In their absence the private J system of §2 has at most two edges in one path (a triangle is excluded). The pair obstruction if any then needs at most three indices. This strengthens the size conclusion for the actual switch comparison while leaving §4 relevant to the *binary subsystem* alone. An analogous dichotomy for a family with arbitrary intersections only gives a transversal by one path at a power. See [SharedCenter](SharedCenter.md) for a loss of every uniform size bound in that case.
