# Directed terminal steps give an explicit detour bound at fixed circumference

The aim is to remove the dependence of numerical price control on **logical order**. A path orientation test for an individual band gives a bound using **logical circumference** M. It uses neither a numerical multiplicative detour constant nor a relative gap hypothesis.

## The path-order lemma

Let J be simple and 3-connected, with a distinguished edge \(xy\) contained in no proper three-edge cut, where proper means at least two sites on each side. On the sites other than x and y put the arc \(u\to v\) if **some** simple x-to-y path of \(J-xy\) traverses \(uv\) in this order. The paths certifying different arcs need not agree.

**Lemma.** This directed graph is strongly connected.

If it had more than one strongly connected component, choose a source component U in the acyclic graph of components. Give weight one to the edges of the cut of \(U\cup\{x\}\) and zero to the others. Every simple x-to-y path of \(J-xy\) has weight **exactly one**. Indeed no internal step from outside U into U is possible, and the initial and final vertices cannot be revisited. The [interior-link lemma](interior_weights.md) over the integers forces twice the weight of every edge disjoint from \(xy\) to vanish. But \(J-\{x,y\}\) is connected by 3-connectivity and has an edge from U to another component. This proves the lemma. This use needs only the zero-one case of the path-difference assertion. It avoids accumulating approximation errors through its inductive proof.

## The physical setting

