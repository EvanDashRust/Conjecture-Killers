# Removing a high coordinate by coloring its essential pairs

29 December 2026 UTC. A finite algebraic descent at the [two-defect minimum](tight_two.md#application-to-a-maximum-cut-at-m), with a maximum cut having three monochromatic edges. It applies at any number t of high branches. The physical part is used once, before the algebraic descent. It requires [the large-middle exclusion through five](five_high_two_free.md) at the end, including the computational kernel classification there.

Assume a middle of degree at least five exists. Delete it and select any five neighboring branches as in [the first deleted-middle test](four_high_two_free.md#deleting-one-high-middle). Use arbitrary trims elsewhere. Each high branch is an even-subset coordinate block on its incidences and one dummy symbol. A block is bad if the word there is a two-symbol set, called an edge. Let the score be the number of bad blocks.

The test gives a binary subspace C of dimension \(2t-6\) and lifts \(p_0,\dots,p_4\), with \(p_0=0\), obtained by subtracting the base neighbor from the four other labels. Define
\[
        D=C+\langle p_1,p_2,p_3,p_4\rangle .
\]
The following are the only score data used here.

1. Every nonzero word in C and every word of \(p_i+p_j+C,\ i\ne j\), has score at least three.
2. Every word in the translate of C by a sum of four distinct \(p_i\)'s has score at least one.

These tests use the full rank after deleting one large middle, the two-free comparison and the four-neighbor restoration with just one pair chosen at the deleted middle. They are [proved here](five_high_two_free.md#the-six-dimensional-kernel) for t equal to five, and the same proofs give the displayed dimension and conditions at all t. In particular the four additional generators are independent modulo C, since the two types of sums test all fifteen nonzero classes. The tests exclude \(t=5\) entirely, even as abstract data, by that theorem's proof. We start at \(t\ge6\).

## A smaller algebraic problem

In one coordinate j make a graph \(G_j\) on its symbols. Keep an edge exactly when it occurs in a word that **attains** the relevant score bound, three in case 1 or one in case 2. We can omit j if \(G_j\) has a proper coloring by at most four colors.

Use binary pairs as colors. Let L be the linear map on D summing the colors of the selected symbols in block j. If \(L(x)=0\), dropping this block retains both score tests on x. Indeed the score can decrease by only one, and in a word attaining a bound the only way to decrease it would be to lose an essential edge. All such edges have nonzero color sum. This argument does not require coloring any other edge.

**Claim.** \(L(C)=\mathbb F_2^2\). For otherwise a nonzero linear functional on this plane vanishes on \(L(C)\). Three of the five values on \(L(p_i)\) have the same bit. For their indices \(i,l,m\), let
\[
                  J=C+\langle p_i+p_l,p_i+p_m\rangle .
\]
Every nonzero word of J has score at least three. We have \(\dim J=2t-4\), and \(L(J)\) has dimension at most one. On the kernel of L in J, drop coordinate j. The image has dimension at least \(2t-5\), since no nonzero word can map to zero. Each nonzero image has at least three edge blocks among \(t-1\).

But on any such subspace the dimension is at most \(2(t-1)-4=2t-6\). Indeed ignore two blocks and impose on every other block the binary quadratic equal to half its weight modulo two. Any edge block violates the corresponding equation. Summing the product of one plus these quadratics on subspace coordinates would give zero in larger dimension, while the only accepted word is zero. This proves the claim.

Restrict C to \(\ker L\) and adjust every \(p_i\) by a member of C to place it in \(\ker L\), leaving \(p_0=0\). Now omit block j. The new C has dimension \(2t-8\), and all required translates obey both tests. Thus these are genuine data at \(t-1\), with no need to construct another physical graph. In particular the adjustment uses only the old cosets, before projecting anything.

## Consequences

Repeat while possible. At least six blocks survive. In each surviving block the essential graph has chromatic number at least five. The latter conclusion is about the terminal data. Indeed the essential graph must be **recomputed after each projection**, since a former slack word can attain a bound in the smaller problem.

In the original data, at least six blocks have among their D-images the even subsets of a five-symbol set. Indeed the edges occurring anywhere in a fixed linear subspace form a disjoint union of cliques on the symbols. If this union is four-colorable, it stays so on every further restriction. All such blocks can therefore be removed first. In every surviving block of arity four or five, the essential graph itself contains a five-clique. For five symbols this is immediate. For six, unless five mutually adjacent symbols exist, the complement has two disjoint edges or a triangle, giving a four-coloring. To justify this last alternative, every pairwise intersecting edge family is contained in a star or forms a triangle, and a star in the complement leaves the other five mutually adjacent.

For example, in the [four-even case](five_high_two_free.md), if one side has exactly six high vertices, deleting any opposite degree-five vertex requires **each** of the six high coordinates to exhibit a five-clique of essential pairs, for every permitted trimming of the other high middles. This counts real incidences through their binary block symbols, including one possible dummy. It does not assert the indicated tight words can all be used in one physical state.

## Every transfer is invertible when there are six high branches and four even highs

This consequence also uses [the spread calculation](even_star_spread.md#when-e-is-four). Suppose the entire cut has four even high vertices, and the branch side A has exactly six high sites. All high degrees are four or five. The opposite side has exactly \(6-2=4\) middles of degree five. Fix any trimming of its degree-four middles to triples. Delete all four degree-five middles, marking each of their five neighboring branches. The four marked groups are disjoint. Each marked branch has just two remaining incidences.

Use the binary row space on remaining middles modulo the ordinary columns still cubic. Let W be this quotient. As usual their triples are independent, and the map \(\Phi\) from the six high incidence blocks to W is onto. Indeed any nonzero functional annihilating the high coordinates would supply a simultaneous triple of matching bits at each of the four deleted middles. Restoring these triples gives an impossible row dependence by the [final-trim comparison](tight_two.md#application-to-a-maximum-cut-at-m). Its source and target now have equal dimension: the count at one deleted middle is \(D-2t+6\) for W, with D the high-coordinate dimension, and each further deletion adds two, giving D at \(t=6\). Thus \(\Phi\) is an isomorphism.

For a deleted z and an even subset of its neighbors sum the two remaining incidences at each indicated neighbor in W. Pull the result back through \(\Phi\). This defines a linear transfer \(L_{vz}\) from the four-dimensional even subsets at z to each high block v. **Every one of these 24 maps is an isomorphism onto the even subsets of five symbols** in its target, possibly omitting one of six symbols. The omission may depend on v and z.

To prove it, suppose the image in block v lies in the kernel of a functional given by a partition of the target symbols into two parts, each of size at most four. Here the functional takes parity on one side. At every other deleted middle y, the composition of this functional with \(L_{vy}\) is also parity on a subset of its five symbols. Select three neighbors on the same side of that subset. Restore precisely those three incidences at each y other than z.

In the new quotient with just z deleted, each such y is the common value of its three neighboring two-row sums. The only new relations among the old coordinates are equality of those sums. Therefore the subspace C in the first part is spanned by the transferred pair differences in the three chosen triples. The subspace D there is generated by these and the whole four-dimensional input at z. The displayed partition functional at v annihilates all these vectors by construction. Hence every edge of D at v has both ends in one part, and no five-clique is possible. At six initial blocks the descent forbids this.

On five symbols every nonzero functional has such a partition, so the image is full. On six symbols the only permissible nonzero annihilators are singleton cuts. There can be at most one since the sum of two different singleton cuts has a two-versus-four partition. There must be one because the target has dimension five while the input has dimension four. Its kernel is exactly the even subsets omitting that symbol.

The combined transfer also satisfies two useful simultaneous restrictions.

* From any nonzero tuple of the four even inputs, let j count inputs of weight four. The sum of all the corresponding output words has score at least \(3-2j\), where score counts high blocks with an edge. In the two positive cases pair the two selected contacts in each weight-two input, and two of the four in a possible exceptional input. The same physical projection as before rules out fewer bad output blocks.
* Reduce each target block of raw degree five modulo its all-ones word (equivalently complement on all six symbols). Read the outputs at **any four** of the high branches. The map from all four inputs to these four reduced outputs is an isomorphism. Indeed the even-middle map (4) of [the rank argument](even_star_rank.md#injectivity) in its [two-free form](even_star_spread.md#input-and-binary-spaces) is injective after suppressing any two high branches, using the given omission at every degree-four middle. Any nonzero input whose four reduced outputs vanish would give a nonzero state in its kernel. Use the specified bits on the four degree-five middles, all three incidences on their selected neighboring branches, the computed high incidences and the ordinary triples correcting the remaining row parity equations. The degree-four omitted neighbors see zero, all other low branches are either cubic and constant or inactive. Thus this state has the required interpretation. Both sides of the map have dimension sixteen.

These conditions concern one matrix of actual binary incidence choices for each fixed trim, without assuming that a physical projection can pair four contacts at a single middle.
