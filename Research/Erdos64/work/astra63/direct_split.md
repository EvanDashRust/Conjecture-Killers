# Direct marks with a shared three-edge or five-edge approach

30 December 2026 UTC. Written argument under the one-defect order comparison. This completes the direct-mark count of [the surviving core](healthy_core.md#direct-marked-openings-with-shared-interior-sites) when a short-class component contributes just one witness.

## Counted objects

Let G be finite simple, dyadic-free, of order at most the [one-defect minimum](terminal_comparison.md) N, with infinity allowed. Take \(4\le L\), \(K\ge2L\), \(K>20\), and assume no cycle has length in \([L,K]\). Put \(X=G-H\), where \(|H|=h\), and let \(D\ge1\) bound the maximum degree of X. Use the [short classes](polynomial_band.md#1-the-incidence-graph) in both G and X. The short-class facts used here do not require that G or X be 2-connected. An X class belongs to one original G class B since every short cycle in X is still short in G.

Use the 2-core I of the class and port incidence graph of X. An X class is a core class when its center survives in I. Consider a core class C with sites a and g that are **not** ports of I, each having a direct unit edge to H, and with an actual simple path of length two or six between a and g in C. In particular this applies to marked bivalents meeting these conditions. Charge the witness to the pair
\[
                         (B,\ J),
\]
where B is the original class containing C and J is the connected component of \(B-H\) containing C. Deletion here takes place inside B. Count each such pair only once. We claim that the number of pairs is at most
\[
                      3\cdot10^6\,h\log_2(2D).                    \tag{1}
\]
This need not bound the number of possible witnesses in one pair.

Choose one record per counted pair, including the two actual edges to H, and distinguish its short and long types by the length two or six inside C. Its H labels are distinct, since equality closes a square or octagon. Different records are in different X classes, and two such classes meet at most once. No a or g can occur on any other record because a site shared by two core classes is a port in I, by adding its two incidences to the core. We call these two sites private.

## Two elementary counts

A family of internally disjoint paths of a common power length at least two with distinct ends in a site set S, and with interiors outside S, has size at most \(2|S|\). A repeated pair closes twice the price, and a dyadic cycle in the simple projection would lift with the common multiplier. A nonempty projection has order below N because at least one interior vertex is omitted. It is 2-degenerate by the one-defect comparison applied to every subgraph of minimum degree at least three, proving the count. We will also use that a proper subset S of the physical sites induces at most \(2|S|\) edges, by the same comparison. We may assume a record exists, so \(H\ne\varnothing\).

If two records share a site v in X, it is **impossible** for their approaches from v along their records to a common H label to have lengths at most five each. Indeed v is the only possible common site in X. The two approaches form a simple cycle of length at most ten, since their inner sites are in X and neither approach can be a single edge by privacy. This cycle is short in G by the gap. It includes an X edge from each record, so the two original classes B agree. The shared site v now puts both X classes in the same component of \(B-H\), contrary to selection. This argument does not compare paths starting from different labels.

For length two inside C, let U be the set of middle sites. One four-edge opening per middle has private interior from all others, giving \(|U|\le2h\). The two-edge prefixes from H to U, one per record, have private interiors. They therefore cost at most \(2(h+|U|)\le6h\) records.

## Cutting the remaining openings

Write m for the number of six-edge records. Their full paths have the form
\[
                   H,\ a,b,c,d,e,f,g,\ H .
\]
Let \(T=1024\). Choose a maximal family with disjoint open interiors and let \(Y_0\) be the union of those interiors. There are at most \(2h\) chosen records, and \(|Y_0|\le14h\). Count the load of an X site by the number of the original m records containing it. Put in Y all of \(Y_0\) and every site with load at least T. Write y for its size. Thus
\[
                              y\le14h+7m/T .                     \tag{2}
\]

Discard the chosen family. The private sites a and g of any other record are outside Y. All remaining records meet \(Y_0\), by maximality. We now discard further records until every survivor meets Y at exactly one site, either c or e.

* At most \(2(h+y)\) records have b or f in Y. Choose a two-edge prefix from the appropriate end of each and project on \(H\cup Y\).
* At most \(2y\) records have an adjacent pair of \(c,d,e\) in Y. Use one actual edge of \(G[Y]\) per such record. Distinct X classes use distinct edges.
* At most \(6y\) records have both c and e in Y with d outside. First choose one path \(c,d,e\) for each different such d. This gives at most \(2y\) different d by two-edge projection. Then count original edges from c to d in the union of these sites and Y.
* If d alone is in Y, choose a maximal family of internally disjoint halves from the first H end to d. They have length four with interior outside \(H\cup Y\). The set Z of all their internal sites has size \(z\le6(h+y)\), and every such half meets Z internally. At most z records meet Z at a, by privacy. Among the rest, at most \(2(h+z)\) meet Z at b by projecting the first two edges onto \(H\cup Z\). At most \(2(y+z)\) meet Z at c, by the distinct physical edges from c to d.

All physical sets used in the induced-edge counts miss H. Including the first chosen family the total discarded is at most
\[
                          36h+42y .                             \tag{3}
\]
Reverse the survivors where necessary so the sole meeting is c. It lies in \(Y_0\), even though we used the larger Y to classify the exceptions.

## Sampling labels at one scale

A surviving record now gives two legs from its center c to H, of lengths three and five. Their interiors are outside \(H\cup Y\). Let s be the number of surviving records at a given center. Among the \(2s\) legs there, all H ends are different by the shared-site observation, and all interiors are disjoint. The first edges in X are distinct, giving \(2s\le D\). Discard records at centers with \(s<128T\). This costs at most \(14h\cdot128T\) because the centers are in \(Y_0\).

Group the remaining centers by \(r\le s<2r\) for powers of two r. Fix one group of u centers with \(m_r\) records, so \(m_r\le2ru\). Sample H sites independently with probability \(1/r\). Keep a leg whenever its own final label is sampled. A center has at least one kept leg of each length with probability
\[
             \big(1-(1-1/r)^s\big)^2\ge (1-\exp(-1))^2>1/4 .
\]
No independence between centers is asserted.

Count conflicts between legs at **different** centers that meet internally. Each record contributes six internal leg sites, and each such site is on fewer than T legs, since it is outside Y and lies on at most one leg of a given record. There are at most \(3T m_r\) conflicting unordered pairs. Each pair has two different H ends by the shared-site observation at its intersection, taking the two suffixes to H. Thus the expected number of kept conflicting pairs is at most
\[
                    3T m_r/r^2\le 6Tu/r\le 6u/128 .
\]
Discard one center per kept conflicting pair if both centers remain. Of the centers with both kinds of leg, at least \(u/8\) remain in expectation.

For each such center take **one** kept leg of each length. Their records may differ. At one center these two legs meet just at the center and have distinct H ends. At different centers they have disjoint open supports, since all centers are in Y and the remaining leg interiors have no conflicts. Hence the resulting length-eight paths project on the sampled labels under precisely the two elementary count hypotheses. The number is at most twice the sample size in every outcome. Taking expectations gives
\[
                     u/8\le 2h/r,\qquad m_r\le32h .
\]
The choices at other records, including unkept legs, play no role in these paths.

There are at most \(\log_2(2D)\) groups. Inserting (2) into (3) gives
\[
                 m\le 624h+294m/T+14h\cdot128T+32h\log_2(2D).
\]
Absorbing \(294m/T\) and adding the at most \(6h\) shorter records proves (1).

[Finite controls](check_direct_split.py) and [receipt](check_direct_split.txt) check the short-class qualification, small sampling models and constants. They do not verify the order comparison or the general theorem.
