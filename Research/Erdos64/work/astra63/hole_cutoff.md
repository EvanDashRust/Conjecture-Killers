# A finite cutoff allowing holes at the first exceptional letter

This is a concrete finite coverage criterion. It uses only the **first all-ordinary price window**, together with an independently certified partial-region bound at fixed data. Neither a passing replacement for every failed output nor a price cap on a second generation of failed outputs is required. The conclusion is conditional on the stated finite checks. No successful unrestricted instance is claimed.

## Fixed data and sole catalogue window

Use admissible full bodies, their actual physical decompositions and the one-defect minimum N as in [first bad slot](first_bad_slot.md). Write
\[
             X=1+L,\qquad m=\max X,\qquad
 E(A)=\max\{b-2a:\ [a,b]\cap\mathbb Z\subseteq A,\ a,b\in\mathbb Z,\ a\le b\}.
\]
Menus in this note are the genuine finite sets of simple through prices. Different occurrences of a letter have private interiors and can use different passages.

Fix \(s\ge4\) integral and use the parameters of [pair closure](pair_closure.md), or any other fixed classification with the two ordinary-letter properties below. For clarity one explicit choice is
\[
   \gamma=2/s,\quad\delta=1/s,\quad
   k_s=\left\lceil(1+\gamma)(s+1)/(\gamma-\delta)\right\rceil,\qquad
   J=\left\lceil1+s k_s+s/\delta\right\rceil .
\]
A letter is ordinary when \(m\le s\) or \(E(1+X)\ge\delta(m+1)\).

1. Any real slot all of whose letters are ordinary passes at \(J,\delta\), counting the flags of actual joins. This is the [singleton test](singleton_test.md) small-letter argument, recalled in [pair closure](pair_closure.md). Bare edges pass too.
2. In the sum of any nonempty collection of ordinary charged letters, excluding the extra outer shift, there is an interval of width at least one and excess at least \(1-J\). Indeed \(1+\sum X_i\) either qualifies by positive excess or has maximum at most J. In the latter case choose a unit step from one term, guaranteed by [unit passage](unit_passage.md), and fix the others. For an empty sum use zero, dropping the width requirement.

Obtain a **verified partial** certificate at these same fixed parameters yielding \(B\ge4\), as in [regional rounds](regional_rounds.md). In particular no eligible physical partial region with \(n\ge B\) logical sites and at most \(3n/B\) marks can occur. Put
\[
          H=\lceil1+2J(1+1/\delta) B\rceil,\qquad
          U(b)=2\cdot3^{4b^2+1}.
\]
Only the following list \(\mathcal E\) needs to be tested. Take the nonordinary charged menus of all admissible bodies with all immediate child letters ordinary. Such a body has order below N and a rigid opening of order at most B, or a parallel opening. On each circuit the true slot maxima sum to at most \(J(1+1/\delta)\) times its logical length, and the even-set argument of [first bad slot](first_bad_slot.md) gives \(m\le H\). Thus the list can be determined by physical enumeration through \(U(H-1)\), including the no-one-defect-witness row at each tested order. It is harmless to use all nonordinary admissible bodies with \(m\le H\). The comparison requiring a first all-ordinary parent is used only in the forward direction.

A negative graph actually encountered in such a comparison gives a verifiable output by the usual wedge if necessary. The estimate itself uses the earlier finite physical order bound and the indicated graph inputs. It does not assume that the smaller singleton condition holds at untested orders.

## Finite conditions

For all \(X,Y,Z\in\mathcal E\), with repetition permitted, check the following inequalities. The individual ones are applied to every X even if the list has just one entry.
\[
 \begin{array}{rl}
   E(X+Y)&\ge352 B+J+3,\\
   E(X+Y+Z)&\ge2B+J+5,\\
   E(X+\{0,1\})&\ge2B+J+2,\\
   E(X+\{0,2\})&\ge2B+2 .
 \end{array}                                                        \tag{1}
\]
All tests concern sumsets. They make no assertion of a physical additional route unless the proof below exhibits one.

**Claim.** On success all admissible bodies have charged maximum at most \(H+2\). Any finite one-defect minimum satisfies
\[
                         N\le \max(B,1+U(H-1)).                     \tag{2}
\]
In fact the top closing requires only single exceptional checks on the original catalogue and small ordinary root words, in addition to the cubic case.

## The representative-free induction

Induct on actual decomposition height. At every stage all proper children are ordinary, in \(\mathcal E\), or one of the following specific dipoles. This last kind has charged menu
\[
                            X^*=\{2\}\cup(X+2),\qquad X\in\mathcal E,
                  \qquad (X+2)\cap\mathcal D=\varnothing .            \tag{3}
\]
It arises from one bare alternative and the body X with two ordinary leads. In using (1), count either kind of exceptional letter by a lower set \(X+\sigma\), \(\sigma=0\) or 2. One may prioritize ordinary status when the ordinary test holds. Every letter of either exceptional type has charged maximum at most \(H+2\).

Apply [pair closure](pair_closure.md) to the current parent. Its proof needs only the two ordinary properties above and the first inequality of (1) reduced by four for the possible shifts \(\sigma\). Thus the opened order n is at most \(2B\). Here the sign of an edge is the parity of the number of **exceptional occurrences** in its series list. This is precisely the test inside the induction. It does not presume anything about the output being formed.

If at least two exceptional children occur, some circuit contains at least two. Indeed each edge lies on a circuit, and any two different edges in a 2-connected graph share a simple cycle. Group the exceptional children on this circuit into pairs and at most one triple. The total interval excess is at least \(2B+J-1\) by (1) even after the shifts. Ordinary letters contribute at least \(1-J\), and the net logical shift is at most \(2B\). Thus a physical dyadic occurs, impossible.

