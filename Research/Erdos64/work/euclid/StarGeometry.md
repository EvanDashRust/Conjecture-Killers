# Which hub pairs must have divergent ratios?

2 January 2027 UTC. This strengthens [StarSpread](StarSpread.md) on exactly its physical and uniform inputs. In the small-slack low hull, all but at most **two** actual incident pairs must have divergent ratios. Neither the owner diameter nor the number of contacts is bounded in this inference.

## 1. A common larger normalization

Continue to write x for the hub, L for all other old contacts, m for the owner's least adjusted price, \(D=m-a\), B for the maximum adjusted excess off x, T for the least private arm minimum. Use the one tree with distances \(D_{yz}=m-\tau_{yz}\). Define
\[
       F=\max_{y\ne w\in L}\operatorname{dist}_{\rm tree}(x,[y,w])
        =\tfrac12\max_{y\ne w\in L}(D_{xy}+D_{xw}-D_{yw}),
                 \qquad S=\max(T,F).
\]
Here \(F\ge D/2\) by the pendant bound. Every fixed ratio bound on the following quantity is impossible in the stated large-D regime:
\[
                \boxed{\qquad
        \frac{\min_{z\in L}(P^Z_{xz}-d^Z_{xz})}{S}
                         \longrightarrow\infty.\qquad}         \tag{1}
\]

Indeed choose y,w attaining F. For \(|L|=2\) use the whole core A. Otherwise take **one** private y branch A as in StarSpread §4. Every internal mark v in A lies on a real proper y,w path in K. In the private branch use its through witness extended by one ordinary continuation from the branch joint to w, off the open branch and with no intervening labels. Each such path is within tree distance \(B/2\) of the y,w segment under the common nonexpanding map of [AccessTree §4](AccessTree.md#4-all-owners-on-the-same-tree). Thus every private x arm reaching one of the chosen marks has
\[
                          d_i\ge\max(T,F-B/2)\ge(1-c)S.
\]
In the last inequality use \(B\le cD,\ D\le2F\).

If a raw x,z spread were at most \(R S\), both spread bounds of StarSpread §2 would be at most \(R S\) with that same z. The displayed lower bound at the internal marks of this **particular** A gives ratio at most \(1+R/(1-c)\) for those arms. They give separation at least \(\gamma(1-c)S/2\) for large D as there. Because \(B\le2cS\), apply the proof of §§4–6 to this A with scale S and these fixed constants. It gives bounded damage and the same signed contradiction. This proves (1). We do not assert the improved arm lower bound for marks outside A.

## 2. Proper approach to any chosen label

For each \(z\in L\), in fact
\[
                      D_{xz}\le d^Z_{xz}\le D_{xz}+2T+B.        \tag{2}
\]
Choose a shortest private arm to its joint v with tree image \(v'\). Take any proper other-label path in K through v. If z is not an endpoint, approach its ordinary part from z through the connected ordinary K and stop at the first hit. Continue in the direction through v to a label b. If z was already an endpoint just use the original path from z. In each case the resulting z,b price is at most \(D_{zb}+B\), and its part after v has length at least the tree distance from \(v'\) to b. Thus the approach from z through v costs up to v at most
\[
                  D_{zb}+B-\operatorname{dist}(v',b)
                         \le \operatorname{dist}(z,v')+B
                         \le D_{xz}+T+B .
\]
The private arm costs T more, proving (2). This does not assert a triangle inequality for proper minima via an intervening old label.

For every fixed C the true ratios therefore diverge **uniformly on every** \(x,z\) with \(D_{xz}\le C S\). Equivalently at fixed R any remaining pairs with \(P^Z_{xz}\le R d^Z_{xz}\) must have \(D_{xz}/S\to\infty\) uniformly. The common prefix of two such tree segments from x has length at most F by definition. In particular those far segments separate early. These assertions still permit an unbounded number of long branches in an arbitrary tree.

## 3. Two possible exceptions in a low hull close to its minimum

Let the original two terminal poles be s,t at distance d, \(k=a-d\), and put \(h(u)=d_{F_a}(s,u)\). All old sites are on true routes through \(d+k\). For any distinct old u,v we have
\[
 m-d+|h(u)-h(v)|-2k\ \le\ D_{uv}\
                            \le m-d+|h(u)-h(v)|.                \tag{3}
\]
For \(h(u)\le h(v)\), any opposite approaches cost at least \(d-(h(v)-h(u))\). When \(h(v)-h(u)>k\), the true shortest s,u and v,t paths are disjoint. The former has h at most \(h(u)\), and the latter has h at least \(h(v)-k\) by the terminal price bound at v. They cost at most \(h(u)+d-h(v)+k\). For a difference at most k the general estimate \(\tau_{uv}\le a\) gives \(D_{uv}\ge D=m-d-k\), which suffices for the uniform loss of \(2k\) in (3). No uncrossing at zero cost is required.

Split L by \(h(z)\ge h(x)\) and \(h(z)<h(x)\). For y,w in one part put \(a_1=|h(y)-h(x)|\le a_2=|h(w)-h(x)|\). Use (3) with the uniform loss \(2k\). Then
\[
                     2F\ge m-d+2a_1-4k .
\]
It follows that \(D_{xy}\le m-d+a_1\le F+(m-d)/2+2k\le 2F+3k\). Here \(m-d=D+k\), \(D\le2F\). On each side at most one contact can therefore have \(D_{xz}>2F+3k\). Under \(k=O(S)\), at every fixed R all but at most two hub pairs have true ratio greater than R, for large D. The exceptional sites can be taken as the farthest in h on the two respective sides, with ties arbitrary. This uses one actual low graph for all contacts. In particular \(k=O(D)\) suffices, independently of \(m/D\) or the true through maximum in the low graph.

This last conclusion is about the simultaneous list of actual hub pairs. It does not give disjoint ordinary supports for their longest paths. When L consists of just two contacts on opposite sides it can be silent on ratio, while (1) still enforces divergent raw spread on both.
