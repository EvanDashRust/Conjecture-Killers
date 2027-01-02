# Three expensive turns out of a two-label witness

2 January 2027 UTC. Use the rigid opening and **second witness** of [the gate test §1](radial_gate_layers.md#1-data-and-statement). Write e=ab for the terminal marker and p for the maximum ordinary through price. If there are at least sixteen different gates at threshold t, then
\[
                                  p\ge3t.
\]
The cycle with four independently priced sections in that proof does not require e. Here we include e and keep at least three sections. The argument uses the actual two available turns at each gate, not the through options of an arbitrary three-contact fold.

## 1. Approaches and one spare pair

Use T, the two sites y,z, the disjoint open sides \(U_i\), the gates \(v_i\) and the common 2-connected block D of the witness. Neither y nor z can be a or b, since both have at least sixteen neighbors and the ends of e have degree three. Disregard at most two sides whose gates are a or b. Keep all their material in the graph as ordinary material, without requiring any of its prices.

In \(T-e\) omit the remaining listed open sides. The target set consists of their at least fourteen gates and y,z. There exist two disjoint paths starting at a,b and stopping on **different first targets**, at least one of them a gate, and a further path between two other gates disjoint from these paths and avoiding both labels. No internal site of the two starting paths is a target. We prove this in §2. D avoids y,z by the witness, and the further path meets no retained open part.

Assume these paths given. If one starting path ends at a label, say y, and the other at a gate, continue from that gate through its part to z. From z use the part of one gate of the further path, follow that path, and use the other part to reach y. If both starting paths end at gates, continue one through its part to z, use the further path with both parts from z to y, and join y through the last gate's part to the other starting path.

These are simple a,b paths avoiding e. All listed portions meet only at the intended gates or labels. Each turn uses its own marked link at maximum, in the indicated direction, by [the two exit choices](radial_gate_layers.md#2-what-happens-in-a-light-side-carrying-a-mark). Ordinary links of the real approaches and further path have private expansions disjoint from the chosen parts. Therefore one physical terminal passage has length at least \(3t\).

## 2. Three initial paths

Take three paths to distinct first targets starting respectively at a,a,b. They are disjoint except for the permitted start repetition. Indeed impose vertex capacities two at a and one elsewhere, using a common source to a and b with those capacities and restricting a,b to initial use. For a cut of capacity below three, if both starts are available at least one reaches a surviving target. Use 3-connectivity in T after deleting the cut sites, then trim at the last start and the first target. This trimmed path uses neither e nor any removed open side, since every entrance to an omitted side is a target. If one start is absent, deleting that start and the cut's remaining sites still costs at most two sites. The surviving start reaches a target by the same argument. Removing both costs three. This proves the assertion by integral flow and Menger, with target sites of unit capacity.

Among these triples maximize the number of gate destinations. It is at least one. A pair of initial paths is admissible when it uses different starts and has at least one gate destination. There is at least one admissible pair.

Delete all the triple's sites from D. If some remaining component contains two unused gates, use a connecting path there and any admissible pair, as required. Otherwise at least eleven different components contain unused gates. At least two triple sites belong to D, since deleting just one would leave D connected. By 2-connectivity each remaining component has at least two distinct neighbors among the triple sites of D. Disregard any such components adjacent in D to a or b. This loses at most six, by the original degrees. In particular at least two components remain for use below.

Each such neighbor is on a path ending at a gate. Otherwise replace the suffix from the neighboring site of a label-ending path by a route into the component to its unused gate. The new path has a new first gate, is disjoint from the other two except at its start if allowed, and contradicts maximality.

If one neighboring path can be omitted while leaving an admissible pair, the unused gate can reach its neighboring site through the component and follow the suffix of the omitted path to its gate. This gives the desired further path, disjoint from the chosen pair. It avoids both starts since the neighboring site was not a start.

There is at most **one** gate-ending path which cannot be omitted in this way. If at least two paths end at gates, either of the two paths from a can be omitted. If just one ends at a gate, only that one matters. Thus in the remaining case all indicated neighbors are on the same indispensable gate-ending path. Take two different components with different neighboring sites on it, possible since each has at least two choices. Use an admissible pair including this path. Trim the path at the earlier neighboring site and turn to the unused gate in that component. At the later site join the other unused gate to the old terminal gate along the now spare suffix. The two components are disjoint and the used prefix ends strictly before the used suffix starts. This proves §1. A spare suffix need not lie in D, only in the retained graph off the omitted parts and the two labels.

[Finite control](expander_gate_three_check.py) and [receipt](expander_gate_three_check.txt) check the small assignment cases of §2, including attachments with repeated neighbor choices. This does not test the physical gate premises.
