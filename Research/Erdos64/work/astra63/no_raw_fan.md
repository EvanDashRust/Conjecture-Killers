# A finite comparison obstruction for a path with private arms

29 December 2026 UTC. This is an arithmetic countermodel to a specific **proof method**, with a block argument about all its test graphs. It is not a physical graph construction. No raw menu constructed here is asserted to occur on an ordinary body.

## What the method can test

Consider positions \(1,\ldots,n\) on a bare unit path, \(n\ge 3\). At each position attach one arm to the same outside site z. Each arm has two ordinary unit leads and a private body with two bivalent terminals, otherwise full. Write \(P_i\) for its raw menu, so that its total arm cost is in \(P_i+2\). A circuit involving two arms asks for a dyadic in
\[
                    P_i+P_j+4+|i-j|\qquad (i\ne j).                 \tag{1}
\]
These are exactly the simple cycles using more than one arm. This fan has just two bivalent path endpoints. Such arms have one incidence at each end, in contrast to the decorations with at least two incidences at the apex used in [short strands](unbounded_group_strands.md).

A test template consists of a finite multigraph of ordinary unit edges and raw edges, the latter labeled by indices \(i\) with repetitions allowed. An ordinary edge counts once and a raw edge twice at each end for the degree test. All counted degrees must be at least three apart from at most one of degree two. Ordinary edges by themselves form a simple graph. Think of substituting **copies** of the raw bodies, identifying their terminals at the specified ends, retaining every unit edge, and using the raw menu exactly once for each edge of a tested simple circuit. This permits arbitrary unit leads and bare connectors. For this arithmetic test allow also raw loops or parallel edges, counted as circuits of one or two edges when appropriate. The test does not allow looking inside a raw body. In particular it does not describe every valid comparison at the physical minimum.

