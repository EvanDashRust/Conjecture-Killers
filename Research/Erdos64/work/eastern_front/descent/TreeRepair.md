# Exact repair after simultaneous deletion of cubic components

**Written descent, with a finite local example.** Take an unrestricted minimum counterexample $G$ by order $n$ and then size $e$. Let $H$ consist of vertices of degree at least four. It is independent by edge minimality. Every vertex outside $H$ has degree three, and none has three high neighbors since deleting it would preserve minimum degree three. Call the components of $G-H$ cubic components. A dyadic cycle here is a simple cycle of length a power of two.

The usual [cut test](../incidence/CascadeForest.md) retains a collection of cubic components and requires at least one high vertex with one or two contacts left. The following descent allows us to **restore** contacts after a deletion. It works at physical scale one, even when a cycle crosses the deleted part several times. It gives a necessary condition on every cut and a reduction using five high vertices that applies even with no triangles in the two-edge projection.

## 1. Exact tree substitution

Delete a nonempty family of cubic components with vertex union $S$. At first keep every high vertex. For $v\in H$ let $r(v)$ be its remaining degree. Supply any number of trees, each with at least one internal vertex. The internal vertices are fresh, have degree at least three, and are distinct between trees. The leaves of a tree are distinct members of $H$. Trees can have common leaves. For each tree reserve a subset of $S$, disjoint from the subsets for other trees.

Require that every family of pairwise vertex-disjoint paths between distinct leaves in the tree has a simultaneous realization by vertex-disjoint simple paths in $G$, with the **same pairs and the same individual lengths**, internally in its reserved set. Different families can use different realizations, including ones that overlap each other.

Let $u$ be the total number of fresh internal vertices, $m(v)$ the number of new trees having $v$ as a leaf. Insert all the trees and omit any now isolated high vertices. Assume $u<|S|$ and that the result is nonempty. Then some $v\in H$ satisfies
$$
                        1\le r(v)+m(v)\le 2.                   \tag{1}
$$

Indeed each retained cubic vertex still has all three neighbors. Every new interior vertex has its tree degree. The resulting graph is simple since the only old vertices used by a new tree are its distinct leaves, every new edge meets a fresh vertex, and different trees have different internal vertices. Its order is at most $n-|S|+u<n$.

Every simple cycle can be lifted without changing length. In each new tree, the nonempty runs of tree edges on the cycle are pairwise vertex-disjoint leaf-to-leaf paths. This uses that the internal vertices have no edges outside that tree and each leaf has only one edge of the tree. Different trees can follow one another at a shared leaf. Replace the runs in each tree by the certified simultaneous family. Their interiors are disjoint, avoid the entire retained graph, and do not introduce repeated vertices. The resulting cycle in $G$ is simple and has the same length. Consequently, failure of (1) would give a strictly smaller counterexample.

There is a strengthening when the new order $N$ satisfies $2N-1<n$. In that case **two distinct** highs must satisfy (1). If there is a single bivalent, identify that vertex between two disjoint copies. Its new degree is four, other degrees are unchanged, and the result is simple. A simple cycle stays in a single copy since it cannot pass twice through the identified vertex. For a single leaf, delete it first. Its neighbor goes from degree at least three to degree at least two, so either no defect is left or the same construction applies. The order bound in both cases is strict.

One can also apply (1) repeatedly, deleting from the current collection every retained component or new tree incident to a chosen weak high. All remaining trees still have the same realizations. Drop isolated highs at each step. Thus the combined collection must peel to the empty set. This is an obstruction involving the actual locations of the boundary contacts.

## 2. A numerical test on arbitrary cuts

On any set $A\subseteq H$ form $E_S[A]$ by using each site of $S$ meeting two members of $A$ to join those two. Two sites for one pair give a square in $G$. A square in $E_S[A]$ gives an octagon in $G$. In particular distinct triangles in $E_S[A]$ share no edge. Let $t_A(v)$ count its triangles containing $v$.

Take $A=\{v:r(v)>0\}$ for a cut retaining at least one component. Then
$$
           \boxed{\text{some }v\in A\text{ has } r(v)+t_A(v)\le2.} \tag{2}
$$
Each triangle pays for a new three-leaf star. Its three possible passages use its three distinct old two-contact sites, one per pair. A cycle uses at most one of them. The sets reserved for different stars are disjoint by the square argument, and the number of new vertices is at most $|S|/3$. This proves (2) by (1).

One can enlarge $A$ first. Starting with all highs repeatedly remove any $v$ with $r(v)=0$ and $t_A(v)<3$, recomputing triangle counts. At the end every vertex outside the original positive set either has been omitted or receives at least three tree contacts. Thus (2) still holds with this enlarged terminal set and the witness still has $r(v)>0$. In particular, if all positive weak degrees are two, at least one such high must avoid **every** triangle of the final projection. No assignment of component owners is required.

## 3. The first larger trees

Consider distinct high vertices $a,b,c,d,e$. In a private subset of $S$ suppose the following paths are available, with all interiors in that subset.

* Two two-edge paths $a-u-b$ and $c-v-d$ with $u\ne v$.
* A four-edge path from either of $a,b$ to either of $c,d$, for each of the four pairs.
* A three-edge path from each of $a,b$ to $e$ avoiding $v$, and a three-edge path from each of $c,d$ to $e$ avoiding $u$.

