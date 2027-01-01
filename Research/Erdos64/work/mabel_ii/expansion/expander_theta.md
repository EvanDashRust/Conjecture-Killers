# Paying for a station coordinate by short physical cycles

1 January 2027 UTC. In the [adaptive signed-count argument](expander_palette.md) one may want *integer* station coordinates, with no prior shortening modulo the link integer. Here is a way to recover them even when an activation exit hits an internal point of the provisional return. All additions of prices in this note are formal counting operations, except for committing one actual on/off switch as indicated.

## 1. Theta between two anchors

Use a stable E and current working graph P as in [the one-fixed-end construction](expander_two_fifths.md#3-actual-exits-and-updating-a-path). Every P anchor is an E anchor. Every activated P link has a true passage of length at most \(8t+1\). Put \(L=\lceil\log_2(2u)\rceil\). Let \(\mathcal C_E\) denote prices of all simple E cycles costing at most \(R=tL^{22}\) and visiting at least three E anchors. We assume large parameters so that \(O(tL^{16})<R\) for every fixed coefficient below. Let \(\mathcal V\) be the list of current genuine positive switch sizes. When using formal signed sums of \(\mathcal V\), assume every member of \(\mathcal C_E\) is itself available as a signed sum of at most k current offers, with repetitions allowed. The [last section](#5-the-stability-test) gives a sufficient stabilization condition.

For any two distinct P anchors x,y there is a physical theta in P, with pairwise internally disjoint x,y paths, each of cost \(O(tL)\), each projecting to a different simple path of its skeleton. If they are endpoints of a common P link prescribe any one of that link's true transits as one branch. For this case suppress the whole link and use two disjoint x,y paths in the remainder. The simple 3-connected skeleton minus one edge still admits them. For a nonadjacent pair in the skeleton use three paths. In each flow omit x,y as ordinary sites, using their neighbors as sources and sinks with the initial and final edges restored. Use [short rank](../short_rank.md#1-the-rank-bound) with the corresponding ordinary graph before dropping x,y, hence two losses, expansion \(\Omega(1/t)\) and constant demand. This proves the cost. Different branches cannot use the same link, since the latter would either be the one prescribed direct connection or require sharing a third anchor. In particular
\[
                       2|R_1|=|R_1+R_2|+|R_1+R_3|-|R_2+R_3|
\]
uses only members of \(\mathcal C_E\). The same conclusion holds at every true price on one P link.

## 2. A passage at one repeated label

Let e and f be two different P links. On each choose a true passage and an internal station with a path to the same label v outside P. The path misses the rest of its passage and stays in the private open link until the final edge. Suppose the arm lengths are \(O(t)\). Choose starts x,y on e,f respectively, different and passing the [joint giant test](../two_links.md#1-a-finite-four-choice-theorem). Let U be the actual path between the starts through the two arms and v. It is simple, since the interiors of the two links are private and neither opposite pole is visited by its own approach.

Choose the theta of §1 at x,y. At most one branch uses e, at most one uses f. Write R for a third branch, avoiding both. It therefore meets U only at x,y. We will recover \(2|U|\) in at most \(O(k+1)\) signed current offers.

**When \(v\in E\)**, this works even if the label is an old reservation unusable in any new activation. In that case \(R+U\) is a simple E cycle visiting at least three E anchors. Indeed if R already visits a third P anchor this is immediate. Otherwise R traverses the P link xy. Since it avoids e and f, neither of those links can be xy. The E path U cannot then be a single E link xy. Its first nonempty approach starting at x uses an open site of e. If U lay wholly on one E link xy, that site would be in the private open part of that E link. The true P transit on e could not then reach any P anchor other than y without first passing through y, and it cannot return to x. This would force e to be the P link xy. A direct edge attempt for U is impossible since U has internal stations. Thus \(2|U|=2|R+U|-2|R|\) is paid by §1.

**When \(v\notin E\)** require v fresh. In the graph with e,f suppressed take two disjoint exits from R to two fresh buffers, trimming to last R visits a,b in order along R. Here R need not be shortest. The same joint giant test from x,y gives the rank from all its sites, and the [exit construction](expander_two_fifths.md#3-actual-exits-and-updating-a-path) gives cost \(O(tL^{16})\). At the two contacts the genuine signed change is
\[
                          \Delta=|U|+|R|-2|R[a,b]|.              \tag{1}
\]
Its magnitude is in \(\mathcal V\) when positive, and zero can be dropped. It remains to recover twice the subarc in (1).

## 3. The actual location of the exits

Take the two exits and a short supplementary connection between their distinct fresh buffers in E, off R and the open exits, as in [the reset and join proof](expander_shield.md#5-renewing-one-moving-contact-at-full-rank). More explicitly take an auxiliary quarter-pruning of P off R, the off-tree exits and all other immediate reservations, sample suffixes from the two buffers missing those sites and all other trees and ending in that giant, and join their endpoints there. Use tree portions from the two exit contacts to those suffixes. Erase loops only inside the connection between the two contacts. Together with the exits this gives an a,b path Z, missing R internally, of cost \(O(tL^{16})\). In particular Z includes a site of each of the two trees. This supplementary connection is a test, never installed along with the actual switch.

Both a and b are E anchors. Indeed the E path R runs between E anchors. An internal nonanchor on it belongs to an E open link whose two poles are both on R. A path starting there and avoiding the rest of R cannot reach outside this open part. But its destination tree is connected, misses R and has order exceeding \(8t\): the original prefix has at least its rank in sites since deleting the entire prefix separates it from the giant. This applies at the ranks of the cited proof. The same argument shows that Z cannot lie entirely in a single E link ab, since it meets a connected tree of that size missing a,b. Hence Z visits a third E anchor.

Write the other two branches of the theta as A,B.

* If Z misses A and B off R, put \(J=R[a,b]\). Then
\[
              2|J|=|J+Z|+|R+A|-|(R-J+Z)+A|.
\]
All three are simple cycles with at least three E anchors. In particular the first and last have the additional anchor of Z. The usual arc replacement leaves A disjoint off the ends, even if one or both tested contacts are x,y.
* If Z meets A or B away from R, start from a and use the first such contact w. For a distinct from x,y this gives a chord path from a to an internal site w on, say, A. Its interior misses the theta. Then w must itself be an E anchor. Otherwise it lies on an open E link with both poles on A, and the chord could not enter there from the different E anchor a without a prior theta contact. The theta with this chord is a subdivision of \(K_4\) on \(x,y,a,w\). For its edge corresponding to \(R[x,a]\), take the two triangles containing that edge and subtract the four-cycle made by their other edges. Their physical prices give \(2|R[x,a]|\). Apply the same reasoning separately at b by following Z backwards. At x,y the prefix is respectively empty or all R, already covered by §1. Subtract to obtain \(2|R[a,b]|\). The two chord tests need not be disjoint from one another, since each is a separate signed identity.

All these cycles have costs \(O(tL^{16})\) and at least three E anchors. Together with (1) and §1 this proves the asserted representation of \(2|U|\). The use of the theta and its two extra branches is only for the price test. In an actual activation R is the only theta branch reserved.

## 4. Unreduced positions

Suppose the same positive integer i occurs on two distinct links as a station coordinate from their respective selected first poles. Take any two arms to the same actual label, of prices \(O(t)\), with the preceding privacy. Their lengths need not coincide. If the label is outside E require it fresh. There are two usable sign choices differing in just one pole selection by the four-choice theorem. The difference of the two U prices is, up to sign, \(p-2i\), p being the price of the link at which the starting pole changed. By §§1–3,
\[
           \boxed{4i\ \text{is a signed sum of }O(k+1)
                                \text{ current positive offers}.}  \tag{2}
\]
There is no residual modulus in (2). In the fresh case only one actual choice of a label visit can be selected. The two visits are virtual tests for the signed count.

If this gives \(cD\) different i with \(i\le D\), take scale \(4D\) in [the adaptive arithmetic proof](expander_palette.md), reducing the fixed density by four. Only one of the current offers in that proof is used. All labels consumed in any actual choice must stay excluded in subsequent trials. In particular the common gcd must be verified anew if offers from actual exterior visits are included. Without such a check the bounded-step output of that proof still applies.

## 5. The stability test

For completeness let \(C(P)\) consist of zero and prices at most \(R=tL^{22}\) of simple cycles with at least three P anchors, reduced modulo \(M=\lceil R^2\rceil\). It decreases by inclusion under working restrictions, by inheritance. Each actual price in a working P is a signed sum of at most three current ordinary offers from the same cycle, by its three exits and the signed arc identity. A short test cycle with three anchors is a lift of a simple skeleton cycle. Assume the stable E was chosen to leave
\[
     |j C(P)|\ge(5/6)|j C(E)|,\qquad
                       1\le j\le4\lceil\log_2 M\rceil+1
\]
for every full allowed trial. This can be arranged by taking a violating trial whenever possible, since every individual count can drop by the factor \(5/6\) only \(O(\log M)\) times. An increasing link integer can be handled at the same time. Include the resulting \(O(\log^2 M)\) histories in the cumulative budget.

Some \(1\le j\le4\lceil\log_2 M\rceil\) has \(|(j+1)C(E)|\le(6/5)|j C(E)|\) by the product of growth factors. Both \(j C(P)\) and its translate by any member of \(C(E)\) occupy more than half the set \((j+1) C(E)\). Their intersection gives the requested signed representation of that member by \(2j\) prices in \(C(P)\). The equality is exact in the integers since \((2j+1)R<M\) eventually. Thus \(k=O(\log R)\) suffices in §§1–4. The stabilization argument is the one used in [the stable palette proof](stable_palette.md).
