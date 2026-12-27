# An explicit positive gap for the high-vertex fraction

## Result and scope

For a nonempty finite simple graph of minimum degree three and without a dyadic simple cycle, least first by order and then by edge count, write $h$ for the number of vertices of degree at least four. Then

$$
                    (3+2^{-10000000})h\le n.                         \tag{1}
$$

This very small absolute improvement on $3h\le n$ gives an explicit version of the qualitative gap in [DimerDensityGap.md](../../shore_push/DimerDensityGap.md). The proof is finite and uses an exact computer-assisted interval-cover lemma. The graph arguments are written mathematics. They do not require the analytic and infinitary inputs of that earlier note. A new projected graph late in the proof uses **global order minimality**. Thus the proof here uses stronger assumptions than just the four local and projection hypotheses of the earlier note.

The conclusion concerns vertex counts. It gives no positive lower bound for $h$ and leaves the cubic case open.

## 1. Two colors and a local length interval

Use $H$ for the high vertices and $L_i$ for the cubics with $i$ high neighbors. An edge within $H$ could be removed, contradicting edge minimality. A vertex in $L_3$ could be deleted, contradicting order minimality. On $H$, join each pair of high neighbors of an $L_2$ site by one edge of $Q$. There are no parallel edges by square exclusion. Cycles lift to simple cycles of twice the length via their private sites. Thus $Q$ is 2-degenerate by global order minimality, since $h<n$. The case $h=0$ already satisfies (1).

Set $a=|L_0|,\ x=2h-|L_2|$, and $\eta=\sum_{v\in H}(\deg v-4)$. The high incidence count gives

$$
        |L_1|=2x+\eta,\qquad \xi=n-3h=x+\eta+a.
$$

If two $L_2$ sites are adjacent, deleting them both forces a common high neighbor of degree four to prevent a smaller counterexample. There can be just one common high neighbor by square exclusion. Call the pair of sites a dimer and the common neighbor its apex. The two edges of $Q$ furnished by a dimer form a pair at their apex.

Discard edges coming from sites outside dimers, at most $2|L_1|+3a$ by counting their cubic neighbors. Delete the vertices of $H$ with degree above four at cost at most $5\eta$ edges. The remaining graph has $N$ vertices and $m$ edges, with $h-N\le\eta$ and
$$
        2N-m\le x+2|L_1|+3a+5\eta\le7\xi.
$$
Orient forward in a degeneracy order, obtaining outdegrees at most two. Since degrees are at most four, each vertex's excess of indegree over two is bounded by its outdegree deficit from two. Delete at most $7\xi$ more edges to cap indegrees at two. Let $K$ be the graph with these remaining arcs. Even if an edge lost its mate, both physical sites of its dimer remain available.

Split arcs into two matchings between tail copies and head copies by alternating colors on paths and even cycles in that bipartite graph. Each color gives directed paths including singletons because the orientation is acyclic. Call the red paths rails and the blue arcs links. Write $r,b$ for the respective numbers of red and blue paths. In particular $b$ counts vertices without an outgoing link. Then
$$
                  d=r+b=2N-|E(K)|\le14\xi.                        \tag{2}
$$
On the same rail every link goes forward.

Consider a simple undirected cycle of $K$ with $k$ edges, and let $s$ count dimers for which both edges occur. Each such pair occurs successively through its apex. In a physical lift the portion through the apex can be shortened by one via the true edge joining the two cubic sites. Each singly used pair permits lengthening by one by going from its apex to the unused site and then to the used site, or in reverse. Even if an apex has several pairs, the cycle uses just two incident edges there. The length changes use disjoint sets of cubic sites, and a removed apex is incident to no other cycle edges. Consequently **all** integer lengths from $L$ to $U$ occur in simple physical cycles, where
$$
 L=2k-s,\quad U=3k-2s,\quad U-L\ge k/2,\quad U\ge 4L/3,\quad U\ge2k.
                                                                    \tag{3}
$$
Here $s\le k/2$. The interval contains no power of two. In particular $K$ has no square.

On a rail $v_0,v_1,\ldots$ put $\tau_i=1$ if the two rail edges at $v_i$ form a dimer pair and zero otherwise, including at ends. Give $v_j$ coordinate $z_j=\sum_{i<j}(2-\tau_i)$. The cost of a rail segment from $v_i$ to $v_j,\ i<j$, taking twice its number of edges minus the paired turns at its interior vertices, is $z_j-z_i+\tau_i$.

## 2. A one-dimensional packing estimate

Suppose $S$ is a finite nonempty integer set of diameter $D$. For every positive difference $t$ suppose there is an integer $j\ge0$ with
$$
                    2^j-6<t\le\tfrac32 2^j.                        \tag{4}