When \(N=\infty\) for the [one-defect comparison](terminal_comparison.md#exact-reduction), every realizable such template must have a circuit whose menu hits a dyadic, since every internal cycle in a raw body was already safe. This includes the usual [spacer tests](folded_spacers.md) and repeated copies in series. For a finite N make only the actual order-licensed comparisons. For the obstruction here we can require all the tests in the following bounded-offset class, including every graph size.

**Claim.** Given \(n\ge3,\ B\ge 4+n\), there are finite positive integer sets \(P_1,\ldots,P_n\) with the following properties.

* None of (1) contains a dyadic. Each menu has a unit step, an arbitrarily large absolute and proportional extremal margin (the latter approaching one for \((\max P-2\min P)/\max P\)), and no raw interval \([a,2a+1]\). If \(n\to\infty\), its cardinality is at least \((1/2-o(1))\max P_i\). The largest actual number used can be taken at most \((n+B)^{O(1)}\).
* Every test template whose simple circuits each contain at most B unit edges has a circuit menu hitting a dyadic. Here we use just the bare-graph comparison at \(N=\infty\), or equivalently its conclusion for the template's all-unit nonbridge blocks. There is **no bound on the number of uses of the alphabet**, even in one circuit.

Thus all bounded-offset wiring tests of this kind, together with these menu estimates, do not exclude an arbitrarily long fan. The claim applies even if B is any fixed polynomial in n. It does not license taking one finite alphabet and using the conclusion for unbounded B.

## The menus

Put \(d_{ij}=4+|i-j|\). We arrange the stronger table for every integer \(0\le t\le B\).
\[
\begin{array}{c|c}
\text{sum shifted by }t & \text{contains a dyadic}\\ \hline
P_i & \text{yes}\\
P_i+P_i & \text{yes}\\
P_i+P_j,\ i\ne j & \text{yes exactly when }t\ne d_{ij}\\
\text{any sum of at least three terms} & \text{yes}.
\end{array}                                                        \tag{2}
\]
All dyadics used are at least four.

Write \(Z=16(B+n+2)\), and let R be the least power at least \(4096(n+1)Z\). Start every \(P_i\) with the two intervals
\[
                 [R,11R/8],\qquad [2R,19R/8].
\]
A sum of k such choices, \(k\ge3\), fills the interval from \(kR\) through \(19kR/8\), since the widths \(3kR/8\) exceed the spacing R. After adding any \(0\le t\le B\) this contains a dyadic. Two choices shifted by \(d_{ij}>0\) give no dyadic, by checking the three ranges starting at \(2R,3R,4R\).

Use a fresh power Q at each stage below, starting at \(32R\) and multiplying by 32 between stages. All stages use one of two forms.

**Single shifts.** In a stage of this form offer \(Q-t\) to the specified indices for the specified shifts.

1. For \(0\le t\le3\) take a separate stage per residue of i modulo five.
2. For each dyadic \(K\ge4,\ K\le n+4\), use the shifts \(K\le t<2K,\ t\le B\). Take separate stages for the five residues of \(\lfloor i/K\rfloor\) modulo five.
3. For any still unused larger shifts through B use one stage on all indices.

In the first case at distinct indices of one color, \(d_{ij}\ge9>6\). In the second, the distance \(|i-j|\) is less than K or at least \(4K+1\). Consequently \(d_{ij}<2K\) or \(d_{ij}>4K\). In the last case every shift exceeds \(n+4\). Thus two numbers of the same stage taken at different indices never close at \(2Q\) with the indicated \(d_{ij}\).

**Pair shifts.** In one stage of this type we have disjoint cells of indices, numbered c from one. Within a cell designate a left part and a right part. For the repeated-index test only, use singleton cells with that index in both parts. Give the left indices i the number
\[
             3Q/8+cZ+i ,
\]
and the right indices j the numbers
\[
             5Q/8-cZ-j-s,\qquad -n\le s\le B+n.
\]
Omit \(s=4\) except in the repeated-index test.

Use one repeated-index stage. Then bisect the ordered index interval recursively into contiguous halves through singletons. At each depth take one stage, with the current nonsingleton intervals as cells and their two halves as the parts, left before right. Every pair \(i<j\) appears on the opposite sides of a common cell at one depth. In that cell the displayed numbers sum to \(Q+i-j-s\). They close at Q with shift t by taking \(s=t+i-j\), precisely excluding \(t=d_{ij}\). In the singleton test they give every shift at the repeated index.

At distinct cells the offset of at least Z in absolute value cannot be canceled by the indices, s and \(d_{ij}\). Two left choices or two right choices are too near \(3Q/4\) or \(5Q/4\) respectively to hit any dyadic. All choices of the stage are within \(Q/1024\) of the displayed power fractions apart from their leading fractions themselves, by the choice of R. In particular the only possible dyadic on a left and a right choice is Q.

**Different stages and the last interval.** A choice made before Q is at least R and at most \(19Q/256\), including the first two intervals. Adding it and \(d_{ij}\) to \(Q-t\) gives a number strictly between Q and \(2Q\). Adding it and \(d_{ij}\) to either fraction in a pair stage stays strictly inside the same gap between powers as that fraction. Thus no unwanted cross term has been introduced.

Write \(Q_*\) for the last stage power and choose a power \(S\ge n^4 Q_*\), the least such power for the polynomial bound. Finally give every menu the interval
\[
                             [S,2S-4Q_*].
\]
With an earlier choice, even at shift \(d_{ij}\) the sum lies strictly between S and \(2S\). With another last-interval choice it lies strictly between \(2S\) and \(4S\). This proves (2).

No interval component in these menus reaches twice its own minimum. The separated power ranges and the two separated fractional ranges in each pair stage ensure this also for their union. The last interval has cardinality \(S-4Q_*+1\), all minima are R, and there are \(O(\log(2n))\) stages because the single shifts beyond the index range use just one power. These observations give all displayed bounds on the menus. The ratio \(S/Q_*\) may also be enlarged as desired.

## Every test template has a hit

Suppose there were no hit. By (2) every simple circuit using raw edges has exactly two of them, of different labels i and j, with exactly \(d_{ij}\) ordinary edges. In particular a raw loop or parallel pair is impossible. We can work with one connected component.

We first show that **every** nonbridge block with raw edges needs at least two sites of counted degree below three, irrespective of its position in the block tree. Thus for this assertion choose any such block W and assume it has at most one such site.

Any two edges of a 2-connected block lie on a common simple circuit. Thus all the raw labels in W are distinct and there are at least two. On deletion of the raw edges W leaves exactly two bare connected components, each possibly a single site. Indeed no raw edge can have both ends in a single component, and the common circuit for any two of them uses just those raw edges. Thus all run between the same two components. Write \(p_i^a\) for the contact of label i in component \(a=1,2\). Every simple path between a pair of contacts within either component has a fixed length \(d^a(i,j)\), possibly zero. The two paths are independent and
\[
                         d^1(i,j)+d^2(i,j)=4+|i-j|.                \tag{3}
\]

Each of the components is a tree. Otherwise take a bare nonbridge block J inside it. Project every contact to its site on J or the unique attachment site of its hanging part. At least two distinct projections occur. Otherwise the sole such site would separate the remaining J from the other component in W. Every hanging branch has a contact, by the same separation. Between any two distinct projection sites every simple path in J has constant length, by appending the fixed approaches of the two contacts.

There cannot be three distinct such sites. Indeed on a cycle through two of them they must be antipodal. A third site on the cycle would have to be antipodal to both. If it is off the cycle, take two disjoint approaches to distinct cycle sites. A hit away from the original two would force the same impossible double antipodality, by using each of the two arcs after the fixed approach. Thus the approaches end at those two sites. For either destination the direct approach length equals the other approach length plus half the cycle, impossible for both.

Therefore exactly two projections exist. Every other site of J has its full W degree there and all its edges are bare. At most one such site is bivalent. Since there is no bare dyadic circuit, the [fixed-pair two-spare theorem](fixed_two_spare_step.md) gives a step between the two projections, impossible. This proves the tree assertion. Each of the two trees is spanned by its contacts, since a bare leaf without a raw contact is impossible in W.

With exactly two raw edges the two trees are paths of combined length at least five by (3). There are at least three distinct bare bivalents in those paths, a contradiction. Suppose there are at least three raw edges. For either extreme label i in their ordered list, let \(l_a(i)\) be the distance from \(p_i^a\) to the subtree spanned by all the other contacts in tree a. We claim
\[
                            l_1(i)+l_2(i)\ge3.                     \tag{4}
\]

In either tree the length of the common initial part of the routes from \(p_i^a\) to \(p_j^a,p_k^a\), for distinct j and k other than i, is
\[
           m_a(j,k)=\tfrac12(d^a(i,j)+d^a(i,k)-d^a(j,k)).
\]
At fixed j the minimum over k is exactly \(l_a(i)\), by the unique path from \(p_i^a\) to the subtree. This remains true for coincident contacts. There are j and k attaining both minima at once. Indeed first fix j and take minimizers \(k_1,k_2\) in the respective trees. If neither is a simultaneous minimizer, \(k_1,k_2\) are distinct. Their two routes agree just to the earlier split from the route to j in each tree. Thus use \(k_1,k_2\) as the pair. By (3) the sum of the two common lengths at *any* such pair is
\[
             2+\min(|i-j|,|i-k|)\ge3
\]
since i is extreme, proving (4).

For each extreme i, one of its two pendant paths has length at least two, contributing a bare bivalent interior site. Its open interior has no other contact and no other branch since the tree is spanned by the contacts. The sites contributed by the two extremes are distinct. Within the same tree this follows by using the route to a third contact, which separates the two open pendant portions. This contradicts the supposed at-most-one loss in W.

A bare nonbridge block likewise has at least two bivalents by the bare comparison. A bridge as a single-edge block has both its ends of counted degree below three, whether it is raw or bare. A graph with only one block is now impossible. If there are several blocks, each of two different leaf blocks retains a site of counted degree below three away from its cutvertex. These two distinct losses persist in the template, proving the claim.

## Implication and limits

Even including arbitrarily many copies in the finite comparison cannot force a contradiction for these abstract arms at the specified bare-offset cutoff. The obstruction already uses the tests for every possible simple circuit at those offsets, without comparing a non-extremal order to the unrestricted minimum. It leaves genuine internal properties of the arms, larger connector lengths relative to the chosen alphabet, and tests involving the rest of a host outside this fan entirely open.

The [control](check_no_raw_fan.py) and [receipt](check_no_raw_fan.txt) check the displayed table and the pendant-length selection on finite input ranges. They do not certify an ordinary body with these prices or a counterexample to any physical graph assertion.
