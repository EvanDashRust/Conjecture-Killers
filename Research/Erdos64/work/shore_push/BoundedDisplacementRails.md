# A dyadic cycle in a sufficiently long two-rail strip with bounded displacement

Let $K$ be fixed. There is an effective $N(K)$ such that the following finite simple physical graph contains a simple cycle of length $2^k$, $k\ge2$, whenever $L\ge N(K)$. Take disjoint unit-edge paths $a_0,\dots,a_L$ and $b_0,\dots,b_L$ and unit edges $a_i b_{\pi(i)}$, where $\pi$ is a permutation of $[0,L]\cap\mathbb Z$ with $|\pi(i)-i|\le K$. Any graph containing this strip as a subgraph has the same conclusion. The order is unrestricted, with no periodicity or stationarity assumption. The theorem requires the two physical rails and their bounded-displacement matching; their existence in a least counterexample is separate.

## Physical switches

An inversion $i<j$, $\pi(i)>\pi(j)$ permits a substitution on two initially straight, left-to-right rail paths. The path entering on top travels to $a_i$, takes its rung, then goes right from $b_{\pi(i)}$. The other travels to $b_{\pi(j)}$, crosses to $a_j$, and goes right on top. The two used top subpaths are disjoint, and the two bottom subpaths are disjoint. This saves exactly

$$d_{ij}=(j-i)+(\pi(i)-\pi(j))-2=e_j-e_i-2,\qquad e_i=i-\pi(i).$$

The paths swap their exiting rails. The two rungs and both omitted rail arcs also form a physical cycle of length $d_{ij}+4$. Thus when there is no square every loss is positive. On distinct column intervals containing all four feet of their respective switches, the two disjoint through paths can be concatenated regardless of the swap parity. With an endpoint rung on each side, their union is one simple cycle.

## The inversion-loss modulus

**Finite version.** For a permutation of a finite interval of at least two sites with no physical square, there is at least one inversion and the gcd of all inversion losses divides two. This part has no displacement bound.

**Bi-infinite version.** For a permutation of $\mathbb Z$ with bounded displacement whose strip has no squares or 16-cycles, the inversion losses are nonempty and have gcd 1 or 2.

Suppose all losses are divisible by some integer $g\ge3$. If there are no inversions, the permutation is increasing, hence an interval translation and gives a square. A decreasing triple is impossible: for its three inversions, $d_{ik}=d_{ij}+d_{jk}+2$. In the inversion graph, vertices are positions, and each edge is oriented from earlier to later in the domain. Every nonsingleton component has two roles. A top vertex has only outgoing edges, a bottom vertex only incoming edges; a vertex of both types would give a decreasing triple. The images of vertices of either one role increase in domain order.

A component is an interval both in its domain and in its image. An inversion $i<j$ includes every intermediate position $k$ in the same component, since $\pi(k)<\pi(i)$ or $\pi(k)>\pi(j)$. The same holds in inverse order for the image. Along each inversion $e_{\rm bottom}=e_{\rm top}+2\bmod g$. Connectedness makes $e$ constant modulo $g$ on each role in that component.

Two consecutive domain top sites in the component have images differing by $1\bmod g$ in increasing order. The difference cannot be one, since that would give a square. The at least $g$ intervening output sites must therefore all be bottom. They contain at least $g-1$ adjacent bottom pairs. Different original adjacent top pairs yield disjoint sets of these output pairs, even if the original pairs shared a top site. Conversely any adjacent bottom pair in the output produces at least $g-1$ adjacent top pairs in the domain, by the same argument on its two preimages. Iteration starting from a single adjacent pair produces at least $(g-1)^r$ pairs at step $r$. In the finite case this contradicts finiteness. In the bi-infinite case all resulting positions stay within distance $rK+1$ of the starting interval, also impossible. With roles reversed the same argument excludes adjacent bottom pairs in the domain and adjacent top pairs in the image. Thus the two roles alternate in both orders.

On a finite component, the first domain site is top and the first output site is bottom. Increasing bijections of each role's sites, which occupy alternate positions in both orders, send the first two domain sites to adjacent images in reversed order. This gives a square. The same enumeration from the finite end works on a half-infinite component (at a right end the roles reverse). With bounded displacement its output interval has a finite end on the same side. If there is a doubly infinite component, it is all of $\mathbb Z$. Alternation and increasing order on each role give translations on the two parities. After translating coordinates on the two rails we can take

$$\pi(2i)=2i+c,\qquad \pi(2i+1)=2i+1-c,\qquad c\ge1.$$

Indeed the two additive shifts have matching parity for a bijection, and the top shift is larger if there is an inversion. A common integer translation centers them at zero. For $c=1$ an adjacent inversion gives a square. For $c\ge2$ traverse the following physical subpaths in order, using a rung between successive rail subpaths and one last rung back to the start:

