# A finite set of off-path vertices controls every large contact group

31 December 2026 UTC. This applies [outside piece concentration](outside_piece_concentration.md) to **all choices of the incidences at once**. The cut is in the original graph. In particular a single connected outside component can require many labels before cutting, and is allowed arbitrarily large order or diameter.

## 1. Statement and uniform form of the input

Use the longest path P, length n, and absence of linear-width arithmetic progressions of bounded step in its terminal menu as in [the preceding result](outside_piece_concentration.md#1-statement). Given \(\epsilon>0\), there exist **fixed** integers b,r such that for all sufficiently large n one can choose
\[
          Y\subset V(G)-V(P),\quad |Y|\le b,\qquad
          E\subset V(P),\quad |E|\le\epsilon n,
\]
so that **every** component of \(G-(V(P)\cup Y)\) has fewer than r different neighbors in \(V(P)-E\).

The conclusion also holds under just this combinatorial input. In \(F=G-V(P)\) take arbitrary disjoint connected pieces with distinct stations on P assigned to them, each station adjacent to its assigned piece. Every sequence with \(o(n)\) pieces and maximum assigned load \(o(n)\) has total assigned load \(o(n)\). This was proved there with those price assumptions. No assumptions on orders, multiplicities, degrees or numbers of alternative neighbors are added here.

For each fixed \(\eta>0\) the input supplies an integer \(r\ge2\) and \(\delta>0\), such that whenever **all** assigned loads are between r and \(\delta n\) the total is less than \(\eta n\). Otherwise choose successive violations with \(r=j\), \(\delta=1/j\), passing to a subsequence with n increasing. There are at most \((n+1)/j\) pieces and the maximum load is at most \(n/j\), impossible.

## 2. First cut by paths

Take the last assertion at \(\eta=\epsilon/3\), decreasing \(\delta\) to at most one. Call a connected set in F large if it has more than \(\delta n\) different neighbors on P. The number of disjoint large sets is bounded by a constant s. Indeed, given a diverging number of them, take a diverging sublist of length \(j=o(n)\). Assign each \(\lfloor\delta n/(2j)\rfloor\) new adjacent stations greedily. Even if their neighborhoods coincide, fewer than \(\delta n/2+1\) stations were assigned earlier, so this is possible, contradicting the input.

There is a union Q of at most s vertex-disjoint simple paths of F meeting every large set. Here is the full argument. In a depth-first spanning forest of the current graph, the shallowest vertex of a connected set is unique and is ancestor to all its vertices, since every edge joins comparable vertices. Among large sets choose U with this top as deep as possible. Remove the root path ending at its top. Any large set meeting U had top on that path, by comparing both tops at a common vertex. Thus every surviving large set is disjoint from U. Repeat in the remaining graph. The chosen U's are disjoint, so at most s paths suffice. We retain the separate paths making up Q even if the original graph has edges between them. Singletons are allowed.

Take a maximum number of distinct P stations assigned to components of \(F-Q\), requiring every used component to have at least r assigned stations. The upper bound \(\delta n\) on each load holds automatically. Call the assigned set \(E_0\). Thus \(|E_0|<\epsilon n/3\). Every component has fewer than r neighbors on P outside \(E_0\), since otherwise all these additional stations could have been assigned to it.

## 3. Replace the paths by boundedly many vertices

Consider records from \(x\in V(P)-E_0\) to \(q\in Q\) of either sort.

* There is an actual edge xq.
* There is one component W of \(F-Q\) adjacent to both sites.

Choose a maximal family with distinct x, no W used twice, and at most \(\lfloor\lambda n\rfloor\) records at each q. For any fixed \(\tau>0\), taking \(\lambda>0\) sufficiently small and fixed forces **every** such family, even without maximality, to have size below \(\tau n\) eventually.

Indeed otherwise diagonalize to obtain a contrary sequence with \(\lambda\to0\), \(\lambda n\to\infty\). On each of the at most s paths in Q group consecutive vertices greedily up to the first time the cumulative number of records reaches \(\lambda n\), then begin again. Each group has at most \(2\lambda n\) records, and there are \(O(s+1/\lambda)=o(n)\) groups including leftovers. Adjoin to a group the whole components W of its records. The resulting pieces are connected and disjoint, because the path groups are disjoint and the W's were used only once. The records assign at least \(\tau n\) distinct stations to these pieces with maximum load \(o(n)\), a contradiction.

Take \(\tau=\epsilon/(3(r+1))\) and such a fixed \(\lambda\). Put in Y all saturated q, at most \(3/\lambda\) sites for large n. Enlarge \(E_0\) to E by adding the selected starts and every P neighbor of each used W. The extra charge is at most \(r\tau n\) by §2, so \(|E|\le\epsilon n\). For any start outside E every record ends in Y. Otherwise it is a fresh direct record or uses an unused W, so it could have been added.

In \(F-Y\) no component meeting \(Q-Y\) has any neighbor on P outside E. Indeed follow a connection from such a neighbor up to its first visit to Q. This gives a forbidden record. All other components lie within individual components of \(F-Q\) and have the bound from §2. This proves the result.

The exceptional set E is a set of **contacts**. The proof gives no degree bound there. Incidences to E must be accounted for in any later argument using the full stars of a surviving piece. Likewise Y need not have bounded order independent of \(\epsilon\).

[Finite controls](check_finite_outside_cut.py) and [receipt](check_finite_outside_cut.txt) test the divisor optimization, DFS intersection rule, and cut construction on small instances. They do not evaluate any asymptotic constant.
