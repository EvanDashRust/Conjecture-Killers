# Bounded numbers of lengths force bounded terminal paths

This is a purely finite graph lemma. No degree upper bound, price condition, cycle restriction or order comparison is used.

Let $G$ be a finite simple graph and $T$ a set of at most $t$ sites called terminals. Assume every nonempty set of nonterminals has at least three distinct exterior neighbors. For every two distinct $a,b\in T$ use only simple paths between them with **all internal vertices outside $T$**. Suppose their number of distinct lengths is at most $k$ for each pair. Then every such path has length bounded by a function of $k,t$.

We count edges as lengths. One explicit bound is $f_k$, given by
\[
 f_0=0,\qquad t_*=\max(t,k+1),\quad
 B_h=\max(1,2f_{h-1}),\qquad
 f_h=1+t_*k^2+B_h h^2(h+2)(1+B_h h).
\]
Keep $t_*,k$ fixed throughout. Induct on the **number of lengths of one prescribed pair**, proving the bound $f_h$ whenever that number is at most $h$, the total terminal count is at most $t_*$, and each of the other pairs still has at most $k$ lengths. The case $h=0$ has no path.

## On a longest path

Take a longest allowed path $P=v_0\cdots v_m$ for the prescribed $a,b$, in that order. Write $K$ for the savings from $m$ to the allowed lengths, including zero. All savings are nonnegative, with $|K|\le h$. A path between $v_i,v_j$, $i<j$, with nonempty interior off $P\cup T$, means here that **all** its internal vertices lie outside $P\cup T$. It has length $p\le j-i$, and
\[
                                 j-i-p\in K                                      \tag{1}
\]
by substitution. This also applies to a chord.

If an interior $v_i$ has a path to some $c\in T-\{a,b\}$ with open interior off $P\cup T$, including a possible direct edge, let its length be $p$. Then $i+p$ and $m-i+p$ are allowed lengths for $a,c$ and $b,c$. Subtraction determines $i$. Thus at most $t_* k^2$ interior positions have any such path.

Every interior $v_i$ has degree at least three. Apart from the positions just counted, its additional incidence must be a chord or lead into a component $Y$ of $G-(V(P)\cup T)$ whose entire neighborhood outside $Y$ is on $P$. Indeed a component also touching an old terminal outside $P$ would have provided a path in the preceding test. Such a $Y$ has at least three distinct contact sites on $P$ by the exterior-neighbor condition.

## A smaller number of lengths inside a component

Fix such a $Y$. Take a spanning tree inside it and append each of its contacts by just one edge as a pendant leaf. Its contact count is at most $h+1$. For the first contact $v_{i_0}$ in line order, use the paths in this tree from $v_{i_0}$ to every later contact. For $i_0<i<j$, the two tree distances from $v_{i_0}$ to $v_i,v_j$ differ by at most the tree distance between $v_i,v_j$ minus two, by the two pendant edges. The latter distance is at most $j-i$ by (1). Hence the savings from $v_{i_0}$ strictly increase. There are at most $h$ of them.

In the graph consisting of $Y$, its contacts and their incidences to $Y$, use these contacts as the new terminals. Include no edges between the contacts. The three-neighbor hypothesis persists for every nonempty set of internal sites, since none loses any incidence. All terminal-pair length counts are at most $h$ by (1).

For a pair other than the two extreme contacts, its count is at most $h-1$. For example take $i<j<q$ contacts and **any** path through $Y$ joining $v_i,v_j$. From $v_q$ approach this path through $Y$ to a first hit, necessarily internal since one can work entirely in $Y$ after the first edge. Denote the three leg lengths from the hit by $x_i,x_j,x_q$. With $s_{ij}$ the given path saving and the two other savings formed via this hit,
\[
                       s_{iq}=s_{ij}+s_{jq}+2x_j>s_{ij}.
\]
Thus none of the savings on $i,j$ is the greatest member of $K$. The case with the third contact before both is symmetric. Every nonextreme pair has a third contact on one of these two outside sides.

By induction all these nonextreme paths have length at most $f_{h-1}$. For a path through $Y$ on the extreme pair, approach from a third contact as above. Its two portions extended back to that third contact are on nonextreme pairs. Hence its length is at most $2f_{h-1}$. We have bounded **all** paths through this component by $B_h$. For $h=1$ the strict decrease already forbids such components.

## Counting positions, even with repeated contacts

Use one representative per component, its tree path on the extreme pair. This representative has **positive** saving. Indeed the two tree paths from an intermediate contact to those extremes together cost the representative length plus at least two, and their spans sum to the outer span. Include every chord as another representative of positive saving and length one.

Fix a representative length $p\le B_h$ and a positive saving $s\in K$, so the span is $d=p+s$. Keep one representative per distinct left index. Their open interiors are pairwise disjoint. Take the first remaining left index $i$ and group with it all remaining starts up to and including $i+d$, repeating until exhausted. For any start $i<j<i+d$ in this group, use the first route to $i+d$, go backwards along $P$ to $j$, and take the second route to $j+d$. This is a simple replacement giving saving $2(j-i)-2p$. These savings are distinct for the different $j$ and belong to $K$. Together with $i$ and the possible $i+d$, the group has at most $h+2$ starts.

The first representatives of different groups span vertex-disjoint intervals. Any subset may be used simultaneously on $P$, so the number of groups is at most $h-1$ by the distinct sums of the fixed positive saving. Over all choices of $p,s$, there are consequently at most $B_h h^2(h+2)$ left indices.

Every contact of any represented component with first index $i$ has index $i$ or $i+p'+s'$ with $1\le p'\le B_h$ and $s'\in K$, by using the tree path from $i$. The same count covers both tips of every chord. Thus the left indices pay for at most $B_h h^2(h+2)(1+B_h h)$ positions even when arbitrarily many components have the same extreme contacts. Adding the earlier $t_*k^2$ positions accounts for all $m-1$ interior sites, proving the recurrence.