Use the tree with three fresh vertices $U,Z,V$ on a path, joining $a,b$ to $U$, $e$ to $Z$, and $c,d$ to $V$. On a realization, at most one passage uses $Z$. A passage across the two cherries uses both $U,V$ and leaves no second passage. A passage to $e$ can coexist only with the opposite two-edge path. With no passage at $Z$ the two short paths can be used together. These are exactly the compatibility requirements above. The private set has at least three sites from the four-edge paths. For a strict saving use more than three sites in total per such tree, or the aggregate order comparison in Section 1.

For example, if all positive weak highs have residual degree two and they are covered by trees of this form and triangle stars, with disjoint reserved sets and every leaf having positive residual degree, (1) gives a contradiction as soon as the order decreases. Highs already of degree at least three need no repair. One can cover a weak high of degree one by two trees.

More generally, attach a collection of disjoint leaf pairs to one central vertex via one distinct neighbor per pair, and attach additional single leaves directly to the center. Require center degree at least three. Supply a private two-edge path per pair with different internal vertices. Each path through the center, of length two, three or four, must have a realization avoiding the internal vertices of all the short pairs it does not use. These conditions suffice by the same one-center argument.

## 4. Why two adjacent branching vertices alone do not help

There is a rigidity obstruction for the four-leaf tree with adjacent trivalent internal vertices. In the same setup, suppose $a-u-b$ and $c-v-d$ give the two cherries, with all four cross pairs between $\{a,b\}$ and $\{c,d\}$ having three-edge paths internally in $S$. Then $u,v$ are adjacent. Their cubic component is exactly that pair, so the same substitution is obtained just by retaining this component.

Here is a proof. Suppose $uv$ is absent. If any cross path uses $u$ or $v$, relabel so it is $a-u-q-c$, with $q\ne v$. This also gives $b-u-q-c$. For $i=a,b$ choose a cross path $i-p-r-d$. It cannot use $u$, whose only neighbors are $a,b,q$ with $q$ not touching $d$ (else $q=v$ by square avoidance). It cannot use $q$ either. The case $r=q$ is excluded since $q$ misses $d$, and $p=q$ would require distinct neighbors $u,c,i,r$ at the cubic vertex $q$. The two cross paths from $i$ and $c-v-d$ would therefore give an octagon unless $i-p-r-d$ uses $v$. This forces $r=v$ since $v$ already touches $c,d$ and has just one cubic neighbor. The choices for $i=a,b$ use the same predecessor of $v$, which must then be $u$, a contradiction.

Thus all cross paths avoid $u,v$. Fix one path per pair. The two paths from $a$ to $c,d$ must intersect internally, else together with $c-v-d$ they give an octagon. They cannot have the same last interior vertex, since that would be $v$. If one first interior vertex is the other's last, the paths have form $a-p-q-c$, $a-r-p-d$. The three neighbors $a,q,d$ of $p$ force $r=q$. Now $p,q$ have neighbors $\{a,q,d\}$ and $\{a,p,c\}$ respectively. No three-edge cross path from $b$ to $c$ can use either, since neither touches $b$ and the only one touching $c$ has just $p$ as cubic neighbor. That path and $a-p-q-c$ give an octagon with $a-u-b$. Hence both paths from $a$ have the same first interior vertex.

By symmetry this holds at each of $a,b,c,d$. Write $p_a,p_b,p_c,p_d$ for their four first interiors, orienting each path away from its specified endpoint. Equality on the same side forces $u$ or $v$, and equality across sides is impossible on the chosen simple path. Now all four cross edges between $p_a,p_b$ and $p_c,p_d$ are present, giving a square. This proves rigidity.

## 5. A connected example beyond triangle repair

The [checker](check_tree_repair.py) gives a concrete 15-site cubic component with five two-contact boundary highs $a,b,c,d,e$ and seven other one-contact boundary highs. It is a tree after deleting all those highs. Including the boundary vertices, the only two-edge projection edges are $ab,cd,dG$ where $G$ here is the name of an extra boundary vertex. There is no triangle. The local graph has no dyadic simple cycle.

The key sites have edges
$$
 au,bu,uz,zv,vc,vd,\quad ex,xp,xq,pa,qb,\quad ey,yr,ys,rc,sd.
$$
Add a seven-edge path from $z$ to $p$ on fresh interiors, the edge $qr$, and seven separate contacts to fresh highs, one at each interior of the new path and one at $s$. The three-edge paths to $e$ use $x$ or $y$ while the four-edge paths use $u,z,v$. Thus a fresh center can take the place of different old sites on different passages. The [receipt](check_tree_repair.log) checks every one of the 15 nonempty disjoint terminal path families in the replacement.

In a proposed completion with precisely two exterior contacts at each of $a,b,c,d,e$ and at least three at each other boundary high, deleting this component would leave five bivalents. The smaller three-vertex tree restores them all, ruling out that occurrence in an unrestricted minimum. The example is only a partial graph. No extension to a counterexample or claim that the configuration is unavoidable is made.

Run this check in the directory containing this file.

~~~sh
python3 -B check_tree_repair.py | diff -u check_tree_repair.log -
~~~

The graph arguments are written proofs. The script verifies the example only. The cuts where no compatible repairs cover all defects remain open, including the general cubic case.
