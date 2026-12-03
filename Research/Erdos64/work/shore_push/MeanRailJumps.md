# Two rails with bounded mean forward jumps and tight inverse jumps

Let finite strips consist of two disjoint unit paths on $0,\ldots,L$ and the matching rungs $a_i b_{\pi(i)}$. Suppose the strip sizes tend to infinity. Write $J(i)=|\pi(i+1)-\pi(i)|$ for $0\le i<L$ and $J'(i)=|\pi^{-1}(i+1)-\pi^{-1}(i)|$. If the means of $J$ stay bounded and the empirical distributions of $J'$ have uniformly vanishing tails, then all sufficiently long members contain a vertex-simple dyadic cycle. One may exchange the roles of the two rails. Bounded means in both directions imply the assumptions. A fixed numerical bound and fixed vanishing tail envelope give a uniform (here nonnumerical) length threshold.

These conditions concern jumps between consecutive rail sites, distinct from a bound on $|\pi(i)-i|$. A cyclic translation by half an interval has unbounded typical displacement and bounded mean jumps in both directions. The proof below uses the physical switches and the loss classification from the earlier arguments. [Inversion switches](BoundedDisplacementRails.md) · [Stationary mass transport and dyadic endpoints](TightDisplacementRails.md)

## Root each rail at the two ends of a matching edge

Suppose an unbounded dyadic-free sequence exists. Extend the finite permutation to $\mathbb Z$ by the identity off its interval. For a uniformly chosen original top site $I$, use $I$ as the top origin and $\pi(I)$ as the bottom origin. Record

$$\sigma(x)=\pi(I+x)-\pi(I),\qquad \sigma^{-1}(y)=\pi^{-1}(\pi(I)+y)-I.$$

For each fixed $x$, the forward variable is tight. With probability tending to one its finite interval crosses no end. There it is bounded in absolute value by the sum of $|x|$ nearby forward jumps, each of which has a tight distribution under the shifted uniform index. For each fixed $y$ the inverse variable is tight by the identical telescoping argument using inverse jumps, since $\pi(I)$ is uniform on the bottom interval. Joint tightness on the countable forward/inverse array and a subsequential limit follow by the summable-coordinate bounds of the stationary-displacement proof. The finite cylinder implications $\sigma(x)=y\Rightarrow\sigma^{-1}(y)=x$ and the converse give a full bijection fixing zero in the limit. A fixed candidate finite physical cycle lies in the original two paths with probability tending to one for a bounded set of offsets: each root separately is uniform and the number of coordinates is fixed. No dyadic simple cycles occur almost surely.

The limit law is invariant under the top re-rooting action

$$\Theta_u\sigma(x)=\sigma(u+x)-\sigma(u).$$

This corresponds exactly to changing $I$ to $I+u$ in the extended bijection. Uniform averages over two shifted intervals differ by at most $2|u|/(L+1)$ times the test-function norm. For passage to the limit, $\Theta_u$ is continuous on the space of bijections with pointwise forward and inverse convergence: near a fixed sample its entry $\sigma(u)$ has stabilized, so every finite set of re-rooted forward or inverse entries requires only finitely many original entries. Equivalently one can truncate the tight $\sigma(u)$ first. The expected absolute forward step $|\sigma(1)|$ in the limit is finite. The original forward jumps have bounded mean and the sole possible step crossing the upper end contributes at most one more to their mean over roots. Apply this uniform bound first to every truncation of $|\sigma(1)|$.

## Orientation and reach of a physical switch