Use one genuine [rigid opening](general_pole_geometry.md#physical-bodies-and-decomposition) below the one-defect minimum N. Write R for the restored simple 3-connected skeleton and \(st\) for the marker. The two terminal sites have logical degree three in R. All logical paths below use \(R-st\). On each slot e let \(d_e,p_e\) be the true minimum and maximum through prices. Bare ones have \(d_e=p_e=1\). Require every nonbare slot to supply an interval \([a,2a+1]\), including its real joins. Thus \(p_e\ge2d_e-1\) on every slot. Use the actual through extrema d and p of the body and let
\[
        q=p-2d,\qquad L=M^2,\qquad T=q+L ,
\]
where \(M\ge3\) bounds the logical circumference of this opening. The physical [three-edge detour](full_third.md) gives \(q\ge3\). For a proper body in a least failed derivation this already follows by the singleton test.

We claim
\[
 \begin{split}
     d_e&\le L(2L+3)T \quad\text{for every slot},\\
     p&\le [\,2L^2(2L+3)+1\,]\,(q+L).                            \tag{1}
 \end{split}
\]
This is useful in the small-q direction. In particular a physical transit much larger than any fixed polynomial in M cannot have small absolute surplus.

By 3-connectivity the opened graph is 2-connected. Each simple logical path has at most L edges, by the [path bound](exceptional_price_bound.md#a-low-realization-on-every-slot). For any simple logical s-to-t path P of j edges,
\[
              2\sum_{e\in P}d_e-j\le\sum_{e\in P}p_e\le p .
\]
The upper bound uses independent real substitutions. Consequently every such route has d-cost in \([d,d+T/2]\). Since each slot lies on some such route, separating its excess from the other \(j-1\) terms also gives \(p_e\le2d_e+T\).

Give a site v the potential \(g(v)\) equal to its shortest distance from s at weights \(d_e\). Whenever \(u\to v\) is a step of **any** simple s-to-t path,
\[
                  0\le d_{uv}+g(u)-g(v)\le T/2 .                 \tag{2}
\]
The nonnegative quantities telescope on that path to its cost minus d.

## Inside and between consecutive bands

Use [the band decomposition](clean_strands.md#decomposition-and-clean-pieces) at \(st\). The proper three-edge cuts containing \(st\) are nested and give consecutive connected bands of the nonterminals. Each band with the preceding and following shores contracted to local terminals, or keeping s or t at the two outer ends, has a simple 3-connected completion with the local marker on no proper three-edge cut. At every seam there are two real slots, with distinct ends on either neighboring band. Include also the two slots out of s and the two into t as end seams with one singleton side. These assertions include the case of just one band.

Every local terminal traversal in the band extends left to right to a global simple s-to-t path. Keep the two actual crossing slots indicated by the local traversal. Join their outer ends within the disjoint outside shores to the original terminals, using a trivial path at a singleton. Connectivity of each shore follows from the minimal edge cuts. Thus all arcs of the path-order lemma on the interior sites of this band obey (2).

Between any two sites of a band in either direction there is a simple directed path. Its underlying path has at most L edges. Each step drops g by at most T by (2). Hence the oscillation of g on a band is at most \(LT\). In particular
\[
 d_e\le (L+1)T,\qquad p_e\le(2L+3)T
\]
on every **internal** edge. For the two slots e and f at a seam, both are traversable left to right and the oscillations on the two sides give
\[
                             |d_e-d_f|\le(2L+1)T .               \tag{3}
\]

Suppose a seam slot satisfies \(d_e>L(2L+3)T=:C\). Both seam slots must be nonbare by (3), since \(L\ge9\). Each supplies a weak interval of excess one, and the width of the first exceeds C. On each adjacent band restore in full just its internal slots, keeping every site of the band. Between the two seam contacts on this side take the true path menu. The graph is connected, simple, dyadic-free and below N, since it is an actual subgraph of the body. Every through path projects simply and has at most L logical steps. Thus the maximum on this side is at most C.

For the lower bound on its excess there are at most four omitted logical incidences, two at each end of the band. All private internal sites are full. Each logical incidence kept at an anchor gives at least one actual incidence there. Since the two distinct contacts each lose one of the seam directions, exempting them as terminals leaves at most two units of [site deficit](site_deficit.md). This counts truncated deficit even at shared contacts of successive seams. Hence on that turn
\[
                           \max-2\min\ge-2 .
\]
For a singleton end s or t use the trivial menu of cost zero. No site-deficit assertion for coincident terminals is made.

The two turn menus and the two seam intervals can be used independently on one cycle. Indeed the opposite sides are disjoint, the two seam slots are private, and a common singleton is visited just once. The initial interval of width greater than C absorbs **both entire turn spans**, since each has maximum at most C. The sum has excess at least \(1+1-2-2=-2\) and minimum at least three. It contains a dyadic, impossible. This proves the first bound of (1). Now \(d\le LC\) and \(p=2d+q\), proving the second.

## A numerical slot estimate

Use the setting of a least failed [weak singleton](bounded_gap_singleton.md) and take M to bound the largest logical circumference of all the opened atoms. Every opening is rigid. Write \(d_f,p_f\) for an actual slot. Then
\[
                 p_f-2d_f\le M \quad\Longrightarrow\quad
                 p_f\le P_0=32M^9.                              \tag{4}
\]
For a nonbare slot with k bodies, let \(q_i\) be their true raw excesses, each at least three. Let j be the number of unit joins, \(j\le k+1\), including both possible leads. The slot excess equals \(\sum_i q_i-j\ge2k-1\). Therefore \(k\le(M+1)/2\le M\) and \(\sum_i q_i\le M+k+1\le 2M\). Apply (1) separately to each **immediate** constituent. With \(L=M^2\),
\[
 p_f\le M+1+[2L^2(2L+3)+1]M(L+2)\le32M^9 .
\]
There is no iteration of constants down the derivation. Bare slots meet (4) directly.

## Explicit polynomial control in the bounded-gap branch

Now also require the raw R-bounded-gap condition throughout the derivation, writing R in this paragraph for the integer ratio parameter. Choose the widest qualifying interval on every nonbare slot and let W be the maximum of one and these widths as in [effective pricing](effective_log_price.md). Then
\[
               W\le32000 R M^{10},\qquad
               \max L(X)\le 2^{179} R^{11} M^{108}.              \tag{5}
\]
The second statement also bounds every true slot maximum.

Indeed suppose \(W>1000RM P_0\) in the opening of a widest slot. Use as links all widths above \(W/(4R)\). On every other nonbare slot f the absorption step in [the width argument](bounded_gap_singleton.md#a-width-bound-on-the-whole-opened-atom) gives \(p_f-2d_f\le M\). This is the step **before** any quantitative use of a multiplicative detour margin. Thus all light slots have actual maximum at most \(P_0\) by (4), even though the chosen opening need not attain M. Restore them in full. The light turns on any simple projected circuit total at most \(MP_0\), since a simple physical lift using links projects through at most M edges of the opened logical graph. Every link has width greater than \(250MP_0\). The [whole-circuit lower comparison](whole_circuit_width.md) and overlapping longest lifts now contradict [component offsets](component_offsets.md), including its strict single-link version, exactly as in [the sum-below-a-cut proof](effective_log_price.md#a-bound-from-the-sum-below-a-cut-instead-of-the-number-of-bands). This proves the width bound.

Finally the [numerical clock estimate](effective_log_price.md#the-hierarchy-and-the-logarithm) uses \(T_0=M^2W\) directly, since its path-length input works with M. Formula (2) there gives a maximum at most \(2^{40}(4R)^2(M^2W)^9\). Using \(32000<2^{15}\) proves (5).

The point of (5) is to make the logarithmic price charge **numerical on the circumference scale**. This is the input to the finite label comparison.
