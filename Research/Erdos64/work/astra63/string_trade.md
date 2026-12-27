# Strict descent in strings even with every join paid

Use the setting of [reallocating joins](reallocated_joins.md) at an actual finite order minimum N. The previous block deletion needs enough identifications. This comparison also applies to a subcubic string with **all joins ordinary edges**. There is no bound on any exterior return. Internal blocks not used in the comparison can have arbitrary order.

## Three integers per block

Fix an integer \(B\ge4\). A type is the triple
\[
        (a,c,e)=(1+\min L,\ |F|,\ 1+\max L)
\]
of a finite simple dyadic-free 2-connected graph F of order at most B with two bivalent ports and all other degrees at least three. L consists of actual simple port-path lengths. Use **all** such types as candidates, even ones not present in the string. The analysis works with any smaller finite list including the types under test. Each coordinate is positive and at most B. The usual notion of 2-connectivity here requires at least three vertices.

In one string count the occurrences of each such triple, with no requirement of isomorphism or of identical intermediate prices. Put
\[
          C=B(B+1),\qquad T=18B^2(C+1)+B+3 .
\]
Call a triple frequent in that string when it has at least T occurrences.

**Necessary condition.** There are nonnegative real numbers \(\alpha,\beta\), with \(\alpha+\beta=1\), and a common \(\gamma>0\) such that
\[
                 \gamma a\le \alpha c+\beta e,\qquad
         \gamma a=\alpha c+\beta e\quad\text{at every frequent type}.  \tag{1}
\]
Thus all but at most \(B^3(T-1)\) of the blocks of order at most B in a string minimize **one common functional** \(\alpha c/a+\beta e/a\). Only the blocks through B are counted in this assertion. Equivalently their two ratios must lie on a common supporting line with nonnegative normal. All weights can be taken rational. With no types present the condition is vacuous.

This is an exact test against two cheaper resources together, order and longest transit per unit of minimum transit. A multiset comparison is essential. It can rule out coexistence of frequent types even when neither is beaten strictly in both ratios by any single alternative.

## Constructing a violation rather than assuming an interval at the target

For each available candidate take the column \(v=(a,-c,-e)\), and for each frequent type allow its negative as well. A nonnegative combination strictly positive in all three coordinates gives a descent. Indeed rescale it so the output is at least \((1,1,1)\) coordinatewise. Choose a vertex of the polyhedron of nonnegative coefficients with these three lower bounds. One exists by minimizing the sum of coefficients and then taking an extreme point of the compact minimizing face. At most three coefficients are positive. The tight rows on the positive support have full column rank by extremality. Select an invertible square minor there. By Cramer's rule, multiplying through by the absolute determinant yields nonnegative integer coefficients at most \(6B^2\) each, still with all three gains at least one. This uses the all-ones right hand side.

