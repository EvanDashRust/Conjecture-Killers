# A length-three arm with two unit accesses cannot support the short-crossing bank

Take alternative 3 of [the short reduction](short_crossing_reduction.md#alternatives) with its [larger separation](short_crossing_reduction.md#a-larger-separation-for-the-paid-alternatives). We prove this alternative impossible for all sufficiently large M. It suffices to assume
\[
   L=\lceil\log_2(2M)\rceil,\quad \lambda=\log_2 L,\qquad
   J_0=\log_2 F\ge\lambda^8,\quad
   J_0^{10}=o(\log_2 a),\qquad |H|\le M/2^{J_0^{20}}.
\]
Here C is one logical cycle in an actual opening, of at most M steps. The short reduction supplies the displayed scale separations in the paid case. This result does not require any relation between the cyclic orders of the contacts of different records.

Use \(M/F\) or more private records, all of one of the following types. In both, \(t,u\) are sites of C of logical span at least a. All contacts on C are distinct and avoid H.

* A bare path \(t,x_1,x_2,u\).
* A bare tripod with additional C contact v, arm \(t,x_1,x_2,x_3\) at t, center \(x_3\), and each of its three through prices at most \(F^{10}\).

The open supports miss C and H. The two internal sites \(x_1,x_2\) have true unit edges to H. Thus at each contact of a record there are two consecutive arm prices to actual H labels, with no other contact or label on these paths. At t they are 2,3. At u in the pair case they are again 2,3. At u or v in the triple case they are \(d+2,d+3\) if the arm at that contact has d steps before reaching \(x_3\). Within one record only one link or endpoint arm is ever used. Different records have private supports outside H, including for these arm choices.

The sparse part is proved in [the light-pair calculation](paid_six_light.md). We give the complementary construction on repeated bin sets.

## Separate the rails needed for one passage

Trim C at H sites and the \(O(L^2)\) exceptional edges of [price trimming](route_trim.md), opening once more if necessary. Use chosen lower prices on the remaining stretches. They give integer physical coordinates of total range \(O(M)\) on \(O(1+|H|+L^2)\) stretches. A passage along a stretch is always a real one.

Use
\[
 z=2^{\lceil100000J_0\rceil},\quad
 B_s=z^4,\quad U_s=2^{\lceil J_0^3\rceil},\qquad
 B_l=2^{\lceil J_0^4\rceil},\quad U_l=2^{\lceil J_0^{10}\rceil}.
\]
For large M each B divides its corresponding U. Use \(B=B_s,\ U=U_s\) for pair records. For triple records, if at least half have t and v in different stretches or at physical coordinate separation at least \(U_s\), use just those and the small parameters. Otherwise use the remaining records and \(B=B_l,\ U=U_l\).

On each stretch partition the integer positions into bins of at most B sites grouped inside larger intervals of at most U positions. Use an aligned grid allowing cut-off pieces at the ends. In the large case take a uniform shift on each stretch so that t and v occupy the same B bin with probability at least \(1-U_s/B_l\). Retain those records for a fixed choice achieving at least the expected count. The total numbers of bins and larger intervals are \(O(M/B)\) and \(O(M/U)\), including short pieces. This uses \(U\ll M/L^2\) and \(U|H|=o(M)\).

The t and u contacts cannot share a U interval, because physical distance along it dominates the logical span. The v contact is either in the **same B bin as t**, or outside t's U interval. Independently color the U intervals active or passive. Keep records with t active and all contacts outside its U interval passive. Some choice retains \(\Omega(M/F)\) records. One can separate into a constant number of cases by the equality pattern of the B bins. In all retained records there is one active bin and either one or two passive bins. Passive bin portions may be used in a module without interfering with any of the active larger intervals.

Call a bin pair heavy if it occurs together in more than \(h=B/z\) records. In the two-bin cases drop the records of nonheavy pairs. For a triple with two contacts on one bin use the singleton bin as I in the light-pair calculation. In the three-bin case drop the records having two or more nonheavy pairs. Use their common bin as I, separating into at most three role assignments. All these drops together are \(O(M/F^2)\) by [the light-pair estimate](paid_six_light.md). In particular no independent-price assumption has been made on two uses of one tripod.

A bin has at most \(2B/h=2z\) heavy neighbors by counting contacts. In the remaining records a triple of bins uses at least two heavy pairs. Thus there are \(O((M/B)z^2)\) possible bin sets. Now \((M/B)z^2=o(M/F)\) in both cases. Omit sets supporting fewer than one hundred records, keeping \(\Omega(M/F)\) in total. Greedily select disjoint bin sets. Each choice removes at most \(3B\) records, since their tips are distinct. We obtain at least \(\Omega(M/(BF))\) disjoint sets, each with one designated active bin A.

## Three-track and two-track identities for a single path

In each selected set construct four passages with the same two ends on the active bin A. They continue A from left to right, and are otherwise confined to the given bins and their records. Their prices \(w_1,w_2,w_3,w_4\) satisfy
\[
                         w_1+w_2-w_3-w_4=6 .                     \tag{1}
\]
One option is the straight A interval. A gain below is the price change from the straight passage, including the entire intervening rail segment removed. We calculate each option separately.

### Two-contact records

Pick three records \(i,j,k\) in A order whose u contacts on the passive bin are monotone in one orientation. This is possible among five by the elementary monotone subsequence argument. For each pair use the excursion from A by the first record to the passive bin, along it, and back by the second. The gains \(G_{ij},G_{jk},G_{ik}\) satisfy
\[
                            G_{ij}+G_{jk}-G_{ik}=6 .
\]
Both rail costs cancel by monotonicity, and the middle record of price three occurs twice. Take the straight passage as the fourth term.

### The t contact alone on the active bin

Take three records \(i,j,k\) in t order. Write \(u_i,v_i\) for the two passive sites of record i. We require the segments \(u_i u_j\) and \(v_j v_k\) disjoint. This is immediate on separate bins. When u and v share a bin, first retain one common orientation \(u_l<v_l\). If three of those intervals have a common point, their u and v sites lie on opposite sides of a strictly separating point, by distinctness. Otherwise five intervals can be chosen pairwise disjoint. Repeatedly take the earliest right end and discard the intervals containing it, costing at most two each. Among five disjoint intervals, three are in monotone order after sorting on t. This ensures the required disjointness, interchanging u and v on these three records if necessary.

Use the following three replacements, always extending straight along A before and after the indicated contacts. Each step on a bin denotes the actual interval, and each step within a record denotes its private pair route.
\[
 \begin{array}{ll}
     t_i\ \to u_i\ \to u_j\ \to t_j, &\text{on }[t_i,t_j],\\
     t_j\ \to v_j\ \to v_k\ \to t_k, &\text{on }[t_j,t_k],\\
     t_i\ \to u_i\ \to u_j\ \to v_j\ \to v_k\ \to t_k,
                                      &\text{on }[t_i,t_k].
 \end{array}
\]
The first two gains minus the third give \(p_{tu}(j)+p_{tv}(j)-p_{uv}(j)=6\). In particular the long third line does not visit \(t_j\). The open parts of all record paths miss even the unused bin contacts.

### The t and v contacts together on A

Choose two records with t contacts before v in one orientation of A, and with \(t_i<t_j<v_j\). A common orientation is obtained by keeping at least half. Use replacements
\[
     t_i\to u_i\to u_j\to t_j,\qquad
     t_j\to v_j,\qquad
     t_i\to u_i\to u_j\to v_j.
\]
In the middle option use the actual t,v passage of j. In the last option neither \(t_j\) nor an extra A segment is used. The first two gains minus the third again equal \(p_{tu}(j)+p_{tv}(j)-p_{uv}(j)=6\). This is valid regardless of where \(v_i\) lies, since it is never on the open part of the \(t_i,u_i\) route. Reversal of the complete passage restores the ambient orientation if necessary.

## Serial closure to real labels

Use each construction on the **convex hull of all its A contacts**, extending by the unchanged rail where needed. Every option costs at most \(5B\), since it uses at most three bin portions of total price at most \(3B\) and at most three links each of price at most \(F^{10}\). Different constructions occupy disjoint active intervals and disjoint passive bin sets. The rest of the relevant U interval is available as an actual path, and all H labels lie outside its interior.

There are \(\Omega(M/(BF))\) disjoint constructions. Ignore any U interval with fewer than \(U/(BF^2)\) of them. Their total loss is \(O(M/(BF^2))\), so at least \(\Omega(M/(BFU))\) U intervals retain a list, using even the crude cap U constructions per interval. On a retained list in A order reserve alternating constructions for endpoint use. Each supplies a fixed position t with a price-two arm to H. At reservation sites use the unchanged active rail, except for a chosen endpoint arm when closing a subpath. These arms never use a varying construction.

Group the intervening constructions into consecutive strings of \(k=O(\log B)\) options, taking \(2^k>10kB+1\). Their price identities give one true choice of increment six per complete string. Indeed put \(x_i=w_1-w_3,\ y_i=w_2-w_4\) at each position. At the first subset-sum collision on the x's, two earlier subsets have sums differing by the new x. Realize that difference by the two x options on their symmetric difference and use the y options at the new site. This gives \(x_i+y_i=6\) as a difference on complete passages, with either sign arranged by the order of the two alternatives. The same test includes \(x_i=0\). All unchanged intervening rail pieces contribute equally. Incomplete strings at the ends can be ignored.

Use one reserved t at each macro boundary between complete strings. The cumulative low prices \(P_i\) along the resulting path between these positions are distinct integers of total span \(O(U)\). Indeed there are at most \(U/B+2\) disjoint active bins in the U interval, and each chosen local passage costs at most \(5B\). Keep a largest class of \(P_i\bmod6\). It has at least order \(U/(BF^2\log B)\) members. For any two kept indices \(i<j\), the genuine H-to-H path spectrum contains
\[
                        P_j-P_i+4+6[0,j-i]_{\mathbb Z}.             \tag{2}
\]
The two labels may agree. The summands are supported on entire physical passages, so every one of these prices is realizable.

Apply [Vivian 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md) at these coordinates, with Q equal to two and **all tested powers required to be powers of four**. To check this refinement, take the initial coordinate bound \(N_0\) to be the least power of two with odd exponent exceeding the final cumulative price. The half-length \(P=N_0/2\) is then a power of four. Choose the fine-bin count m on either half to be a power of two with odd exponent, the least such at least \(16/\epsilon\).

At every refinement the half-length is divided by \(2m\), still a power of four. All estimates in the paired-bin proof use only \(m\ge16/\epsilon\) and the count of levels up to fixed factors. The retained density reciprocal is \(O(BF^2\log B)\) and \(\log N_0\) is of order \(\log U\). With \(\epsilon\) chosen as there, \(\log m=O(\log B)\). Thus there are at least order \((\log U)/\log B\) levels before the last usable scale. This dominates \(\log B\) since \((\log B)^2=o(\log U)\) for both scale choices.

The paired-bin test therefore gives a power P of four with
\[
                    (1-\epsilon)P\le P_j-P_i
                       \le(1-\epsilon/2)P,\qquad
                     j-i\ge\epsilon P,\qquad \epsilon P\ge 8.
\]
This places P in the range of (2). Since \(P\equiv4\bmod6\), the residue is also correct. This gives a genuine dyadic or a power between different H sites on each of \(\Omega(M/(BFU))\) disjoint U intervals.

The open supports of the resulting paths are disjoint because the large active intervals are disjoint, all used passive bins are separate and lie outside every active interval, and all records are private off H. The [actual projection bound](simultaneous_apices.md#joint-projection-budget) is \(O(|H|L)=o(M/(BFU))\), a contradiction. Thus the third alternative is excluded. The variable-price final labels in other alternatives have not been identified as actual common endpoints by this argument.

## Finite controls

Run `python -B check_paid_six.py`. This [control](check_paid_six.py) tests the compulsory prefix vertex, all paired orders for seven records at a repeated passive bin, the single-rail price identities and the endpoint correction modulo even steps below 100. Its [receipt](check_paid_six.txt) is a finite check, separate from the written proofs and earlier scale estimates.