Let $f(\sigma)=\sigma(1)$. Since $\sigma(0)=0$, increments telescope as $\sigma(n)=\sum_{j=0}^{n-1} f(\Theta_j\sigma)$ for $n>0$. The pointwise ergodic theorem in the forward and backward directions gives the same finite invariant limit $\mu$ of $\sigma(n)/n$ as $n\to\pm\infty$. Its absolute value equals one. Indeed if $|\mu|<1$, the distinct images of $[-n,n]$ eventually fit in an interval containing fewer than $2n+1$ sites. If $|\mu|>1$, all sites of absolute value at least $n$ eventually map outside $[-(|\mu|-\epsilon)n,(|\mu|-\epsilon)n]$ for a fixed $|\mu|-\epsilon>1$, contradicting surjectivity. Reflect the bottom coordinate on the invariant negative-slope event. The physical strip is unchanged up to isomorphism and the reflected law is invariant under the same re-rooting action. Henceforth $\sigma(n)=n+o(|n|)$ in both directions almost surely.

The stationary inversion-loss classification still holds. For a covariant transport $m(i,v)$ from top sites to bottom sites, substitute $v=\sigma(j)$ to obtain a transport $M(i,j)=m(i,\sigma(j))$ on the top index line. Under $\Theta_u$ the two top indices shift together, and the bottom output origin shifts by $\sigma(u)$, so this transport has ordinary stationarity. Consequently the expected total from top zero equals the expected total into bottom zero, also on any invariant conditioning event. Apply the two transports between consecutive top-role and bottom-role pairs in the inversion proof. They imply almost sure absence of any global inversion loss divisor $g\ge3$, using the same component and 16-cycle argument. Thus some finite list of positive inversion losses has gcd one or two almost surely. [Stationary classification](TightDisplacementRails.md)

Choose a concrete pattern with positive probability at the root that realizes such a finite list. All top feet of the pattern lie within $H$ of the top root, and all bottom feet within $H$ of its matching bottom root, for some finite $H$. The two roots now move separately. To keep repeated switch boxes in the **same order on both rails**, use the following further condition at a pattern start $x$. Because of the two directional drift limits, there is a finite $C_x$ such that

$$y\ge x+C_x\ \Longrightarrow\ \sigma(y)>\sigma(x)+2H,\qquad
y\le x-C_x\ \Longrightarrow\ \sigma(y)<\sigma(x)-2H.$$

At $x=0$ this holds almost surely for some finite $C_0$. Choose a deterministic $C>2H+1$ such that the event consisting of the chosen pattern and $C_0\le C$ still has positive probability. This is a measurable event, even though it includes inequalities about far sites. Its translates under $\Theta_x$ are exactly the corresponding good starts at $x$. Birkhoff gives a positive-probability set of environments with at least $\rho n$ good starts in $[0,n]$ for all sufficiently large $n$, for some $\rho>0$.

## Closing a simple dyadic cycle

Use $\epsilon<\rho/(100(C+1))$ and a power of two $R$ larger than both $100/\epsilon$ and $100/\rho$. Among three sufficiently large sites $t_r=\lfloor(1+\epsilon)R^r\rfloor$ at consecutive exponents, choose $i=t_h<j=t_k$ for which $\sigma(i)-i$ and $\sigma(j)-j$ have equal parity. Since $\sigma(t)=t+o(t)$, the rectangle ending at these two physical rungs has an even surplus over $2R^k$ lying between $\epsilon R^k$ and $3\epsilon R^k$. The two rungs occur in increasing order on both rails.

Take good starts more than $C$ after $i$ and before $j-C$. There are at least $\rho j/2$ for sufficiently large indices because $i/j$ is small. Greedily keeping starts more than $C$ apart gives at least $\rho j/(2(C+1))$ disjoint representatives. Their top intervals are disjoint. By the defining two-sided reach condition, their bottom intervals are disjoint and appear in exactly the same order. The same condition, applied at each representative with $y=i,j$, places both bottom endpoints outside its box with the correct orientation. Thus they really are available as sequential switches on this rectangle.

The representatives outnumber the surplus and each supplies the same finite loss menu of gcd one or two. The finite-coin argument realizes the exact sufficiently large even surplus using at most that many switches. Two disjoint through paths and the two endpoint rungs give a single simple cycle of length $2R^k$, a contradiction.

This is a written argument. It allows arbitrary order consistent with its jump hypotheses. It leaves permutations with escaping inverse local coordinates or uncontrolled mean forward jumps unresolved.
