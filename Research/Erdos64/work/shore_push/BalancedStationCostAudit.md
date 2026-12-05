# Exact dyadic arithmetic for paired branch stations

Assume that in an embedded model any directed simple tour on distinct station labels has a physical baseline of length $B=\sum c_{ij}$, with the sum over its directed steps. Each $c_{ij}$ is an integer in $[\ell,CK\ell]$. The physical station at $i$ consists of separate tips $L_i,R_i$ with a fixed central path. A step from $i$ to $j$ uses the path from $R_i$ to $L_j$. Its cost may include the exit turn at $R_i$, the arrival turn at $L_j$ and a consistently assigned central cost. This requires independent physical turns at the two tips and vertex-disjoint interiors of all simultaneously used routes. The statement below is conditional on this additivity, simplicity and the specified full adjustment interval.

## Multiplicative supply

Suppose every physical tour with even $B$ realizes every even length from $B$ through $(1+\delta)B-E$, with $0<\delta\le1$ and a uniform endpoint loss $E\ge0$. Split the available station labels into two sets of size $t$. For each cross pair $(i,j)$ record the parity and the geometric bin (ratio $1+\eta$) of each ordered cost $c_{ij}$ and $c_{ji}$. Here $0<\eta<\delta$. This gives at most

$$
q=4\bigl(1+\lceil\log_{1+\eta}(CK)\rceil\bigr)^2
$$

colors. If $t\ge 2s(2q)^s$ and $s\ge2$, some color contains a $K_{s,s}$. For instance, its color class has density at least $1/q$. Counting the $s$-subsets of left neighbors of right vertices, convexity and the degree average give at least $t\binom{\lfloor t/q\rfloor}{s}$ such incidences. The hypotheses give a ratio to $\binom ts$ of at least $t(2q)^{-s}\ge s$, hence some $s$ left sites have $s$ common right neighbors.

Let $u$ be the sum of the two lower bin endpoints for this color. A directed tour alternating between $j$ distinct labels of each color side has

$$
ju\le B\le (1+\eta)ju.
$$

If $j$ is even then $B$ is even: there are exactly $j$ steps in each direction between the color classes. Let $D$ be the largest power of two at most $(1+\eta)su$. Every even $j$ in

$$
\left[\frac{D+E}{(1+\delta)u},\,\frac{D}{(1+\eta)u}\right]
$$

is usable. The right endpoint is at most $s$, and the interval length is greater than

$$
\frac{s(\delta-\eta)}{2(1+\delta)}-\frac{E}{(1+\delta)u}.
$$

Taking $s$ to make this greater than two, and large enough for a positive even $j$ and $D\ge4$, gives the physical dyadic. In particular a bounded $E/\ell$ and a fixed $\delta$ permit $t$ polynomial in $\log(2K)$, with constants depending on $\delta$ and $E/\ell$.

## Additive supply

If the upward step-two interval has width $\gamma j\ell-E$ on a tour with $j$ labels (now $j$ counts all labels), a separate bound of order $(1+1/\gamma)CK+E/(\gamma\ell)+1$ on the total number $t$ of stations suffices.

Write $p_{ij}$ for the directed arc parity. If there are distinct $u,x,v$ with $p_{uv}\ne p_{ux}+p_{xv}$ modulo two, reserve these three labels. The edge $u\to v$ will appear in every unadjusted tour. Use it or $u\to x\to v$ to fix the baseline parity, changing the reserved contribution by at most $2CK\ell$. If there is no such triple, every directed tour is already even. Indeed $p_{ij}=p_{ir}+p_{rj}$ for a root $r$ and $i,j$ outside it. For any $k\ne r$, choose distinct $i,j$ outside $\{r,k\}$ and compare this formula with $p_{ij}=p_{ik}+p_{kj}$ to get $p_{rk}=p_{kr}$. Thus all arc parities are sums of the two terminal labels. In this case simply reserve any two labels $u,v$.

List the remaining $t-2$ or $t-3$ labels in arbitrary order and write $\Sigma$ for the sum of the consecutive directed arc costs. It is at least $(t-4)\ell$. Partition as many labels as possible into eight disjoint contiguous blocks of equal size, discarding at most seven labels for this initial choice only. The cheapest block has internal sum at most $\Sigma/8$ and has at least $t/10$ labels for $t\ge55$. Close it by the edges $u\to v$, $v\to\mathrm{first}$, and $\mathrm{last}\to u$, using the parity correction if needed. The resulting even baseline is at most $\Sigma/8+4CK\ell$.

Extend the selected block by one neighboring label at a time, as a contiguous interval in the original list, until it fills the entire list. Apply the same parity correction independently at each stage. Each extension replaces one connecting edge by two and can change the reserved route. Hence successive even baselines differ in absolute value by at most $4CK\ell$, while the final baseline is at least $\Sigma$. If, for example, $t\ge100CK+55$, the initial baseline lies below half the final one. Take the largest dyadic at most the final baseline. At its first upward crossing, the preceding even baseline has deficit at most $4CK\ell$. All tours have at least $t/10$ labels, so $\gamma t\ell/10-E\ge4CK\ell$ suffices. No monotonicity of the changing baseline or geometric cost bins are needed.

The order of the dependence on $K$ here cannot be replaced by a polylogarithm for fixed $\gamma$. As a control on the numerical hypotheses, take $\ell=1$, every $c_{ij}=2^r+1$, and grant exactly the interval of width $\gamma j$ above the baseline on $j$ labels. When $(1+\gamma)t<2^r$, every such interval lies strictly between successive multiples of $2^r$ and misses every dyadic. This numeric control does not purport to realize the cost data in a physical graph.

Neither calculation constructs the physical ports, certifies their full intervals or rules out overlaps among candidate lift paths. These are separate graph-level hypotheses. This is a written arithmetic and selection argument.
