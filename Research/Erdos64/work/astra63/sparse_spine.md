# A single branch for sparse physical deletion menus

30 December 2026 UTC. The conclusion of [the narrow branch theorem](nested_deleted_receivers.md) extends to few distinct lengths, regardless of spread, at **skeleton** ends. We give additional statements at the physical circumference scale. They include a concentration test at the slots responsible for two exceptional vertices.

## 1. Notation and result

Use an ambient finite simple 2-connected dyadic-free X of order at most N with d vertices below degree three. Write \(L=\operatorname{circ}(X)\). Take ordinary body trees as in [the physical scope](nested_deleted_receivers.md#1-physical-scope). We consider here rigid occurrences having a genuine exterior joining their ports. A whole root with no such exterior is outside this comparison. Each ordinary body has order strictly below N. At an occurrence P let R be its completed skeleton, marking the edge whose **actual network is the whole exterior**. For any skeleton vertex y take all simple paths in \(X-y\) at an arbitrary pair of distinct surviving skeleton vertices. A test has maximum p, number k of different lengths, and cost \(q=k+d+1\). The cost includes the original low vertices of X only once.

For some absolute \(\epsilon>0\) the following hold.

1. The occurrences admitting any test with \(q\le\epsilon p\) form a chain. At each such node there is only one possible receiver. A later node lies inside a real slot incident to every earlier receiver, in that receiver's own opening. If P is earlier and Q later then for any such tests
\[
                        p_P\le C q_Q,\qquad p_Q\ge2p_P .            \tag{1}
\]
There are \(O(\log(2L))\) nodes and the sum of the largest such p per node is \(O(L)\).
2. Even the occurrences admitting a test with \(q\le\epsilon L\) at a **nonport** receiver lie on a single branch. At each one there are at most two possible such receivers. If two, they are neighbors and their common real slot contains the only possible next node. At a strict ancestor in this chain every exceptional receiver is incident to the slot containing any fixed later node.
3. More precisely, for two nonport tests at different nodes P,Q, either their bodies are nested or \(L=O(q_P+q_Q)\). In the nested case with Q deeper, the same bound holds unless Q lies in a y slot for the earlier tested y. At one node with two different nonport receivers y,z, let \(T_e\) be the maximum true passage in their common slot e, taken to be zero if no such slot exists. Then
\[
                             L\le C(q_y+q_z+T_e).                  \tag{2}
\]

The two sparsity criteria differ. At a port, deleting the receiver may disconnect a large exterior from the observed core, so the second criterion is explicitly for nonports.

## 2. Three prices of an occurrence

Write U for the maximum true port-to-port length of P and V for that of its exterior. Both are positive. Any exterior edge lies on an exterior passage by 2-connectivity of X. The omitted side meets the rest only at its ports. Cycles contained in either side have length at most twice its respective maximum by the longer-arc argument in the through block chain. A crossing cycle uses one passage of each side. Consequently
\[
                        U+V\le L\le2\max(U,V).                      \tag{3}
\]
Also the maximum passage of any one real slot is at most U since it belongs to a terminal route in P.

At an internal receiver, a translate of the entire exterior menu occurs in the observation. For each real slot not incident to the receiver there is a translate of its whole menu as well, by the [exterior argument](nested_deleted_receivers.md#2-visibility-from-the-exterior). Indeed the surviving skeleton is 2-connected, the chosen ends are skeleton sites, and a single path suffices for each slot. The [linear ordinary count](linear_terminal_unbounded.md#1-statement) gives
\[
               V\le C q,\qquad
               p_f\le C q\quad(f\text{ any surviving real slot}).   \tag{4}
\]
The exterior has at most \(d+2\) low sites, and a real slot at most two. At a port receiver the whole test stays in P with that port deleted. This connected physical graph has at most three low vertices, the opposite port and the at most two affected neighbors. Thus \(p\le C q\) by the same theorem. A relative exception in part 1 cannot occur at a port if \(\epsilon\) is small enough.

Every tested path projects to a simple path in R. For edge weights equal to the maximum physical transit lengths, [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) for a simple 3-connected graph gives ten cycles covering each edge of a prescribed simple path at least four times. Thus
\[
                     p\le 5L/2,\qquad p\le 5U+V.                   \tag{5}
\]
For the second estimate charge zero to the marker in the cover. A cycle avoiding it costs at most \(2U\), and one using it has internal cost at most U. Pay the one possible actual exterior passage on the tested path separately. This is just a weight inequality. No zero edge is used on a physical cycle.

## 3. What the next node sees

For incomparable P,Q, the entire body P is in Q's exterior. There is a path between the ports of Q through any given edge of P, and it traverses P from port to port, by the physical inclusion rules. In particular
\[
                               U_P\le V_Q .
\]
By (3) and (4), two tests at nonports give \(L=O(q_P+q_Q)\). Together with (5) this also excludes incomparable relative exceptions.

Now let Q be a proper descendant of P in a slot e with endpoints r,s. Remove that slot and its open interior in X, retaining r,s and the true exterior of P. The rest is 2-connected: it expands \(R-e\), a 2-connected skeleton, and every retained network is a through graph. Let V' be its longest r,s price. There is an r,s transit in e through Q by the through property at each descent. Its two portions up to the ports of Q together with any r,s path in the rest give a genuine exterior path of Q. Hence \(V'\le V_Q\).

All cycles of the rest have length at most \(2V'\). A cycle projected at P using e has cost off e at most V'. Apply the same ten-cycle cover, charging zero to e, to get
\[
                     p_P\le 5V_Q+\boldsymbol{1}_{e\not\ni y}p_e ,
                                                                    \tag{6}
\]
where y is the earlier receiver. With (4) this gives \(p_P\le C(q_P+q_Q)\) at nonports. If e is not incident to y, then \(U_Q\le p_e\le C q_P\). Equations (3) and (4) at Q would give \(L=O(q_P+q_Q)\) again. This proves the asserted localization for the global criterion. For two relative exceptions, (5) also excludes this last case for small \(\epsilon\). Equation (6) then gives (1) directly. The sum and depth follow from (5) and geometric growth, and uniqueness at one node follows from [the two-deletion count](two_deletion_count.md#1-precise-scope).

## 4. Two exceptional sites at one node

For different nonports y,z, apply [the two-deletion count](two_deletion_count.md) in X. It gives \(p_y+p_z=O(q_y+q_z)\). Omit the possible common real slot e. As in [the two-arc argument](absolute_deletion_count.md#3-the-only-slot-both-tests-could-miss), every cycle in the remainder has length \(O(q_y+q_z)\). In the present setting a cycle internal to the exterior network is seen after either deletion. Indeed that network is part of the large 2-connected block in both cases. Every real slot other than e is seen in at least one deletion, and a projected cycle containing both receivers but not e can be opened by a connector between the two arcs and the longer arc retained in one deletion.

If e exists, the remainder is connected and has at most \(d+2\) low sites. Apply [linear omission](linear_omission.md#1-statement) to the y,z menu there, at its maximum V'. An interval of excess \(cV'-C(q_y+q_z)\) or better, closed with e at minimum, must miss every dyadic, so \(V'=O(q_y+q_z+T_e)\). All cycles using a transit of e are covered. Any cycle inside e has length at most \(2T_e\). This proves (2).

Thus two sites with q sufficiently small relative to L require \(T_e\ge c_1 L\) with \(c_1>0\) absolute. No third site can qualify at the same node since its deletion would preserve e with that full price, contradicting (4). Every later exceptional node must be inside e, the only real slot incident with both. Moreover if both q are \(o(L)\) then \(V'=o(L)\). Indeed \(T_e\le L\) by lifting a circuit with e, and every internal gap of e is \(o(L)\) by the [connected gap theorem](vanishing_gaps.md) with at most two low sites. An interval of excess \(\Omega(L)\) in the remainder would absorb the whole e menu as in the two-arc proof, impossible. This shows actual exterior concentration even if no numerical slope for the minimum of e was known in advance.

## 5. Scope and controls

The global condition tests the **whole** pair menu with the original exterior allowed. Tests restricted to one side or to a specified interface choice need separate analysis. Many distinct lengths may still all miss a prescribed set of targets. The theorem does not settle the exceptional branch or the unrestricted conjecture.

[Controls](check_sparse_spine.py) and [receipt](check_sparse_spine.txt) test the weighted cover consequences on small skeletons. The [nested path checks](check_nested_deleted_receivers.py) concern the actual exterior transfer. No numerical value of the constants is claimed.
