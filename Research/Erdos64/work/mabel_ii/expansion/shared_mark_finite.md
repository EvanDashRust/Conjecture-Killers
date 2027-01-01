# Effective weak path coverage with arbitrary initial defect ratio

1 January 2027 UTC. This replaces the supplied cut estimates of [the ball program](shared_mark_program.md) by [weighted finite extraction](shared_weighted_cutoff.md). It needs no polynomial relation between the number of defects and the ambient order. The result uses the qualitative finite-test [no-lines theorem](../../astra63/no_lines.md) only to prove termination, together with its indicated dependencies.

## 1. Uniform threshold

For every integer \(B\ge0\) and rational \(0<\eta<1\) one can compute a finite integer R with the following property. Let F be a simple nonempty dyadic-free graph of order \(n<N\) with a numerical one-defect cutoff. Let Z cover all sites of degree below three. Suppose every nonempty connected U off Z with at most two outside neighbors has order at most B. Then for every family \(\mathcal P\) of p mutually vertex-disjoint simple paths,
\[
                |Z|+2p\le n/R
       \quad\Longrightarrow\quad
                \sum_{P\in\mathcal P}|V(P)|<\eta n .             \tag{1}
\]
No connectivity, degree bound or comparable scale of the paths is assumed.

## 2. A terminating finite search

Put \(\mu=\eta/2\). At each integer \(s\ge\max(2^{20},1/\mu)\), test all nonempty simple dyadic-free graphs J of order \(v\le2^{s^{40}}\) with sets D for these properties together.

1. Every site off D has degree at least three and \(|D|\le2v/s\).
2. Every nonempty connected set off D with at most two different outside neighbors has order at most B.
3. Some family of at most \(|D|\) pairwise disjoint paths covers at least \((\mu/2)v\) sites. Allow singletons.
4. No one-defect witness of order at most v embeds as a subgraph after deletion of at most two vertices of the witness. Each 2-connected subgraph of J whose degrees off two specified vertices are at least three satisfies terminal maximum at least twice minimum plus two and difference gcd one at that pair.

At the first empty round stop and take \(R=\lceil s^5/\mu\rceil\). All tests admit finite enumeration of graphs and vertex, edge and path sets. No order cutoff learned from a first witness is used.

**Termination.** Otherwise a candidate per round has \(|D|\ge1\) by row 4, hence \(v\ge s/2\to\infty\) and \(|D|=o(v)\). Its number of blocks, counting bridges, is \(O_B(|D|)\). Indeed each component has a mark and each leaf block needs a mark away from its joint by row 4, unless it is a bridge whose open leaf is low. In the ordinary block-cut forest append the marks as leaves. All nodes of degree at least three have total degree \(O(|D|)\), as do marked nodes and their incident blocks. The remaining centers form \(O(|D|)\) chains. In a chain of \(l\ge2\) blocks the open part between the two extreme joints contains at least \(l-1\) sites, is connected and has just those possible contacts. Each end block with its outer joint deleted is still connected to the next joint. All interior articulations here are unmarked and have just their two indicated blocks. Thus \(l\le B+1\) by row 2. Single blocks and isolated vertices are paid directly.

Split the paths at block transitions. There are \(O_B(|D|)\) segments since transitions require distinct articulation sites. The sum of low counts in the nonbridge blocks is \(O_B(|D|)\) by paying articulation occurrences with the tree degree sum. Every nonbridge block satisfies the two local tests of [no lines](../../astra63/no_lines.md) at every fixed threshold eventually by row 4. Apply that theorem at tolerance \(\mu/16\). The sum of the orders of all blocks is at most \(2v\). Blocks above its allowed low fraction, short segments, bridges and singletons cost \(o(v)\) altogether by these counts. The total coverage is at most \((\mu/8)v+o(v)\), contrary to row 3. This termination proof uses only the qualitative input, with no extracted rate for it.

**Validity of the output.** In a graph violating (1), augment Z by all path ends and give weight one precisely to the covered vertices. The augmented marked count is at most \(\mu n/s^5\). The [weighted extraction](shared_weighted_cutoff.md#1-finite-lemma) gives a nonempty induced graph J of order at most \(2^{s^{40}}\) with damage count at most \(2v/s\) and path weight at least \((\mu/2)v\). If the whole graph is below this extraction cutoff, it itself already qualifies. Otherwise the small comparison through \(s^9+3\) is legal at \(n<N\).

Take D to be all its actual damaged sites, including the augmented marks in J. Every set off D has the same exterior in J as in F, giving row 2. Orient the original paths and retain their consecutive portions in J. Each such portion starts at a marked endpoint or a site losing a predecessor. All starts are different members of D, proving row 3 even if one original path broke into many portions. The last row follows by \(v\le n<N\), [the additive bound](../../astra63/full_third.md) and [the difference gcd](../../astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths). This gives a candidate at the empty round, impossible.

This argument makes the coefficient in (1) computable only for the stated bounded two-contact class. It does not compute the weak path rate on arbitrary 2-connected graphs by a truncation that creates unrestricted serial chains.

The [path truncation checks](shared_weighted_check.py) verify 8,757 retained-set instances with the path ends included as marks. See the [receipt](shared_weighted_check.txt).
