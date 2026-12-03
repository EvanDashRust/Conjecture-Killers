# Two-rail descent under tight displacement tails

**Theorem.** Consider a sequence of finite two-rail strips with unit physical rails and unit matching rungs $a_i b_{\pi(i)}$ as in the bounded-displacement theorem. Let their orders tend to infinity. Assume that for every $\alpha>0$ there is a finite $K$ for which in every strip the fraction of indices with $|\pi(i)-i|>K$ is at most $\alpha$. Then every sufficiently long member of the sequence contains a simple dyadic cycle. In particular a uniform bound on the **mean** absolute displacement suffices, by Markov's inequality. For any fixed tail envelope tending to zero there is a uniform order threshold for that envelope. The proof here gives no numerical value for this more general threshold.

No stationarity is assumed for the inputs. The random root below is an argument by contradiction. The shifts are measured in a common physical column coordinate on the two rails. Passing from arbitrary scrambled matchings to such a coordinate system is a separate obligation.

## A stationary limit still has both rails and every matching edge

Suppose there is a sequence of dyadic-free examples of unbounded order meeting the tail hypothesis. Extend each permutation to $\mathbb Z$ by the identity beyond its two ends, and put a uniform root $I$ at an original column. In coordinates relative to $I$ record **both** arrays

$$
 \delta_j=\pi(I+j)-(I+j),\qquad
 \eta_j=\pi^{-1}(I+j)-(I+j).
$$

The empirical multiset of absolute inverse displacements equals that of the forward displacements. For each fixed $j$, the corresponding tail probabilities for the shifted root are bounded by the same envelope, since the extension has zero displacements outside. To obtain joint tightness choose a finite coordinate bound for each of the countably many recorded integers, making the sum of their individual tail bounds arbitrarily small. Their product of finite ranges is compact. Equivalently a diagonal subsequence of finite cylinder probabilities retains total mass one by these bounds. Pass to a probability measure on pairs of arrays. Shifting the root by one changes a bounded cylinder average by at most twice its supremum divided by the number of original columns, so the limit law is invariant under simultaneous shifts of the two arrays.

For every fixed pair $i,d$ the cylinder implication $\delta_i=d\Rightarrow\eta_{i+d}=-d$ persists. The reciprocal implication from the inverse array also persists. Intersecting the countably many full-measure events shows that $\pi(i)=i+\delta_i$ is a genuine bijection of $\mathbb Z$, with the recorded inverse. No matching edge has disappeared at an escaping coordinate. Any fixed finite list of vertices forming a dyadic simple cycle would require only finitely many specified rung coordinates. The root lies far enough from both finite ends with probability tending to one for this fixed list; the same rail edges and rungs would then have formed a cycle before extension. The event has limit probability zero. There are countably many such lists. Almost surely the limiting physical graph is dyadic-free.

## Inversion losses in the stationary model

Use the physical inversion switch and notation

$$d_{ij}=(j-i)+(\pi(i)-\pi(j))-2=e_j-e_i-2,\qquad e_i=i-\pi(i)$$

for $i<j$ with $\pi(i)>\pi(j)$. All losses are positive in a square-free strip. For the finite and bounded-displacement versions and the explicit alternating-translation 16-cycle, see the companion proof. [Physical switches and inversion components](BoundedDisplacementRails.md)

Fix an integer $g\ge3$. The event that $g$ divides every inversion loss is shift-invariant. If it has positive probability, condition on it. Its law remains stationary. A decreasing triple would imply $g\mid2$, so each nonsingleton inversion component has top and bottom roles. It is an interval in each of the two orders. Within a component, the top sites increase in both orders as do the bottom sites; $e_i$ is constant modulo $g$ on each role. These facts are deterministic and require no displacement bound.

Send one unit from each consecutive top domain pair (within a component) to each adjacent bottom pair strictly between its two images. There are at least $g-1$ targets: the images increase, are spaced $1\bmod g$, cannot be adjacent by square-freeness, and there is no other top between them. Each bottom output pair receives at most one unit since the interiors of the generating intervals are disjoint. Different components have disjoint output intervals. The expected total sent at index zero equals the expected total received there: for the nonnegative transport $m$ this follows from $\sum_v\mathbb E\,m(0,v)=\sum_u\mathbb E\,m(u,0)$ by stationarity and summation. Index a consecutive pair by its lower site. It follows that