$$
Then
$$
             |S|\le769\max(1,D)^p,\qquad p=\tfrac12-\tfrac1{400}.
                                                                    \tag{5}
$$

Use induction on $D$. For $D<769$ count integers. Otherwise translate the minimum to zero and choose $j$ in (4) for $D$. Then $j\ge10$ and $u=2^j/128\ge8$. Call cell $i$ occupied if $[iu,(i+1)u)$ meets $S$. The last cell $m_0=\lfloor D/u\rfloor$ lies between 127 and 192.

A necessary test for a cell $i$ is that $[i,i+1]$ meets some $[\alpha,3\alpha/2]$ for $\alpha=1,2,4,\ldots,128$. For two occupied cells at index difference $l$, the same test holds with $[l-1,l+1]$. Indeed for a positive difference the normalized value belongs to $(\alpha-6/u,3\alpha/2]$ for a dyadic $\alpha$. No $\alpha>128$ can occur. For $\alpha\ge1$ an integral upper cell bound exceeds $\alpha-1$, hence is at least $\alpha$. For $\alpha<1$ or difference zero use the test with 1. Moreover the diameter of points in $w\ge1$ consecutive cells is at most $u c(w)$, where
$$
             c(w)=\min(w,\,\tfrac32\,2^{\lfloor\log_2 w\rfloor}).
$$
In fact the same upper-bound argument forces $\alpha\le w$ for the diameter.

**Finite cover calculation.** For each last cell $m_0$ in this range and any set passing the tests and containing $0,m_0$, partition the occupied cells in order into groups, with $w$ the width in cells of each group including gaps. A partition exists with
$$
        c(w)\le96\text{ for each group},\qquad
        \sum \sqrt{c(w)}\le(98/100)\sqrt{m_0}.                     \tag{6}
$$
[check_dimer_cover.py](check_dimer_cover.py) checks this using integer arithmetic. Run with Python 3.10 or later. The [receipt](check_dimer_cover.txt) records 44,658 search nodes. For clarity the exhaustive logic is as follows.

* Start with the cells passing the first test and compatible with $m_0$, requiring $0,m_0$. The first test implies compatibility with zero.
* For the full current possible set find the cheapest prefix partition by trying each possible start of its final group and using previously computed prefix costs. Charge a group $\lceil10^8\sqrt{c(w)}\rceil$, or $10^{12}$ for $c(w)>96$. Accept when the sum is at most $\lfloor98000000\sqrt{m_0}\rfloor$. Both roundings are exact via integer square root. Acceptance covers all subsets by restricting groups and dropping empty ones, since $c$ is nondecreasing.
* Otherwise branch on one optional cell. Either exclude it or require it and remove all cells incompatible with it. A failing set of required cells stops the program with an error. The pivot heuristic changes only search order.

Each child group has diameter at most $96u<D$. Apply induction group by group, using $u c(w)\ge1$. The ratio of the resulting bound to the target in (5) is at most
$$
 \sum(c(w)/m_0)^p
 \le 192^{1/400}\,(98/100)
 \le(1+8/400)(98/100)<1.
$$
For the last step use $192<2^8$ and convexity of $2^x$ on $[0,1]$. This proves (5).

## 3. Links between disjoint rail intervals

For two disjoint intervals of rails, possibly on the same rail, each of at most $M$ vertices, the number of links from the first to the second is at most
$$
                       2^{22}M^{1-1/200}.                        \tag{7}
$$
Any two such links have distinct tails and distinct heads. Their two rail segments and the links form a simple cycle in $K$. Let $t$ be the sum of the two coordinate distances on the rails. The segment formula and the at most four boundary turns give $t\le L\le t+6$, counting the two links at cost four before turns. Since $2^j<L\le U<2^{j+1}$ for some $j\ge0$, (3) gives (4) for $t$.

Order the links by tail coordinate. In an increasing subsequence of head coordinates use the sums of the two coordinates. In a decreasing subsequence use tail minus head coordinate. In either case the numbers strictly increase and all their differences are the corresponding values of $t$. Their diameter is at most $4M$, so each such subsequence has length at most $769(4M)^p$. The ranks given by longest increasing and decreasing subsequences ending at each link form distinct pairs. The link count is thus at most $769^2(4M)^{2p}$, proving (7).

## 4. A rail with few external links

Write $\ell$ for the number of links between different rails. A link within a rail is a chord, of span the difference of its two vertex indices. Set $R=2^{12000}$. We show
$$
                      N\le B(d+\ell),\qquad B=2^{12020}.           \tag{8}
$$

### Long chords

A chord of span $m\ge R$ starting at index $i$ has start interval $[i,i+m)$ in index units. Call it terminal if no chord starting in this interval has span greater than $2m$.

