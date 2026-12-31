# Exponential logical volume inside the fixed-receiver components

31 December 2026 UTC. A consequence of the [bare bipartite structure](receiver_bipartite_core.md) in [case 3](whole_component_bill.md#3-a-trichotomy-at-all-exterior-labels). The estimate uses [spaced short ears](spaced_short_ears.md) and no bound on the logical or physical degrees.

## 1. Local statement

Use one component W after the thinning in [the receiver proof](receiver_bipartite_core.md#3-every-edge-except-the-slots-to-y). Denote its assigned start by x, its unique contact on the opposite flank by y, and the whole set of its exterior contacts by C. Write \(r=|C|\) and b for the largest proper passage price at any pair of different contacts. The whole graph of W with its contacts retains the true slots and is strictly below N. Every site in W has its full logical star there. All slots inside W or incident with contacts other than y are bare. The graph F on W with x and the edges between W and x is bipartite.

Suppose the proper \(x,y\) menu has cardinality at least \(c_0 b\), with fixed \(c_0>0\). Let k count the prices of the parity needed by the [actual terminal test](receiver_bipartite_core.md#1-data). More explicitly these are the offered lengths m with \(\pi(x)+m+\pi(y)+d\equiv\sigma\bmod 2\). Use \(b\to\infty,\ k=o(b),\ r=o(b)\). In particular this covers the surviving bounded-contact list. Then there are constants \(c_1,c_2>0\) depending at most on \(c_0\) such that
\[
                          |W|\ \ge\ c_1 b\,\exp(c_2 b/k).         \tag{1}
\]
Here \(|W|\) counts **logical** sites only. The proof will also give \(k\ge1\) at large b. The estimate can allow \(r\le c_3 b\) with \(c_3\) sufficiently small. It applies to the price menu at the actual pair x,y, even though other contacts of W might have a much higher number of incidences than x or y.

## 2. Useful exits and one rooted path with few ordinary prices

Let U consist of all bases in W of nonbare slots to y and the sites with a direct edge to y that would produce the prescribed parity on extending any proper path from x. This last condition is well-defined by bipartiteness. The other y bases have direct edges and all lie on the **same** side of the bipartition. Call them silent.

For every base in U and every simple path from x to it in F, at least a fixed positive fraction of the maximum price of its y slot is available in the required terminal parity. For a useful unit this is immediate. For a nonbare serial slot this follows from [linear counts of both parities](linear_raw_parity.md) and independent summation. More explicitly, if one raw accounts for a fixed fraction of the slot maximum, hold the others fixed and use the count on it. Otherwise keep one raw unit pair for parity and vary all other raws, gaining the sum of their excess cardinalities by integer addition. Selecting one parity with the unit pair costs at most a factor two. The independent real joins number at most the raw count plus one and do not spoil the constant. This covers bounded prices by availability of the two parities. Write \(\kappa>0\) for a uniform coefficient. In particular the **entire** slot at any useful site has maximum at most \(k/\kappa\).

There is an expansion estimate for every \(A\subseteq W-U\):
\[
                    |A|\le C_1(1+r+|N_W(A)-A|).                \tag{2}
\]
Indeed retain A, its boundary in W and the actual contact vertices. Restore every incidence at A. They are all bare, including the silent edges to the actual y. Mark all sites outside A. All unmarked stars are present, so the inherited three-neighbor condition licenses [bare loss](embedded_loss.md). The same bound holds if only the nonbare bases are excluded from A.

Take a longest proper \(x,y\) path and discard its final y slot and the point x, leaving a simple path in W of order \(\Omega(b)\) since the last maximum is \(o(b)\) and the original length is at least \(c_0 b\). From this path to U the vertex linkage rank in W is \(\Omega(b)\). Indeed take a Menger separator D, allowing terminals, and use (2) on the union of components of \(W-D\) meeting the remaining path. Its exterior boundary in W lies in D. This proves the rank claim since \(r=o(b)\). In particular U is nonempty and \(k\ge1\). One may even target only nonbare bases, using the last observation about (2).

Trim the disjoint accesses at their last path hits. The latest hit measured from x is at distance \(\Omega(b)\) along the original path. Following the original prefix, including its initial x step, then that access gives a simple x-to-u path in F of length \(\Omega(b)\) for one fixed \(u\in U\). Now take a **longest** path P from x to that particular u in F. Its length m satisfies
\[
                              c_4 b\le m\le b .
\]
The upper bound follows by appending its actual y slot. By bipartiteness, one fixed correcting price of that slot puts *every* \(x,u\) path in the prescribed parity. Therefore the number K of **ordinary** \(x,u\) prices in F is at most k. The same fixed shift works even for paths using different intermediate sites of U. No through path uses y before its final incidence.

## 3. The distance from P to useful exits

For an integer \(R\ge1\), let \(J_R\) be the P sites reaching some useful base through F within R steps with no further P visit. A trivial path at a useful base is included. We claim that the union of the radius-R neighborhoods of \(J_R\) along P has size \(O(Rk)\).

Use coordinates from x along P. At a site i of \(J_R\) fix such an access of length \(d_i\le R\) to a useful base with y-slot maximum \(p_i\ge1\). Following the P prefix to i, this access and the final slot gives at least \(\kappa p_i\) **different** prescribed-parity prices in the interval
\[
                              [i,i+R+p_i].
\]
Every such use is simple. Different i need no simultaneous witnesses. Greedily select disjoint closed intervals of this kind in decreasing length, so their \(p_i\) sum to at most \(k/\kappa\). Each selected interval of length \(R+p_i\) pays for \(O(R+p_i)\) integer positions in the threefold enlargement with a further R steps at either end. These cover the asserted neighborhoods. The sum is \(O(R k)\).

Now allow arbitrary paths in F from P to U. By [spaced short ears §2](spaced_short_ears.md#2-all-changed-starts-at-once), at all but \(O(RK)\) positions of P every path of length at most R starting there has all its returns to P within R positions of its start. In particular a shortest such path to U has its last P hit there, and that hit belongs to \(J_R\). Consequently
\[
                |\{w\in V(P):\operatorname{dist}_F(w,U)\le R\}|
                                   =O(Rk).                    \tag{3}
\]
This argument allows unbounded degrees and overlapping accesses to the very same sites.

## 4. Growth and the alternative with many silent edges

Take \(R=\lfloor c_5 b/k\rfloor\), with \(c_5>0\) sufficiently small, so at least \(c_4 b/2\) P sites have distance greater than R in (3). Omit x if needed. Let A be the remaining set and take its successive closed neighborhoods in W. Through radius R they avoid U. By (2), a set of order at least \(|A|\) among them gains at least \(1/(2C_1)\) of its size at every step, since \(r=o(b)\). This proves (1).

One further consequence in case 3 with bounded r is that \(\Omega(b)\) **different silent bases** are necessary, after the additional ordinary sparse-destination test below. At the chosen x, for all \(z\in C-\{x,y\}\) require the proper \(x,z\) counts to be \(o(b)\). This can be imposed after \(o(H)\) losses. Otherwise there is a second dense choice on a linear list. No different Q destination exists by [the inversion test](receiver_bipartite_core.md#2-an-odd-bypass-would-change-many-individual-parities). A P destination is excluded by [the same-flank count](bounded_labels_prefix.md#2-ordinary-dense-systems), while off-L labels are paired as in [whole-component bills §3](whole_component_bill.md#3-a-trichotomy-at-all-exterior-labels), since altogether there are only \(o(H)\) labels. The two actual maxima in a pair can be unequal. Each chosen menu is dense in its own maximum, so addition retains that property. These tests use only actual contacts.

Delete only the silent edges, with their bases retained. All remaining \(x,y\) proper prices number \(O(k)\) in **both** parities together. Indeed for every permitted path to a remaining y base use the interval from its prefix cost to that cost plus its final slot maximum. This contains at least \(\kappa\) times the maximum in prescribed prices, so the same longest-interval selection as in §3, without the R enlargement, bounds the full union by \(O(k)\). There is still a proper \(x,y\) passage of length \(\Omega(b)\) by §2. The expansion leaves the connected open physical interior intact, with no new low sites except possibly the silent bases. Apply [the prescribed-entrance count](proper_terminal_count.md#1-statement) to all contacts of this physical region. With r bounded the other cost \(O(r^2\log(2+b))\) is negligible. Since every other count out of x is \(o(b)\), there are at least \(c b\) silent bases as stated.

In particular the entire nonnegligible \(x,y\) price count comes from **actual bare final incidences in one bipartition class**. We have not converted a silent edge into a vertex usable repeatedly on one passage, and do not conclude that the necessary exponential growth is impossible.

[Finite tests](check_receiver_bipartite_core.py) and [receipt](check_receiver_bipartite_core.txt) cover the pairing, contact parity, spacing and interval calculations.
