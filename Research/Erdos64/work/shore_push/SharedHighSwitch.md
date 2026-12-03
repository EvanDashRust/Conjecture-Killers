# One high vertex can obstruct prescribed odd-cycle switches

Take an 11-cycle C in the order t,L,a1,a2,a3,a4,b1,b2,b3,b4,R and add LR. Add two disjoint pentagons A and D. Match their vertices, in cyclic order, respectively to (t,a1,a2,a3,a4) and (t,b1,b2,b3,b4). The graph has 21 vertices and 32 edges. Only t has degree four; all other sites are cubic.

Mark any edge e inside A. Consider a cycle F through e for which F, F△C, F△D and F△C△D are all single simple cycles. F and F△C must each meet D, since a cycle disjoint from D becomes a disconnected edge set after toggling D. Both also use e.

The cut surrounding A together with a1,a2,a3,a4 has three edges. Two lie on C and the third joins A to t. If F misses the third, both F and F△C must use both of the first two in order to traverse the cut. Toggling C complements these two memberships. Consequently F uses the third edge. The same argument for D together with b1,b2,b3,b4 forces F to use the edge from D to t. The two exterior edges at t saturate its degree in F, so F△C has degree four there, a contradiction. The two specified odd cycles cannot be simultaneously switched for any such e.

The graph is 3-connected. After removing t the remaining perimeter closes through LR and gives a cycle. Removing one further site leaves every remaining pentagon site connected to the surviving perimeter. If t survives and both deleted sites are on C, both pentagons remain attached to t and to every surviving private rim site. If only one site of C is deleted, C and the two pentagons each remain connected after any one deletion inside them, with surviving attachments. If both deletions are internal, the intact rim connects every remaining internal site directly through its own attachment. Each component outside C has four private feet on C.

Exhaustion of all 1,330 three-vertex deletions finds 1,293 connected remainders and 37 with exactly two components. The graph therefore simultaneously admits a single high vertex, the private-foot counts above, and at most two components after every three-vertex cut.

**Choosing new odd cycles repairs the example.** Take C′=tLR and keep D. For each e inside A, begin at t and enter A at its matching neighbor; traverse the arc to the neighbor of a1 that contains e. Follow the main rim from a1 through b1. Enter D there, traverse a pentagon arc to the neighbor of b4, then return by b4,R,t. This simple cycle meets C′ in the single edge Rt and D in a single arc, so all four switches are simple. Over all 32 possible marked edges, 30 admit some pair of disjoint odd cycles avoiding their endpoints. All 30 admit a successful pair. Only the two t-to-pentagon spokes have no qualifying pair. The graph has cycles of all lengths from 3 to 21, so the obstruction does not establish a result for dyadic-free hosts or exclude the existential choice of the two odd cycles.

Run `python work/shore_push/shared_high_switch.py` for the connectivity enumeration and the edge-set checks.
