# A physical switch obstruction with no bounded full-bank core

2 January 2027 UTC. This answers the size question for the **complete** switch formula of Vivian 925–927 in one direction. It is a Level 4 adversary. All powers, both hubs and simultaneous switches of arbitrary subsets are tested. It has ordinary degree losses, and is inapplicable as a counterexample to the conjecture or to an assertion using the full ordinary degrees. The original selected-child fold is a different formula.

## 1. Statement

For every \(m\ge5\) and power \(T\ge64m\) there is a finite simple dyadic-free graph with m actual cleaned arms for which

* switching **all m** arms forces a dyadic in every assignment,
* switching **any proper subset**, including all but any one arm, admits a dyadic-free assignment,
* the complete switched system at all m arms has a minimal unsatisfiable family of m port inequalities, all at the single price \(T-2\) before adding the hub legs, and no other cycle clauses are necessary or present apart from duplicates.

All paths realizing the inequalities share one ordinary internal vertex. By [SwitchCores §5](SwitchCores.md#5-a-smaller-certificate-in-the-full-switch-problem), two disjoint same-price paths would instead suffice on at most four indices. This identifies a genuine distinction between vertex-disjointness of endpoint pairs and of their physical paths.

**Stronger variant in §6.** For \(T\ge512m\) the same full-bank formula occurs even when **every nonempty partial switch is obstructed**. Every port has degree at least three. Only the open spoke subdivisions are low. In this version a subfamily of the *full-bank clauses* must be distinguished from the clauses of the *same graph with fewer arms operated*. Their logical behavior is different.

## 2. Construction

Take m actual arms \(s-v_i-b_i-y\) with \(v_i-p_i,\ b_i-c_i\) as in SwitchCores. Use indices \(0,\ldots,m-2\) and an additional index q. Add a new site o joined by a separate subdivided path to **every** port. Spokes have no common sites other than o. Use length
\[
                         r(x)=T/2-1+8a(x)
\]
for the spoke to port x, where
\[
\begin{split}
 a(p_0)&=a(c_{m-2})=1,\qquad a(p_q)=-1,\quad a(c_q)=m,\\
 a(c_i)&=i+2,\quad a(p_{i+1})=-i-2\quad(0\le i\le m-3).
\end{split}
\]
These are positive lengths. No additional edge is used. Each old arm interior has degree three, both hubs and the center have high degree. No old port has a direct hub incidence.

## 3. Exact cycle inventory for every partial assignment

Perform the P or X switches of [Vivian 925](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf987241f2e22b4bfd265f8480da5ce7d0c605d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-925.md) on any subset, leaving other arms untouched. After o and the open spokes are removed, every cycle uses two intact old arms and has price six. Every remaining simple cycle in the physical graph must use exactly two whole spokes to different ports x,x'. Its complementary path outside the star has price \(2\le l\le9\). Indeed a direct old paired path has length three. The approaches to a hub have length at most three, and a simple path visiting both hubs uses at most one further complete old arm between them. A price two is possible exactly when both ports have been switched to the same hub. Unchanged ports have different ordinary neighbors, none of which is a hub.

The full cycle price is
\[
                         T+8(a(x)+a(x'))+(l-2).
\]
It lies strictly between \(T/2\) and \(2T\) by the choices of scales. It equals T if and only if \(a(x)+a(x')=0\) and \(l=2\), since \(0\le l-2\le7\). Thus the original graph is dyadic-free. After any partial switches its only dyadic cycles correspond **exactly** to a complementary pair of spokes whose two ports have both been switched and assigned to the same hub. In particular there are no other two-hub clauses that might shorten the core.

## 4. The whole Boolean obstruction

The exact port inequalities, when both indicated arms have been switched, are
\[
     p_0\ne p_q,\qquad p_q\ne c_{m-2},\qquad
     c_i\ne p_{i+1}\quad(0\le i\le m-3),
\]
where the port name denotes its assigned hub. In a switched pair one always has \(p_i\ne c_i\). With all switches made, the last group forces every \(p_0,\ldots,p_{m-2}\) equal. The first two together would force \(p_0=c_{m-2}\), impossible. On the actual ports the contradiction is one odd circuit of length \(2m-1\), using every displayed inequality and every old pair except that at q.

After coding by one Boolean variable per arm the m equalities or inequalities form a signed circuit on m variables with inconsistent product. Any omitted displayed inequality leaves a forest, satisfiable by propagation. So does every proper subset of selected arms, where only the induced constraints remain. In fact for a proper subset the assignment count is exactly two to the number of its connected runs on this index circuit, including value one for the empty set.

## 5. Scale and degree audit

Physical spokes have order proportional to T, and a large core in this family uses a growing T. The logical star alone has no high cost. Every port and every open spoke site is bivalent, so even though all switches preserve degrees at retained sites, none of the comparisons starts from the true one-defect minimum. In particular this family **fails** the necessary condition that every singleton switch already be obstructed in a true minimum. It falsifies a bounded-subfamily deduction just from actual dyadic avoidance, arm geometry and the complete all-arm formula, even with one common transversal site. It does not falsify a deduction using singleton minimality.

A branch replacement keeping the same two terminals and only a bounded number of through prices would require linearly many physical losses or exterior names by [AdditivePuncture](AdditivePuncture.md), under the one-defect order and completion guards there. Thus the ordinary missing degrees cannot freely be repaired inside private two-pole spokes while keeping the singleton prices. This is the precise point where the construction ceases to model the minimum.

## 6. Every partial switch can fail in that very graph

The following construction realizes the same full-bank clauses as §4 and additionally forces a dyadic whenever a nonempty proper subset is switched, in **every** assignment. Put the m arm indices in any cyclic order. Use the original arms and ports. Use one center o as before, replacing all the spokes by these new ones. Make a list of \(5m\) requests:

1. The m unordered port pairs of §4, each with requested closing length \(e=2\).
2. For each consecutive directed index pair \(i,j\) around the index circuit, the four pairs from \(\{p_i,c_i\}\) to \(\{p_j,c_j\}\), each with \(e=3\).

Give the requests distinct numbers \(t=1,\ldots,5m\) and choose any ordering of the two ports of each request. Build two separate paths from o to the two ports of that request, respectively of lengths
\[
                   T/2-1+16t,\qquad T/2-1-16t-(e-2).
\]
Give the paths fresh, disjoint open interiors, also between different requests. Shared ports are retained literally. There are no other edges. Now all old arm interiors are cubic, each port sees at least four spokes and the old arm, and both hubs and the center are full.

After **any** partial assignment, a simple cycle missing o has length six, since the open subdivisions cannot be used. One visiting o uses two entire spokes. Between their outer ends it has a path off o and all open subdivisions, of length l as in §3, allowing also \(l=0\) for two paths ending at the same port. Its total price is
\[
                    T+16(t_1'+t_2')+l-2-\eta_1-\eta_2,
\]
where each \(t_i'\) is the signed request number of that spoke and \(\eta_i\) is zero or one. Only a negative spoke of an \(e=3\) request has the latter value one. This price lies strictly between \(T/2\) and \(2T\), because \(T\ge512m\) and the absolute change is at most \(160m+7\). Since \(-4\le l-2-\eta_1-\eta_2\le7\), it equals T exactly when the two spokes are from the **same request** and \(l=e\). In particular no two routes to the same port can produce a dyadic.

Before any switches, the two ports of a request belong to different indices and their distance outside the star is at least four. Thus the original graph is dyadic-free. After all switches, every path between ports in the graph off the star has length two, if it exists. The \(e=3\) requests disappear from the formula completely. This leaves exactly the m inequalities of §4. Each inequality forbids two assignments at its two arms. The resulting \(2m\) clauses are even individually indispensable. Dropping one inequality leaves a spanning path on the indices. Its two opposite solutions violate opposite clauses at the omitted inequality, hence dropping just one of these clauses suffices for satisfiability.

Finally, for a nonempty proper selection take i switched followed by j untouched on the cyclic list. One of the switched ports of i is newly adjacent to s. In the graph off the star it has a true three-edge path to \(p_j\) via \(s,v_j\). Its \(e=3\) request now closes to T. This proves simultaneous failure of **every** nonempty selection with all physical labels and paths in one fixed graph.

The common o is the only shared internal site of the requested passages between distinct port pairs, apart from their possible common ends. The additional obligations on partial assignments have therefore placed no bound on the minimum full-bank core size in this degree-deficient model. The construction does not satisfy either full stars in the spoke interiors or the true original comparison for other surgeries such as deleting a long subdivision. Those are genuine remaining restrictions, separate from the Boolean tests.
