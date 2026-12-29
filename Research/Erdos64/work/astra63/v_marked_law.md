# Transfer of the marked laws and the bare return patch to raw (V)

29 December 2026 UTC. This is an adaptation of [the weak marked apex law](weak_apex_law.md) and [the bare return patch](bare_return_patch.md). The same topological, transport and limiting inputs are used. For the deterministic finite parts we use the **zero- and one-exception strand tests for (V)**. The one-exception test is needed for the return-patch application only.

## Access hypotheses

On the graph in the marked law give each edge either the bare price one or an actual interval of width at least one and signed cost at most one. Signed cost of \([a,u]\) is \(2a-u\). An access at a marked site may be bare, or a positive integer interval of width at least one with signed cost \(\sigma\le1\), subject to
\[
        \sigma=1\ \Longrightarrow\ a\ge4,\qquad
        \sigma=0\ \Longrightarrow\ a\ge3
\]
for nonbare accesses. A nonempty terminal set carries all such accesses, every bivalent is marked, and all the simultaneous path and cycle exclusions of the original law hold. The assumptions for the two respective random rooted settings remain those of the original theorem. Then both conclusions there hold unchanged.

In the physical application use [raw (V)](v_only_prices.md), requiring it for every smaller ordinary comparison, including the smaller folds. On a real nonbare slot with \(q\) children and \(j\le q+1\) ordinary joins, the raw intervals give signed cost \(j-q\le1\). Each raw low is at least two, since price one and a three-edge alternative form a square. Thus the slot has low at least \(2q+j\). For sign one this is at least four, for sign zero at least three. At a successful single-joint fold the same incident-degree argument as before gives a chain of ordinary blocks with at most \(q-1\) bridges and at most one more unit if the joint had been a leaf. Thus the folded access in the bare return application has sign at most zero, and at sign zero has low at least three, since that hanging side has at least two distinct original label contacts. In the general two-ended arm test both ends can cost one lead. This allows sign one but then the low is at least four.

## Recurrence without a spacing assumption

