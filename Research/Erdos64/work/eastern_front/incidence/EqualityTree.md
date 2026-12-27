# Strictness for all mixed singles

**Written theorem with an inductive certificate, 27 December 2026.** In the unrestricted minimum of [PhaseTree](PhaseTree.md) use the eight-edge budget enlarged as in [ZeroLayer](../ZeroLayer.md), allowing the owner as an extra terminal at cost two. For **every** group of one mixed component,
$$
 \boxed{T=8C+4+d+6(u+L)-A\ge1.} \tag{1}
$$
There is no restriction on the cycle rank of the component. In particular, if $m_1$ counts single-component groups meeting $L_0$, then the bound of PhaseTree becomes
$$
 2(43n-23e)\ge 12\rho+86\varepsilon + m_1 .
$$
The group inequality (1) is the useful part for further combinations. The [checker](check_equality.cpp) refines the tree induction **only on transitions capable of equality**. Two additional tests suffice. They are the exclusion of physical cycles of lengths $4,8,16$ through the owner and an independent eight-edge projection with that owner among the terminals.

## 1. Equality in the first score

We refer to [PhaseTree, Sections 1–3](PhaseTree.md#1-the-local-target) for notation and the starting induction. In particular the mixed component has $a$ zeros in $L_0$, $P$ marked sites, $X$ unmarked sites and $A=a+X$ blanks. A marked site sees the owner or a free high vertex. A dual site sees both and is a leaf in the cubic component, since it has two high neighbors. The number $d$ of dual sites is capped at two. Color all sites with a free contact free, and other marked sites owner-only. Put
$$
 C=2-K-u+X+f+g-d .
$$
All of $C,u,L$ are nonnegative. In particular $u$ is the extra count from assigning ends at zeros and $L$ counts pieces of remainder one plus twice the number of zeros with no assignments.

Suppose $T=0$. In the piece-preserving spanning tree choose a dual leaf as final root when available. Take the maximum packing of triples, stars and free-ended seven-vertex paths of PhaseTree. When $d=1$ use its bonus at the unique dual leaf. If $R$ denotes the resulting score, PhaseTree equation (2) and its mixed component lemma give
$$
 0\ge
 \begin{cases}
 36-R,\quad R\le18 & d=0,\\
 15-R,\quad R\le15 & d=1,\\
 18-R,\quad R\le18 & d=2 .
 \end{cases}
$$
Only the last two cases are possible, both attaining the respective root bound exactly.

For $d=2$ let $p$ be the largest number of vertex-disjoint seven-vertex tree paths with **marked** ends, independent of the first packing. Join each path to high contacts, either free or the owner. Equal contacts would give a physical octagon. The eight-edge projection with the owner as an extra terminal gives $p\le g+2$. These choices can be made separately in each group, since the groups have distinct owners and disjoint cubic interiors. The bound $M\ge K+u-X$ on ordinary marked packets and $f\ge M-2$ give
$$
 g\le C+2,\qquad p\le C+4 .
$$
Thus when $d=2$ equality requires
$$
 A=6+8C+6(u+L),\qquad A-8p\ge-26. \tag{2}
$$

## 2. Refining the finite induction

### Retaining equalities

The first table is the unrestricted run of [check_phase.cpp](check_phase.cpp), including its final closure check. Start from a dual root whose bound is exactly $15$ with the bonus at $d=1$, or $18$ without the bonus at $d=2$. Every subtree must attain its bound in the first table. Indeed the raw transition score is the sum of the child scores and an increment depending only on their states and the transition. If a child score is strictly below its table bound, so is the parent's score. At a zero transition this applies also to the intermediate arm maximization over the same physical data and upward assignment bit. The actual child must tie the maximum, or the final inequality would be strict. The checker retains all such ties. Trace **all** equality transitions backwards from the possible final children until no new states are reached. No possible equality tree is lost.

### The additional fields

For $d=2$ designate a second dual site among the other free-colored leaves. The computation tries all possible locations. Extra dual sites remain free-colored with their owner contact ignored, a relaxation. For $d=1$ there is no second designation. In each retained state of the first table keep the following additional fields.

* Count additional designations, never exceeding $d-1$.
* Count blanks with the result capped at seven.
* Record distances $0$ through $13$ from the current root to **any** owner-only or designated dual mark in the subtree. These distances are independent of all packings.
* For the independent seven-vertex paths record distances $0$ through $5$ to exposed marked ends. An exposed end has its entire path up to the current root unused in some maximizing packing for $p$.
* Record an upper bound on $A-8p$ for this subtree, using the actual value of $A$ before capping.

The additional contact distances exclude pairs of owner contacts at distance $2,6,14$ in the tree. Such a pair and its two edges to the same high vertex give a forbidden simple cycle. Across children exclude pairs whose child distances sum to $0,4,12$. At an owner contact exclude child distances $1,5,13$. Shift the union of child distance sets up one and add distance zero for a contact here. Truncate at $13$. This also checks the actual final dual root.

For the independent packing the gain over the child optima is one when marked ends can form a seven-vertex path through the current root with exposed ends below it. This means two child exposure distances sum to four, or a marked current root and a child distance of five are available. There can be no larger gain. Any positive gain requires all child optima to be retained. This proves the test. On positive gain the exposure set becomes empty. Otherwise shift and truncate the union of the child exposure sets, adding distance zero for a marked root. The new upper bound is the sum of the child bounds plus one for a blank root, minus eight times the gain. At the final root the same update applies with one child and a mark.

For the same first-table state, designation count, capped blank count and exposure set, a row with a **subset** of the owner-contact distances and a **larger or equal** upper bound covers the other row. Indeed it passes all future distance tests passed by the other row. The subset property is preserved by the shifts, unions and truncations, while the upper bound order is preserved by the score updates. The checker uses this comparison to reduce the number of rows.

### Certificate

Starting from absent children, the checker forms a table and then tests closure on that table. Every admitted transition must produce a row covered by one in the table. Induction on tree height proves coverage of every possible equality tree. This argument needs no size cutoffs. The [recorded output](check_equality.txt) gives the following counts. State and row counts include absence.

|$d$|Final child choices|Reachable first states|Equality transitions|Refined rows|Refined transition checks|
|---|---:|---:|---:|---:|---:|
|1|2|184|400|6,808|105,541|
|2|4|180|332|14,625|300,479|

No final row survives at $d=1$. At $d=2$ no row survives below six blanks, and the bounds on $A-8p$ are $-10$ at $A=6$ and $-50$ at $A\ge7$. By (2) the only case left is
$$
 d=2,\qquad A=6,\qquad C=u=L=0 .
$$

## 3. Six blanks

The projection researcher also identified the obstruction on six blanks. We include the argument here to cover both zero and positive cycle rank.

Since $C=u=L=0$, we have $M=K-X=f+g$ and every zero has one assigned piece of remainder two. There are no internal pieces. Indeed opening both ends of an internal piece of remainder two offers an extra end at no packing cost. An internal piece of remainder zero offers two ends at a cost of one. In either case there is one extra unit overall, since each zero already has one offer and two or three offers there give weight one or two. This works also when both links go to the same zero. Removing unmarked endpoints loses at most $X$, contradicting $M=K-X$.

The direct zero graph is therefore connected with maximum degree two. Each assigned pendant arm is fully marked by single-site protection in a piece of positive remainder. If the zero graph is a cycle, no other pieces are present. Otherwise it is a path, with two additional pendant pieces of remainder zero, one at each extreme or both at a singleton. Only the first site next to its zero on each such piece can be unmarked. Indeed, in a piece of order $3k$, reserve the first site and protect any unmarked site farther out in the remaining $3(k-1)+2$ sites. With the reserved site and the assigned end, take a packet through their zero. Before unmarked losses the packet compensates the reduction from $k$ to $k-1$ triples. Avoiding even one such loss contradicts $M=K-X$.

Extend the path by any such unmarked first site. Its remaining piece becomes an arm of order two modulo three at the new position. We now have a path or cycle on $A=6$ vertices. Each has a fully marked arm of order two modulo three. Write $s_i,b_i$ for its first two sites at position $i$. Leave all six vertices and these twelve sites unused, packing every remaining multiple of three completely. This gives $K-X$ disjoint marked triples, including those on the untouched additional pieces where present.

Whenever two of the twelve sites are joined by a six-edge simple path on unused vertices, exactly one has an owner contact, and that site has no free contact. Two owner contacts would form an octagon. Two free contacts would add a disjoint direct eight-edge route and yield $f+g\ge K-X+1$ by [VirtualZeros, equation (3)](VirtualZeros.md#2-a-tree-packing) at $d=2$. In particular $b_i$ and $b_{i+2}$ must be of opposite types. On the six-cycle this is already impossible at positions $1,3,5$.

On the path each $s_i$ has a partner $b_{i\pm3}$, and each $b_i$ has such a partner $s_{i\pm3}$, using whichever sign stays on the path. Thus none of the twelve can be dual. Both designated dual sites occur in the packed triples. Each is an outer end, since it is a cubic leaf. They are in distinct triples by square avoidance and each of those triples supplies a leg to the owner while retaining free contacts at both ends.

Let $j$ count packed triples lacking a free contact at an end. Each has one such end and is another leg by square avoidance. We have $f\ge K-X-j$. The two designated legs give $g\ge1$, and any three disjoint legs give $g\ge2$ by the three-terminal label through the owner. Thus $j\ge2$, or $f+g>K-X$. We have **at least four** separate legs and $g\le2$, since $f\ge M-2$.

Consequently there is no direct free-to-free eight-edge route meeting at most one packed triple. At least three legs would remain disjoint from it, giving $g\ge3$. But a third site on any arm, or on an untouched additional piece, rules itself out as follows. It has two opposite-type partners at tree distance six with both paths meeting only its first packed triple.

* At an interior position $i$ use $b_{i-1}$ and $b_{i+1}$.
* At position one use $b_2$ and $s_3$. These are opposite since $b_2$ and $b_6$ have the same type, and $s_3$ is opposite to $b_6$.
* At position six reflect the preceding choice.

That third site is marked. An owner contact would form an octagon with its owner partner, and a free contact gives the excluded direct route. No such third site can exist. This leaves no packed triple in which to put either dual leaf, the final contradiction.

## 4. Replay

In this directory, with the Lean toolchain on the path, run

~~~sh
g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_equality.cpp -o /tmp/check_equality
/tmp/check_equality | diff -u check_equality.txt -
cd ../Lean
lean ../incidence/EqualityTree.lean
~~~

The [Lean file](EqualityTree.lean) verifies the conditional arithmetic. The graph proof and the finite tree certificate are separate.
