# Signed terminal growth after folding and deleting an apex

30 December 2026 UTC. This removes the raw interval hypothesis in [the earlier apex theorem](one_apex_count.md) for the embedded case below and replaces its loss by a polynomial in a logarithm. The last step works for an apex representing arbitrarily many real labels. The new ingredient at the two ends of a physical traversal is to force a **discount from an unspecified dyadic**. Two discounts can be used at matching powers even when their individual arms are much longer than the path being studied.

## 1. The setting and result

Take finite simple dyadic-free \(U^+\) of order strictly less than the [one-defect minimum N](terminal_comparison.md). It consists of U and one vertex v. Mark d sites of U including distinct connected x,y. The other sites must have degree at least three in \(U^+\). Use the [embedded hypotheses](t3_positive_matching.md#1-hypotheses-inherited-under-refolding). At the unmarked sites keep every actual incidence, with all edges to a set of outside sites redirected to v. Require at least three distinct **original** exterior neighbors of every nonempty set of unmarked sites leaving at least three original sites outside. The folded graph is assumed simple and dyadic-free, even at v. No bound on the number of represented labels is required.

In U let m be the maximum x,y path length. Use all actual savings K from m between those ends in U, including zero. Write
\[
                  q=|3K-K|-1,\qquad
                  L=\lceil\log_2(16+16\mu)\rceil ,
\]
where \(\mu\) bounds the length of every simple path in U. Then for an absolute constant C,
\[
                    \boxed{m\le C L^{200}(q+d+1).}               \tag{1}
\]
For every sufficiently large integer L with \(2^L\ge8(2+\mu)\), (1) holds with C one by the same proof. No path counted by K uses v. As usual the signed set counts different integers, allowing repetitions. An integer in it need not itself be a physical length.

### Why a bounded donor is available

Whenever the argument encounters a dyadic-free connected two-terminal graph of order below N with terminal degrees at least two and every other degree at least three, choose one graph of least order in this class as a donor. Its order w is an absolute constant, since the class is fixed independently of the input, not just the arms available on this path. For a graph with exactly two bivalents the terminals are determined. There must be exactly two by the order test. One can also take a bare ordinary leaf of bounded order as in [donor trimming](donor_trim.md#setup). There is no need to presuppose such a graph if every arm is a unit. This argument does not evaluate w.

## 2. A finite end test

Let r be a joint in the actual nonapex graph. Suppose a path to v is available either as a direct edge or by keeping r, v and a private connected hanging side between them with all stars in its interior complete. Each end has at least one edge into the side. We first need the case of two incidences into v and one or two into r. These are the true endpoint counts at a nontrivial hanging side in the embedded application. More generally this test works also with one incidence at v. Suppose the entire arm support is simple, connected, dyadic-free and below N.

With both terminal degrees at least two use this graph itself as a pole F. At either leaf end prune off the terminal and use the inward neighbor as terminal, restoring the unit in the final price. The two inward ends cannot coalesce when there are two leaves. Otherwise the common neighbor needs a further incidence into the side, which would hang just there, contradicting the one-defect comparison after possible leaf pruning. In particular a single interior vertex between leaves cannot meet the full-degree premise. Thus there is a pole F as above, with lead count \(0\le e\le2\). A direct edge needs no such test.

For an integer \(T\ge3\) with
\[
                          |F|+Tw<N,                             \tag{2}
\]
join F and T pairwise disjoint donor copies cyclically by one edge per interface. All degrees are at least three, and it is simple. A forced dyadic Q must traverse the ring as all individual terms are dyadic-free. With donor lengths \(l_j\in[1,w-1]\), the true r-to-v price supplied by F and its restored leads is
\[
                 Q-s,\qquad s=1+\sum_{j=1}^T(1+l_j)-e,
                 \qquad T\le s\le(w+1)T.                      \tag{3}
\]
The output is a path in the original arm. No part of a fresh donor is used in that path. When testing a folded end we need the route in the fold, and its last incidence may be either of the two available ones. Orders of different end tests are compared separately.

## 3. The records

Assume L is sufficiently large and \(q+d+1<m/L^{200}\). Apply [the positive matching proof with the replacement small-matching step](t3_positive_matching.md) to a longest P. We detail the quantitative use of those inputs.

* There is H consisting of v and \(O(L(q+d+1))\) P sites, a common bisection depth, and a dyadic \(D\ge m/(L^{10}(q+d+1))> L^{190}\), with \(D\le m\). The construction before final thinning gives at least \(m/(80L^6)\) records in \(O(m/D)\) ordered ladder lists, by [the final binning calculation](positive_matching.md#binning-before-cutting-at-h). Every record uses a different unmarked component E off P with a neighbor of v. The fresh P contacts outside H lie in two clusters in opposite halves of one bisection node. There are at most two contacts in each cluster. The fresh sets of all records are disjoint. The further fold identifying all H contacts of E at a new vertex is simple and dyadic-free.
* By [the tripod test](ancestral_signatures.md) at most \(4|H|+20L^2q\) records have any contact at \(H\cap P\). Discard them. Discard lists smaller than \(D/L^{12}\), at a cost \(O(m/L^{12})\). At least \(m/L^{15}\) records remain. In particular every E retained now sees only its fresh feet and v outside. The original v may represent many labels.
* Take a remaining ladder of n records. The rails and interleaved transits have exactly the price and support data of [the gain argument](batch_gains.md#2-a-ladder-in-either-longitudinal-direction), apart from its temporary short end assumption. In particular any proper passage between fresh feet has length below \(2D\). The selected proper choices for opposite feet cost at least \(D/2\), all menus used in the oriented substitutions cost at most \(6D\), and their difference gcd is one or two. This last bound follows from [the two small end cores and the middle network](t3_positive_matching.md#3-removing-the-extra-feet-from-a-congruence-test), where the one-lead or zero-lead placement at the initial fresh fold is important.

## 4. End prices inside this ladder

At every record keep the return core on the fresh feet, using just the incidences to E and the edges within E. It is the union of proper paths between distinct fresh feet. At any prescribed A-rail foot one can reach a contact to v as follows. Take a neighbor of v in E. If it is on the core choose it as r. Otherwise choose the joint r of its component off the core, which is in E since all inward neighbors of fresh feet are in the core. This is a hanging side with only exits at r and v. Its physical restoration satisfies §2 by [the local rule](t3_positive_matching.md#1-hypotheses-inherited-under-refolding).

Get to r from the chosen foot entirely through E in at most \(4D\) steps. Indeed r lies on a proper fresh traversal. If the chosen foot is not an end of that traversal, reach its interior inside E at first hit. This approach can be taken in the core and costs at most \(2D\) as it extends to a proper passage. The portion from the hit to r costs at most another \(2D\). No visit to another P site is needed.

Set
\[
                           T=\lceil D^2/L^{25}\rceil .
\]
Condition (2) holds separately at every required arm. The other \(n-1\) rungs have mutually private open interiors each of order at least \(D/2-1\), omitted by F. Their total order exceeds \(Tw\) for large L since \(n\ge D/L^{12}\). In particular, this uses actual omitted physical sites even if the original test is just one site below N.

Thus each end can offer either

* an actual price at most \(4D+1\), or
* a price \(Q-\sigma\), with Q dyadic and \(T/2\le\sigma\le(w+1)T\).

Indeed the prefix of cost at most \(4D\) reduces the discount s in (3) by at most \(4D\), and \(T/D\to\infty\). In the latter case \(Q\le\mu+1+(w+1)T\), since deleting the final incidence gives a path in U. There are at most \(3L\) possible powers Q here for large L, using \(D\le m\le\mu\).

## 5. Closing the price equation

In each retained list take \(10L\) candidates regularly spaced in rank, with successive differences at least \(\lfloor n/(10L)\rfloor\). Tag each by its short type or by its Q in §4, and by the parity of its chosen actual arm price plus its A coordinate. Two tags agree. The number of intervening rungs is at least \(n/(12L)\) eventually. The unused candidates need no protection in the interior of this gap. Only the chosen two arms are used. Their support interiors are mutually disjoint, and distinct from all intervening records. They close the A segment of length a between their two tips to a **simple** cycle in \(U^+\).

Use the intervening rungs in consecutive pairs as in [the ladder construction](batch_gains.md#2-a-ladder-in-either-longitudinal-direction). There are \(j\ge n/(30L)\ge D/L^{16}\) pairs. If some distinguished gain occurs more than \(D/L^{110}\) times, charge this list by [the multiplicity argument](batch_gains.md#3-high-multiplicity-pays-directly). Otherwise every even increment from some \(u=O(D^2/L^{30})\) up to at least
\[
                  c jD \ \ge\ c' D^2/L^{13}
\]
is actually available over the segment, with \(0\le u\). These are consecutive even choices on the same two rails.

For two short arms the initial baseline is even and at most \(10D\), so the resulting interval of even cycle lengths covers a dyadic. For the other type, the required increment to reach \(2Q\) is
\[
                             \sigma_i+\sigma_j-a .
\]
It is even by the tag. It lies between \(T-D\) and \(2(w+1)T\), entirely inside the increment range for large L. This gives a forbidden actual cycle of length \(2Q\).

Thus all lists must have been charged. But the total number of records on them is \(O(L^{110}q)=o(m/L^{15})\). This contradiction proves (1), enlarging C to include bounded L. The only additive input for the batches is [Lev's interval corollary](https://arxiv.org/pdf/0806.4580#page=4). No bound on the through spectra of the private donors was assumed.

## 6. Interpretation

When v is one actual vertex, one may take \(L=O(\log(2m))\) regardless of the ambient path bound. Restrict U to its x,y core, retaining v and its edges to that core. Mark the old marked sites there and the joints of discarded branches. There are at most d marks in all, since any discarded component attached to the core has an original mark or it would have had just its joint and v outside, missing also both terminals from its open interior. Ignore components disjoint from the core. Required stars and the three-neighbor tests pass to this restriction. In its nonapex block chain the terminal maxima add to m. Every block with through maximum p has circumference at most \(2p\) by two disjoint links, hence all its paths have length at most \(4p^2\) by the [vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits). Thus all paths in the restricted U have length at most \(4m^2\).

In this one-real-vertex case the older [embedded order theorem](embedded_loss.md), under its own full chain of hypotheses and written inputs, already bounds the order by a constant times \(d+1\) by marking v as well. The substantive scope here is that v can be a **fold of many real labels**, even in an original region much larger than the bound relative to d. Applying the embedded order theorem before the fold would pay for the original labels. Applying it to the fold without proving the neighbor condition there would be invalid.

The paper [on unmerged labels](unmerged_t3_count.md) gives the transfer to separate excluded sites using (1). The present result alone does not cover unrestricted unfilled two-edge cuts. It gives neither the missing absolute bound for all genuine logical openings nor an exclusion at the first finite obstruction. [Finite checks](check_batch_gains.py) and their [receipt](check_batch_gains.txt) cover separate integer and routing calculations. This is a written proof with earlier computational dependencies and no formal verification.
