# Actual movement through a nested matching at a denied activation band

2 January 2027 UTC. Even a completely unadjustable short path cannot advance far along a nested matching of adjustable returns. For a connection leaving the two rail ranges, the exceptional destinations can be **actual vertices of P**, regardless of how many open paths intersect off P. The proof uses the physical [connector test](shared_anchor_matching.md#2-no-short-connection-between-two-open-supports) and a third-link switch. No condition on total order or degrees is needed for the finite statement.

## 1. Physical data and rank

Let P be an m-edge path in the [working graph](shared_anchor_hub.md#1-statement), with no useful activation in \([m-\eta m,m+\eta m]\), \(0<\eta<1/4\). Use only permitted edges throughout, including the ordinary or specified-edge convention and the true two-contact region convention there. Put
\[
                           d=\eta m/100\ge 1.
\]
Take two ordered disjoint P intervals A,B each of coordinate length at most d and a family of l active P ears joining them. Their closed supports, including actual P tips and all variable sites, are pairwise disjoint. Each has k independent unit changes in one private bounded two-contact network with all prices at most d. An ordinary link is an allowed simple path otherwise off P between different P positions, with no requirement of any price variation. Chords are allowed. Successive P steps can also be used when counting motion.

Read A forward and B backward. By [the order and separation test](shared_anchor_matching.md#2-no-short-connection-between-two-open-supports) the active tips \(a_i\) on A and \(b_i\) on B are strictly increasing in these respective orders. Any two open supports have distance above \(20d\) off P. Indeed otherwise the two near connections along the respective ear arms and the connecting path allow one to keep the full adjustment from the first ear on at least one of the two near returns. Thus **any** ordinary link costing at most \(2d\) meets at most one active open support internally.

At each site x of either interval use the integer
\[
     r(x)=\#\{\text{matched tips strictly preceding x
                                 on its own oriented rail}\}.
\]
In particular \(r(a_i)=r(b_i)=i-1\). Every rank between zero and \(l-1\) occurs on both rails.

## 2. Every short ordinary link pays rank displacement

If x and y are the tips of an ordinary link of cost at most \(2d\), both on the two rails, then
\[
                \boxed{|r(x)-r(y)|\le
                   \begin{cases}
                       3&\text{on the same rail},\\
                       2&\text{on opposite rails}.
                   \end{cases}}                                  \tag{1}
\]
First suppose the tips lie on one rail, say A. Their open interval cannot contain three matched A tips. Otherwise keep two of the three ears missing the ordinary link internally. Their opposite tips are in the reverse order on P. Number the six sites in increasing P order. The ordinary link goes from 1 to 4 and the active ears join 2 to 6 and 3 to 5. Follow
\[
                             1,4,5,3,2,6
\]
with the two old outer tails. Only the intervals between 4 and 5 and between 3 and 2 are walked on P in this list. The path is simple and retains both active ears. It drops at most \(3d\) P steps, and adds at most \(4d\) steps even with any of the first ear's changes. This contradicts the band hypothesis. Reflection covers B. Since at most one of the inequalities in the count can be affected by an endpoint equal to a matched tip, the same-rail bound follows.

On opposite rails, suppose for example \(r(x)-r(y)\ge3\), with x on A. Among indices from \(r(y)+1\) to \(r(x)\) the A tips are strictly before x. The B tips are at or after y in the oriented order, so at least two are strictly after. Each of those ears interleaves the ordinary link strictly in **P order**. One of the two misses its open part. The two-link reversal retains that ear and all its choices, dropping at most \(2d\) steps and adding at most \(3d\), impossible. The other ordering gives the same bound.

Let W be any path or walk between rail sites in the working graph, visiting P only on A and B. Between successive visits one may erase loops or ignore zero displacement. In (1) the shorter links and all unit steps give at most three rank units for each step. Even for a link longer than \(2d\) the total available rank range is at most \(l\le d+1\). Thus
\[
                \boxed{\quad |r(x)-r(y)|\le3\,|E(W)|.\quad}     \tag{2}
\]
More precisely a walk of short legs changing rails j times pays at most three rank units at each leg on one rail and two at each change. A way of moving through common off-P junctions still has to obey this test. We do not count a collection of ports at one physical vertex as disjoint rail rungs.

## 3. Outside destinations in one direction

Partition the part of P outside A and B into disjoint further intervals C of coordinate lengths at most d. Use at most
\[
                            H\le 300/\eta
\]
such intervals by taking groups of \(\lfloor d\rfloor+1\) vertices on each of the at most three complementary portions. For one source rail, say A, and one C take every ordinary link costing at most d from an A site of rank in
\[
                                  [6,l-6]
\]
to a C site. If this range is empty the assertion is vacuous.

Two such links cannot be vertex-disjoint including tips. Indeed choose five matched ears with A tips strictly on the same side of both starts. We can choose either side, since the six-rank margin gives at least five strictly earlier and five strictly later tips. When C precedes A or follows B use the earlier tips. When C is between A and B use the later ones. In either case the two link groups, one between A and B and the other between A and C, interleave in four consecutive tip groups. Keep two of the five matched ears missing both ordinary open parts, by the separation in §1. The [three traversal rows](shared_anchor_matching.md#4-actual-third-destinations) apply since at least the matched group is reversed, with arbitrary actual order for the ordinary links. They give a single path using both active ears and omitting and adding at most \(4d\) steps each. This proves the assertion. Use reflection for B.

Consequently the list in this one direction satisfies the following dichotomy.

* All its starting ranks lie in an integer interval of diameter at most six.
* All its arrivals are the **same physical site** of C.

Indeed if two starts have rank difference above three and different arrivals, the links must meet off P. Joining the two approaches and simplifying gives an ordinary link of cost at most \(2d\) between the starts, violating (1). If the extreme ranks differ by more than six they must therefore give the same destination, and every start differs from at least one extreme by more than three, proving the second outcome. This handles an off-path intersection even when the supports have unbounded multiplicity.

## 4. Movement against unrestricted ambient routes

Use the dichotomy in both directions on both rails, one outside bin at a time. In the first case mark its at most seven ranks, and in the second put the one external site into Z. Also mark the ranks outside \([6,l-6]\). Thus
\[
                         |Z|\le2H,\qquad
             \#\text{marked ranks}\le14H+12.                  \tag{3}
\]
All ranks are taken from \(0,\ldots,l\). At every unmarked rank **every** short link of cost at most d leaving the two rails lands in Z, including a direct outside step if that were possible. Let I be any consecutive interval of unmarked ranks. Let x be a rail vertex with rank in I, and let c be the integer distance of \(r(x)\) from the complement of I in the integers.

In \(X-Z\), a walk of fewer than \(\min(d,c/3)\) steps from x cannot hit P outside the two rails or reach a rail rank outside I. Indeed before the first such hit it stays within the permitted working region, since leaving it or using the forbidden marker would first reach an original P end. Neither end is in the allowed rank range on a rail. Until an outside hit, (2) keeps all rail visits inside I. A first outside P hit would require a short link from an unmarked rank to a surviving exterior site. This is impossible by construction. Consequently for **any** rail site y in the same component we have
\[
       \boxed{d_{X-Z}(x,y)\ \ge\
                 \min\big(d,\ c/3,\ |r(x)-r(y)|/3\big).}       \tag{4}
\]
All rail sites remain in one component because the active ears are real and open off P. Z is a set of P sites outside both rails. No deletion of arm interiors or of all incidences at an internal junction was necessary.

When \(l\ge1000(H+1)\), some interval I has size at least \(l/(60(H+1))\) by (3). Taking positions of A near the one-quarter and three-quarter ranks gives two points with distance \(\Omega_\eta(l)\) even in \(X-Z\). Under the hypotheses of [the joint distance repair bound](expander_joint_repair.md#1-statement), at its exponent \(\beta\), they therefore have
\[
                d_X(x,y)\ \ge\ c_\eta l-
                           O_\eta(z+n^{1-\beta}).
\]
Thus on a region of small ambient diameter the matching itself is bounded at this latter scale plus the diameter. This last inference uses the order comparison and distance-repair inputs; (1)–(4) do not.

## 5. A hub landing inside the matching

If a hub h is on one rail and receives links of cost at most d from the other, then every such start has rank within two of \(r(h)\), by (1). A start on its own rail is within three. There is no statement here that these few rank levels have bounded coordinate lengths.

Suppose instead that h lies on a rail at rank in \([6,l-6]\) and receives ordinary links of cost at most d from two different sites of an outside bin C. Orient both links outward from h for the test of §3. Every link to that bin from the same rail in the interior rank range must start within **three** of \(r(h)\). In fact any other start with larger rank separation can pair with one of the two contacts at h having a different destination, impossible by the proof of §3. Thus a star with many distinct actual donors from one outside bin costs a bounded group of ranks, even though it may have many uses on that same group. If there is just one repeated exterior site one uses the deletion alternative of (3).

[Finite controls](shared_anchor_rank_check.py) and [receipt](shared_anchor_rank_check.txt) test the three-link lift, rank rounding at matching tips, direction choices, and the repeated-destination dichotomy.
