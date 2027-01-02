# Local budgets for a small set of prices on one long geodesic

2 January 2027 UTC. This changes the scale of the [difference test](price_difference_seed.md). If the whole r-step test has at most \(r^\theta\) differences at bounded stretch, then most starting positions admit many fewer differences in **all** shorter scales under consideration. We can afford turns at the smaller end of a short branch, or [restart](ear_restart.md) inside a sufficiently long first ear. Only disjoint alterations of the original geodesic are summed.

## 1. Parameters and cap

Use the inputs and margins of [the bounded-stretch difference count](price_difference_seed.md#1-count-differences-on-each-window). Take fixed constants
\[
    2\le q\le4,\qquad
    \frac12\le\theta<1-\frac{q}{2(q+1)},\qquad
         \frac q{q+1}<\gamma<2(1-\theta).
\]
Take \(\epsilon>0\) sufficiently small that
\[
            0<\gamma+\theta-1+2\epsilon<1-\theta-2\epsilon,
                   \qquad \gamma+\theta-1+2\epsilon<\gamma/2 .
\]
Choose
\[
        \gamma+\theta-1+2\epsilon<\beta<1-\theta-2\epsilon,\quad
          \frac{\gamma+\theta-1+2\epsilon}{\gamma}<\sigma<1/2 .
\]
Write
\[
          k=\lfloor r^\theta\rfloor,\quad t=\lfloor r^\beta\rfloor,\quad
                       S=\lfloor r^\gamma\rfloor,\quad
          K=\lceil r^{\gamma+\theta-1+2\epsilon}\rceil .
\]
All subsequent claims take sufficiently large integer r. In particular \(t\ll S\), \(Kt=o(S)\), and \(kt=o(r)\). The number h of short rounds and all buffer and cap constants are fixed independently of r.

A root section P is a geodesic of length \((200A+1)r\) with central interval I of length r, where A is a sufficiently large fixed integer. We count lengths of simple paths with the same ends, changing only within distance \(20Ar\) of I, keeping all original sites beyond this neighborhood on the geodesic fixed. Require total price at most \(300Ar\). This allows all queries used below. A root is poor if the differences of these lengths have cardinality at most k. For a section of an even longer geodesic all changes must also miss its exterior. We always require that a change join back in the original order outside its supporting interval.

The choices of constants can be made in this order. Fix the parameters above, choose h as in [the branching conclusion](ear_power.md#2-the-short-rounds), choose the fixed depth \(h'\) in [the difference count](price_difference_seed.md#1-count-differences-on-each-window) at \((\sigma,q)\), then take for example \(A=10^{10}(1+h+h')^4\). If \(q>3\) in this auxiliary count use the same proof with \(1-\sigma+(h'-1)\nu>q\) there. Nothing in that count except the choice of the fixed depth uses the numerical maximum three.

## 2. Good starting positions simultaneously over scales

For \(m=S,2S,4S,\ldots\) up to the first value at least \(4r\), partition the sites of I into blocks of m successive sites with a possible short last block. At one such block J test **all** changes of P supported at distance at most \(Am\) from J using at most \(Am\) extra edges. In particular the path agrees with P outside the consecutive interval of P coordinates at distance at most \(Am\) from J, using unchanged flanks. Let \(V(m,J)\) be the set of increments. A site of I is regular if at each scale its block satisfies
\[
                |V(m,J)-V(m,J)|
                             \le 1+r^{\theta+\epsilon}m/r.       \tag{1}
\]

Only \(o(r)\) sites are irregular in a poor root, uniformly. Color the blocks cyclically with \(4A+10\) colors. Within one color the neighborhoods and their P intervals are disjoint by geodesicity. The total extra cost using all these changes is at most \(A(r+1+m)\le10Ar\), and all changes lie in the stated root neighborhood. Hence their independent increments add, as do their difference sets. Ordinary integer sumset addition shows that
\(\sum_J(|V(m,J)-V(m,J)|-1)\le k\)
in one color. From (1) the failed blocks at each scale cover \(O_A(r^{1-\epsilon})\) sites. Sum over \(O(\ln(2r))\) scales.

Start now at a regular position x. As in [the four cases](cheap_branches.md#1-the-test-at-an-internal-site) put \(D=r\) at every level. Always choose in case 1 a **shortest** B ear at this start among those of price at least t. It has length at most \(4r\). A price below S is called short for purposes of continuing the branch. Otherwise stop and use §3. At a later node the tested starts are, as before, the first \(t-1\) open sites of the latest ear. All bases thus grow through a single descending chain from x.

When a chain uses only short ears, the price tests of [the difference count](price_difference_seed.md#1-count-differences-on-each-window) can all use K in place of k at this node. In fact every queried terminal path changes P by edges from the at most h ears of price below S plus at most \(O_h(Kt)=o(S)\) short material. The powered rail constant multiplying \(Kt\) is absolute and fixed here. In particular the smaller-length requirement \(10^{20}(h+1)Kt\le S\) is met. A charge at scale \(S\) in (1) is below K.

For the support assertion, all added ears are within \(S+ht\) of x by their starting sites. The first-neighbor trees and the low graphs used in the queries are within \(O_h(t)\) of those sites or starts. All extra power records touch this same neighborhood. In particular no off-base addition on a remote untouched portion of P is being made. Any original P site reached by an alteration is correspondingly close in P coordinates by geodesicity. Unchanged parts of the long P need not be charged again at size S. In the [rail count](shared_cheap_full.md#2-paying-for-all-tips) the number of cutting levels on a long covering path is \(O_A(\ln(2r))\); this uses the actual original length. The count does not require that the P flanks have length \(O(S)\). The same observations apply to a first step using the initial path P alone.

## 3. Large first ears give poor geodesics at a new common radius

At a stop take one long ear E of length \(l\in[S,4r]\), starting at the current tested site. Take m the first of the tested scales at least l, so \(l\le m<2l\). Use [the protected middle of this ear](ear_restart.md#1-a-protected-geodesic-inside-the-ear). Put \(C'=40(h'+1)+1\), and
\[
                          s=\lfloor S/(10^5 C')\rfloor .
\]
In \(I_E=[\lceil l/8\rceil,\lfloor l/6\rfloor]\) take consecutive complete sections of length \(C's\) as in [the difference proof](price_difference_seed.md). There are at least \(c_{h'}l/S\) such sections. We claim that **some section is poor at the exponent \(\sigma\)**, meaning at most \(\lfloor s^\sigma\rfloor\) differences within the earlier buffered test.

Adjoin E to B and choose a true terminal path through the whole E as in [the marker argument](cheap_tree_count.md#1-a-fixed-amount-of-paid-material). The modifications to different sections work on this one terminal path. Their possible new sites are within \(10(h'+1)s\) of their central s steps and avoid B by (1) of the restart proof. They cannot meet E outside their own sections by its displacement estimate. The buffers and the geodesicity of \(I_E\) give disjoint altered supports. Even the sum of all the section caps is at most \(10^6(h'+1)^2l\), hence with the old ears and E the total **extra** edge count is below \(Am\). All new material lies within \(Am\) of the original x, and by geodesicity of P the modifications change nothing on its exterior flanks. This is a test within (1) at the block containing x.

If every section had more than \(\lfloor s^\sigma\rfloor\) differences, ordinary addition of independent difference sets would give at least
\[
              1+c_{h'}(l/S)\lfloor s^\sigma\rfloor
\]
differences there. This exceeds the right side of (1) since \(\gamma\sigma>\gamma+\theta-1+2\epsilon\). Thus the claimed poor section exists.

This argument measures only the ordinary amounts spent on actual paths. Net shortening elsewhere on the earlier base is not needed to pay for the new choices. A long ear through a late node may be much more expensive than every previous ear on its chain.
