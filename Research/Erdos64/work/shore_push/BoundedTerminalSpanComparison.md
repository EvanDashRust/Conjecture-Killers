# A degree-preserving comparison for sparse shores of bounded terminal span

**Status.** Written proof, including independent adversarial review of both the cap estimate and the degree-preserving selection. All graphs are finite, simple and undirected. Lengths count edges. This argument has no Lean replay. It uses no expansion constant and no upper degree bound.

## Selection at a real boundary

Let $G$ have minimum degree at least three. Let $A$ be a nonempty proper vertex set, and let $B\subseteq A$ contain every vertex in $A$ adjacent to the exterior. Suppose every simple path in $G[A]$ has length at most $h$. There is a set $B\subseteq R\subseteq A$ with

$$
 |R|\le |B| (3\cdot2^h-2)
$$

such that the induced graph on $R\cup(V(G)\setminus A)$ has minimum degree at least three. Every cycle of the comparison occurs with the same edges and length in $G$. If $A$ exceeds the bound, the comparison is strictly smaller. In a globally least counterexample to Erdős #64 the inequality therefore holds with $R=A$.

**Proof.** Mark all seeds in $B$ as roots. At each root choose three distinct neighbors in $G$, and mark every previously unmarked chosen neighbor in $A$ as a child. Process newly marked vertices once each. Choose three distinct neighbors including the parent, again adding each newly marked site in $A$ as a child. A parent chain is a simple physical path in $G[A]$. At each root there are at most three children and at each other vertex at most two. The number reached per root is bounded by $1+3(2^h-1)$. Each reached vertex retains its chosen triple. Every exterior vertex retains all its neighbors because all its original contacts in $A$ were marked at the start. The exterior is nonempty. This proves the claim, including the case of an empty boundary.

## Terminal paths control the comparison size

Suppose $A$ is a connected shore with distinct terminals $s,t$, and its simple cap $F=G[A]+st$ is 2-vertex-connected. Keep an existing $st$ if present. Let $b$ be the longest physical simple $s,t$-path length in $G[A]$. Every simple path in $G[A]$ has length at most $b^2$.

Indeed, a cap cycle containing $st$ gives a physical terminal path upon deleting that edge, so its length is at most $b+1$. For a cycle $C$ avoiding $st$, 2-connectivity and vertex Menger give vertex-disjoint paths from $s,t$ to two distinct vertices of $C$. Allow a length-zero contact at a terminal already on $C$, and stop each path at its first contact. If just one terminal is on $C$, alternatively find the other contact in the cap with that terminal deleted. Neither connector can use $st$, since it would visit the other source. The longer of the two arcs on $C$ completes a physical terminal path of length at least $|C|/2$. The cap thus has circumference at most $2b$. Nikoghosyan's Corollary 1 bounds the length of its longest path by the square of half its circumference. [Relative Lengths of Paths and Cycles in 2-Connected Graphs, Corollary 1](https://mpcs.sci.am/index.php/mpcs/article/download/29/15/53#page=2)

Consequently a shore meeting the preceding hypotheses admits the full comparison with $h=b^2$, retaining its exterior verbatim. For a physical two-edge cut with two distinct ends on each side and both entire shores having 2-connected caps, the construction can be applied on both sides with the two seam endpoints as seeds on each. All seam endpoints and both seam edges survive; each chosen triple survives either on its own side or across an actual seam edge. Writing $f(b)=3\cdot2^{b^2}-2$, the order is at most $2f(b_P)+2f(b_Q)$. This gives a genuine bounded counterexample if the original is dyadic-free. The bound can be far too large for direct enumeration.

**Application with an articulation.** In a globally least unrestricted counterexample the two seam edges lie in one 2-connected block $J$. If an articulation $w$ exists, it is unique and separates two equal halves, with two incident edges into each. Thus $|G|=2|J|-1$; otherwise $G=J$. For each shore $A$ of $J$, take $B$ to consist of its two terminals and $w$ if it belongs to $A$. The argument above applies with the entire exterior in the original $G$ held fixed, including any other block. Every possible outside contact in $A$ is a seed. The two-site degeneracy is impossible: both seam endpoints in that shore would have degree at most two in $J$, whereas only $w$ can have degree below three. The cap and block details are given in the companion proof. [Block localization and physical paths](SparseShoreEarTransfer.md)

If both longest terminal paths have length at most $b$, then $|J|\le5f(b)$ since the shores have four seam endpoints and at most one additional seed in total. Therefore $|G|\le10f(b)-1$ when there is an articulation, and $|G|\le4f(b)$ when there is none. For a given order these inequalities give a lower bound on the longer of the two terminal paths. A long path on one shore still needs a compatible path on the other to close a dyadic cycle.
