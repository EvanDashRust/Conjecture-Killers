# Random deletions and the four-edge budget

**Written finite reduction.** The target is \(15e\le28n\) at the unrestricted order-and-size minimum. This uses the actual physical graph and avoids suppressing a high-arity star more than once on a cycle. The aggregate identity, comparison rule and pentagon argument below are independent of the large tree certificates on the Eastern Front.

## The four accounts

Assume a counterexample exists. Minimize \(n\) first and \(e\) second among all nonempty finite simple graphs of minimum degree at least three with no dyadic simple cycle. The graph is connected. The high vertices (degree at least four) form an independent set by edge deletion. No cubic vertex sees three highs, by vertex deletion. If there are no highs the density comparison is immediate. Otherwise write \(h\) for their number and \(L_j\) for cubic vertices having \(j\) high neighbors, so \(j=0,1,2\).

Use the grouping of [WholeComponents](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/WholeComponents.md). Assign each component of the cubic graph to a high vertex with at most two contacts outside it. This exists by deleting that component. A high vertex can own at most two components, since in each it needs at least its degree minus two contacts. A double has degree four, two contacts in each component, none outside. Combine the components assigned to one owner into a group. Other highs are free. Write \(t\) for their number. The group indicator for a double is \(w_i\). Write \(\rho_i\) for the cycle rank of the cubic components in a group and \(\rho\) for their sum. Let \(a=|L_0|\) count zeros. All other cubic vertices are sites. A site carries a free mark if it sees a free high vertex and an owner mark if it sees its own group's owner. Use letters A, V, D, X for free only, owner only, both, neither, ignoring foreign owners. Also write \(X_i\) for the count with neither mark, and \(d_i\) for the D count capped at two.

Use [PhaseTree](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/incidence/PhaseTree.md) notation. A clean component has no zeros, and a mixed component has at least one. The site pieces are paths or cycles. In a mixed component they are paths, possibly singletons. Let \(K_i\) sum the floors of their orders divided by three over **all** pieces of the group, and \(r_i\) sum the remainders on the clean components alone. In each mixed component assign one end of every positive-remainder piece to an adjacent zero, maximizing the sum \(u_i\) of \((j-1)_+\) over zeros, where \(j\) counts assignments received. Let \(k_i\) be \(u_i\) plus the number of remainder-one mixed pieces plus twice the number of zeros with no assignment. Put \(P_i=K_i+u_i\). The site count of the group is \(3P_i+2a_i+r_i-k_i\). A group has a packing of weight \(P_i\) at length four on all high terminals. Tile each piece by disjoint consecutive triples leaving the assigned end out. Use the assigned sites around a zero for a single label when there are two or three. High contacts at the outer sites give the pairs, with repetitions inside any one label excluded by the square test.

Write \(b=|L_2|\), \(x=2h-b\), and \(y=2h-\sum P_i\). For a double let \(b_i\) count its owner's contacts in \(L_2\) and \(\delta_i=(2-b_i)_+\). Set \(\delta_i=0\) at a single. Use three nonnegative accounts
\[
 E_x=x-\sum\delta_i,\qquad
 U=x+\sum(d_i-X_i-2w_i),\qquad
 B=2t-\sum g_i .
\]
Here \(g_i\) is an achievable eight-edge weight on free terminals with private interior in that group, allowing promotion of the owner at cost two. Different choices for testing \(B\) and \(y\) need no simultaneous realization.

