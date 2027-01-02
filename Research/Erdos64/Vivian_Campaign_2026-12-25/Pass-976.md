# Pass 976 — Leviathan: the expensive rigid hub leaves at most two nonroot sides at any two-cut

Pass 975 obtained one genuine simple 3-connected rigid atom R around the actual high hub x, with private physical slot expansions in a strict q-free ordinary body G_x. We now remove x and use the true minimum to constrain the two-cuts of the remaining 2-connected skeleton. The bound is absolute and does not require any price ratio. Where two substantial sides survive, exact one- and two-edge closing comparisons enforce actual powered prices on their joint through pair.

## 1. Rooted two-cut multiplicity

Let the formal marker of R be st, and fix any two different actual skeleton sites a,b other than x. Consider the components of R-{x,a,b}, calling a component nonroot if it contains neither s nor t. Each such component sees each of x,a,b by 3-connectivity of R: absence of one of the three contacts would disconnect it from that surviving contact after deleting the other two. None of its boundary incidences is the formal st marker.

For each nonroot component retain its actual ordinary skeleton sites, every physical expansion of an internal link or of a link joining the component to x,a,b, and just those three true boundary sites. Omit links wholly between boundary sites. This produces an actual connected three-contact module, all its ordinary stars retained, q-free because G_x is q-free. Different modules have disjoint ordinary supports, with genuine separate incidence edges at each of the three true common contacts. A contact with an expanded slot contributes at least one real edge; no multiplicity of an artificial link is counted as new degree.

Select three nonroot components if there are three. Their true union has degree at least three at each of the three boundary sites as well as at every ordinary site, and is a strict smaller subgraph of H since G_x has order below N. This is impossible. If a or b is a root terminal, the same actual incidence count already contradicts that terminal's degree two in G_x. Consequently

    # nonroot components of R-{x,a,b} <= 2.                  (1)

Among the other components there is at most one containing a surviving root terminal: if both s,t survive, the formal edge st puts them in the same component of the skeleton; if only one survives the statement is immediate. Hence deleting any two sites of R-x leaves at most three components (at most two when both roots are deleted). This is a structural condition on the actual logical skeleton; the formal edge is used only for identifying the root side, never for supplying a physical cycle.

An equivalent useful interpretation is that no rooted separating pair can have three distinct full physical sides away from the root marker, even at arbitrarily high degree of x. This is stronger than simply knowing R-x is 2-connected.

## 2. The boundary incidence bill when two sides survive

Suppose two nonroot components survive, and keep their two actual modules as above. Write d_x,d_a,d_b for the actual incidence degrees in their union. Each is at least two. If at least two of these degrees are >=3, the union is already a genuine strict smaller one-defect graph, impossible. Thus at most one of the three actual degree sums can exceed two.

In particular, whenever the pair of sides has d_x>=3, necessarily

    d_a=d_b=2.                                              (2)

Each of a,b has exactly one inward incidence in each actual side. We do not count incidences from the omitted root component or other parts of G_x. This guards the physical closure operations below. It also shows that extra ordinary incidences cannot all be placed at different boundary labels of the two nonroot sides.

## 3. Three exact closing phases

Retain the same two-sided union J in the case (2), with actual high x. Its a,b are bivalent, and all other retained vertices have degree at least three. There is no retained edge ab, since boundary-only links were omitted.

Identify a,b and remove any duplicate edge to their common neighbor. There is at most one such neighbor in J (two distinct common neighbors would make a real C4 in H), so the merged vertex has degree at least three. At most one ordinary degree drops by one, creating at worst a single bivalent. This is a finite strict smaller simple admissible graph. It must contain a dyadic cycle. Any cycle avoiding the merged vertex is old. If a cycle at the merged vertex can use two edges coming from the same actual preimage, it is also old, including the case where one incidence could have either preimage because of a common neighbor. Therefore the forced cycle has two unique opposite preimages and unfolds into one real a,b simple path of power-of-two length in J.

Separately add the genuine single edge ab to the original union J. Both real a,b become full and all other degrees were full already. Strict minimum forces a dyadic cycle containing that edge, so a real a,b path of power-minus-one price occurs. Finally, when |V(J)|+1<N, separately join a,b through one fresh bivalent site. Both endpoints become full, the new site is the only bivalent, and the forced dyadic cycle gives a true a,b path of power-minus-two price in J. These are three separate comparisons; their witnesses may use different powers and different paths. A path in J may traverse the actual x, so these are not automatically proper a,b prices in the original x-avoiding core.

In particular a,b cannot have an actual direct edge external to J in H: it would make the single-edge closure an admissible strict smaller **subgraph**. Under the one-unit strict-order slack guard, they cannot have an actual common external ordinary neighbor either, since retaining it with its two incident edges yields the two-edge closure as a subgraph. Thus the omitted genuine exterior cannot supply these especially cheap repairs. This conclusion does not forbid a common neighbor already inside J.

## 4. Scope and next target

The three-side obstruction (1), the exact boundary bill (2), and the first two closing comparisons use only true numerical minimum and the actual finite ordinary-body decomposition of Pass 975. The last closing comparison has the explicit one-unit order guard. No uniform signed estimate, maximum degree ceiling, or unproved actual path-cap in R-x is used.

We have removed the unlimited parallel branching of nonroot two-cuts of the expensive rigid hub. This is a real restriction for a further rooted two-cut tree/path-cover argument: its nonroot branches must be binary, and the two-side case at high x has only one actual incidence at each other port. It does not rule out an arbitrarily deep nested binary chain or determine a hard upper bound on the number of expensive spokes. The exact a,b phases are available for comparing successive such sides. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass976.js) and [receipt](check_pass976.txt) verify actual boundary incidence addition, literal common-neighbor folds and the exact price translations on finite artificial modules. They do not assert first-failure degree conditions for the fixtures.
