# A descending certificate for arbitrary degree through radius five

31 December 2026 UTC. We prove the following finite statement using [the radius-four theorem](center_radius.md) and [the five-position certificate](fifth_layer.md).

> In every finite simple graph on at least two vertices with a site o of eccentricity at most five and degree at least three at every site other than o, there is a simple cycle of length **4, 8, 16 or 32**.

There is no degree bound at o. We also give an estimate for simultaneous coverage from many sites in §7. This is a computer-assisted proof with separate verifiers of finite search trees. The search does not bound the order of the input graph.

## 1. What a successful row proves

Use the marked graph F of [the five-position test](fifth_layer.md#1-claim). It has no cycles of length four, eight, sixteen or thirty-two and no path between distinct marks of length two, six, fourteen or thirty. At every site in the required ball, marks have degree at least two and other sites have degree at least three and are within four steps of some mark. Write T for the sites of **exact** distance four from the marks.

Use the following radii, allowing extra room at three positions for a second decreasing parameter.
\[
 R_5=125,\quad R_4=R_5+200,\quad R_3=R_4+126\cdot200,\quad
 R_2=R_3+200,\quad R_1=R_2+200.
\]
A verified row p, together with the rows strictly above it through five, excludes a simple path on p vertices of T where the required conditions hold within distance \(R_p\) of the path's starting point. Extra edges between these p vertices are permitted. For five positions we use [the earlier direct certificate](fifth_layer.md), whose radius 92 is sufficient for this statement.

We apply the rows downward, so the row immediately above is available at each invocation. The argument is local to the support. In particular it does not require a diameter bound, a degree cutoff, or the simultaneous validity of unrelated completions of a partial graph.

## 2. Choices at a partial support

The support starts with the p sites of a path, at level zero. Higher levels use
\[
               a(v)=4-\operatorname{dist}_F(v,\text{marks}).
\]
When a represented vertex below level four has no represented neighbor of higher level, one may ask for a strictly ascending path to another old site or a new mark, all interior sites fresh. Existence follows from a shortest route to the marks, stopped at the first old site or mark. At any site of insufficient degree one may ask for one of the [different-destination extensions](fifth_layer.md#2-moves-at-the-fifth-layer).

For clarity, in the second test an unused edge at the site x either goes to another old site or to an outside component. In that component send unmarked sites one step at a time to higher levels, with a single consistent choice at each site where needed. Stop at any mark or old site, assigning each old site its own name. Take the first crossing from the region of x, including x, to another destination. An outside site flowing to x may itself have an edge to an old y, which counts as a crossing. Reversing the first trajectory and following the other gives a simple path since the trajectories cannot intersect. Every site flowing to x is within four steps of x. Thus it suffices to assign the parents in the ball of radius nine about x, including the neighbors of every site flowing to x and their forward routes. If there is no crossing, the component flows to x by connectivity and can have no mark or other contact. Its sites are all full. With x restored they are all within four steps of x, contradicting [the radius-four center test](center_radius.md#1-claim).

For initial level a and final level b, including four at a fresh mark, list every positive length
\[
       \max(1,|a-b|)\le l\le a+b+1,\qquad
                           a_j=\max(a-j,b-l+j).
\]
Do not repeat an existing edge. In the first test use only strictly increasing rows. In the second test this entire list covers the compulsory choices because levels decrease by ones on a reversed trajectory, change by at most one on a crossing and increase by ones on a forward trajectory.

## 3. The additional refusal

For each option the stream supplies one of the following entries, or at three positions only, the additional entry of §4.

* A child proof on the support with that path added and new sites named consecutively.
* A literal old simple path between old ends whose length plus the new price gives a forbidden cycle.
* A pair of disjoint old paths from the two old ends to marks, possibly trivial, giving a forbidden marked length via the added path. For a fresh mark just one old path at the original end is needed.
* When \(p<5\), an actual simple path on \(p+1\) level-zero sites in the support **with this option installed**.

The last refusal requires no restriction on how much of the old p-site path is used. If the option existed in F, the larger path would actually be present. Row \(p+1\) precludes it.

Here is the locality check for rows one through four. The verified maximum support order is at most 148 in each row. A connected such support is within 147 steps of its starting site. Extension tests need at most nine additional steps. Thus a longer-path witness starts within 156 steps of the current starting site, leaving room for its required radius \(R_{p+1}\). We allow 200 steps per invocation. For row three, multiple invocations are justified next. Exceeding storage is a failed run.

## 4. Three positions and a decreasing rank

At three positions we consider an **ordered** simple path on three sites of T with a specified strictly ascending four-step path from each position to a mark. Require that after two such arms meet they coincide to their common end. Such assignments exist by a consistent choice of a rising neighbor at each site. The arms can meet only at equal heights, since all levels are genuine distances. For arms A,B set \(m(A,B)\) equal to the first height of a meeting, or five if they have no common site. Define
\[
       h(A,B,C)=25m(A,B)+5m(A,C)+m(B,C).
\]
There are at most 125 values. The parameter is attached to the order of the three sites and to these particular arms. It need not be independent of the arm assignment.

At the start of this row the verifier permits only the increasing tests until the three ascending arms are present. At the first degree test it recovers the three arms from the stored graph, checking that each rise from each starting site has a unique continuation **in the stored graph**, and computes their rank. No subsequent increasing test is used. On every branch reaching this stage the representative arms are therefore fixed before a rank comparison can be made.

In particular any specified coherent assignment in F can be followed through this initial stage. Inductively the current support consists of the initial edges and parts of these arms. A site queried for a rise has one unambiguous prescribed continuation since the assigned arms coincide after meeting. Follow that continuation to the first old site or a fresh mark. Each unrepresented interior is fresh and contains no mark, so the option is present. This retains the representation by the prescribed arms. If the initial stage terminates in a degree test, its three complete paths agree with the prescribed ones, even if there are other rising neighbors in F. No rank comparison is allowed during this initial construction.

After the rank has been set, one additional refusal is allowed. With the current option installed, the stream can give 15 site names for a new ordered triple and its three complete ascending arms. The verifier checks all levels, path edges, distinctness of the three starting sites, coincidence after meeting and strict decrease from the initial rank. In particular the arms may be chosen anew in F, including in the reverse order of a triple.

To see that the local proof is well founded, begin with any coherent assignment at the three sites. If it can be followed to a rank refusal, use the displayed earlier assignment as the next starting triple. The new start is within 156 steps by §3 and its distance and degree data are available. At most 124 such decreases are possible. There is room for every inspection and the final call to the four-position bound since \(R_3\ge R_4+125\cdot200\). Equivalently one can argue by induction on the position of the rank in its ordered list. For a whole graph satisfying the degree and distance conditions everywhere one can simply choose the least realized rank over all ordered triples and all their coherent assignments.

## 5. Independent replay of the shorter rows

At four, two and one positions use [the C generator](outer_short.c) and [the separate C verifier](short_replay.c). At three use [the rank generator](rank_three.c) and [the rank verifier](rank_replay.c). All four rows use [the same Python driver](verify_outer_short.py). The two programs run as different processes, joined by a binary pipe. The generator ranks possible branching sites using path masks and numerical weights. This selection method has no force in the verification. Each explicit refusal is tested separately.

At a node the verifier checks the selected site and type of test. For each possible end it generates the level sequences independently by choosing the bottom level and whether it occurs once or twice. It discards length zero and a repeated edge, and enforces strict ascent when requested. For explicit paths it reads the actual old site lists and checks all edges, lengths, endpoints, simplicity and required disjointness. For a longer-path refusal, it first constructs the proposed extension with its true levels, then reads \(p+1\) site names and checks their distinctness, levels and path adjacencies. The analogous installation for a rank refusal checks the three new arms explicitly as in §4. It restores the old support before the next option. It requires a verified subtree for every remaining option, in order after all the options at the current node. Both processes must exit successfully and no extra byte is allowed.

~~~sh
cc -std=c11 -O3 outer_short.c -o outer_short
cc -std=c11 -O3 short_replay.c -o short_replay
python -B verify_outer_short.py ./outer_short ./short_replay 4
~~~

For two or one positions change the last argument accordingly. For three use

~~~sh
cc -std=c11 -O3 rank_three.c -o rank_three
cc -std=c11 -O3 rank_replay.c -o rank_replay
python -B verify_outer_short.py ./rank_three ./rank_replay 3
~~~

Reproduction regenerates the binary streams without storing them. A row uses the higher rows. Use the verification instructions for [radius four](center_radius.md#3-finite-certificate-and-independent-replay) and [five positions](fifth_layer.md#3-finite-certificate) as well.

| Positions and receipt | Nodes | Max sites | Depth | Cycles | Marked paths | Longer paths | Earlier ranks |
|---:|---:|---:|---:|---:|---:|---:|---:|
| [5](check_fifth_layer.txt) |112,110|84|22|10,422,982|2,687,516|0|0|
| [4](outer_short_4.txt) |889,546|105|31|96,796,373|65,988,012|183,801|0|
| [3](rank_three.txt) |1,403,553|148|41|150,652,154|174,624,595|156,821|359,349|
| [2](outer_short_2.txt) |713,785|103|29|69,757,506|51,384,785|290,471|0|
| [1](outer_short_1.txt) |185,477|88|29|16,961,119|15,659,902|321,928|0|

The number of recursive children in each row is the node count minus one. The 128-site version for four, two and one positions packs its test flag and selected site into one byte. The 192-site version for three uses separate bytes and adds the rank comparison. In particular the unsuccessful storage-limited run of the first generator at three positions is not a certificate. The regenerated row at three uses an independent complete tree. For an extra check, [a Python control](check_outer_ranks.py) enumerates the 25 endpoint-level pairs, all 35 coherent ordered merge diagrams and every possible initial query order on each diagram. [Its receipt](check_outer_ranks.txt) checks agreement of the printed producer and verifier counts for all four shorter rows. The five rows have 3,304,471 nodes in total. These computations are not proof-assistant verifications.

## 6. Closing the distance-five argument

At a tested embedding some listed move exists in F, as proved in §2. A cycle or marked-path refusal on it is impossible. A larger path or earlier assignment is excluded by the induction just given. Every other option continues to a verified child, still embedded. This is impossible in a finite fully checked tree. Hence the one-position result holds, excluding even one site of T with the local hypotheses.

Put \(r_*=R_1+103=26,028\). It is impossible for the degree and distance hypotheses of §1 to hold in the ball of radius \(r_*\) about any site v in F. Indeed there must be a site of T within distance 103 of v, since otherwise the [local radius-four result](center_radius.md#4-a-local-form-without-further-search) applies at v. That site has the full required ball for the one-position test.

Now delete the proposed center o and mark its old neighbors. The remainder is nonempty. Marks have degree at least two, every other site has degree at least three, and all sites are within four steps of a mark. Each excluded path between distinct marks would close to a cycle of length 4, 8, 16 or 32 using its two real edges to o. The local contradiction proves the claimed radius-five theorem.

## 7. More than one center

Let G be a finite simple dyadic-free graph of order n, let d count its sites of degree less than three and take any set Y. Let f count sites at distance greater than five from Y, including unreachable sites. Then
\[
                               n\le C_A(d+f+|Y|).
\]
Here A is a bound at least one on the ratio of edges to vertices for G and each of the common-price projections below. We may take A to be an absolute integer by [the density bound](hub_links.md#packing-paths-of-a-given-number-of-links).

Apply [the finite degree cutoff](absolute_radius_three.md#3-choosing-a-degree-cutoff-before-a-small-set-is-known) with \(a=1,\epsilon=1/4,K=57A,r=r_*+5\), and initial set the union of Y, all low sites and the f far sites. If its size is at most \(\delta_r(1,1/4)n\) with n positive, take W and \(H=G-W\) supplied there. For each of prices 2, 4, 8, 16, 32 take a maximal family of paths between different W sites with interiors disjoint and off W, separately by price. Each projection is simple by doubling and dyadic-free by the true power multiplier. Their combined open interiors form a set Z of size at most \((1+3+7+15+31)A|W|\).

In \(F=H-Z\) mark the sites with a neighbor in W. Each sees only one such neighbor by the two-step test. Each forbidden path between marks either closes directly at a common neighbor or increases one of the maximal families at the appropriate price, since its open route and both marks miss Z. Now take a site v in H outside the closed r-neighborhood of Z in H, which exists because W and this neighborhood each have size at most \(n/4\). Within \(r_*\) steps of v in F every original star is full, with only the single edge to W missing at a mark. Every such site has an original route to Y of length at most five. Stop at its first visit to W. All previous sites are in H within \(r_*+4\) steps of v, hence are in F, supplying a mark at distance at most four. This contradicts §6 and proves the stated estimate with \(C_A=1/\delta_r(1,1/4)\). No minimum-order license is needed.

## 8. A complete alternative with no rank comparisons

An independent second run at three positions needs **only** the four option types of §3, including the longer-path refusal. It uses [the larger generator](outer_three.c) and [its corresponding verifier](three_replay.c), both with capacity 192, the two-byte node header, and no earlier-rank test. Thus §4 can be omitted entirely. Use

~~~sh
cc -std=c11 -O3 outer_three.c -o outer_three
cc -std=c11 -O3 three_replay.c -o three_replay
python -B verify_outer_short.py ./outer_three ./three_replay 3
~~~

[The receipt](outer_three_log.txt) gives 2,560,953 nodes, 2,560,952 children, maximum order 135, maximum depth 35, 277,922,367 cycle refusals, 245,377,188 marked-path refusals and 759,588 longer-path refusals. The complete proof with this replacement uses 4,461,871 nodes across the five rows. The four other rows are unchanged.

With this proof the local radius \(r_*\) in §§6–7 may be replaced by **658**. Indeed for a row of maximum order b, every reached support lies within \(b-1\) steps of the starting position. Its extensions and their required parent choices cost at most nine further steps, with no other reach needed for the no-crossing contradiction. Thus the cost before the next larger row is at most \(b+8\). The radius-four local check, five-position cost and shorter rows give respectively
\[
                     103+92+(105+8)+(135+8)+(103+8)+(88+8)=658 .
\]
This does not depend on the control for coherent assignments. Both versions give the same radius-five graph theorem.

## 9. A third replay using the same short-row interface

The smaller version also completed row three without a rank test after changing only its choice of which deficient site to extend first. Its age multiplier for this row is 1.09. The other rows retain their original settings. The verifier makes no use of these multipliers. An earlier run at multiplier 1.08 stopped at its storage guard and was discarded.

~~~sh
cc -std=c11 -O3 outer_short.c -o outer_short
cc -std=c11 -O3 short_replay.c -o short_replay
python -B verify_outer_short.py ./outer_short ./short_replay 3
~~~

The [completed replay](outer_short_3_direct.txt) has 2,870,842 nodes of order at most 111, depth at most 33, with 312,165,340 cycle refusals, 274,471,609 marked-path refusals and 818,171 longer-path refusals. Thus this implementation can be used for all four shorter rows after the five-position check. Its bound corresponding to §8 is \(103+92+113+119+111+96=634\), since the only changed row has radius cost \(111+8\). One can use the 24-step variant in [the single-mark proof](center_radius.md#5-one-marked-seed-and-a-24-step-local-test) to reduce the initial 103 in these bounds as well.