To see \(E_x\ge0\), project all \(L_2\) sites to edges between their high contacts. Repetitions give a square. Cycles lift simply at twice their length. Hence this ordinary graph and every subgraph is 2-degenerate by order minimality. Delete doubles with \(b_i<2\). Each removed vertex lowers the deficit \(2v-e'\) by at least \(\delta_i\).

For \(U\), count contacts to foreign owners, at most two per single owner and none from doubles. Write \(b_F\) for sites with two free contacts and \(d'_i\) for uncapped dual counts. The number of foreign contacts is \(b+\sum (X_i-d'_i)-b_F\) by counting at each site. Project the \(b_F\) edges and the \(d'_i\) edges for owners with \(d'_i>2\) on the free vertices and just those owners. The resulting deficit \(2t-b_F-\sum(d'_i-2)_+\) is nonnegative as before, and adding the shortfall of foreign contacts from two per single gives exactly \(U\).

Let \(p\) count cubic components. Degree counting gives
\[
 b=a+2p-2\rho,\qquad 2t=a+x+2\sum w_i-2\rho,\qquad
 2n-e=h+(a+x)/2,\qquad n=7h+3a-3y+\sum(r_i-k_i).
\]
Substituting gives
\[
 15e-28n=-3\rho-6x-6y-2B+
        \sum_i(2r_i-1+3w_i-2k_i-2g_i).
\]
For any \(\beta\in[0,6]\), split the coefficient of \(x\) between \(E_x\) and \(U\). Thus
\[
\begin{split}
 15e-28n&=-(6-\beta)E_x-6y-\beta U-2B+\sum_i R_i,\\
 R_i&=2r_i-1+(3-2\beta)w_i-2k_i-2g_i-3\rho_i\\
 &\quad+\beta(d_i-X_i)-(6-\beta)\delta_i .
\end{split}\tag{1}
\]
The useful value below is \(\beta=5/2\). In particular no cost for the number of zeros remains.

## Projection rule with a conditional internal vertex

Use a fixed length \(D=4\) or \(8\) and a set of \(m\) terminal highs. On the set of incident endpoint bits of each region give a finite list of states. The only all-zero state is the empty one. The **order** is at least \(r\) if the sum of any monomial of degree less than \(r\) over the states vanishes modulo two, including the constant monomial for positive \(r\). Here the variables are endpoint incidences, so coincident terminal names at different incidences need not be identified. Record a formal graph for every state, with the indicated endpoint degrees. Only use lists for which any simultaneous choice surviving the following degree test gives a loopless graph in which parallel edges and simple dyadic cycles lift to simple physical cycles of exactly \(D\) times their length.

Require at each terminal, on its incident bits \(x_i\),
\[
                  \sum_i x_i+\sum_{i<j} x_i x_j=0\pmod2.
\]
This excludes one and two selected incidences. If the sum of the local orders exceeds \(2m\), sum the product of one plus each test polynomial over the product of state lists. Every monomial falls below the local order on at least one factor, so the sum is even. The all-empty state would have a nonempty companion. Its graph on the active terminals is simple, dyadic-free, nonempty and of minimum degree at least three, impossible since \(m\le h<n\). Thus total weight is at most \(2m\). This is the endpoint argument of [Configurations](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/parity/Configurations.md) with **every** terminal tested. No defect comparison is needed.

An ordinary pair gives order one, a label on three terminals with all pair choices gives order two. For the latter use the empty option and the three choices, one bit per terminal of the label. Distinct labels have disjoint possible interiors away from the terminals. Unused high contacts do not matter. A family using free terminals and independent promotions in the eight-edge projection therefore has net weight at most \(2t\), giving \(B\ge0\). Disjoint seven-site paths with free contacts at their ends give pairs at length eight. A leg is a three-site path from an owner mark to a free mark, extended at its two ends to the indicated highs. Any two disjoint legs give another length-eight pair through the owner, and three give a three-terminal label. Coincident outer contacts for such a pair would give an octagon. These options are compatible with any disjoint direct paths. Alternatively, with promotion, use disjoint seven-site paths with both ends marked, paying two for the owner.

Here is an additional rule at length four. A **retained** owner \(v\) may serve as a private internal vertex in a local state having **no** local incidence at \(v\). All other groups together use at most two incidences at \(v\), provided each actual foreign contact supplies at most one incidence in each state. The degree test forces zero in this case. Thus no chosen route elsewhere meets \(v\). Distinct internal vertices so released are in different groups and the ordinary lifting proof applies. This rule depends on imposing the equation at \(v\). It does not authorize two routes at once through one center.

### The pentagon state

Consider a clean single with word DAAD, the four sites numbered from one. Let \(a,b,c,d\) be their chosen free high contacts, and \(v\) their owner, touching sites 1 and 4. On the cyclic list
\[
                       v,\ b,\ d,\ a,\ c,\ v
\]
every consecutive pair has a length-four path. For \(vb\) use sites \(4,3,2\), for \(bd\) use \(2,3,4\), for \(da\) use \(4,v,1\), for \(ac\) use \(1,2,3\), for \(cv\) use \(3,2,1\). Consecutive names are distinct by square avoidance. Nonconsecutive coincidences do not affect the test. Take one bit at each of the five positions. The empty state and each of the five single edges have even total count and every bit occurs twice. Thus the order is at least two. The only turn using \(v\) internally uses no incidence there. The rule above applies in every accepted choice. With the owner retained the gain over \(P_i=1\) is one. This pays \(R_i=6\) at \(\beta=5/2\), even at \(g_i=0\).

If an actual star of [RealStars](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/review/RealStars.md) is used, its center is that group's owner. The center may have many local incidences. This does not affect the two-contact test at another group's owner as long as each exterior contact there is a leaf incidence at most once. A simple cycle using two spokes from the same region must use them consecutively. Replace them by the supplied length-eight turn and all single uses by length-four passages. The only terminal that may occur inside the turn is its dropped center. This preserves simplicity and the exact scale. Ordinary labels and the pentagon state are compatible with these turns on disjoint regions.

## A local comparison using random terminal sets

Choose a deletion probability at most \(1/2\) for each single owner. Use independent random choices. These are deletions from the terminal set only. All free vertices stay available. Each double can decide separately whether to be a terminal, since none supplies another group. For each outcome let \(W_i\) be an achievable four-edge weight in group \(i\) with exactly this availability, and put
\[
        G_i=W_i-P_i+2\mathbf1_{\text{owner deleted}}.
\]
All choices should satisfy the incidence and lifting rules above. The endpoint test on the actual remaining terminals immediately gives \(y\ge\sum G_i\). Thus it suffices to pay \(R_i\) with \(6\mathbb E G_i\) in every group, allowing total additional charges up to \((6-\beta)E_x+\beta U+2B\).

For the base calculation at \(\beta=5/2\) cap a foreign supplier's deletion probability on an \(L_1\) site at \(5/12\). Keep its actual probability, at most \(1/2\), on \(L_2\). These are **bookkeeping marks**. Use the same uniform random number for both thresholds at one supplier and independent numbers at distinct suppliers. A single X site loses its last contact with probability at most \(5/12\) in the capped calculation. Indeed an \(L_2\) site of type X needs both of two distinct foreign owners to disappear, of probability at most \(1/4\). A V site in \(L_2\) retains a foreign contact with probability at least \(1/2\), also conditional on its owner's deletion. A and D have an available free contact.

Pass from the capped tests to the actual choices by removing each use of a falsely available exterior contact. This costs at most one unit per such contact. For a pair or three-terminal label this is ordinary restriction. For a real star leaf drop its spoke. More generally, if the incidences using that contact are specified bits and at most one is active in any state, restrict to all these bits zero. Its indicator is one plus their sum over the binary field, so the order drops by at most one. This restriction is made **before** the final endpoint test, leaving no route through a falsely available site. Consequently a supplier of deletion probability \(p_i\) with \(j_i\) exterior \(L_1\) contacts needs to cover at most
\[
                        6j_i(p_i-5/12)_+                      \tag{2}
\]
additional units, in the scale of (1). It can have at most two such contacts. In particular \(p_i=1/2\) costs at most one extra unit.

Using the original packing and retaining one's owner always gives \(6\mathbb E G_i\ge-5X_i/2\) in the capped calculation. Each missing outer site reduces a label's weight by at most one. Thus any **single** with
\[
                      2r_i-1-2k_i-2g_i-3\rho_i+5d_i/2\le0
\]
is already covered. For a mixed single this leaves five cases. In a clean cycle \(d_i=0\) and \(\rho_i=1\), enough for the same test.

## A comparison at half probability without any cap

Here is a second way to implement (1). It does not use the bookkeeping correction (2). Take \(p_i\le1/2\) with actual availability at every incidence. For \(s_i\) sites define
\[
       H_i=12\,\mathbb E W_i+24\Pr(\text{owner deleted})
                      +8a_i-4s_i+5X_i .
\]
Since \(s_i=3P_i+2a_i+r_i-k_i\), the local inequality \(6\mathbb E G_i\ge R_i\) at \(\beta=5/2\) is **exactly**
\[
       H_i+4g_i+6\rho_i\ \ge\ 5d_i-2-4w_i-7\delta_i.       \tag{3}
\]
No remainder or assignment variable occurs. Each group can use either the decision to retain or an independent fair deletion, as long as the claimed conditional lower bounds work at the worst allowed availability probabilities of the other owners. The decision of which probability to use is fixed before the draw.

### Three packings at actual half prices

For one mixed component with \(s\) sites, \(a\) zeros, rank \(r'\) and \(X_2\) sites of type X in \(L_2\), the always-retain option satisfies
\[
         12\mathbb E W+8a-4s+5X\ \ge\ X+2X_2-8+4r'.       \tag{4}
\]
This holds on a clean path as well. In a mixed component take a spanning tree preserving all edges inside the site pieces. The deleted \(r'\) cubic edges have at least one zero endpoint each. On the tree set \(\mu=2\) on marked sites, 1 on X, zero on zeros. For each tree vertex \(v\) with at least two site neighbors take as a possible packet the star on \(v\) and all its site neighbors. Two neighbors give a triple and three give a three-terminal label. The expected weight in twelfths is at least
\[
                      6\bigg(\sum_{u\sim v}\mu(u)-2\bigg).
\]
Indeed each available outer site contributes one before deducting a single unit, with negative weights replaced by zero. A vertex without such a packet has nonpositive expression.

Color these subtrees in three classes so each class has disjoint supports. At most three subtrees contain a vertex, since a zero is never an outer site and a site has at most two cubic neighbors. Root the tree and greedily color the subtrees in nondecreasing depth of their highest vertices. Any earlier subtree meeting a new one contains its highest vertex, so at most two colors are forbidden. Use the best class, at least the average. Before cutting to the tree, the sum of \(\mu\) weighted by cubic degrees is \(4s-2b-2X+X_2\), with \(b=a+2-2r'\) the component's number of leaves. Cutting costs at most \(2r'\). Hence
\[
       12\mathbb E W\ge2(4s-2b-2X+X_2-2r'-2s-2a),
\]
which gives (4). On a clean cycle cut one edge. The lost weighted degree is at most four, so the same calculation with no original leaves gives the left side at least \(X-8\). Its rank allowance of six in (3) suffices since \(d=0\).

In particular a single mixed component or clean path still requiring attention has
\[
                     X+2X_2+4g+10\rho_i<5d+6\le16 .         \tag{5}
\]
In a clean path of order \(s\), a maximum of \(M\) disjoint seven-site intervals with marked ends gives \(g\ge M-2\) by promotion. Greedily choose earliest finishes and delete just their last sites. This hits every such interval. Within a remaining piece of order \(l\) containing \(z\) unmarked sites the marked set and its translate by six are disjoint, so \(2(l-z)\le l+6\). Thus \(s\le2X+7M+6\le2X+7g+20\le50\) by (5). No order bound on mixed components follows by this argument alone.
