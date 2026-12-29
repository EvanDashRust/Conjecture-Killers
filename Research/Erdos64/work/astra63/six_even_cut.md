# At least six even high vertices at the three-edge cut

29 December 2026 UTC. This uses [positive middle masks](positive_middle_masks.md), the [two-free comparison](tight_two.md#application-to-a-maximum-cut-at-m), [even-star rank](even_star_spread.md#the-result), the [small high-branch tests](four_high_two_free.md) and [the switched four-contact middle](switched_high_cut.md). The last profile list uses also [the five-branch exclusion](five_high_two_free.md) with its finite inputs. No assertion is made about all maximum cuts having this parameter.

Let a finite dyadic-free graph of minimum degree at least two and at most two bivalents attain the two-defect minimum M, with fewest edges second. Suppose a maximum cut has exactly three monochromatic edges. All degrees below are in the crossing graph. Then the number E of **even degrees at least four** satisfies
\[
                                  E\ge6.
\]
In particular the four-even range from [the earlier argument](six_transfer.md) is excluded entirely. The proof here does not require the six-branch transfer matrix, the four-block finite test or the five-block computation for this inequality.

At \(E=6\), the following additional necessary conditions hold. The parts have equal size n. On each side there are exactly six high sites, with the indicated degree list the same on both sides.

| High degrees | n |
|---|---|
| 4, 4, 4, 5, 5, 5 | 37 through 41 |
| 4, 4, 4, 5, 5, 7 | 39 or 40 |

This table concerns potential minima, without a claim that any exists.

## Notation and inequalities

Use parts A,B with orders \(a,b\), high counts \(h_A,h_B\), even high counts \(E_A,E_B\), degree excesses \(S_A,S_B\) above three, and bivalent counts \(z_A,z_B\). We have, writing \(d=a-b\),
\[
        z_A=4+2d,\quad z_B=4-2d,\quad S_A-S_B=d,
        \quad |d|\le2,\quad d\equiv E\pmod2 .
\]
High sites are independent with disjoint cubic neighborhoods. Hence
\[
     b\ge z_B+h_B+3h_A+S_A,\qquad
     a\ge z_A+h_A+3h_B+S_B,\qquad
     a+b\ge 8+6(h_A+h_B)-E.                                  \tag{1}
\]
The last inequality counts degree at least four at every even high and at least five at every odd high.

Use \(R,L,F\) and \(P=P(A,B)\) of the mask theorem, with the improved \(F(4)=2\). Thus
\[
 \begin{split}
       1+b+z_A+E_A+\sum_{v\in B\ {\rm high}}(F(d_v)-1)
                   &\le P =16
            \frac{\prod_{v\in A\ {\rm high}}R(d_v)/4}
                 {\prod_{v\in B\ {\rm high}}L(d_v)/4},\\
                        P(A,B)P(B,A)&\le256(3/2)^E .              \tag{2}
 \end{split}
\]
Products in the ratio use each individual factor divided by four. The constant is \(4^{a-b}2^{z_B}=16\). Each high contributes at least \(2/3\) inside the sum. We use (2) also with the sides exchanged.

## Four and five even highs

The earlier two-free theorem gives at least four degree-four vertices. At either \(E=4\) or 5, we also have \(h_A,h_B\ge5\). Indeed the switched argument gives at least four highs on each side. If \(h_A=4\), the opposite highs all have degree four. If there are four of them, the same holds on A, impossible. Otherwise there are exactly five, E is five, and A has four odd high sites. Then \(S_A\ge8\) and \(S_B=5\), impossible.

At \(E=4\), (1) gives \(a+b\ge64\), so \(a,b\ge31\). Each lower bound in (2) is greater than 35 even before the \(z_A+E_A\) or \(z_B+E_B\) term. These latter terms total 12. Thus the product exceeds \(35(35+12)>1296\), a contradiction.

At \(E=5\), if \(h_A+h_B\ge11\) then \(a+b\ge69\) and \(a,b\ge34\) by parity. The product is at least \((115/3)(115/3+13)>1944\), again impossible. Suppose therefore both high counts are five and take \(a=b+1\). By [two-free rank](even_star_spread.md#the-result), any two high degrees on B, each rounded down to even, sum to at most eight, and on A to at most ten. So all high degrees are four or five except possibly a single six or seven in A. Let j indicate this exception. Then
\[
                 1= S_A-S_B=5-2E_A+2j,
                       \qquad E_A=2+j .
\]
When \(j=0\), \(P(B,A)=36\) by (2). But \(a+b\ge63\), hence \(a\ge32\), and its lower bound is at least \(1+32+2+3+10/3>36\). When \(j=1\), \(P(B,A)\) is 36 or \(81/2\) according as the exception has degree six or seven. Now \(E_B=2,\ S_B=8\), so \(a\ge6+5+15+8=34\). The required lower bound is at least \(1+34+2+2+10/3>81/2\). This proves \(E\ge6\).

## The six-even profiles

Here use the [four-branch computation](four_switched_cut.md) to start at five highs on each side. If \(h_A=5\), all opposite highs have degree four by [the five-branch test](five_high_two_free.md). With five opposite highs the reflected statement is impossible. With six, all five highs of A have odd degree, giving \(S_A\ge10\), \(S_B=6\), also impossible. Thus both counts are at least six.

If \(h_A+h_B\ge15\), (1) gives \(a+b\ge92\) so both sides have size at least 45. The product in (2) is at least \(50(50+14)>2916\). Hence \(h_A+h_B\le14\). Also the sum of any two high degrees rounded down to even on either side is at most 12 by the rank test. Thus all high degrees are at most nine.

The [small integer check](check_six_even.py) uses exactly these finite bounds. For each \(d\in\{-2,0,2\}\), try the high counts and degree lists in nondecreasing order, requiring the two rank bounds \(10+d,10-d\) and the degree excess identity. Use (1) for lower bounds on b and (2) for upper bounds on b after substituting \(a=b+d\). Keep only nonempty integer ranges. The [receipt](check_six_even.txt) gives the table above up to exchange of the two sides. This last computation concerns arithmetic profiles, not a search of all incidence graphs with the listed degrees.
