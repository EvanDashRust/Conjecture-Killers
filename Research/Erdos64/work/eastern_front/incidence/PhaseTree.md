# Preserve the pieces when passing to a tree

**Written theorem with a finite inductive certificate, 27 December 2026.** Among all nonempty finite simple graphs of minimum degree at least three without a simple cycle whose length is a power of two, suppose one minimizes order $n$ first and size $e$ second. Then
$$
 \boxed{43n-23e\ge 6\rho+43\varepsilon,\qquad e/n\le43/23.}
$$
Here $\rho$ is the cycle rank of the induced graph on cubic vertices and $\varepsilon$ indicates a free high vertex in the assignment below. This does not rule out cubic counterexamples.

The proof refines [VirtualZeros](VirtualZeros.md) and [DualRoot](DualRoot.md). In passing to a tree we keep every piece induced by the sites and retain the chosen end of each positive-remainder piece. This allows the exact remainder loss of the original graph to enter the induction. The [checker](check_phase.cpp) proves the finite transition inequalities for trees of arbitrary size.

## 1. The local target

Retain [the notation and projection bounds of VirtualZeros](VirtualZeros.md#1-inputs-and-accounting). We recall the inputs needed here. The high vertices $H$ of degree at least four are independent. Their number is $h$, and each remaining vertex is cubic with zero, one or two neighbors in $H$. The three cubic layers are $L_0,L_1,L_2$. A zero is a vertex of $L_0$ and sites are the vertices of $L_1\cup L_2$. Take $h>0$, since otherwise $e=3n/2$, $\varepsilon=0$, $\rho\le3n/2$ suffice.

Every component of the cubic graph has a high owner with at most two neighbors off that component. Each owner has a group of one or two components. A double owner has exactly two contacts in each of its components. High vertices without groups are free. Put $t$ for their number and $\varepsilon=\mathbf1_{t>0}$. A clean component has no zeros. A mixed component contains at least one. A piece is a component induced on the sites within a cubic component.

Use local counts below and sum over groups for their global versions. Let $w$ indicate a double, $a$ count zeros, $K$ sum the floors of piece orders divided by three, and $r$ sum the remainders of clean components. The charge $\delta$ is as in [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost). It is zero on singles. On doubles $0\le\delta\le2$ and $r\le1+2\delta$.

In the mixed components assign an end of every positive-remainder piece to a neighboring zero, maximizing $u=k'$ as in [ZeroChains](../review/ZeroChains.md). This counts additional assignments beyond the first at a zero. Let $C_0$ count zeros with no assignment, $P_1$ count remainder-one pieces of mixed components and $L=P_1+2C_0$. The total number of sites is $3K+2a+2u+r-L$.

A marked site has a neighbor that is free or is its group owner. Let $d$ count sites having both kinds of contact, capped at two, and $X$ count unmarked sites. The number of marks and the number of blank vertices respectively are
$$
 P=3K+2a+2u+r-L-X,\qquad A=a+X.
$$
Use the four-edge and eight-edge projection weights $f,g$ of VirtualZeros. Put
$$
 H_i=K+u-X-f-g+d,\quad C=2-H_i,\quad D=1+C+2\delta-r,
$$
where $C,D\ge0$. Define
$$
 T=8C+4+d+(2+10\delta)w-6r+6(u+L)-A .
$$
Let $x=2h-|L_2|$ and use the global differences
$$
 E=x+2h-\sum(K+u+\delta),\quad U=x+\sum(d-X-2w),\quad
 F=2t-\sum f,\quad B=2t-\sum g.
$$
Then $E\ge4\varepsilon$ and $U,F,B\ge2\varepsilon$. Write $q=2n-e$, $\Lambda=8q-n$. The exact equations in [EndpointExposure, Section 1](EndpointExposure.md#1-keeping-the-differences-in-the-counts), together with $2t=a+x+2w-2\rho$ in global counts, give
$$
 2(43n-23e)=2(3\Lambda-q)
 =12\rho+10E+7U+8F+8B+\sum T . \tag{1}
$$
We will prove $T\ge0$ separately for every group.

## 2. Packings and the refined score

A marked site is colored free if it sees any free high vertex, and owner-only otherwise. A dual site is colored free. Two owner-only marks cannot be at distance two or six in any tree of cubic edges, by square and octagon avoidance. Use the disjoint packings of [VirtualZeros, Section 2](VirtualZeros.md#2-a-tree-packing).

* A path of three vertices with marked ends has weight one.
* A star on one center and three marked neighbors has weight two.
* A path of seven vertices with both ends free has weight one.

Take $\ell=1$ for $d=0,1$ and $\ell=0$ for $d=2$. In a group with $d=1$ we may award one extra unit if a three-vertex packet or a star uses the unique dual site as an outer end. As proved in [DualRoot, Section 2](DualRoot.md#2-the-extra-choice-of-a-terminal), the other ends of that packet are free by square avoidance. This is the one-unit improvement in the leg argument. Thus for the whole packing weight $W$, bonus included, we have $f+g\ge W-\ell$. It is immaterial which component contains the unique dual site. No bonus is assigned for a seven-vertex path.

Define the score of a packing by
$$
 R=8P-13A-24W-10(u+L).
$$
The counts add across components, assigning the bonus at most once. The equation for $P$ gives $3C=6-3d-P+2A-u+r-L+3(f+g)$, hence
$$
 3T\ge60-21d-24\ell+(6+30\delta)w-10r-R . \tag{2}
$$
The first three terms on the right sum to $36,15,18$ when $d=0,1,2$ respectively.

**Mixed component lemma.** Each mixed component has a packing with the following upper bounds on $R$.

|Hypotheses|Ordinary packing|Unique dual site here, with bonus allowed|
|---|---:|---:|
|Any number of owner-only marks|18|15|
|At most two owner-only marks|12|9|

In the second row, if there are at least five blank vertices the ordinary bound improves to $-3$.

## 3. Proof of the mixed component lemma

### Choosing the tree

In a mixed component each piece is a path with one or two links to zeros, including the possibility of a singleton with two links. Retain every edge internal to each piece. For each piece retain **one** link to a zero, the assigned one if its remainder is positive. This is a forest, since each piece attaches to just one zero, and no direct edges between zeros have been retained yet. Extend it to a spanning tree by adding edges within the mixed component. This tree has the original pieces, the original positive-remainder assignments and the original values of $u,L$. No rank cost has been incurred.

Root the tree at a leaf, choosing the unique dual site when using the bonus. Such a site has just one cubic neighbor. Distinguish four vertex types in the tree. These are a true zero, an unmarked site, a free mark and an owner-only mark. All but true zeros have at most one child. True zeros have at most two.

### Physical states

Use the tree packing state and transition rules of VirtualZeros Section 2, augmented by the dual-root option in DualRoot Section 2. For completeness, each state records whether the root is marked, its packing gain $b\in\{0,1\}$ over the sum of child optima, and the distances zero through five to exposed marks of each color. An exposed mark has a root-to-mark path left unused by some maximum packing. Two further fields record whether a parent can complete a star, and the potential gain from supplying a dual parent.

Reject owner-only pairs at distance two or six whenever detected among exposed marks across children or between the root and a child subtree. This discards no admissible tree. Gain one occurs exactly when there is a three-vertex or seven-vertex packet through the root using exposed ends, or a marked root can complete a star at its child. Every object using the root precludes all other objects using it. A star centered at a child has two ends in that child's subtree already giving a weight-one path, so completion gains at most one. If gain is one there are no exposed marks. Otherwise inherit child distances shifted up by one, truncated at five, and add the root at distance zero if marked.

A blank root with two marked children offers a star completion exactly when $b+b_1+b_2=1$, with $b_i$ the child gains. This sum is the cost of reserving the three vertices, since the grandchildren retain their individual optima. Similarly the extra field for a potential dual parent records the maximum of zero, $2-b-b_i$ for each marked child, and $3-b-b_1-b_2$ if both children are marked. This field is used only when attaching the final dual leaf. Its weight-one bonus is allowed only on a short packet at that leaf. When attaching the dual leaf, also test for a free mark exposed at distance five from the child root, giving gain one without the bonus. Reject any visible owner-only mark at distance one or five from that child root. In the restricted run also count owner-only marks exactly, rejecting totals above two, and count blank vertices capped at five.

### Tracking the original pieces

The new fields record the residue of a piece and the destination of its assignment. Store a separate tag for a true zero. At a site store the residue modulo three of the number of consecutive sites beginning at the subtree root and going downward until a zero or the end. For both kinds of vertex store a bit called *down*.

* At a true zero, the bit predicts whether this zero receives an assignment from a piece on its parent side.
* At a site, the bit says that the open piece has already been assigned to a zero below it. At a site without children this is zero. Otherwise inherit the child's bit. The residue is one at a site with no child or a true zero child, and otherwise increases the child residue by one modulo three.

When a zero receives a child subtree, a direct edge between zeros requires the child's bit to be zero. A site child closes a piece. For a zero residue the bit must be zero. For a positive residue, if the bit is zero assign this piece to the parent zero, and if the bit is one it contributes no assignment to the parent zero. Subtract ten from the score for residue one. At this parent, combine all assignments from children with the guessed *down* bit for the parent side. With $j$ assignments in total subtract
$$
 10\big((j-1)_++2\mathbf1_{j=0}\big).
$$
Together these subtractions give exactly $10(u+L)$. At the final leaf root, a true zero must have bit zero. A site closes a piece with no zero above, so the bit must equal the indicator of positive residue and the same residue-one subtraction applies.

The remaining score update adds eight for a marked vertex or subtracts thirteen for a blank one, and subtracts $24$ times the gain at the new root. On each state take the greatest bound. For a pair of children of a zero, the calculation uses only each child's physical state and whether it contributes an assignment to the parent, once its piece is closed. Therefore the checker takes maxima among rows with these same data before combining. This cannot decrease any required upper bound. No restriction on an optimal orientation of the assignments is needed.

### Finite certificate

The program [check_phase.cpp](check_phase.cpp) constructs a finite table, then checks all admissible transitions on that final table. Starting with absent children of score zero, the final check proves by induction that every possible subtree has a state whose bound dominates its score. A missing state or failed inequality stops the program. Only the final leaf transitions are used as root bounds. At a dual leaf, use the improvement rule in the physical state above in place of the ordinary gain. The induction covers arbitrarily tall trees.

The [recorded output](check_phase.txt) gives

|Run|States|Site transitions|Zero transitions|Site root|Zero root|Dual root|
|---|---:|---:|---:|---:|---:|---:|
|Unrestricted|3560|8583|1644586|18|3|15|
|At most two owner-only marks|9695|22651|3972010|12|3|9|

In the second run the maximum over ordinary roots with at least five blanks is $-3$. This proves the mixed component lemma.

## 4. Group verification

### All-clean groups

Here $a=u=L=0$. Apply [EndpointExposure, equation (2)](EndpointExposure.md#1-keeping-the-differences-in-the-counts), obtaining
$$
 T=6D-[2(H_i-1)+(2\delta-4)w+X-d]-2w\ \ge\ 2D-2w .
$$
This suffices except at a double with $D=0$. The classification in [VirtualZeros, Section 3](VirtualZeros.md#3-paying-for-the-groups) then gives $H_i=2$, $d=2$, and either $\delta=0,r=1,X\le2$ or $\delta=1,r=3,X=0$. Substitution gives $T\ge0$.

### Mixed groups

For a single mixed group equation (2) suffices by the tree lemma, using the dual-root improvement for $d=1$. For two mixed components the owner has just two contacts on each component. Use the second row of the tree lemma. At $d=1$ the component containing the dual uses the special root, hence the sum of the scores is at most $9+12=21$. At $d=0,2$ the sum is at most $24$. Equation (2) again suffices.

For a double with one mixed and one clean component take an ordinary marked packing of maximum weight $M_c$ on the clean component. Write $n_c=M_c-K_c+X_c$. The bound $X_c\le3n_c+2-r$ of EndpointExposure equation (4) gives
$$
 R_c=8r+3X_c-24n_c\le6+5r-15n_c .
$$
Positive remainder and $n_c=0$ force $X_c=0$. Thus $R_c$ is at most $6,8,16$ at $r=0,1,2$, respectively. On the mixed component $R_m\le12$. In particular equation (2) suffices when $r=0$ or $\delta\ge1$.

The remaining case has $\delta=0,r=1$. If $n_c>0$, use $R_c\le-4$. Otherwise the clean path is fully marked, and its two ends are the only $L_2$ contacts to the owner. This is the zero-charge classification of WholeComponents. For $d=0$ equation (2) suffices. At $d=1$ pack from the dual end of the clean path. Its first triple is a leg with both ends free by square avoidance. This permits $\ell=0$ in (2) without using a bonus in $W$, proving the claim.

Thus take $d=2$. Equation (2) reads $3T\ge6-R_m$. Since $X_c=0$, all $A$ blank vertices are in the mixed component. The tree lemma finishes the proof for $A\ge5$. Otherwise
$$
 T=8C+2+6(u+L)-A ,
$$
so we need only treat $C=u=L=0$, $A=3,4$.

### The residual pair

The packing difference $N=M-K+X$ obeys $0\le N\le C+u=0$ in the notation of VirtualZeros. Every zero receives one assignment, from a piece of remainder two. No such piece is internal. Otherwise reserve both ends, adding one offer to the assigned ends, and gain one in total center weight. Even if both links reach the same zero, the two ends are distinct. No internal piece of remainder zero is possible either, since opening both ends at cost one adds two offers. In either case unmarked losses cost at most $X$ in total, contradicting $N=0$. Here all original center occupancies are one.

Thus the direct zero graph is connected of maximum degree two. Every zero has one fully marked remainder-two pendant arm, by $N=0$ and protection. If the direct graph is a cycle, it leaves no other links, giving $X=0$. Four zeros give a forbidden square. On three zeros the second sites of any two arms have a simple six-edge path through all three zeros. Leave the first two sites of each arm unused and pack the remaining triples, using also the ordinary clean packing. Each pair of those second sites must have at least one owner contact, since a free pair would supply an extra disjoint direct eight-edge route and force $C\ge1$. But no pair can have two owner contacts by octagon avoidance. This is impossible for three sites.

If the zero graph is a path, the cubic component is a tree. The argument in [VirtualZeros, the remaining pair](VirtualZeros.md#the-remaining-pair) rules out $A=4$ and rules out $A=3$ except $a=1,X=2$. For the last possibility use [CoverEquality, the last pair](../projection/CoverEquality.md#the-last-pair). We give its short verification in this notation.

There is one zero $z$, one fully marked arm beginning at $s,b$, and two more pendant pieces of orders divisible by three whose first sites alone are unmarked. Omit the first two arm sites and the first three sites on each of the latter pieces. Pack all remaining triples and the ordinary clean triples. As above the two omitted third sites, joined by a path of six edges, require exactly one owner contact. Number its piece outward from $z$ starting at one. Position 3 is in $L_1$, so this piece has order at least six. Positions 3 through 5 give a leg, hence $g\ge1$ using the clean leg. The other mixed owner contact must occur at an outer site of a packed triple, since $f+g=K-X$. Thus $f\ge K-X-1$ and $g=1$.

This second mixed leg must intersect positions 3 through 5, since otherwise three disjoint legs give $g\ge2$. Hence the contact is at position 4 or 6. At position 6 the piece has order at least nine, since the contact is in $L_1$. Take a leg on 6 through 8 together with the clean leg, and separately a direct route with free contacts at 4 and $b$. This gives two disjoint eight-edge labels, impossible.

Suppose the second contact is at 4. The clean path has order one modulo three and both ends dual. Order seven gives an octagon with the owner. At order at least ten its first seven sites give a direct route disjoint from a route via its last three sites, the owner and the mixed leg. So the clean path is $t_1,t_2,t_3,t_4$. The free contacts at 5, $s$ and $t_1$ now give a three-terminal label. With the group owner denoted by $v$, the following three six-edge paths between sites provide it:
$$
 (5,4,3,2,1,z,s),\quad
 (s,z,1,2,3,v,t_1),\quad
 (5,4,v,t_4,t_3,t_2,t_1).
$$
The two extra high-contact edges on each path give length eight. Coincident free contacts would give an octagon. Overlap is permitted within this single label. Its weight is two, contradicting $g=1$. This completes the proof that $T\ge0$.

## 5. Summation and checks

Equation (1) now gives
$$
 2(43n-23e)\ge12\rho+10E+7U+8F+8B\ge12\rho+86\varepsilon .
$$
The result follows. In particular, approaching the new coefficient requires all four global differences and the sum of the nonnegative group charges to be small relative to the order.

Run the following commands in this directory with the Lean toolchain on the path.

~~~sh
g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_phase.cpp -o /tmp/check_phase
/tmp/check_phase | diff -u check_phase.txt -
python3 -B check_tight.py | diff -u check_tight.txt -
cd ../Lean
lean ../incidence/PhaseTree.lean
~~~

The [Lean certificate](PhaseTree.lean) checks the arithmetic under the indicated graph and tree inequalities. The tree induction is written out above and its finite table is verified separately by the C++ program. This is not an end-to-end Lean proof of $43/23$.