In a terminal interval, every chord starting there has both ends in $[i,i+3m]$. Divide these available indices into at most 1000 consecutive blocks, each of at most $\lfloor m/200\rfloor$ vertices. Any chord of span at least $m/100$ joins different blocks. By (7) applied per ordered pair of blocks the number of such starts is at most
$$
              2^{42}m^{1-1/200}\le m/2^{18}.
$$
We claim that at least $m/100$ starts in the interval have missing or external outgoing link. Otherwise fewer than $m/50$ starts are bad, meaning missing, external, or span at least $m/100$.

A good start has chord span at least two by simplicity. Span three and two consecutive starts of span two are both forbidden by square exclusion. Build an increasing path from $i$ to $j=i+m$. While the current index $v$ has $j-v>m/100+2$, use the following rules.

* At a bad start take one red step and charge that bad start.
* At a good start of span at least four take its chord.
* At a good start of span two with $v+1$ good, take a red step then the chord at $v+1$, of span at least four.
* At a good start of span two with $v+1$ bad, take the chord at $v$ and charge the bad start $v+1$.

All advances stay within the prescribed segment. Finish on the rail. The charges are distinct. Uncharged advances before the final suffix use at most $2/5$ as many edges as the distance advanced. Thus the path closed by the original chord gives a simple cycle of order at most
$$
            2m/5+m/50+m/100+2+1\le 0.45m.
$$

Start instead with the full rail segment closed by the original chord. Successively apply the shortcut chords of the constructed path, in order. The replaced red segments have disjoint interiors and no other shortcut endpoint inside them. Every cycle stays simple, the closing chord is retained, and for each shortcut of span $a'<m/100$ the change in $L$ is at most $2(a'-1)+a'+1\le 3m/100+1$. Only the two ends and removed vertices can change paired turns.

Choose a dyadic $D_0\in[m,2m]$. Initially $U\ge2m$ and finally $L\le0.9m$. At the first cycle with $L\le D_0$, if it is initial then $U\ge D_0$. Otherwise the preceding cycle has order at least $m/2$, so the current order is at least $0.49m$. By (3) the width exceeds the change in $L$, giving $U\ge D_0$ again. This contradiction proves the claimed $m/100$ lower bound.

From any long start follow a chord starting within its start interval of more than twice its span when available. This process terminates at a terminal chord, and forward movement to its start is less than its span by the geometric sum. On each rail select disjoint terminal intervals greedily in decreasing order of span. Every terminal interval meets a selected one at least as long. All long starts assigned in this way to a selected interval $[j,j+M)$ lie in $[j-2M,j+2M)$. The selected lengths sum to at most $100(b+\ell)$, by the lower bound just proved. There are at most $400(b+\ell)$ long starts in total.

### Runs of bounded spans

At most $401(b+\ell)$ vertices lack an outgoing chord of span less than $R$. A run of $64R$ consecutive vertices having such chords is impossible. To see this, start two paths at the first two vertices of the run, reserving the red edge joining them. At each step advance the earlier tip by one red edge unless it would meet the other tip. In that case use the outgoing chord, passing the other tip. Every previously used vertex except the tips is strictly behind the earlier tip. Thus the paths remain disjoint, and tip separation stays at most $R$. The earlier tip index increases by exactly one per step, so both tips stay within the run through $32R$ steps.

After $q\ge2$ steps, both paths have advanced. Join the tips by the intervening rail segment, whose interior is unused. Together with the reserved red edge this gives a simple cycle of order $k=q+1+\text{tip separation}$. At $q=2$, $L\le 2R+6$. At $q=32R$, $L\ge 3k/2>32R$. The change in $L$ at each step is at most $4R+6$. Indeed the order changes by at most $R+1$, and paired turns can change only on the two old and new closing segments including tips, at most $2R+4$ vertices. Immediately before the first crossing above the dyadic $32R$ we have
$$
                  32R-4R-6\le L\le32R\le4L/3\le U,
$$
contradicting (3). Splitting the rails into runs gives $N\le64R(r+401(b+\ell))$, proving (8).

## 5. A projection through external links

Choose powers of two
$$
  \delta=1/(2B),\quad J=2^{16},\quad P=2^{24128},
  \quad W=2^{9750000}.
$$
We prove $N\le PWd$. Suppose otherwise. By (8), $\ell\ge\delta N$.

Use the rail coordinates of Section 1 to divide each rail into half-open bins of width $W$ starting at zero, and into chunks of $P$ consecutive bins, padding the last chunk if needed. Count only nonempty bins as possible vertices. Each bin has at most $W$ vertices. There are at most $2N/W+r\le3N/W$ nonempty bins, and at most $2N/(PW)+r\le3N/(PW)$ chunks. This follows by applying the coordinate span bound separately at each width.