Every access has an available power, allowing one and two. In fact every interval \([a,2a-1]\) contains one. An active edge supplies a unit change. In [the two recurrence calculations](weak_apex_law.md#two-recurrence-calculations), each logical edge contributes at most one to twice lower minus upper. Thus the long-gap proof still has \(0<L_{ij}-D_{ij}=O(k)\). The bounded-mean proof needs just one unit step in each indicated gap. The bare proof with a fixed change not divisible by four uses the power access alone. None uses a spacing condition on the marked sites.

Consequently the visibility and guard arguments, two-end recurrence and multiple-end traversal apply unchanged. They use the graph topology to present separate choices to those recurrence tests. In the cutvertex case the graph is bare and all turns agree modulo four. In a 2-connected graph with more than one end the graph is bare and changes between distinct ends agree modulo four. A one-ended 2-connected graph with an active edge has a change of one, as before. Thus the deterministic congruence checks only require a **bare graph** with the new access rule.

## The deterministic checks

Here are the spacing properties replacing the stronger old prohibition. Write \(a,b\) for the access lows at the ends of a path of \(k\) bare edges. If \(D\) precedes the lower sum, then
\[
            1\le a+b+k-D < (k+\sigma_a+\sigma_b)/2
                                 \le (k+2)/2 .
\]
For \(k=1\) this gives \(a+b=D\) and both signs equal one. For \(k=2\) it gives \(a+b=D-1\) and both signs nonnegative, with at least one equal to one. In this second case \(D\ge8\), since a sum of three would require low two. Such marks cannot also be joined at any length four through eight. Indeed the latter sum interval contains \(2D\). Three consecutive marked sites are impossible by parity of the three sums.

Suppress nonlive bivalents in a nonbridge block, or all bivalents in the 2-connected graph. In either use the suppressed interiors are marked. Strands have lengths at most three. At most two stretched strands (length two or three) can meet at a site, since the closest interior marks on any two must have opposite low parities. Three facts will be used.

1. Two length-three strands cannot meet. Along them write the four successive marked lows as \(a,b,c,d\) with one intervening common site between \(b,c\). The two strands may have the same outer end. Then
\[
                  a+b=P,\quad b+c=Q-1,\quad c+d=R
\]
for powers with \(P,R\) either two or at least eight, \(Q\ge8\). The distance-four test on \(a,d\), whose sum is odd, gives \(a+d=S-3\). If \(P,R\ge8\), then \(P+R-Q+4=S\), impossible modulo eight since \(S\ge8\). If \(P=2\) then \(a=b=1,\ c=Q-2\) and \(d=R-Q+2\ge4\). The distance-three test on \(b,d\) gives \(b+d=S'-1\) by parity, hence \(R-Q+4=S'\ge8\), again impossible. Exchange the two sides for \(R=2\).
2. A simple chain of length-two strands has at most three strands. For four such stretches let \(a,b,c,d\) be their respective inner lows. By the distance-two tests \(a\equiv c,\ b\equiv d\bmod 8\). By the distance-four tests \(a+c=P-2,\ b+d=Q-2\) for powers. Both powers are at least four. Reducing modulo four forces both \(a,b\) odd, a contradiction.

3. On a cycle of physical length six through ten, no two stretched strands can meet consecutively. The two closest marked interiors would have the two-edge path and an alternative of length four through eight. Parallel strands of the same length are impossible by simplicity, square exclusion and the first fact. A cycle entirely of length-two strands is impossible too. At a triangle in the suppressed graph use the third fact, and on longer cycles use the four successive marks of the second fact.

### A nonbridge block with live corners

Use [the formal-root test](weak_apex_law.md#the-deterministic-congruence-obstructions) at modulus four. Parallel strands would agree modulo four and therefore have equal length. This also excludes a parallel bundle between just two retained sites. The formal root and the 3-connected cap construction use no further spacing rule. Take the designated cycle through the first pole avoiding the second and the approaches from the second pole to every cycle site. Subtracting arc comparisons gives even weights on the cycle edges off the first pole, as before. These are actual length-two strands, consecutive and at most three in number.

Write \(j=1,2,3\) for this number and \(a,b\in\{1,2,3\}\) for the lengths of the two remaining strands at the first pole. If a formal vertex was used it was chosen as the second pole, so both remaining lengths are real. Comparison at the first neighbor gives \(a\equiv b+2j\bmod4\). For odd \(j\), \(\{a,b\}=\{1,3\}\), giving length six or ten with consecutive stretches. For \(j=2\) we have \(a=b\), again giving length six, eight or ten with consecutive stretches. Each contradicts the third fact.

### Two-connected graphs

For any relevant modulus \(g>2\), each finite part behind two poles has all its passages congruent by the same exterior substitution. The zero-exception (V) strand test makes it a path of at most three edges. Thus the suppressed graph is infinite and simple, retains 2-connectivity, and has no finite nonempty component behind two sites. When there is one end or at least three, the [cycle with three escapes](many_ends.md#a-finite-cycle-with-three-escapes) gives \(g\mid2w\) on every edge of a finite cycle. Since the possible weights are \(1,2,3\), this would be an entirely length-two cycle or an entirely length-three cycle. Both were excluded.

With two ends use the [finite two-ended cap](two_ended_marks.md#a-finite-cap-protecting-any-prescribed-central-set) at modulus four. The internal graph in each band is a tree since its weights are all two and no such cycle exists. Therefore the [same degree sum](two_ended_marks.md#counting-bands-away-from-the-two-artificial-roots) bounds the two end bands and forces every middle band to have just two sites with one length-two link. Between two consecutive middle bands both joining links must be bare. Indeed the circuit with the two internal links and the two joining links has physical length between six and ten, and a stretched joining link would give two consecutive stretches there. Thus three consecutive middle bands give the same forbidden octagon as before.

The remaining tree contradiction uses just one available power per mark in the stationary entropy calculation. In the truncated line case a treelike graph without branching has three consecutive bivalents on a double ray and is already impossible. Consequently the vertex law has the asserted one-ended 2-connected conclusion and gcd one or two. The [one-ended line construction](weak_apex_law.md#the-one-ended-alternatives) uses the two recurrence calculations already verified.

For the vertex-law cluster conclusion the old finite guard construction uses just the gcd result and genuine endpoint alternatives. In the [expensive cluster comparison](weak_apex_law.md#clusters-with-no-access-price-cutoff) the updated inequality is
\[
           (d_{ij}-2)/2 < D_{ij}-a_i-a_j<d_{ij}.
\]
Its middle term is a nonnegative integer, so \(D_{ij}>64r\) still holds in that test. The cross distances are between \(9r\) and \(12r\), the two other distances at most \(r\). Thus the four-power difference is greater than \(7r-2>0\) and at most \(24r\). The same divisibility contradiction proves finiteness of every cluster.

## The bare return argument

In [bare_return_patch.md](bare_return_patch.md), take the comparison below the one-defect minimum with raw (V) on all strict smaller ordinary bodies. Write \(L=\lceil\log_2(2M)\rceil\), with \(M\) the same maximum opened circumference. Require
\[
                   hL^4=o(r)
\]
in place of \(hL^2=o(r)\), leaving its other hypotheses unchanged. Then the bounded-patch conclusion still holds, conditional on the same inputs and the (V) one-exception strand test.

Use (1) of [the (V) price estimate](v_only_prices.md#statement). Each private fixed-power projection now pays \(O(L^2)\) exponents. In the [mixed projection](bare_return_patch.md#a-mixed-projection-estimate) the first charge on \(H\) costs \(O(hL^2)\), and charging the remaining high approaches costs \(O(hL^4)\). The four-support inequality there is unchanged since its input is only the stated signed cost. This yields \(O_B(|Y|+hL^4)\) for this mixed estimate. The complete physical folds still omit the other return-core sites, so the smaller-order license is strict. The new arm signs and minimum costs are as above. A unit step to \(Y\) followed by an access to \(H\) gives either the price two or an interval of sign at most two starting at least at three. Both give a power, as required for the double-incidence exclusion.

After the degree truncation, take one designated arm at each retained terminal. For any fixed \(k\) use the same disjoint-path tests. The mixed sign bound is still \(k+2\), and the set of exceptional sites has negligible fixed-radius neighborhoods. These tests use all available choices of the arm prices even when the selected old destination label depends on the price.

On the rooted limit allow a terminal with diverging lower cost to be marked by infinity provisionally. A finite component or finite side behind one site would give a finite 2-connected nonbridge leaf block with all internal bivalents marked except possibly its joint. Its bare graph is already visible on a bounded neighborhood of positive probability if this case occurs. Apply the (V) one-exception theorem **before** passing the arm prices to the limit. Indeed at a fixed bound on this neighborhood all the necessary paths in the leaf are tested in finite approximants outside vanishing exceptional neighborhoods. The arms there have finite actual prices. Obtaining a bounded patch in that bare leaf contradicts the absence of such patches in the sequence. This reasoning requires no parity convention for an infinite mark. Thus every site is on a double ray.

To remove infinite marks take the two nearby pairs of the [same four-site transport proof](bare_return_patch.md#removing-infinite-prices), at respective distances at most \(a\ge1\), both cross distances above \(10a\), with all four distances at most \(k\). Require the finite approximant lows at least \(4k\). For each pair the integer \(D_{ij}-l_i-l_j\) now lies strictly between \((d_{ij}-2)/2\) and \(d_{ij}\). Thus all four powers are at least \(8k\), and
\[
             8a-2<D_{13}+D_{24}-D_{12}-D_{34}<2k ,
\]
impossible. The finite-path tests therefore exclude the limiting event of an infinite mark.

The retained law now meets the vertex-rooted version proved above, so a component with terminals is 2-connected, one-ended, and has double-ray change gcd one or two. The [finite collar](patch_menus.md#a-fixed-list-from-one-ended-graphs) gives the same prohibited bounded patch. Thus terminal intensity vanishes and the bare embedded-loss contradiction closes the argument exactly as before.

This proof transfers these marked-law and bare-return steps only. In particular it does not import the old prohibition of every two-step terminal pair into other calculations.
