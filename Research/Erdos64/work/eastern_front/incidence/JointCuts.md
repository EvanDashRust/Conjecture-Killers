# A joint incidence forest and cuts of the two projections

**Written results with finite arithmetic.** Apply [FourteenPoints](FourteenPoints.md) to obtain the two-edge graph and the private four-edge labels on a common terminal set, with all two-edge interiors reserved. This note establishes an incidence forest combining triangles at the first scale and pairs available at both scales. Contraction gives a simple quotient at the first scale. A second use of the same restrictions gives a randomized comparison of the two weights without a proper coloring.

Write $m=h'>0$ for the terminal count, $E=E'$ for the two-edge graph with $b=b'$ edges, and $W=W'$ for the weight of the four-edge labels of size two or three. Let $T$ count size-three labels. All four-edge paths in distinct labels have mutually disjoint interior regions avoiding the terminals and all two-edge interiors. The two-edge paths have private interiors as well. As in FourteenPoints put
$$
                          D=W-5m+2b .
$$
The correction needed at the end of that argument is an upper bound on $D$.

## 1. Triangles and overlaps

Take **any** spanning subgraph $J\subseteq E$. Count its triangles by $\tau$. Call a pair in a four-edge label an overlap if it is an edge of $J$. Let $o_2,o_3$ count overlaps on labels of sizes two and three, and $o=o_2+o_3$.

No pair on a label has a common neighbor in $E$, since the two two-edge paths and the label passage give a simple octagon. Thus no overlap is in a triangle of $J$ and each size-three label has at most one overlap. A pair cannot belong to two labels, again by octagon exclusion. Triangles in $J$ share no edge, since otherwise $J$ has a square, which physically lifts to an octagon.

Make one block per triangle on its three terminals and one per overlap on its two terminals. **The bipartite incidence graph of blocks and terminals is a forest.** In particular if there are $c$ components, counting isolated terminals, then
$$
                          2\tau+o=m-c .                            \tag{1}
$$

Indeed no two blocks meet in two terminals. Suppose there is a shortest incidence cycle with $k$ blocks, necessarily $k\ge3$. For a triangle on the cycle its third terminal is off the cycle, since an additional incidence to a cycle terminal is a chord. The third terminals of consecutive triangle blocks differ, since otherwise they would share two terminals. Two nonconsecutive triangle blocks cannot share a third terminal either. Their two-edge incidence path through that terminal would replace an arc of length at least four while leaving the other arc unchanged, producing a shorter cycle. For $k=3$ all block pairs are consecutive.

Each triangle turn now offers normalized lengths 1 and 2, using the single edge or both edges through the third terminal. The normalization divides physical lengths by two. Each overlap offers the same prices using its edge or its four-edge label. These choices are private along the cycle, including all the extra third terminals in triangle detours. Thus the physical graph has a simple cycle for every normalized length in $[k,2k]$, including a dyadic one. This proves the assertion.

## 2. A simple quotient

Contract each tree of the incidence forest to a vertex. Remove from $J$ the $3\tau+o$ edges used in the blocks. The remaining edges descend to a **simple** graph, so
$$
                      |E(J)|-3\tau-o\le \binom c2 .              \tag{2}
$$
Moreover each four-edge label without an overlap has all its terminals in different components of the forest.

In a tree, the path between terminals gives a passage with every normalized length in $[j,2j]$, where $j$ is the number of blocks on the path. All third terminals of triangle turns are distinct and off the path, by acyclicity. The assertion includes the empty path at $j=0$. A remaining edge within a component would close a nonempty path, with interval $[j+1,2j+1]$. A label without an overlap inside a component would similarly give $[j+2,2j+2]$. Its interior is disjoint from all overlap labels. Finally, two remaining edges joining the same two components use one tree path in each component, possibly empty on one side. They cannot be empty on both sides, by simplicity of $J$. For the sum $j$ of the two block counts, the resulting simple cycle again admits $[j+2,2j+2]$. Each interval contains a power of two. Indeed for integer $a\ge2$, the least power of two at least $a$ is at most $2(a-1)$. This proves (2) and the assertion on labels.

In general this proof does not show that the quotient is dyadic-free. For instance a quotient square with one inserted block along its expansion would only give normalized lengths 5 and 6. Individual cycle tests are still available. If three remaining edges form a triangle on the quotient and their tree paths use $j$ blocks in total, the interval $[j+3,2j+3]$ must miss all powers of two. This forces $j+2$ to be a power of two. The case $j=0$ would be a triangle already counted among the blocks.

## 3. An arbitrary bipartition

Partition the terminals in two, possibly allowing an empty side. Let $B$ be the total weight of the labels restricted separately to both sides. Thus a pair contributes one exactly when its endpoints have the same color. A triple contributes one, plus one more when monochromatic. Let $a_v$ count crossing edges of $J$ at $v$, and put $g(a)=\min(2,(a-1)_+)$. Then
$$
                          B+\sum_v g(a_v)\le 2m-2.               \tag{3}