Multiply the integer relation by \(C+1\). Remove the blocks specified by the negative columns and insert disjoint copies of representatives of the positive columns. No more than \(18B^2(C+1)\) of either kind are needed. At least one type of each sign is used since all three type coordinates are positive. Choose actual occurrences for the removals. In terms of totals on the changed sublist we have
\[
  \sum_{\rm new}a\ge\sum_{\rm old}a+C+1,\quad
  \sum_{\rm new}e\le\sum_{\rm old}e-C-1,\quad
  \sum_{\rm new}c\le\sum_{\rm old}c-C-1.                         \tag{2}
\]
There are at least \(C+1\) removed blocks. Also at least \(B+3\) bounded blocks are left unaltered, by the definition of T. By [the shortest path deletion rule](reallocated_joins.md#what-it-removes-from-the-recursive-problem) the old identification count z is at most B. Thus the new string can carry **the same number z** of identifications. Distribute them arbitrarily, using edges elsewhere.

The old removed blocks have both parities and a difference of one or two by [terminal comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) since each has order below N. Their adjusted menus \(1+L_i\) therefore have sum containing every integer between the sums of their a and e coordinates except possibly for a loss of C at each end. For detail reserve \(B+1\) menus. If one supplies a unit gap, use that pair and gaps one or two on the others to get an interval of width at least B. Otherwise use B step-two pairs and an opposite-parity pair of difference at most B from the remaining menu. The two grids together cover an interval of width at least B. These choices lose at most C at either end. Adding any further bounded menu fills all the way between the resulting extremes since its largest gap is at most B. This is the elementary sum argument in [the string bound](unbounded_strings.md#the-cost-of-a-long-part-of-a-string). No such structure is required of the inserted menus.

With the endpoint joins counted, the total crossing prices are
\[
                          1-z+\sum_i(1+L_i).
\]
With only internal joins counted replace \(1-z\) by \(-1-z\). In both conventions the constant depends only on z, even when the number of blocks changes. By (2) every new value on the inserted sublist is supplied by the old removed sublist. Keep all the other choices unchanged, including any unbounded blocks. The order drops by at least \(C+1\), since the number of identifications is the same. The vertex degrees and simplicity are as in the deletion rule. There are at least two blocks in the new string, avoiding any single-edge duplication. All inserted blocks have no internal dyadic. A simple cycle that uses the outside and this string crosses exactly once, and the price inclusion lifts it to one old simple cycle of the same length. No simultaneous use of two different passages at one pole is required. This proves the descent.

## Why one pair of weights works for all frequent types

If no strictly positive combination exists, separate the cone of columns from the open positive orthant. There is a nonzero nonnegative functional \((\gamma,\alpha,\beta)\) that is nonpositive on every column, and zero on those with both signs. With a frequent type this implies \(\gamma>0\) and \(\alpha+\beta>0\). Normalize, obtaining (1). Equivalently minimize a weighted sum of the points \((c/a,e/a)\). The admissible \(\alpha\)'s in \([0,1]\) for any given type are a closed interval, possibly empty, given by rational inequalities. Thus a failure is already visible on **one or two** frequent types. If every interval is nonempty and every two intersect, their full intersection contains a rational point. With no frequent types take any strictly positive weights on c and e and a small positive \(\gamma\).

## Consequences down the actual decomposition

If F has a proper nonbridge descendant Q with \(\min L(Q)\ge\min L(F)\), then F cannot be frequent in this string. In fact all Q passages can be used in a fixed traversal of F by choosing the other passages on the route to Q from [the recursive decomposition](rigid_connector_budget.md#three-possible-operations). At a rigid node any particular edge belongs to a terminal passage by 2-connectivity upon restoring its marker, and a direct terminal edge is itself a choice in parallel. At least one additional edge is needed outside Q in such a traversal. At a series step there is another nonbridge block, at a parallel step the two leads, and at a rigid step the path uses at least one different link. Thus \(\max L(Q)<\max L(F)\). The order is strictly smaller too. Both ratios at Q are strictly smaller, and Q is a permitted candidate.

In particular a frequent parallel type cannot have a bare terminal edge. If both branches are nonbare, the two child minimum prices differ by at most one, since the parent minimum is two plus the smaller of the two. At a rigid node the same strict distance test is necessary against **every** nonbridge descendant, whether or not two of them can be traversed together.

The [checker](check_string_descent.py), run with `python -B check_string_descent.py` alongside [the connector helper](check_rigid_connector.py), compares the supporting intervals with an independent search of determinant witnesses on synthetic triples. See [the receipt](check_string_descent.txt). For example the triples \((5,22,12)\) and \((5,18,18)\) are each optimal for some weights among them and \((5,19,14)\). They share no optimizing weights. Twenty-one copies of the third triple against ten of each of the other two improve total minimum, order and maximum by 5, 1 and 6 respectively before amplification. No graph realizability of these numerical triples is claimed.

These conclusions constrain a repeated block even when there are no free joins. A whole string made of a single undominated type could pass the test. The finite comparison does not force every string to contain a dominated type or force the external cycle length.
