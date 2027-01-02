# Packing distant sites with controlled spread from one pole

2 January 2027 UTC. **Conditional on the stated uniform and finite inputs.** The scale here measures path spread. It may be arbitrarily small compared with the length of the graph. The second spread hypothesis concerns only paths to the sites being packed, from just one common pole.

## 1. Statement

Let G be a finite connected simple dyadic-free graph of order strictly below the one-defect cutoff N. Let s and t be different sites and suppose every site is on a simple s,t path. Write z for the number of sites below degree three. Use unit edge prices. For fixed \(R\ge1,\ \lambda>0\) and sufficiently large D suppose

* the spread (maximum minus minimum) of **all** s,t paths is at most \(RD\),
* the sites of Y have pairwise distance at least \(\lambda D\) in G,
* all s,y paths have spread at most \(RD\), for each \(y\in Y-\{s\}\).

Then
\[
                    \boxed{\quad |Y|\ll_{R,\lambda} 1+z/D.\quad}    \tag{1}
\]
All comparisons are within G. There is no upper bound on the s,t minimum divided by D. Each different marked site may have its own large s,y minimum. We use [TwoLevels](TwoLevels.md) on the guarded strict linear input, and the **unlabeled** case of [RemoteBlock](RemoteBlock.md) including its Mabel signed, joint cut and rail cut dependencies. All scale constants are fixed before increasing D. No ambient degree bound or ordered choice of visits is required.

## 2. Reduction to connected tests with bounded maxima to marks

Set \(k=\lceil RD\rceil,\ L=10^{40}(k+1)\), and use the entire-spread case of TwoLevels. It gives one cut set S including the poles, \(|S|\ll_R 1+z/D\), and connected tests U with
\[
     \sum |S_U|\le4|S|,\qquad \sum z_U\le z+4|S|,\qquad
                       \operatorname{range}_U h\ll_R D ,
        \qquad h(v)=d_G(s,v).
\]
Ignore the marks in S at cost at most \(|S|\). Use the remaining marks in their unique tests. Inside each U choose a path from s stopped at its first U site r, allowing the trivial path. A simple r,y path within U, for any remaining mark y there, concatenates to a simple s,y path. Since the prefix costs at least \(h(r)\),
\[
                 P_U(r,y)\le h(y)-h(r)+RD\le C_R D .           \tag{2}
\]
For \(r=y\) use just the zero path. All these inequalities concern the same choice of r in U, even when different maxima cannot be realized together. Distances inside U are no smaller than in G.

## 3. Near the entries of the blocks

Root the ordinary block and articulation tree of U at r if r is an articulation, otherwise at its block. The entry \(e_B\) of a block B is its parent articulation if present, and r otherwise. Each nonarticulation mark is assigned to its own block. Each articulation mark other than r is assigned to the preceding block on the tree path from the root. Set aside r at cost at most one per U. For any assigned y, every simple \(e_B,y\) path in B extends to an r,y path along the earlier blocks. Moreover the distance from r to \(e_B\) is at most \(C_R D\) for each block with any assigned site.

Count first the marks of distance less than \(\lambda D/4\) from their block entry **within that block**. The entries for the counted marks along one rooted chain appear on one actual simple path starting from r of length at most \(C_R D\). Use a shortest path to the deepest relevant entry. Every earlier entry on the chain is obligatory by the articulation tree. For two such marks the actual intervening length between their entries is at least \(\lambda D/2\), by joining to those entries and using the separation in G. This is just a walk upper bound on distance. There are at most \(1+2C_R/\lambda\) of them on a chain. The nonbranching chains, and the branch blocks taken singly, give \(O(|S_U|)\) lists by TwoLevels §3. Thus all these near marks together cost \(O_{R,\lambda}(|S_U|)\).

## 4. Inside a nonbridge block

For large D each remaining mark y belongs to a nonbridge block B. Call the set assigned and still remaining in B \(Y_B\). For nonempty \(Y_B\) use \(Y_B\cup\{e_B\}\), mutually separated by at least \(\lambda D/4\) in B. From (2) all simple paths from \(e_B\) to the other members have cost through \(C_R D\). In particular its circumference is at most \(2C_R D\). Indeed two disjoint approaches from \(e_B\) and any such y to distinct sites of a longest cycle allow its longer arc. Take trivial approaches where necessary and stop at first hit.

Apply [RemoteBlock §1](RemoteBlock.md#1-precise-inputs-and-claim) to this single unlabeled block with root \(e_B\), at scale \(\lambda D/4\) and a fixed cap depending only on \(R,\lambda\). Its strict order and dyadic freeness hold as subgraph properties. With \(z_B\) the sites actually below three in B it yields
\[
                            |Y_B|D\ll_{R,\lambda} z_B.           \tag{3}
\]
Adding \(e_B\) is important here. There is no unused exception of one mark in **every** block.

Sum over the b blocks with nonempty \(Y_B\). Their nonarticulation low sites count at most \(z_U\). Their articulation incidences count at most \(2b+O(|S_U|)\). In fact each such block contributes its degree in the block and articulation tree, and the total positive excess of degrees over two is bounded by the number of leaves. This includes arbitrarily large branching degrees. In (3) absorb the term proportional to b into the left side for sufficiently large D, since \(b\le\sum_B|Y_B|\). Thus
\[
                        D\sum_B |Y_B|\ll_{R,\lambda} z_U+|S_U|.
\]
Adding the previous charges and summing proves (1).

## 5. Scope

This proves a bound at the **given separation**, potentially much smaller than the full spread and much smaller than the coarse scale L. It does not use a bound on the longest simple path between all pairs in a block in terms of circumference alone. Without (2) the depth-first search in RemoteBlock may run far deeper than the scale of its cycle bound. Without the cuts, a path to a mark may spend most of a large common minimum before reaching the relevant block. Both losses have to be addressed.