| Rail | Start | End | Edges on rail |
|---|---:|---:|---:|
| top | 0 | -6 | 6 |
| bottom | $c-6$ | $c-3$ | 3 |
| top | $2c-3$ | $2c-1$ | 2 |
| bottom | $c-1$ | $c$ | 1 |

The top intervals are disjoint because $2c-3\ge1$; the bottom intervals are disjoint by inspection. The indicated rungs are precisely the permutation edges. The cycle has length $6+3+2+1+4=16$. Finally, if all components are singletons there is a square as in the inversion-free case. This proves both versions.

## From the infinite obstruction to uniform finite windows

Encode a finite or bi-infinite permutation strip by $\delta_i=\pi(i)-i\in[-K,K]$. For a fixed $g\ge3$ the following simultaneous conditions have finite forbidden words of length at most $W=32(K+1)+1$.

- Two domain sites at distance at most $2K$ never have the same image, and each output index has a preimage among the $2K+1$ possible nearby sites.
- There is no physical four-cycle or 16-cycle. The columns visited by such a cycle span at most $16\max(1,K)$, since all steps change the column by at most $\max(1,K)$. A factor containing the sites and the rung letters suffices to detect it.
- Every inversion has loss divisible by $g$. Inversion feet in the domain differ by at most $2K$, so this is local as well.

These rules cannot hold on a bi-infinite word, by the preceding classification. The finite directed graph of length-$(W-1)$ contexts with allowed one-letter overlaps therefore has no directed cycle: repeating a cycle would give a bi-infinite valid word. A factor of length greater than $M=(2K+1)^W+W$ cannot meet all local rules wherever their complete windows lie inside the factor. This observation requires no enumeration at that scale. The case $K=0$ gives an immediate square.

Now take any factor of length $M+1$ of an actual finite square- and 16-cycle-free strip. Its available interior rule checks of injectivity and surjectivity hold since the ambient map is a permutation and is $K$-bounded. The gcd of the losses of inversions with both domain sites in the factor must be 1 or 2. Otherwise choose this gcd as $g$, or choose 3 if the menu is empty. The factor would meet all the forbidden-pattern rules, which is impossible. Each nonzero loss is at most $2K$ by its expression in terms of $e_i$. Surround each factor by $K$ unused columns at both ends to keep its actual bottom feet inside its block.

## Exact synchronization

Use disjoint blocks of $M+1+2K$ consecutive columns, each with a padded factor as above. Their inversion-loss menus are subsets of $[1,2K]$. Among any $n$ such blocks one menu occurs at least $n/2^{2K}$ times. For any such menu every sufficiently large multiple of its gcd is a nonnegative sum of its elements. For completeness, divide first by the gcd, fix one denomination $s$, and take residues modulo $s$. Nonnegative combinations attain every residue since a finite additive semigroup containing zero in a finite group is a subgroup. Increasing the representative by multiples of $s$ fills that residue above its representative. A uniform threshold is effective because there are finitely many menus here. A positive target $T$ in this range needs at most $T$ summands. With at least $T$ occurrences, the corresponding actual inversions can be chosen on separate blocks.

It remains to arrange an even surplus above a dyadic, not just an arbitrary integer. Put $H=M+1+2K$. Fix $0<\epsilon<1/(100H2^{2K})$ and a power of two $R>100/\epsilon$. Sample three indices $t_r=\lfloor(1+\epsilon)R^r\rfloor$ at three consecutive sufficiently large exponents $r$. Two, say $i=t_h,j=t_k$ with $h<k$, have the same displacement parity. Since $j-i>2K$, the endpoint rungs and the two straight rail paths give a simple rectangle of length $2(j-i)+\delta_j-\delta_i+2$. Its surplus over $D=2R^k$ is even and, for sufficiently large starting exponents, lies between $\epsilon R^k$ and $3\epsilon R^k$. Indeed $i\le(1+\epsilon)R^{k-1}$, the two roundings cost at most two and the displacement difference has magnitude at most $2K$. Between the endpoints on both rails there are at least $(j-i-2K-2)/H-1$ usable disjoint blocks. After selection of a repeated menu there are more occurrences than the surplus by the choice of $\epsilon$. The surplus exceeds the uniform representability threshold. Perform the associated switches, closing the two through paths with the original endpoint rungs. This gives a simple physical cycle of length exactly $D$.

All constants depend only on $K$. The initial sampling exponent may be chosen effectively, so choosing $L$ at least the largest of the three indices gives the claimed finite threshold. The proof uses no stochastic mixing or assumption about periodic input. These are written graph arguments.

The supporting finite check enumerates all square-free rail permutations of orders 2 through 10 and computes their inversion-loss gcds. At order 10 it finds 478,844 with gcd one and 462 with gcd two. It independently checks the 16 distinct vertices and every physical edge of the alternating-translation cycle for all integer shifts 2 through 256. [Checker](rail_inversion_checks.py) · [Exact counts](rail_inversion_checks.json)

    python work/shore_push/rail_inversion_checks.py --check work/shore_push/rail_inversion_checks.json
