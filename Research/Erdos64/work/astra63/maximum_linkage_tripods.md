# Three-contact returns on a maximum straight linkage

Let H be a finite simple 2-connected physical four-port piece with distinct sockets. The non-sockets have degree at least three. Let disjoint paths P,Q realize the maximum total T for the straight matching, and let L be the largest total over the two crossed matchings. Every path length is an edge count. The following written deductions apply whether or not H avoids dyadics. They refine the test T−L>2A in [the two-link merge](physical_merge_surplus.md). They do not establish that every unfavorable merge has an affordable pair of connectors.

## Two exits or three physical accesses

Put R=V(P)∪V(Q). For any w outside R, failure of three internally disjoint w-to-R paths with distinct feet yields a physical nonbridge block B with two exits. Its other vertices lie outside R and retain their full degree; its two exits have degree at least two in B. For a cubic host the exits have degree exactly two in B.

Indeed, the vertex form of Menger's theorem gives a separator of size at most two, allowing feet themselves in the separator. It excludes w. Since H is 2-connected and R has at least four vertices, the separator consists of two sites r,s. The component D of w after their deletion misses R, and it sees both r,s. In the graph on D and its two exits omit any edge rs. Its block-cut tree is a chain from r to s: a branch off this chain has interior separated from H by its cut vertex. Neither exit is a cut vertex of this side since D is connected. A chain entirely of bridges would give w degree two inside H. Any nonbridge block of the chain works, marking its two chain ends (r or s when terminal). Each exit has an incident edge outside that block. For an end exit of the chain that last fact follows from 2-connectivity of H and existence of R outside the side.

If the component of w outside R contacts both rails and a three-fan exists at w, one can make it mixed at the same root. Given a fan with all feet on P, join a Q foot to the fan using that exterior component, trimming at the first meeting with the tree. Replace the tail of the met arm; if the meeting is w, replace any arm. The other two arms are untouched. Interchange P and Q when necessary.

## A tripod trades scarcity for shortening

Take a physical tripod with arms a,b from its center to x₁,x₂ on P and c to y on Q, with interiors outside R and no shared sites except the center. Write I for the closed x₁,x₂ interval on P and Δ=|I|−a−b. This is nonnegative by maximal straightness, since the two arms can replace I while Q stays fixed. Take a further P–Q connector of length h, feet u,v, disjoint from the tripod including its feet, and internally outside R. Then

    T−L ≤ dist_P(u,I) + dist_Q(v,y) + Δ/2 − c − h.

For j=1,2 the route from xⱼ to y and the second connector have distinct feet and disjoint interiors. Using them with the four rail tails produces a crossed linkage and loses at most dist_P(xⱼ,u)+dist_Q(v,y)−aⱼ−c−h. Average these separate inequalities; dist_P(x₁,u)+dist_P(x₂,u)=|I|+2 dist_P(u,I). This averaging never uses two passages through the tripod center in one linkage. Thus if T−L>2A, u belongs to I and dist_Q(v,y)≤2A+c+h−t, then Δ>2t. For different tripods in disjoint components having disjoint I, all these shortenings coexist on one physical P with the original endpoints and the unchanged Q.

## Two components with gates

In a mixed component with two distinct feet on each rail, take a minimal tree joining any four such feet as leaves, using just one contact edge per foot and otherwise staying inside the component. Such a tree exists by connectedness. Suppress its nonterminal degree-two sites for describing the shape, retaining all physical lengths. If there are no two vertex-disjoint P–Q connectors inside this tree, its split is PP|QQ or it is a four-star. Indeed, a split pairing cross-colored leaves yields two disjoint mixed paths directly. Let I,J be the rail intervals, g the length of the common stem between the same-color branch sites (zero for a four-star), and Δ_P,Δ_Q the two same-rail shortening amounts. Both are individually nonnegative by maximal straightness. If g>0 those two shortenings can be used together in this tree. In a four-star they share the center.

For two such trees in distinct components, assume their feet are all distinct. This holds automatically in a cubic host because each rail vertex, including each bivalent socket, has at most one off-rail incidence. With primed symbols for the second tree,

    T−L ≤ (Δ_P+Δ_Q+Δ′_P+Δ′_Q)/2 −g−g′
           + dist(I,I′)+dist(J,J′) − (|I∩I′|+|J∩J′|)/2.

Intersection lengths and distances here count edges along the appropriate rail. Choose one endpoint of every interval independently and uniformly. The two mixed tree paths so obtained are disjoint; together with the four tails they give a crossed linkage. The mean length of a mixed path in the first tree is (|I|+|J|−Δ_P−Δ_Q)/2+g. For uniform independent endpoints X,X′ of two intervals on a line, sorting all four ends gives E|X−X′|=(|I|+|I′|)/2+dist(I,I′)−|I∩I′|/2. Substitution proves the inequality for any relative interval orders. This gives a physical two-rail cost for scarcity that includes the common length of overlapping contact intervals on each rail.

## Local obstruction

The [eight-site K4 subdivision](four_port_obstruction.py) has exactly four bivalent sockets and all remaining sites cubic, with internal circuit lengths 3,5,6,7. For straight pairs (4,5),(6,7), the unique longest-total straight linkage is (4,0,2,1,5) and (6,7). Its complementary vertex 3 sees the three feet 4,5,7. A second disjoint connector cannot be obtained inside that component, which has three exits and no smaller nonempty two-exit portion. The separate edge 2–6 outside the component helps produce a crossed linkage of length 6, exceeding the straight total 5. This control concerns extracting two connectors from a single mixed component. It is not an example of an actual merger losing charge.

The missing implication is global. No bound above forces a suitable second connector disjoint from an entire tripod, controls the total shortening cost on overlapping rail intervals, or turns every forced shortening into an exact dyadic physical cycle. No new Lean verification is claimed.
