# Paid records on long physical paths, with arbitrary multiplicity

29 December 2026 UTC. This combines [the no-girth incidence proof](dense_paid_tripods.md), [the repeated-pair extension](grouped_paid_tripods.md) and the elementary sections of [paid six](paid_six.md). It concerns fixed bounded prices on one family of disjoint physical paths. Openings are simple and private outside their terminal labels.

## Theorem

In finite simple dyadic-free graphs of order at most N take vertex-disjoint oriented physical paths with a total of M sites, \(M\to\infty\), on \(o(M)\) paths. Let H be \(o(M)\) sites outside them. Use private records with the following data as in [linear packing](linear_packing.md#3-physical-pricing-of-the-prefix).

* A pair has primary tips 0 and 1 on the paths. A triple has also a third tip 2. All tips are distinct. The primary tips are on different paths or have path distance tending uniformly to infinity. No condition is needed on the relative position of the third tip.
* A record has a positive arm price \(b_0\) with alternatives in a finite menu U containing \(b_0\). Its other prices are \(b_1=0\) for a pair and positive \(b_1,b_2\) for a triple. A chosen pair of tips has an actual passage of the sum price, permitting the variation of arm 0 when used. All open parts miss the entire path system.
* A record can instead pay from a primary tip to a site of H with prices \(a_i\) for \(i=0,1\), using a path which may additionally pass its other primary tip but no other path site. These two prices satisfy \(a_0+a_1=2c+b_0+b_1\) with c a power of two. For varying U the two-part of the difference gcd divides \(2c\). For constant U the two-part of \(b_0\) divides c.
* The prices and menus have an arbitrary common fixed upper bound. Every test uses at most one route of each record. Different supports are private off H and the paths, no through route meets H, and a payment meets H just at its actual last site.

Then the number of records is \(o(M)\). In particular the result excludes a positive density even if many of the records recur between just two long paths. No independence is assumed between different traversals of the same record. This claim does not treat an unbounded menu cutoff.

## 1. Reduction to repeated bin sets

Assume there is positive density along a subsequence. Keep a positive fraction with common exact data including the type. In the triple case either all three pair distances tend uniformly to infinity on a positive fraction (distance between paths means infinity), or take one bounded-distance pair on a positive fraction. This dichotomy follows by testing all fixed bounds and taking a slow diagonal. In the second case one tip is 2. Fix the other tip, order and distance of that cluster. Thin by a further constant to ensure disjoint closed cluster intervals, avoiding all tips of the other retained records. This is possible by bounded distances and distinct tips.

For each large integer B divide each path into successive bins of B sites with a possibly shorter last bin. For fixed B the number of bins is \(O(M/B)\) eventually. Remove clusters split by boundaries, at most one per boundary by disjointness. Index a record by the **distinct occupied bins**, two or three, with roles attached. Straight tips have different bins for B fixed and M large. For a pair of bins use the number of records incident to both, disregarding roles, as its multiplicity.

There are some \(\epsilon>0\) and a fixed positive density such that for every sufficiently large fixed B the following retained system has that density for M sufficiently large:
* with two occupied bins retain records whose bin pair has multiplicity at least \(\epsilon B\),
* with three occupied bins retain records having at least two such pairs.

Otherwise choose \(B\to\infty\) sufficiently slowly on a subsequence so a positive density of records has a pair of multiplicity \(o(B)\) in the two-bin case, or two such pairs in the three-bin case. More explicitly, if the assertion fails at half the available density, choose successive thresholds \(1/j\), arbitrarily large fixed widths failing that threshold and then graphs arbitrarily far out failing at that width. We may require \(B|H|=o(M)\) and \(B\) times the number of paths to be \(o(M)\) in these choices. In the three-bin case retain a common incidence of the two sparse pairs. Color the bins independently by role, keeping matching records, using just the primary roles for clustered records. This leaves a positive fraction for some coloring. In the two-bin case apply [dense paid pairs](dense_paid_pairs.md) when it is an exact pair or [dense paid tripods](dense_paid_tripods.md) generally. With three bins apply [grouped paid tripods](grouped_paid_tripods.md). The resulting \(\Omega(M/B)\) disjoint-off-H power openings at a common price contradict \(|H|=o(M/B)\).

Now **fix B** large enough. In each bin at most \(2/\epsilon\) other bins have the required multiplicity to it, by distinct tips. Thus only \(O_\epsilon(M/B)\) occupied sets with roles can remain, using the two large pairs at their common bin when needed. Put \(Q=2b_0\). Take B large enough to discard sets with fewer than \(20Q^3\) records and still keep a positive density. Greedily choose disjoint sets of bins from these, losing at most \(3B\) records per choice. We have \(\Omega(M/B)=\Omega_B(M)\) chosen sets. On each keep at least twenty records with common primary coordinates modulo Q in the respective bins. We call the bin of tip 0 active, all other bins passive.

## 2. What one set supplies

Write \(t,u,v\) for tips \(0,1,2\), and put \(p_{ij}=b_i+b_j\). Take the whole active bin as the local section, with its linear endpoints. Options are simple physical passages between these two ends supported on this bin set and its records. We may follow the straight section. The gain of another option means its length minus the straight length. There is a bounded finite set of options whose difference gcd g divides both \(2b_0\) and \(2p_{01}\), and also divides every \(u'-b_0\) for \(u'\in U\). We verify these claims with the elementary identities.

First choose three records \(i,j,k\) in order on t and monotone on u. This is possible among five. For any two of them detour over the corresponding pair of crossings and their u interval instead of the t interval. With gains \(G_{ij}\), etc., we have
\[
                          G_{ij}+G_{jk}-G_{ik}=2p_{01}.
\]
Both rail gaps cancel. Vary arm 0 in just one crossing to get each of the stated menu differences. For pairs this already gives the whole assertion. For triples add the following choices, using extended straight passages as needed so the section ends are unchanged.

* Suppose t is the only active tip of each record. Take three records in t order \(i,j,k\) with the \(u_i,u_j\) and \(v_j,v_k\) intervals disjoint. This is automatic on distinct passive bins. In a common bin use three monotone disjoint clusters, interchanging the u and v names in this construction if necessary. Choose the three detours
\[
             t_i u_i u_j t_j,\qquad t_j v_j v_k t_k,\qquad
                        t_i u_i u_j v_j v_k t_k .
\]
Consecutive tips from one record mean its through route. Different records in the same bin are joined by its rail subpath. The first two gains minus the third equal \(p_{01}+p_{02}-p_{12}=2b_0\). The third detour never needs \(t_j\).
* If t and v are clustered on the active bin, orient it so \(t<v\), then use two records with \(t_i<t_j<v_j\). Use the detours
\[
                  t_i u_i u_j t_j,\qquad t_j v_j,\qquad
                               t_i u_i u_j v_j ,
\]
where the middle detour uses the record passage. The first two gains minus the third give the same \(2b_0\). Reverse the whole traversal if necessary.

Thus g is positive and bounded, and \(2^{\nu_2(g)}\mid 2c\). The identities need no two options on the same set simultaneously. All omitted contacts are unchanged ordinary rail sites if traversed.

For endpoint use pick two records i,j with \(t_i<t_j\) in the **original** active order. Use \(t_i\) as the anchor. It can start a segment, paying \(a_0\) to H. It can end a segment, paying
\[
                      p_{01}+|u_i-u_j|+a_1
\]
via the first crossing, the indicated passive gap and the second payment. The unused opposite primary tip of the last payment, if visited, is \(t_j\), **after** the segment ends. At a start any extra visit is in the passive bin of that set. Consequently the two prices on different endpoint sets add, after choosing a common gap size, to
\[
                  A=2c+2p_{01}+|u_i-u_j|\equiv2c\pmod g.
\]
Here \(g\mid Q\) and the u coordinates agree modulo Q. These endpoint choices use the straight active rail up to the anchor from the required side. No other option in that bin set is used.

Keep a positive fraction of the sections having exactly the same full finite option menu and endpoint data, including the u gap. This costs only a fixed factor since B and the record prices are fixed. In particular their g and A agree.

## 3. Serial passages

Choose an arbitrarily large fixed V after these constants. Divide all original paths into intervals of V sites, allowing shorter end intervals. Discard selected sets having a bin split by an interval boundary, losing \(O(M/V)\) sets by their disjointness. For fixed V and M large the different bins of each surviving set occupy different intervals by the original separation, apart from a cluster already combined in one bin. Assign each interval independently active or passive, keeping only sets for which all the designations match. This retains a fixed positive fraction for some choice. Thus we have at least \(\beta M\) sections, \(\beta>0\) independent of V, in active intervals. The passive bins are now disjoint from **all** active intervals, so no detour can interfere with another section's connectors.

For one section subtract the option minimum and divide by g to give a primitive menu containing zero and of positive diameter D. In \(2D\) identical sections the normalized sum has a consecutive pair by [the elementary packet argument](polynomial_chain_prices.md#using-whole-bins-as-the-counting-units). Thus for some fixed integer \(k\ge\max(2D,Q)\) a group of k consecutive sections gives two independent total choices differing by g, after fixing the unchanged connectors. In each active interval reserve the first section for possible endpoint use, then k varying sections, then a reserved section, alternating until the list is exhausted. Ignore incomplete final groups.

The number of intervals is \(O(M/V)\) for fixed V and M large. A positive multiple of \(M/V\) intervals each have at least \(\beta' V\) reserved sections, for fixed \(\beta'>0\) independent of V by counting. Within one take the lower packet choices and the straight reserved sections. Measure all anchor distances x from the initial end on this real baseline. The range is \(O_B(V)\) and spacing at least k. Keep the most frequent residue modulo g. Between any retained anchors \(i<j\) all the prices
\[
                            x_j-x_i+A+g[0,j-i]
\]
are realized on simple physical openings between labels, including the corresponding simple cycles at a repeated label. The packets offering the changes are strictly between the two reserved endpoint sections.

Apply [selection at the spacing scale](polynomial_chain_prices.md#selection-at-the-spacing-scale) for V sufficiently large. The proof there needs only that the fixed endpoint correction A is bounded and is congruent modulo g to twice a power c with \(2^{\nu_2(g)}\mid2c\). Indeed choose the working dyadics \(D'\equiv2c\pmod g\), and increase the cutoff K of that lemma to at least both A and c for the absolute distance inequality. The retained density and all spacing constants are fixed independently of V. Thus every indicated interval supplies a power opening of price \(O_B(V)\). The supports are disjoint off H across intervals. Taking one common price gives \(\Omega_{B,V}(M)\) openings, impossible by fixed-power projection. This proves the theorem.

The conclusion uses the two payments in opposite roles. In particular the sum \(2a_0\) alone need not share any residue with a large power modulo g. The fixed-price assumption, the genuine disjoint supports and the sparse set of payment labels remain essential inputs of this proof. The [finite controls](check_grouped_paid.py) cover the grouped residue choices, stochastic transition, ordered clusters and serial arithmetic. See their [receipt](check_grouped_paid.txt). No formal verification is claimed.