If one exceptional child and at least one ordinary child occur, take a circuit containing both. Let \([u,v]\), \(v-u\ge1\), be the ordinary aggregate interval, with \(v-2u\ge1-J\). Since
\[
                   [u,v]=\{0,1\}+[u,v-1],
\]
the interval from the third test in (1) plus \([u,v-1]\) and the exceptional shift has excess at least
\[
                         2B+J+2-J-2=2B
\]
before paying the circuit shift. This again forces a dyadic.

### One exceptional letter and no other child

Let the exceptional slot e have ends x,y. In a rigid opening G, all other edges are now physical bare units. The graph \(G-e\) is connected and its blocks form a chain between x and y. Indeed any component after deleting a site must reach one of these ends, since G is 2-connected. At least one chain block K is nonbridge. Otherwise G would be a cycle, whereas there is a nonterminal logical site of degree at least three. The block K is a genuine square-free unit graph. Off its two chain ends, every site keeps all edges of G, including neither e nor any further lost incidence. Thus at most the two old marker sites can be bivalent there.

By [fixed two spare step](fixed_two_spare_step.md) the two chain ends in K have paths differing in length by \(r=1\) or 2. Fixing the rest of the chain gives two x,y returns in \(G-e\) of lengths \(d,d+r\), with \(d\le n-1\). Both use no interior of e. Let z be the number of identifications at the outer ends of its single letter. The two cycle tests jointly include every price of
\[
                    X+\{0,r\}+\sigma+1-z+d .
\]
The last shift is at most \(2+2B\). Each of the last two tests in (1) therefore gives a physical interval with upper endpoint at least twice its lower endpoint. The physical minimum is at least three, so this is impossible. No assumption was made that a pair of return lengths could be chosen at a specified value.

At a dipole the other alternative must be bare and the exceptional term has two ordinary leads. If it is from \(\mathcal E\) this is exactly (3). If it is already of the form (3), we would need both \(X+2\) and \(X+4\) to miss the powers. Their union is \(X+\{0,2\}+2\), which is impossible by (1). This proves the induction, since a parent with no exceptional input belongs to the initial all-ordinary window.

## The actual closing

For the top word use the same pairing and single-exception computations: the true prices are \(1-j+\sum X_i\), where j counts internal identifications. Thus no top word containing an exception and another letter can miss every power. For a sole dipole (3), \(X+2\) already misses and \(X+3\) is part of its closing. These two shifts together contradict the third test of (1), so it too is impossible.

A sole first exceptional block has charged maximum at most H, hence order at most \(U(H-1)\). Its missed closing, if any, is detected by the direct \(1+X\) test on the original window. An all-ordinary word either contains a dyadic at the ordinary slot test, since the two outside leads are ordinary, or has maximum at most J. In the latter case \(1-j+\sum m_i\le J\). The physical order of each block is at most \(U(m_i-1)\). As \(j\le k-1\) for k terms, \(\sum (m_i-1)\le J-2\). Superadditivity gives the same bound \(U(H-1)\) on their total order. The branch without a bivalent at N is tested through B by deleting one site of the 3-connected cubic minimum and applying the same partial bound. This proves (2). It also gives the corresponding unrestricted numerical bound by doubling a genuine one-defect graph at its bivalent.

## A sufficient condition with missing prices

It suffices, for each \(X\in\mathcal E\), to have two prices \(a,b\in X\) such that
\[
            b-2a\ge352 B+J+2,\qquad
 \text{distinct missing integers in }[a,b]\text{ have distance at least three}.
\]
There is no limit on the number of missing integers. With \(r=1,2\), the sum \(X+\{0,r\}\) fills \([a+r,b]\). For two such sets the sum fills
\[
                  [a_1+a_2+2,\ b_1+b_2-2].
\]
Indeed every integer there has three consecutive representations using the two full intervals. At most one of those can fail on each side. The excess is at least the sum of the two hull excesses minus six. The triple estimate follows by adding the third set to this full interval, since its successive gaps inside the stated hull are at most two. These give (1).

In particular a single hole deep in a wide enough price hull is admissible in this test. For the menu L of [one hole obstruction](one_hole_obstruction.md) the charged hull excess is \(2K-1\), so it qualifies once \(2K-1\ge352B+J+2\). That example has many extra bivalents and does not purport to be an actual first output at this B. The present argument uses the genuine degrees of the complementary block when there is just one exceptional input. It does not find an interval replacement against an arbitrary fixed exterior.

## Remaining finite decision

The data \(s,J,\delta\) precede the regional test. The *verified* B then determines a single finite H, and all of (1) is checked on genuine outputs in that window. There is no trial value for the eventual circumference or graph order fed back into these definitions. An empty regional round, its actual alphabet and a passing set of inequalities have not been evaluated. Nothing here forces (1) in all possible first windows. A failure of (1), in the absence of a realized missed closing, is inconclusive.
## Controls

Run check_hole_cutoff.py with assertions enabled and compare the receipt. It checks all 28,900 ordered pairs of the chosen short spaced-hole lists, both return steps, and 1,164 labelled small square-free openings. An additional 420 openings of the Heawood graph require step two. Those test only the square-free step interface, since octagons are permitted in the control. The script also tests interval aggregation on 2,000 variable-count words, 30,729 pairs for the fringe-window variant in [hit closure](hit_closure.md), and 10,000 direct-versus-largest-set checks of the quantified residual rule. These are controls of individual implications, not a run with the actual regional bound.
