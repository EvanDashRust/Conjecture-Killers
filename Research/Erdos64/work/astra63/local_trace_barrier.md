# Exactly what the direct degree test can certify with edge-local weights

This is a finite obstruction to improving the [trace-flow degree argument](trace_cycles.md#a-degree-test-and-its-exact-limitation) by changing the univariate polynomial at each edge. It allows a different polynomial and set of allowed colors at every edge. There is no restriction on graph degrees, no limit of growing order, and no order comparison.

## Statement

Let \(G=(V,E)\) be a finite nonempty connected simple graph with \(n\) vertices, \(m\) edges and cycle rank \(r=m-n+1\). Fix \(K=\mathbb F_q\), \(q=2^s\ge16\). A dyadic means a power of two at least four. Assign to each edge a univariate polynomial \(g_e\) over \(K\) with \(g_e(0)=1\). Write \(S_e=\{a\in K^\times:g_e(a)\ne0\}\). Require

1. **Local exclusion of branches.** At a vertex, choosing one color from \(S_e\) for each edge of any subset of at least three incident edges never gives a sum of zero. The colors need not be distinct.
2. **Cycle test.** For any simple cycle \(J\) of nondyadic length,
\[
                 \sum_{a\in K^\times}\prod_{e\in J}g_e(a)=0 .
\]

Then the following are equivalent.

* There exist such weights giving the strict degree inequality
\[
                     \sum_{e\in E}\deg g_e<r(q-1).                 \tag{1}
\]
* The graph has a **spanning 2-factor all of whose cycles are dyadic**.

In particular a connected cubic graph of order congruent to two modulo four cannot satisfy (1) under these local hypotheses, even if it contains dyadic cycles. The theorem also applies to the minimum-degree-three problem at arbitrary maximum degree. It concerns one specific sufficient test for nonvanishing. A method permitting branching and later cancellation, or using a bound on actual degree *after* substitution, is outside the theorem.

For context, under 1 a scalar flow contributing to the product has support a disjoint union of simple cycles. The flow along each such cycle is constant. If \(G\) is dyadic-free, property 2 makes the weighted sum over all flows equal to one. On the other hand (1) makes it zero on writing each edge as a linear combination of \(r\) free flow coordinates and summing monomials. A surviving monomial needs a positive multiple of \(q-1\) at every coordinate. Thus the two local conditions give the intended nonvanishing test, including for nonsymmetric edge weights.

## The local inequality

Call an edge active if \(S_e\ne\varnothing\), and put \(s_e=|S_e|\). At a vertex incident with at least three active edges let \(W=\sum s_e\) over them. We prove
\[
               W\le 3q/2,\qquad W+s_e\le 2q
                    \quad\text{for each incident active }e.       \tag{2}
\]
For any two active indices \(i,j\) choose a color \(a\) on a third. The sets \(S_i+a\) and \(S_j\) are disjoint, so
\[
                               s_i+s_j\le q.                        \tag{3}
\]

On the active indices join two when their color sets intersect. Two disjoint joined pairs would give a forbidden four-term sum, taking a repeated color in each pair. Thus this intersection graph consists of a star or a triangle and possible isolated indices. Indeed, given two edges with a common endpoint, any edge missing that endpoint must complete their triangle, after which no other edge is possible.

**Star, including fewer than two edges.** Take a center \(i\) so that all other sets are disjoint. Let \(b\) be the sum of their sizes and \(a\) the smallest size among them. Then \(2a\le b\le q-1\). Translating the union of all but the smallest of these sets by a color in that smallest set gives \(b-a\) distinct nonzero elements outside \(S_i\), by property 1. Thus \(W\le q-1+a\le3(q-1)/2\). Also
\[
              W+s_i=2s_i+b\le2(q-1)+2a-b\le2(q-1).
\]
For any other \(j\), use \(W+s_j=b+s_i+s_j\le 2q-1\) by (3).

**Triangle.** Let \(U\) be the union of all color sets, \(F\) the colors in at least two sets and \(R\) those in three. No color can occur four times. Hence \(W=|U|+|F|+|R|\).

If \(R\ne\varnothing\), choose \(a\in R\). Then \(a+F\) misses \(U\). Indeed, to realize an equality \(a+x=y\) with \(x\in F,y\in U\), assign \(y\) to any occurrence, \(x\) to an occurrence on another index and \(a\) to one of its three indices avoiding those two. This is prohibited. Thus \(W\le q+|R|\). We have \(|R|\le q/2\) by (3), and \(s_e+|R|\le q\) by pairing \(e\) with a different triangle index. This proves (2).

If \(R=\varnothing\), the three pair intersections of the triangle partition \(F\). Choose \(a\) from a smallest intersection, say that on indices \(1,2\). Translating the other two intersections by \(a\) misses \(U\). In fact a color \(x\) on indices \(1,3\) or \(2,3\) and a putative \(y=a+x\in U\) allow the three colors to be put on distinct indices. After assigning \(y\), the two remaining pairs of candidate indices for \(a,x\) cannot both reduce to the same singleton, since the original pairs are different. So \(|U|+2|F|/3\le q\) and \(W\le q+|F|/3\le4q/3\). For an index outside the triangle \(s_e+|F|\le q\). For one in the triangle, \(F\) lies in the union of the other two triangle sets, so \(|F|\le2(q-s_e)\) by (3). Either bound gives \(W+s_e\le2q\).

The first inequality is sharp. With exactly three active edges take every color set equal to a trace-one hyperplane. In fact equality requires this form up to scalar change. Only the triangle case with \(|R|=q/2\) can be tight. Its three sets then coincide with \(R\) and there is no other active index. For any \(a\in R\), \(a+R=K\setminus R\), and \(R+R\subseteq K\setminus R\). Thus the complement is an additive subgroup of index two. Writing \(T\) for the absolute trace, every nonzero binary functional on \(K\) is \(x\mapsto T(cx)\) for a suitable nonzero \(c\), since distinct \(c\) give distinct functionals by surjectivity of trace and the dimensions agree. The degree-minimizing normalized polynomial on that common support is unique by the root bound. For the trace-one choice it is exactly \(T(z)/z\) of the earlier note.

## Paying for every low-degree neighbor

Set \(b_e=q-1-s_e\), so \(\deg g_e\ge b_e\) by the root bound. For each vertex put
\[
                     \delta_v=2(q-1)-\sum_{e\ni v}s_e .
\]
If (1) holds, then
\[
                         \sum_v\delta_v < 2(q-1).                 \tag{4}
\]
Indeed \(\sum b_e=(m-n)(q-1)+\tfrac12\sum\delta_v\). Call a vertex high if its active degree is at least three, and write \(h\) for the number of high vertices. A high vertex has \(\delta_v\ge q/2-2\) by (2). At any other vertex with active degree \(k\) the exact formula is
\[
            \delta_v=(2-k)(q-1)+
                          \sum_{\substack{e\ni v\\e\text{ active}}} b_e .
\]
Consequently every active edge to a low vertex can charge its own \(b_e\) there. Multiple such edges at one low vertex are paid for separately.

Since \(5(q/2-2)\ge2(q-1)\) for \(q\ge16\), we have \(h\le4\). A high vertex \(v\) with an active edge \(e\) to a low vertex costs
\[
              \delta_v+b_e=3(q-1)-W-s_e\ge q-3.                 \tag{5}
\]

* For \(h=4\), even one such edge would cost at least \(q-3+3(q/2-2)\ge2(q-1)\) in total. Thus the high vertices induce an active \(K_4\) by simplicity. There can be no active leaves or isolates by (4) and the four high costs.
* For \(h=3\), each high vertex must have a low neighbor, so (5) gives at least \(3(q-3)\), impossible.
* For \(h=2\), each high vertex has two edges to low vertices. Charging those two costs gives at least \(4(q-1)-3q/2-q=3q/2-4\) per high vertex by (2) and (3), again impossible.
* For \(h=1\), all \(k\ge3\) active edges at the high vertex go to low vertices. At \(k=3\) their costs together with the high cost are at least \(5(q-1)-3q=2q-5\). Parity of the number of odd active degrees forces a leaf, contributing another \(q-1\) independently of its edge charge. For \(k\ge4\), charging four low neighbors gives at least \(6(q-1)-3q/2-2q=5q/2-6\) by (2) and (3). Both cases contradict (4).
* For \(h=0\), any isolate or any pair of leaves violates (4), so every active degree is two by parity.

Thus (1) and local branch exclusion alone force a spanning union of cycles, possibly with one \(K_4\) component.

## The last cycle costs

In the all-cycle case there are \(n\) active edges. The inactive edges each cost at least \(q-1\), so (1) leaves a total degree strictly below \(q-1\) on the active edges. In the case of one \(K_4\) there are \(n+2\) active edges. The bound left for them is strictly below \(3(q-1)\). The six edges of \(K_4\) alone cost at least
\[
             \tfrac12\cdot4\big(3(q-1)-3q/2\big)=3q-6
\]
by (2). Thus the ordinary cycles together still have degree cost strictly below \(q-1\).

A nondyadic cycle component \(J\) would have \(\sum_{a\in K}\prod_{e\in J}g_e(a)=1\) by property 2 and normalization. That requires degree at least \(q-1\) in the product. Thus all the cycle components are dyadic. A \(K_4\) component has a spanning square, proving necessity.

Conversely, given such a spanning 2-factor, take \(g_e=1\) on it and \(g_e=1+z^{q-1}\) elsewhere. Properties 1 and 2 hold, and the degree sum is \((m-n)(q-1)\). This proves the equivalence.

## Limit of the obstruction

The equivalence still allows a proof by identities involving genuinely coupled variables, by cancellation of branching supports in the flow sum, or by exploiting cancellation of high terms after substitution of the actual flow basis. It does not imply that a dyadic cycle must be spanning. For example the triangular prism has a square but has six vertices and hence cannot have a dyadic 2-factor.

The shared [checker](check_local_trace.py) enumerates every multiset of nonempty color sets satisfying local exclusion at one vertex over \(q=4,8\). These small fields test (2), which holds below the separate threshold of 16 in the global result. For every candidate next edge its set must avoid all nonzero sums formed by taking one element from each of at least two previous sets. The checker retains exactly those multiset extensions, tests both inequalities and verifies the stated equality structure. See the [receipt](check_local_trace.txt). The direct degree obstruction is a written proof, independent of this enumeration.