Call a bin heavy if it contains at least $\delta W/8$ starts of external links. The remaining bins account for at most $3\delta N/8$ such links, so there are at least $\delta N/(2W)$ heavy bins. There are at least $\delta N/(4PW)$ chunks with at least $\delta P/12$ heavy bins, since chunks below that threshold account for at most $\delta N/(4W)$ heavy bins.

In each such chunk there are two heavy bins at index difference $l$ with
$$
              3\cdot 2^{j-2}< l\le 2^j-4
$$
for some $2\le j\le J$. Otherwise, for any positive index difference $l$ of heavy bins take the smallest $j\ge2$ with $l\le2^j-4$. It is at most $24129\le J$, and necessarily at least three. We have $2^{j-1}-4<l\le3\cdot2^{j-2}$, satisfying (4). By (5) the number of heavy bins is then at most $769P^p<\delta P/12$, since $P^{1/2}=2^{12064}$.

Take one such pair per chunk and keep the most frequent $j$. We obtain at least $\delta N/(4JPW)$ distinct source chunks with a common $D=2^jW$ and one pair in each. Any choice of vertices from a pair has coordinate difference $t$ in $[3D/4,D-3W]$, using the strict integer lower bound on $l$.

Put $\theta=\delta/(1024JP)$. By (7) each heavy bin sends links to at least
$$
           \frac{\delta W^{1/200}}{2^{25}}\ \ge\ 4/\theta
$$
distinct bins outside its rail. For the numerical inequality, $9750000/200>24128+2\cdot12021+25+2+10+16$.

Preselect every nonempty bin independently with probability $\theta$. A heavy source bin has no preselected external destination with probability at most $(1-\theta)^{4/\theta}\le e^{-4}<1/4$. Hence each source pair obtains two destinations with probability at least $1/2$. For successful pairs fix one such external link from each bin, using any fixed ordering to resolve choices.

Independently color the rails primary or secondary with equal probability. Keep a successful pair when its source rail is secondary and both destination rails are primary. This has conditional probability at least $1/8$, since destinations are outside the source rail and may lie on the same rail as one another. Use preselected bins on primary rails as vertices of a projected multigraph. Each kept pair makes an edge between the two chosen destination bins, via its two links and the red segment between their starts in the source chunk.

The expected number of projected edges is at least $\delta N/(64JPW)$, greater than twice the expected number of vertices, which is at most $3\theta N/W$ before doubling. Some realization has more than twice as many edges as vertices. A loop or parallel pair supplies a cycle of order 1 or 2 in this multigraph convention. In the simple case, degree-at-most-two peeling leaves a nonempty subgraph of minimum degree three, since otherwise the edge count is at most twice the vertex count. It has at most $N<n$ vertices and therefore a simple dyadic cycle by global order minimality. In all cases we have a projected cycle with dyadic order $k$.

The cycle gives a **simple cycle in $K$**. Each edge uses its own source chunk, and those red segments are on secondary rails. Inside each visited primary bin use the red segment between its two incidences. These segments lie in disjoint bins and the incidences are distinct by the blue matching on heads. The sources of all used links are distinct as well. This argument includes the loop and parallel cases.

For a source segment with coordinate difference $t$, the cost before boundary turns is in $[t,t+1]$. Primary segments have at most $W$ edges apiece and nonnegative cost before boundary turns. Two links per projected edge contribute four, paying for at most four boundary turns per edge. Thus **for the whole cycle** the quantities in (3) satisfy
$$
     \tfrac34 Dk\ \le\ \sum t\ \le\ L
     \le\ \sum(t+1+4+2W)\ \le\ Dk,\qquad U\ge4L/3\ge Dk.
$$
The outer estimates use $3D/4\le t\le D-3W$ and $W\ge5$. Since $Dk$ is a power of two, (3) contradicts physical dyadic avoidance. This proves $N\le PWd$. Finally
$$
                 h\le N+\eta\le(14PW+1)\xi\le 2^{10000000}\xi,
$$
which is equivalent to (1).

## Verification boundary

The finite cover is the only computer-assisted step. All other estimates are derived directly above. The proof does not assert that a variable-length expansion always multiplies cycle lengths by a fixed factor. Each selected cycle has an interval of attainable lengths, and the projection bounds put the prescribed power of two in that interval. The quantitative constant is deliberately loose. The projected pair construction uses very wide bins to exploit the small exponent saving in (7).

As a separate check, `bash check_dimer_arithmetic.sh` replays eight auxiliary arithmetic lemmas in Lean 4 with Std. These cover incidence and deletion counts, the length inequalities, the two crossing arguments, the projected cycle estimate and several numerical inequalities. The [Lean receipt](check_dimer_arithmetic.txt) lists axiom dependencies. This script does not formalize the graph constructions or interval search.