$$
In the test on each side use the other side as centers, retaining only crossing two-edge spokes. For each center use up to three neighbors as a label with four-edge passages between pairs. No independence of the centers in the original graph is required because same-side edges are ignored. The old labels still have private interiors disjoint from all the new ones. The uniform comparison on each nonempty side saves two units. This proves (3) with an additional saving of two if both sides are nonempty.

## 4. A cut adapted to degrees at most four

Now assume $\Delta(J)\le4$. There is **no degree hypothesis on $E$**. For each vertex $v$ write $d_v=\deg_J(v)$ and let $t_v$ count its incident triangles of $J$. Set $\gamma=11025/32768$. The following comparison holds with the exact values of $C$ given below.
$$
\boxed{
 D \le 2(b-|E(J)|)+\sum_v C(d_v,t_v)
      +\gamma(o_2+o_3/2)-T/2-4 .}                               \tag{4}
$$
The $-4$ comes from multiplying (3) by two. The stronger saving when both colors occur is unused.

Give every vertex $v$ an independent variable $z_v$ uniform on $\{-2,-1,1,2\}$. Color $v$ by the sign of
$$
                 2z_v-\sum_{w\in N_J(v)}z_w-\sum_{i=1}^{4-d_v}z_{vi},
$$
where the $z_{vi}$ are fresh independent variables of the same distribution. Use a private independent fair sign on ties. These colors are unbiased. For a pair in a four-edge label which is not an overlap, the closed neighborhoods in $J$ are disjoint by Section 1. Thus its colors are independent. For an overlap the only shared inputs are its two endpoint variables, since the endpoints have no common neighbor. The expected product of the signs is $-\gamma$ by the exact calculation below. Using the three-pair expression $(1+s_1s_2+s_2s_3+s_3s_1)/4$ for the monochromatic indicator of three signs,
$$
                 \mathbb E B=W/2+T/4-\gamma(o_2/2+o_3/4).
$$
Taking the expectation of (3), multiplying by two and using $\sum_v d_v=2|E(J)|$ gives (4), with
$$
                 C(d_v,t_v)=d_v-1-2\mathbb E g(a_v).
$$

The local law depends on only $d_v,t_v$. The graph on the neighbors of $v$ is a matching plus isolates by square avoidance. No two neighbors have a common neighbor other than $v$. Conditional on the input at $v$ and its $d_v$ neighbors, the remaining random inputs to the signs at these vertices are therefore independent, including the private padding. A neighbor in the matching has two still random entries in its sum of four, and an unmatched neighbor has three.

For explicit arithmetic let $M_k(x)$ be the sum of $\operatorname{sgn}(x-\sum_i u_i)$ over the $4^k$ words of length $k$ on the alphabet, with sign zero at zero. The conditional probability of color $s=\pm1$ when $k$ entries remain is $(4^k+sM_k(x))/(2\cdot4^k)$. In particular
$$
            -\gamma=4^{-8}\sum_{x,y} M_3(2x-y)M_3(2y-x).
$$
For the star condition on the displayed $d+1$ inputs and on the center sign. Multiply one linear probability polynomial per neighbor, with power one on a crossing and power zero otherwise. Sum the coefficients against $g$, then average over center signs and the $4^{d+1}$ inputs. The [exact calculation](check_joint_cuts.py) gives

| $d$ | $t$ | $C(d,t)$ |
|---:|---:|---:|
|0|0|$-1$|
|1|0|$0$|
|2|0|$34047/262144$|
|2|1|$765/2048$|
|3|0|$-31247649/536870912$|
|3|1|$1011811/8388608$|
|4|0|$-1622305/134217728$|
|4|1|$1130085/16777216$|
|4|2|$360205/2097152$|

A degree-four vertex off the triangles makes a negative local contribution, where ordinary proper coloring charged a full unit. Overlaps and irregular degrees still cost extra. For a coarse bound use
$$
 C(d,t)\le -1/100+(2/25)(4-d)+(2\gamma/3)t .
$$
Since $\sum t_v=3\tau$, equation (1) now gives
$$
 D\le 2(b-|E(J)|)+(\gamma-1/100)m
       +\tfrac4{25}(2m-|E(J)|)-\gamma c-\gamma o_3/2-T/2-4 .
$$

These estimates can be minimized over the choices of $J$ and compared with the other bounds on $D$. They leave the general sign of $28n-15e$ open.

## Replay

~~~sh
python3 -B check_joint_cuts.py | diff -u check_joint_cuts.txt -
~~~

The checker verifies the arithmetic using rational numbers. It also tests the forest count and simplicity of the quotient on the five-vertex edge and overlap patterns admitting every required flexible-cycle choice without a dyadic. This is a finite auxiliary check. The general incidence and probability arguments are written proofs.
