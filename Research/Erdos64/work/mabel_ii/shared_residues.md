# A common corrected-residue set, and a necessary factor of 64

1 January 2027 UTC. The [earlier fixed-rate phase argument](../astra63/plain_terminal_shadow.md#7-all-depth-phases-and-the-two-adic-part) compares two occurrences at the same station role. We use **all** roles on a consecutive interval together. Two different actual labels can be used by doubling the target and taking four arms on one cycle. The cheap prices here are provided by [the quantitative grid](power_grid.md), not a rate assumption on the entire price mesh.

## 1. Scope

Use a genuine ordinary logical X with the private physical and strict order data of [receiver return §1](receiver_return.md#1-data-and-quantitative-conclusion), logical order n, vertex expansion at least \(1/t\), and at most \(c_0n/t\) original low logical sites, for sufficiently small absolute \(c_0>0\). Suppose
\[
       t\le 2^{\xi\sqrt{\log_2 n}},\qquad
       P_*=\max_e p_e\le n\,2^{\xi\sqrt{\log_2 n}}                \tag{1}
\]
for a sufficiently small absolute \(\xi>0\). This price condition holds eventually in a common ordinary derivation with \(M=O(n)\) by [the true-price bound](upper_forks.md). It also allows X to be a subgraph keeping whole genuine slots.

Obtain the bare large block by [weighted reduction](fifth_power.md#1-weighted-reduction-to-the-bare-case). Use [long padding](long_padding.md#1-the-form-needed) at unit prices on the graph so obtained. Write \(J\subset E\) for its two graphs, T the central skeleton of J and H their common integer. The c in the upper endpoint of the return interval can be decreased by an absolute factor to account for the new expansion rate. Every E path between distinct J anchors is physically bare. As before H has a nontrivial odd part. On any subsequence with fixed H we have
\[
                                  \boxed{64\mid H}.               \tag{2}
\]
In particular \(H\ge192\) eventually. For an unbounded H we do **not** assert the divisibility, only the exclusion of every fixed H violating it. Neither this nor the numerical tests answer whether 192 itself can occur.

## 2. A whole list of positions

Fix H. Put \(m=H/\gcd(2,H)\) and \(Q=V(X)-V(J)\), of size \(q=n^{o(1)}\). Use [the clean path construction](receiver_return.md#2-a-bare-skeleton-with-long-returns). It yields a simple T path of \(\Omega(n/t)\) links, each clean including its internal one-joint groups. Its closed links have \(O(t)\) logical sites each. Individual fold failures number \(O(q\log n)=n^{o(1)}\) on that path by considering alternate links separately as in [the actual fold](receiver_return.md#3-folding-and-recording-true-offers).

On each successful link take a through passage with **\(m-1\) consecutive internal positions** carrying power offers, possibly one or two. This is the [exact series window and its spokes](../astra63/nested_power_spokes.md#pole-degrees-and-the-first-long-series-piece). One may use [the direct stopping expansion](../astra63/bounded_spoke.md#compress-only-exact-lengths) instead. It has common length at least m, extends to a passage, and its [internal positions](../astra63/bounded_spoke.md#spokes-along-one-path) have power arms disjoint from the passage off their starts. The latter proof checks orders through just the individual open size plus three, which are strict by omission of \(n-O(t)\) logical sites. Each conflicting pair of arms in the window has both prices at least two and gap **not a power of two**. This is because only the two choices through the same unused parallel alternative can conflict, and its exact length is that gap. For any other pair of prices \(a_i,a_j\) in the window, the prohibition
\[
                   a_i+a_j+|j-i|\text{ is not a dyadic}           \tag{3}
\]
holds by closing at the folded vertex. It applies even when the two actual final labels are different. This is an individual test in the successful fold.

Fix each indicated projection with its **true last label**, reinstating all the genuine slots of that projection as one menu V. Take its power a as the distinguished price. Orient the through passages in path order and complete the bare path P by using any passages on failed links. The arms are disjoint from all other links off their last labels, leave P at their own stations and stay off all anchors up to their last edge. We do not require two arms in one link to be compatible except for (3).

Delete from consideration every window with \(E(V)>C_1t\ln(2n)\) at any position, with \(C_1\) sufficiently large. This costs \(O(q)\) links. At each label two such witnesses on disjoint links make a dyadic via the short two-link diameter bound and independent intervals as in [receiver return §7](receiver_return.md#7-where-the-high-prices-are-paid). At most two links of our simple path can be pairwise incident. Each remaining V has at most \(C_2t\) logical steps.

## 3. Prices small enough to test

Put \(R=n2^{-\delta\sqrt{\log_2 n}}\), with a fixed \(\delta>0\) small enough compared with the exponents of [signed prices](../astra63/signed_global_tradeoff.md#4-closing-the-terms) and [the low-price grid](power_grid.md#1-the-scale-and-the-alternatives). Take \(\xi\) sufficiently small compared with \(\delta\). In particular \(R=o(n/t)\), while \(t^C=o(R)\) for every fixed C. At each station retain the residues of **all** prices of V through R.

* If \(a\le R\), keep that actual power as a low witness.
* Otherwise the menu at the same station and the very same label satisfies, for some \(e\in\{0,1\}\),
\[
  \forall y\equiv e\bmod\gcd(2,H),\quad
       \exists P'\in\{1,4,8,16,\ldots\},\quad
       y+P'\bmod H\ \text{is a retained residue}.                 \tag{4}
\]

Here is the price check in the second case. Write \(b=\max V>R\). The raw expansion of the actual arm is a sum of k genuine raw terms with at most \(k+O(t)\) unit costs. Some raw has maximum \(p'\gtrsim b\). Otherwise the summed two-unit margins and uneven interpolation with endpoint cost proportional to the largest raw maximum give \(E(V)\gtrsim b\) as in [weighted closure §3](../astra63/weighted_linear_closure.md#3-an-individual-large-raw-on-the-selected-arm), impossible. Also
\[
                              \min V=o(R).
\]
Indeed sum the signed **whole-slot** inequalities over the \(O(t)\) steps of the projection. At a slot of maximum p the error is \(O(p2^{-\beta\sqrt{\log_2(2+p)}}+1)\) for an absolute \(\beta>0\). For \(p\le\sqrt n\) charge just \(O(\sqrt n)\). For the other slots use (1) and the factor \(2^{-\beta\sqrt{(\log_2 n)/2}}\). The entire error is \(o(R)\) for \(\delta+2\xi<\beta/\sqrt2\), and \(E(V)\le C_1t\ln(2n)\). The minimum assertion follows. Take the chosen raw at the cost window of the grid theorem with \(r=H\) fixed. Its upper increment \(p'2^{-\alpha\sqrt{\log_2(2+p')}}\) is \(o(R)\), reducing \(\delta,\xi\) if needed since \(p'\gtrsim R\) and \(p'\le P_*\). Minimize everything else. Both cases of that theorem give (4), including the actual translation by the other costs. In particular (4) never asks for a different final label as the residue varies.

## 4. Using distinct labels by doubling

Give a station at position i measured from the first pole x of its link corrected coordinate \(z=\phi(x)+i\bmod H\). Its left and right approaches corrected by their exit potentials have residues z and \(-z\). Record over the \(m-1\) positions each z, its label in Q, the residue list of §3, the low or grid choice, and the distinguished low price when low. This gives \(n^{o(1)}\) vector classes since H is fixed. Take a single class occurring on \(n^{1-o(1)}\) links. If desired take alternate members to ensure every two links used below are disjoint. Every recorded label is outside E. Indeed the two original power offers at that role on two such links have the same price after including also those powers in the class, which costs at most \(O(\log n)\) choices per role by (1). Opposite approaches through this label give corrected sum twice that power. If the label lay in E this would be a simple path in induced E between different J anchors, hence bare with corrected sum zero. The odd part of H excludes this.

Let C be the subset of \(\mathbb Z/H\mathbb Z\) consisting of all retained residues at all positions in the vector class, each shifted by **both** \(+z\) and \(-z\). Let \(\mathcal D\) be the residues of arbitrarily large powers of two, that is the orbit after the two-part has been absorbed. Then
\[
                               (C+C)\cap\mathcal D=\varnothing .   \tag{5}
\]
Take a proposed pair with sum \(d_0\) in that orbit, retaining the label, position, actual cheap choice and approach sign for each entry. If they have the same label, take the two entries on different links, and close through the label using a long bare return. For **different labels** use the first specified entry twice at the first label, on separate links, and the other entry twice at the second, also on separate links. A short connection between the labels uses one record at each. At the last connection take the two remaining records. The corrected total is now \(2d_0\), still in the recurrent orbit. There are four arms and just two visits to exterior vertices, one at each vertex.

Here are the details of the return. Choose records for each connection at that step. Apply [the directional segment construction](receiver_return.md#5-realizing-the-selected-labels-in-one-circuit) on P, using the required direction separately at each end. Previously used closed links and short connecting paths cost \(O(t^2+t\ln(2n))\) sites in J. Prune off them and choose intact closed links with the next \(\lceil t^2\ln(2n)\rceil\) outward edges of P surviving, the two segments disjoint and missing the other link. The excluded positions by distance, missing sites and end effects are \(n^{o(1)}\), negligible in the class. With these link sets omitted except for the two exits there is a short join of price \(O(t^2+t\ln(2n))\), or the endpoint test after one further loss for the final long return. Use [long padding](long_padding.md#1-the-form-needed). It permits the initial forbidden set at this size. Any extra exterior labels are outside E already.

In the one- or two-label case, the short material forms one path of price \(w\le4R+O(t^2+t\ln(2n))\) between the last two exits u,v. Its corrected sum \(w+\phi(u)+\phi(v)\) has the required residue by the actual prices of the short connections. Choose an actual dyadic D at that residue below the upper endpoint \(cn/t\) and above \(2^{-H-2}cn/t\), by periodicity. For large n, \(D-w\) is in the available interval with residue \(\phi(u)+\phi(v)\). Its realization misses the already used material except at u,v. It makes a genuine simple cycle in the original graph. This proves (5). Separate prices tested in (5) need never be simultaneous on one original arm or on one original link.

For \(4\nmid H\), (5) is impossible already at one position. A low power gives its recurrent double with opposite signs. In (4) choose y zero modulo the odd part and of the prescribed parity, to obtain the same conclusion. This uses (4) on the actual translated arm menu.

## 5. A finite line test independent of the odd factor

Suppose \(H=Mq'\), where \(M=2^k,\ k\ge2\), and \(q'\ge3\) is odd. In this section M denotes only the two-part. Our window has \(m-1\) consecutive corrected coordinates with \(m=H/2\). Reversing signs and translating C by m as necessary, it contains all the positions
\[
                           1,\ldots,m/2-1.
\]
Indeed any run of \(m-1\) integers either lies between consecutive multiples of m or has one such multiple and at least \((m-2)/2\) sites on one side of it. Subtracting m from both shifts has the same effect as subtracting m from the corrected coordinate, since \(2m=0\bmod H\). Thus (3) and (5) are unchanged. Write \(x\in C\) also for membership of an integer representative. No two such representatives sum to \(M,2M,4M,\ldots\). This uses (5), including repetitions.

Here are the constraints at **each** retained station i.

* A low offer p has \(p\pm i\in C\). Since \(2p\) is not recurrent, \(p\in\{1,2,4,\ldots,M/4\}\). For two such stations (3) must hold if either p is one or their distance is a power of two.
* Otherwise there is a grid parity e. For every \(y\equiv e\bmod2\), some \(p\in\{1,4,8,16,\ldots\}\) satisfies \(y+p\pm i\in C\), including both signs.

For a finite interval of integer representatives \([-R_0,R_0]\) impose just these consequences of the grid condition.

1. At even parity take \(y=0\). The two prices sum to \(2p\), so \(p\le M/4\).
2. At \(e\equiv i\bmod2\) take \(y=i,-i\) separately. One entry is p itself, so \(p\le M/4\).
3. At each \(x\in C\) in the test interval with \(x-i\equiv e\bmod2\), take \(y=-x+i,-x-i\) separately. One entry added to x gives p, so \(p\le M/2\).

In these three tests the value two is never an option. All constraints are independent of the odd part. For the two short exceptions \(H=48,96\) use the full modular conditions directly on the indicated list. The following table gives the calculations. The final column is the number of additions including the contradiction.

| M | H when fixed | Last station | \(R_0\) | Original clauses | Checked steps |
|---:|:---:|---:|---:|---:|---:|
|4|any|1|4|60|1|
|8|any|5|8|513|10|
|16|\(q'\ge5\)|19|8|2699|82|
|16|48|11|full|1768|41|
|32|\(q'\ge5\)|39|18|11108|8169|
|32|96|23|full|7201|1999|

All six necessary systems are inconsistent. Each indicated last station fits \(m/2-1\), proving (2).

## 6. Proof certificates

[The formulas](grid_formulas.py) have a Boolean for membership of each tested position in C, a Boolean for each possible low witness or grid parity at a station, and conjunction witnesses requiring the two signed entries. Only the implication from a witness to both memberships is imposed. Each option requires its indicated disjunction of conjunction witnesses, also conditional on membership of x in test 3. At least one option per station is required. The sum prohibitions are negative pairs, or a negative unit at a repetition. Thus any actual vector class gives a model. No converse is needed.

[The compressed proofs](grid_proofs.drup.gz) are six consecutive lists of zero-terminated integer clauses. Each list ends with the empty clause. Run [the independent reverse-unit-propagation checker](check_grid.py) with standard Python, comparing [the receipt](check_grid.txt). At each step adding the negation of the new clause as unit assumptions to the preceding clauses already forces a contradiction. Every added clause is thus implied and the final empty clause proves impossibility. [Regeneration](derive_grid.py) used Glucose through python-sat 1.9.dev28. The checker does not use a solver. The graphs, asymptotic estimates and dictionary of station conditions are written proofs outside the scope of these certificates.

[Optional numerical search](probe_residues.py) uses the whole modular window and can additionally require the exceptional pairs of the low witnesses to form a noncrossing matching. It uses python-sat and is separate from the proofs above. A question mark means the conflict budget was reached. In particular the tests through 192 in this version have no further certified exclusion. The initial trial at 192 with **no** within-link price constraints admitted a numerical set. That trial is weaker than the necessary conditions here. No graph is furnished by such an assignment.

## 7. A strengthened search rule

There is a further necessary condition at a grid station, used in [the optional cap search](cap_grid_search.py). We give the proof to separate the search condition from the certificate in §6. Let \(T_i=\{a:a-i,a+i\in C\}\). In the following residue membership tests the two-phase orientation of a normalized position makes no difference, since replacing i by \(i+H/2\) just translates \(T_i\) by \(H/2\). The grid parity may be chosen anew as before.

For a fixed H divisible by four and a normalized i define \(B_i(t)\) to require all three intersections with \(T_i\) to be nonempty, allowing different witnesses. The three sets are
\[
       t+\{4,8,16,\ldots\},\qquad
       t+1+\{2,4,8,\ldots\},\qquad
       t+2+\{1,2,4,\ldots\}.
\]
For each t of the grid parity at least one of the following must hold.

* \(t+1\in T_i\), or \(B_i(t)\).
* \(t+p\in T_i\) for a recurrent power p.
* There are at least two **different** powers \(8\le p<M\) with \(t+p\in T_i\), each admitting an integer \(d\ge1\) with \(2d\le p-4\) and \(B_i(t+2d)\). As in §5, M is the two-part.

Indeed a full parity coset can use the second test at a suitable grid parity. Otherwise take the actual tree in [the grid proof](power_grid.md#2-the-tree-search-at-a-decreasing-relative-scale) with \(r=H\). A bounded nonunit cap has two true leads around a full two-terminal chain W. A fresh bivalent between its inner ends forces the first price type. Adding their edge forces the second type, with that edge itself giving price three after restoring the leads if they are adjacent. For the third, use a direct edge or common neighbor of the inner ends, or identify those ends. The last comparison has full internal stars and forces a dyadic opening. All these cap prices are bounded, so their actual translations fit the cheap window. They give \(B_i(t)\) when the cap starts at t.

Under failure of the first test, every node at that grid phase in the first half of the tree must be binary. If the second also fails, any affordable power in either of its branches is less than M, a fixed bound. Use the affordable cutoff one quarter of the low-price allowance of the grid proof. A bounded power on a continuing branch cannot terminate at a unit, by parity, and it must stop at a nonunit cap d levels down, giving the third test's restrictions. Two branches cannot both offer the same power, by the real dyadic from doubling. Under failure of the last test there must therefore be a power **above** the affordable cutoff at every such binary node, as each of its two branches offers a power. These high witnesses give exactly the [row contradiction](power_grid.md#3-the-grid-at-all-smaller-moduli) on that phase, using the first half of the tree. This proves the rule.

This test is independent of the six proof streams. The additional searches at 192 and 320 reached their chosen conflict budgets without settling feasibility. The code relaxes the physical problem, and no inference from a timeout is used.
