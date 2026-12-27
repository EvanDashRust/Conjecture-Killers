# Repeatedly merging disjoint sets with a common witness

**Written theorem, 27 December 2026.** In an unrestricted minimum $G$ as in [WholeComponents](../WholeComponents.md), let $h>0$ be the number of high vertices and $p$ the number of connected components of the induced subgraph on the cubic vertices. Then
$$
            p\le h+1,\qquad
            \boxed{p\ge h-1\quad\Longrightarrow\quad e\le13n/7.}       \tag{1}
$$
With $a=|L_0|$, $x=2h-|L_2|$ and $\rho$ the cycle rank of the cubic subgraph, the hypothesis for the density bound says $a+x\le2\rho+2$. This includes the case of no zeros and a two-edge projection within two of its basic budget, regardless of repeated owners in an initial assignment.

The point is to use every intermediate collection of components during a merging process. Its final witnesses are for sets of components and need not be owners of *any one* component. Only the two-edge budget of WholeComponents and unrestricted minimality are used.

## 1. The merging rule

Write $H$ for the high vertices, independent by edge minimality. Each cubic vertex has at least one cubic neighbor by order minimality. For a nonempty proper set $A$ of cubic components call $v\in H$ a witness of $A$ if it has **one or two** neighbors outside $A$, where the contacts counted are all cubic. Such a witness exists by [CascadeForest, Section 1](CascadeForest.md#1-every-nontrivial-cut-has-a-partially-surviving-high-vertex) on the retained complement. Zero contacts would not suffice.

Start with each component in a separate block. If two current blocks have a common witness $v$, merge the blocks, setting $v$ aside permanently. It has degree four and exactly two contacts in each child, since each uses at least $\deg(v)-2$ contacts. It has no contacts outside the new block. Thus at every later step $v$ cannot witness any block, including the one now containing all of its contacts. In particular all vertices set aside are different.

Stop when there are $z$ blocks and no further merge is possible. Exactly $r=p-z$ vertices of degree four have been set aside. If $z\ge2$, choose a witness for each final block. These $z$ high vertices are distinct from each other and from the vertices already set aside. Call each the owner of that block. If $z=1$ and an unused high vertex exists, make any such vertex the owner of that one block. In either case each owner has at most two exterior contacts.

The only possible exception is $z=1,r=h$. This proves $p\le h+1$. In this exception every high vertex has degree four. Write $s=n-h$ for the cubic order. Since $4h\le2s$, we have $h\le n/3$, giving $e=(3n+h)/2\le5n/3$ in this case.

In all other cases the number of unused high vertices after choosing the final owners is
$$
                           f=h-p .
$$
They will be called free in this note only, independently of the original assignment.

## 2. Accounting in a terminal block

Let $b=|L_2|$ and $q=2n-e$. The identities
$$
 b=a+2p-2\rho,\qquad q=2h-p+\rho=h+f+\rho,\qquad b=2h-x
$$
follow from the cubic degrees. In each final block distinguish its own owner and all $f$ free vertices. Let $A$ be the sum, over blocks, of the number of contacts to these distinguished vertices within that block. All contacts not counted are from the $r$ set-aside vertices or are exterior contacts of block owners. Hence
$$
                     s+2p-2\rho\le A+4r+2z.                      \tag{2}
$$
For a block of cubic order $s_i$, let $b_i$ be its number of $L_2$ sites, $A_i$ its number of distinguished contacts. If $f=0$ then
$$
                         2A_i\le s_i+b_i .                       \tag{3}
$$
In fact each cubic vertex has at most one cubic neighbor adjacent to that owner, by exclusion of a square. Summing over the cubic vertices counts each owner contact twice except for contacts in $L_2$ which count once. This proves (3).

If $f=1$ we will prove the following two-terminal estimate:
$$
                         2A_i\le s_i+b_i+4 .                     \tag{4}
$$
Combining (2) with (3) or (4) gives respectively
$$
 \begin{aligned}
 f=0:\quad &n\le 7h-x-4z+4\rho,\quad 7q-n\ge x+4z+3\rho,\\
 f=1:\quad &n\le 7h-x-4+4\rho,\quad 7q-n\ge 11+x+3\rho .
 \end{aligned}                                                     \tag{5}
$$
Indeed $s\le b+4r+4\rho$ in the first case and $s\le b+4r+4z+4\rho$ in the second. The desired inequality $7q-n=13n-7e\ge0$ follows.

## 3. A two-terminal estimate from squares and octagons

In a block with two distinguished vertices $u,v$, mark the cubic vertices adjacent to either, recording which terminal or terminals are met. At most one vertex is dual, meeting both, by square avoidance. Let $d$ be the number of duals. Each dual is in $L_2$ and has just one cubic neighbor.

For a cubic vertex $y$ let $\lambda(y)$ count distinguished contacts at its cubic neighbors, including multiplicities. Each terminal contributes at most one by square avoidance. A value of two arises at the neighbor of a dual or at an **ordinary center**, a vertex having two distinct marked neighbors of opposite types. At an ordinary center these two neighbors are singly marked. Write $C$ for the number of ordinary centers, $Z$ for the number of cubic vertices with $\lambda=0$. Counting each contact at the cubic neighbors of its site gives
$$
          2A_i-b_i-d\le \sum_y\lambda(y)=s_i+d+C-Z.
$$
The sum uses every cubic vertex of the block, including those with no high contacts. To prove (4) it suffices to prove $C\le3$ and $Z\ge1$ if $C=3,d=1$.

Each ordinary center $y$ defines a triple of cubic vertices giving a four-edge $u,v$ path. Any two of these triples intersect, since otherwise their paths give an octagon.

**With an unmarked ordinary center.** Fix such a center $y$, and let $a,b$ be its marked neighbors of opposite types. No other triple can use $y$ as an outer vertex. Each must therefore contain $a$ or $b$. Neither $a$ nor $b$ can be an ordinary center since it has at most two cubic neighbors, one being the unmarked $y$. Each has room for just one other neighboring center. Thus $C\le3$. If $C=3$ let $p,q$ be the other centers adjacent to $a,b$ respectively. Their triples must intersect. Their other marked neighbors have opposite types, so cannot be the same singly marked vertex. Neither center can be adjacent to both $a,b$ since the other would then have no place. Hence the two centers are adjacent, with $q$ the second marked neighbor of $p$ and $p$ the second marked neighbor of $q$. The four consecutive singly marked vertices $a,p,q,b$ have oppositely marked ends.

**With all ordinary centers marked.** The induced graph on marked vertices has maximum degree two. Every ordinary triple lies in it. The centers are pairwise at graph distance at most two there. There is no marked cycle of length three, five or six, since stepping by two would force alternation of two types around an odd cycle. Four is forbidden directly. Each remaining cycle has length at least seven. On a path or such a cycle, vertices at pairwise distance at most two form a set of size at most three, with equality only for three consecutive vertices. For instance around one fixed vertex all candidates are within two steps on either side, and two offsets differing by at least three have distance at least three even around a cycle of length seven. Thus $C\le3$. At equality there are five consecutive marked vertices, none dual since each has a marked vertex at distance two. Their marks at distance two are opposite, giving a length-five word of period four. Either the first four or the last four have oppositely marked ends.

**With a dual and three centers.** In either equality case we have a five-edge $u,v$ path using four consecutive singly marked vertices. If the dual has a marked cubic neighbor, these two vertices give a three-edge $u,v$ path. Its interior is disjoint from the four consecutive vertices. Indeed that neighbor of a dual can have no other marked cubic neighbor, since a shared terminal at distance two would give a square. This would yield an octagon. The dual therefore has an unmarked neighbor, and at the dual itself $\lambda=0$. This proves the needed $Z\ge1$, finishing (4) and the density assertion of (1).

## 4. Conditions on all residual degrees

For $f\ge0$ put $\eta_F=\sum_{u\text{ free}}(\deg u-4)$, using the final assignment. The counting proof of (3) applies to owner contacts alone. Thus $2A\le s+b+8f+2\eta_F$ and (2) gives
$$
                  13n-7e=7q-n\ge x+4z+3f+3\rho-2\eta_F.          \tag{6}
$$
In particular a violation of $28n-15e\ge0$ requires
$$
                  4\eta_F>2x+8z+6f+6\rho+q
$$
for **every** choice of merges and final owners.

There is an independent estimate involving the count of possible terminal pairs. In (4)'s argument use the owner and all free vertices as marks in each block. For a given pair of these terminals the number of ordinary centers for the pair is at most three by Section 3. For two free terminals this cap applies across all the blocks together, since their four-edge paths must still pairwise intersect. For an owner and a free terminal use just the owner's own block. Thus the total number of ordinary centers counted with all possible unordered terminal pairs is at most
$$
                      3N,\qquad N=zf+\binom f2.
$$
At a fixed cubic vertex $y$, all $\lambda(y)$ distinguished contacts at its cubic neighbors are to different terminals by square avoidance. Hence $\lambda(y)\le1+\binom{\lambda(y)}2$. A pair counted by the binomial either comes from two neighbors (an ordinary center) or the same neighbor (a dual). In the latter case that neighbor has only one cubic neighbor, so each dual is counted once in this way. Write $d$ for the total number of duals. Each gives a two-edge projection edge on the $f+z$ terminals, so $d\le2(f+z)-2$ by WholeComponents. Summing yields
$$
      2A\le s+b+2d+3N,\qquad
      7q-n\ge x+7f+3\rho+4-3N .                                  \tag{7}
$$
In particular if $3N\le x+7f+3\rho+4+q/2$ then $e\le28n/15$. These restrictions do not yet rule out large numbers of free vertices with substantial degree excess.

### Arithmetic replay

[WitnessMerging.lean](WitnessMerging.lean) checks the conditional arithmetic of the counting identities, the terminal estimates, the dual/center correction and the two residual tests. The merging and path arguments are written proofs.

~~~sh
cd ../Lean
lean ../incidence/WitnessMerging.lean
~~~
