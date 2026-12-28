# An irreducible first failure for the two-lead singleton

Use the admissible ordinary bodies of [physical geometry](general_pole_geometry.md), of order strictly below the one-defect minimum N. A body P has two bivalent terminals, all other degrees at least three, and is simple, 2-connected and dyadic-free. Let \(L(P)\) be the actual terminal menu and set
\[
             Y_P=2+L(P),\qquad e_P=E(Y_P),\qquad
             E(A)=\max_{[a,b]\subseteq A}(b-2a)
\]
for nonempty finite A, using all integer intervals, including singletons. We study failure \(e_P\le0\) of the [unit-surplus condition](bounded_gap_singleton.md) (W). A proportional threshold on the maximum is a separate test.

**Finite alternative.** If any admissible body fails, there is a failure P with the following properties.

1. Every smaller ordinary body occurring privately in P passes, including every immediate constituent. The root has nonadjacent terminals and a rigid opening.
2. Any physical slot over admissible bodies with nonempty price set \(A'\subseteq Y_P\) and with at most \(n_P=|P|\) open vertices has exactly one body, two ordinary leads, the same open order and **the same price set**. Its edge count cannot be smaller either. The claim allows either contact count at the start of the replacement test.

Consequently pure price-set containment cannot by itself force a strict order-preserving descent in all cases unless the failures are altogether excluded. A passing replacement with its prices contained in a failed Y is already impossible by monotonicity of E. The point here is to rule out even a preliminary strict decrease that still fails. This does not apply to a context-dependent replacement changing prices, nor to a proportional failure where positive additive excess is present. A physical replacement with individually inadmissible constituents is outside the statement. The constituent order bound is automatic inside an admissible modified parent, or if the replacement is strictly smaller than a slot in a one-defect minimum.

## Choosing the failure

Minimize the integer
\[
                               V(P)=n_P+e_P
\]
over failed bodies. This quantity is positive on every body. Indeed with d the shortest terminal distance, \(e_P\ge-d-2\) and \(2d\le n_P\) by two internally disjoint terminal paths. The order is at least five since three sites cannot have the required degrees and on four sites the degrees force a square. Thus \(V(P)\ge n_P/2-2>0\), so orders at a fixed V are bounded.

If Q is a smaller private ordinary body in P with all its internal stars intact and no outside contacts except its two terminals, link the parent terminals disjointly to those endpoints by 2-connectivity. Neither parent terminal can be an internal site of Q by degree. First-hit links miss the interior, so every transit of Q can be inserted. For any such pair of flanks of combined length t,
\[
     Y_Q+t\subseteq Y_P,\qquad
     V(P)\ge V(Q)+n_P-n_Q-t,\qquad t\le n_P-n_Q.               \tag{1}
\]
Each edge of a flank corresponds to one site outside Q. This includes every constituent in a real chain with identifications.

Among V-minimizing failures first take one of smallest order. Then (1) shows that all its proper private bodies pass. A slot on k passing bodies with z identifications among its \(k+1\) joins satisfies
\[
         A=\sum_i Y_i-(k-1)-z,\qquad
         E(A)\ge\sum_i e_i+k-1+z\ge 2k-1+z .                   \tag{2}
\]
Consequently no parallel opening is possible. Both alternatives cannot be bare by simplicity, and a nonbare one with either kind of opposite alternative gives a cycle interval of nonnegative excess. The cycle lower price is at least three. In particular the parent terminals are nonadjacent.

In fact **every V-minimizing failure with nonadjacent terminals** has all proper private bodies passing. Otherwise a failing Q forces equality in (1). Every pair of disjoint flanks must use all exterior vertices. Neither parent terminal coincides with a Q terminal, since it would already have two incidences inside Q and all other material would be separated by the second Q terminal. Write the two flanks as
\[
                      x=x_0,\ldots,x_a,\qquad y=y_0,\ldots,y_b
\]
ending at the Q terminals. The second edge at x cannot lead along its own flank, since this would shorten it. No unused exterior vertex exists, and no further edge enters Q's interior. Thus the edge is \(xy_j\) for \(j\ge1\) by nonadjacency. Similarly y has an edge to \(x_i,\ i\ge1\). Using these two edges and the respective tails shortens the combined cost by \(i+j-2\). If that difference is zero, \(x,x_1,y,y_1,x\) is a square. No prescribed matching of the two flanks was necessary.

Now choose among V-minimizing failures with nonadjacent terminals one of **largest** order. Then minimize the cardinality of its menu and finally its edge count. The class is nonempty by the first choice and orders are bounded. The private-child conclusion holds by the preceding paragraph.

## Exact replacement accounting

Suppose the proposed price set \(A'\subseteq Y_P\) uses a slot with \(a\) open vertices, where \(a\le n_P\). A bare edge is impossible since \(\min Y_P\ge4\). For any nonempty word of k bodies \(Q_i\) with z identifications, the [physical formula](realized_grammar.md#exact-transitions) and interval addition give
\[
       a=\sum n_i-z,\quad E(A')\ge\sum e_i+k-1+z,\qquad
       a+E(A')\ge\sum V(Q_i)+k-1 .                             \tag{3}
\]
At least one term fails by (2) and \(E(A')\le e_P\). Its V is at least \(V(P)\), and every other term has positive V. Since \(a+E(A')\le V(P)\), we get equality throughout, with just one body Q and
\[
                     a=n_P,\quad V(Q)=V(P),\quad n_Q=n_P+z .
\]
A direct terminal edge in Q would put \(3-z\in A'\), impossible. The largest-order choice now forces \(z=0\). The cardinality tie-break yields \(A'=Y_P\), and the edge tie-break excludes even a drop in number of edges.

No relative-gap hypothesis enters. Thus for any proposed gap threshold there is either an irreducible private-first failure with a gap at that scale, or one with no such gap, if there is any failure at all. A subset need not inherit the absence of a large gap. The choice does not assert that **every** body of smaller order passes. For a failure chosen instead by minimum order over all failures, every smaller body passes, and a smaller open slot with two ordinary leads is already impossible by (2). Possible one-body substitutions using identifications are why (3) is useful.


## Further finite consequences

* Put \(k=-e_P\ge0\). Every failed admissible body Q of smaller order, even outside the derivation, satisfies \(n_P-n_Q\le k+e_Q\le k\). Thus the unconstrained smaller-order test already holds through \(V(P)-1\). For a root opened circumference M we also have \(k\le\lfloor M/2\rfloor+2\). Indeed the two roots are on a common logical cycle so the shorter logical arc has at most \(\lfloor M/2\rfloor\) edges. Each edge contributes at least minus one in interval excess, by (2) in the nonbare case, before paying the two leads.
* No proper connected subgraph of P retaining both terminals with degree two and all other retained sites of degree at least three exists. Such a graph is a chain of admissible blocks by [the block-chain comparison](general_pole_geometry.md#physical-bodies-and-decomposition), since a single hanging branch would violate N. With two ordinary leads it supplies exactly the prohibited smaller or equal-order slot, using the edge tie-break in the last case. In particular **no two vertices of degree at least four are adjacent**, even if removing the edge destroys 2-connectivity. The removal keeps the graph connected.
* Every actual proper slot inside P is itself irreducible to a strictly smaller open order by a physical sub-menu in the grammar. Otherwise substitute in P. The degree and contact argument of [the strengthened grammar](strengthened_grammar.md#terminal-multiplicities-do-not-constrain-dominance) gives either a forbidden one-defect witness below N or a body of smaller order with its terminal menu contained in \(L(P)\), contradicting the V choice. For equal open order a strict shrinkage of the **root** terminal menu contradicts the menu tie-break, and at unchanged root menu a drop in edge count contradicts the edge tie-break. An inner menu shrinkage need not strictly shrink the root menu.
* Consequently if k' children form an actual internal slot with z identifications, \(z\le\min_i\min L_i\) by the [direct deletion](strengthened_grammar.md#a-direct-reduction-paid-by-identifications). No membership in a least one-defect graph is needed for this local consequence.
