# A power saving on gaps in the actual terminal spectrum

**Scope.** This is a written asymptotic argument under the preceding graph, integer and comparison inputs, including earlier computer-assisted steps. The hypothesis concerns private physical expansions at fixed slot parameters and a genuine outside return. It is not a resolution of the one-defect minimum or of Erdős problem 64. No threshold for a finite search is obtained. See [the proof map](ViseClosure.md) for the separate tasks.

## Statement

Use [the fixed data](uniform_gap_ears.md#statement). More explicitly, work with connected logical graphs \(W\subseteq X\) inside a finite simple 3-connected logical host H. Every edge retained in X has one full private slot, either bare or as in [the physical model](general_pole_geometry.md#physical-bodies-and-decomposition). A logical subgraph takes whole slots. Suppose:

* The expansion of X is simple, dyadic-free and of order at most the [one-defect minimum](terminal_comparison.md) N, infinity allowed.
* Fix \(J_0\ge1,\delta_0>0\). Every real slot of maximum passage price p above \(J_0\) has an integer interval \([a,b]\) of through lengths with \(b-2a\ge\delta_0 p\).
* B bounds the **maximum physical lift** of every simple logical circuit of X. It need not bound orders of individual slots. For some fixed \(0<\delta\le1\) and C, at most \(CB^{1-\delta}\) logical sites of X, and at most that many of W, have any incidence missing from H.
* Distinct logical terminals s,t in W have a simple s,t return in X meeting W only at s,t and using no W edge.

List all distinct ordinary simple s,t prices in the expansion of W, adjoining zero, as \(0=k_0<k_1<\cdots<k_m\). There is \(\zeta>0\) at the fixed data such that eventually as \(B\to\infty\)
\[
                 \max_{1\le i\le m}(k_i-k_{i-1})<B^{1-\zeta}.          \tag{1}
\]
The prices are at most B by the outside return. The result is for **W itself**. It does not allow first deleting an extra connected subgraph of small order while silently charging all its edges by the number of deleted vertices.

## A pair whose two prices must be counted together

If the conclusion fails, choose increasing B with some gap \(g_{\rm gap}\ge B^{1-o(1)}\) below the physical price p of a path P. This is the contrapositive of the existence of **some** fixed positive exponent, with all constants of the hypotheses fixed. The orders in a contrary sequence grow since \(p\to\infty\), so \(N=\infty\) for this argument. All finite one-defect comparisons, even with copies, apply.

Use the following steps in this order.

1. [The polynomial comparison](logical_polynomial_interval.md), [the logical geometry](logical_gap_sections.md#logical-empty-runs-with-a-connected-exterior), [total prices on short paths](dyadic_sweep.md#total-price-of-every-short-logical-path-on-a-circuit) and [the arbitrary-return bound](logical_arbitrary_return.md) precede the gap proof. In particular their treatment of long returns does not use (1).
2. [Simultaneous short ears](uniform_gap_ears.md) on P and [the rotation argument](rotation.md) give [a matched rectangle](matched_rectangle.md) in W, with the genuine crossing outside as in [the minimal hull step](matched_rectangle.md#forcing-a-genuine-return-across-the-paired-section). Its two intervals are oriented from the outer ends toward the inner ends. Through paths are disjoint paths from the two outer ends to the two inner ends, allowing either bijection. The original through pair minimizes **total** physical price. A cheaper pair saves less than \(g_{\rm gap}\), as the two intervals together have length below \(g_{\rm gap}/10\). Either bijection joins to the unchanged P middle and tails in one s,t traversal.
3. The four genuine returns give short individual paths, so [the linkage estimate](rectangle_rank.md) bounds the rank between the two intervals. These single paths need not be mutually disjoint. The separator is used with the endpoints that actually lie on the other rail, as in [ordered windows](rail_windows.md). In particular one uses the underlying cleaned subgraph before reinstating the last between-rail witness when invoking the fan property.
4. Call the longer interval A and the other J. Choose the exponents in the order of [the window proof](rail_windows.md). The rectangle exponent can be arbitrarily small **after** the rank and cell exponents have been fixed. Thus \(d=|A|\gtrsim B^{1-a/100}\), measured in minimum physical prices, with \(k=\lfloor B^a\rfloor\) and \(h=d/k\) for fixed \(0<a<1/10\).

## Interior choices

For each of the ordered cells take exactly the actual total-price menu \(E_i\) of [the signed-growth application](paired_signed_index.md#the-usable-output), allowing all simultaneous ordinary slot choices on a disjoint through pair in that cell. Its two rail intervals are \(A_i,J_i\). A singleton \(J_i\) has the convention of a fixed point and a single traversal of the section off that point. The section off J is disjoint from all the others. The windows \(J_i\) are in order and can touch only at endpoints, allowing repeated singleton windows. All its exterior labels are on its own \(J_i\), apart from the stated small damage. A short arm within the cell joining \(A_i\) to an actual \(J_i\) site has been retained. Use [the optional restoration](rail_windows.md#all-short-targets-and-the-extra-cut) for this.

Let \(w_i=|A_i|+|J_i|\), and put \(M_i=\max E_i\). By the straight pair and actual concatenation,
\[
                  w_i=\min E_i,\qquad \sum_i M_i\le B.
\]
The terminal core of the section off J has shortest actual price \(|A_i|=(1+o(1))h\), by leaving the entire opposite rail unchanged. Every such single traversal has price at most \(M_i\). Each cell has polynomially bounded logical simple path length by the original fan cleaning. The damage and the labels in that cell cost \(o(h/\log^C(2B))\) for each fixed C, from the exponent separation in the window proof. Here C in this log estimate is arbitrary and need not be the damage constant of the theorem.

Keep the at least \(k/2\) cells with \(M_i\le 2B/k=:H_0\). From [the paired signed descent](paired_section.md), with [the single-label case](off_returned_arms.md) at a singleton, we have for each retained cell
\[
             |rE_i-rE_i|\gtrsim h/\log^{202}(2B),\qquad
                           r=2+\lceil2/\delta_0\rceil .
\]
This counts arithmetic combinations of the actual menu, with no claim of physical repetition. Write \(g_i=\gcd(E_i-w_i)\). The signed bound already rules out a constant menu. By [the bounded-modulus result](paired_gcd.md), \(1\le g_i\le G\) uniformly. All cell estimates are uniform by subselection of a contrary cell at each index.

## Actual end connections

In cell i choose a route \(A'_i\) between its A ends in the section, a realization \(J'_i\) of its straight J subinterval, and an arm from \(x\in A'_i\) to \(y\in J'_i\), with no other site on either. Let the arm price be \(p_i\).

* At \(g_i\le2\) use the two straight routes and the retained short arm. The latter has \(p_i=o(h)\).
* At \(g_i>2\) use the price and compatible traversal of [the power-arm statement](paired_gcd.md). The arm has a power price allowing 1 and 2, the largest power of two dividing \(g_i\) divides \(2p_i\), and \(p_i=O(M_i)\). Its label is an actual site of \(J_i\). The traversal on A may depend on the chosen arm. Use J straight.

The two routes are a permitted pair, hence \(|A'_i|+|J'_i|\le M_i\). Use the two prefixes to x and y together with the arm as the **front** connection, of cost \(F_i\). Use the suffixes with the same arm as the **back** connection, of cost \(T_i\). These are distinct tests, never both installed in one cell. Each costs \(O(H_0)\). Since the pair is legal,
\[
 F_i+T_i-w_i
   =2p_i+|A'_i|+|J'_i|-w_i\equiv2p_i\pmod{g_i}.
\]
This is the residue of a power with exponent at least \(v_2(g_i)\). For \(g_i\le2\) it is simply zero modulo the step when the step is two, or unrestricted when the step is one. A potentially different power for each cell suffices.

## Closure

Let \(z_i\) be the sum of the straight physical coordinates of the two left endpoints, each measured from the beginning of its respective rail. At a singleton use the coordinate of that one site. Then \(z_i\) increase with spacings at least \(h/2\) in total range at most \(2d\).

Take any two retained indices \(i<j\). Install just the back connection in i, the front connection in j and actual through choices in any of the intervening cells. Other portions are straight. Every sum
\[
                     z_j-z_i+T_i-w_i+F_j+
                         \sum_{i<l<j}(E_l-w_l)                          \tag{2}
\]
is a simple physical cycle length. Indeed the two disjoint routes between the closing connections can exchange their destinations at any intervening through choice. In either matching the two end connections join their ends into one circle. A shared J endpoint of consecutive positive windows is visited just once, with one arrival and one departure. Suppress all runs of zero J steps at one site. If the entire separating J segment has zero length, all intervening J windows are that singleton, and one A traversal joins the two end connections at the common J site. The connections may use a J segment of their own cell up to that joining point, with disjoint interiors. Through choices in other sections cannot visit either end connection internally. This proves (2), including when some of the contacts repeat. Only one choice per cell is made in each term.

Now [the independent-pair sweep](pair_interval_sweep.md) applies with \(H_0\) as the menu cap. The corrected end residues determine a common progression of admissible exponents on a positive fraction of the indices. Independent interior choices fill the required multiple of their common step. Thus (2) contains a power of two at least four, impossible in X. This proves (1).

## Review and reproduction

[The geometry review](rail_interface_audit.md) covers the rotations, matching, rank and availability of the through choices. [The signed review](paired_section_audit.md) covers the paired cardinality input. [The assembly review](paired_gap_audit.md) checks the end correction, bounded modulus, packet losses and scale selection. These reviews assume the earlier named inputs. The estimates have not been formalized end to end.

Run the [five signed checks](paired_signed_index.md#replays) and these additional controls with Python 3 and assertions enabled.

| Control | Saved output | Test scope |
|---|---|---|
| [check_rotation.py](check_rotation.py) | [receipt](check_rotation.txt) | Stub closures and the relaxed order example |
| [check_rail_audit.py](check_rail_audit.py) | [receipt](check_rail_audit.txt) | Expanded center paths, shared sites, singleton windows and rank inequalities |
| [check_paired_gcd.py](check_paired_gcd.py) | [receipt](check_paired_gcd.txt) | Residual attachments, price placements, physical closures and residue classes |
| [check_pair_interval_sweep.py](check_pair_interval_sweep.py) | [receipt](check_pair_interval_sweep.txt) | 61,200 endpoint pairs in finite menu systems, scale arithmetic and packet growth |

## What the bound controls

Even the first price is covered by the bound. If one uses only that price, the earlier [short-route theorem](logical_arbitrary_return.md) suffices. The new issue here is a hole **below an already available, possibly much longer, path**, where shortening by a large amount alone gives no contradiction. Equation (1) is an approximation statement at large scale. To turn it into an exact dyadic one still has to supply compatible outside prices with the required alignment, or argue by a different exact comparison.