$$
(g-1)\Pr(\mathrm{TT\ in\ domain})\ \le\ \Pr(\mathrm{BB\ in\ output}).
$$

Transporting back from bottom output pairs to top domain pairs gives the reverse inequality with the same factor. Since $g-1>1$, both probabilities vanish. Exchanging roles similarly excludes consecutive bottom domain pairs and top output pairs. By stationarity and countability there are almost surely no such same-role adjacencies anywhere inside any component.

Hence roles alternate in both orders. The finite and one-sided component argument from the companion proof forces a square. For a one-sided infinite component its output interval has a finite end on the same side even without a bound on displacement: components are ordered the same way in both total orders, each is convex in both, and the other components occupy the opposite ray. In a doubly infinite component the same two parity-based translations as in the companion proof force a square or a literal 16-cycle. If there are no nonsingleton components the entire bijection is an increasing translation, again giving a square. All cases contradict the stationary law. Thus the original event has probability zero. Intersect over the countably many $g\ge3$. Almost surely the loss set is nonempty and its gcd is one or two.

## A positive-density physical supply and exact dyadic endpoints

For almost every realization some **finite** list of inversion losses already has that gcd. All four physical feet of its switches have finite integer coordinates. Enclose them in one finite interval and specify the matching letters needed for those switches. There are countably many such patterns and locations. Since some pattern occurs somewhere almost surely, there is a specified pattern with positive probability at some location, hence at zero by stationarity. Write $H$ for a fixed width containing all its top and bottom feet in both coordinates. Its designated positive loss menu $E$ has gcd one or two.

By the pointwise ergodic theorem for the indicator of this occurrence, the density of its starts in $[0,n]$ converges almost surely to a nonnegative variable with mean equal to the positive occurrence probability. There is therefore a number $\rho>0$ and an event of positive probability on which, for all sufficiently large $n$, at least $\rho n$ starts occur in $[0,n]$. No ergodicity assumption on the limit law is needed. Any group of candidate starts in an interval contains at least its cardinality divided by $H+1$ starts for pairwise vertex-disjoint column blocks, by taking the leftmost and skipping its block.

Fix $0<\epsilon<\rho/(100(H+1))$. Take a deterministic, rapidly increasing sequence of powers of two $B_r$ with $B_{r+1}/B_r>\max(100/\epsilon,100/\rho)$. Set $t_r=\lfloor(1+\epsilon)B_r\rfloor$. The powers can be chosen successively so large that $\Pr(|\delta_0|>\epsilon B_r/10)<2^{-r}$. By stationarity and the first Borel–Cantelli lemma, almost surely all sufficiently late sampled sites satisfy $|\delta_{t_r}|\le\epsilon B_r/10$. This conclusion also holds on the positive-probability event just selected. The choice uses tightness of a single marginal, with no assumption of finite expectation.

Choose a realization in that event satisfying all preceding almost-sure properties. Among three sufficiently late sampled sites there are two, $i=t_h<j=t_k$, with $\delta_i$ and $\delta_j$ of the same parity. The straight physical rectangle ending at their rungs has length $2(j-i)+\delta_j-\delta_i+2$. Its surplus $T$ over $2B_k$ is even and lies between $\epsilon B_k$ and $3\epsilon B_k$ for large $k$, since $i/B_k$ is small and both displacement errors have the specified bounds. The matching images of the endpoints occur in the same left-to-right order.

Only starts inside both endpoint intervals may be used. From the at least $\rho j$ starts in $[0,j]$, discard those at or to the left of $\max(i,i+\delta_i)$ and those whose block reaches or passes $\min(j,j+\delta_j)$. For large $k$ this loses at most $i+|\delta_i|+|\delta_j|+2H+3<\rho j/2$. The disjoint-block selection leaves at least $\rho j/[2(H+1)]>T$ occurrences. Every sufficiently large multiple of $\gcd(E)$ is a nonnegative sum of $E$, as shown by the elementary residue argument in the companion proof. Because every loss is positive, at most $T$ summands are needed. Use one prescribed inversion per chosen occurrence, with all other rail portions straight. Irrespective of their output swap parity, the two through paths are vertex-disjoint and close with the two endpoint rungs into one physical simple cycle of length $2B_k$. This contradicts dyadic-freeness of the limit and proves the finite-sequence theorem.

The stationary-limit argument is a written proof. It uses no claim that all finite permutations have tight displacements. A sequence of fixed-size blocks placed in an arbitrary permuted order can violate the tightness assumption.
