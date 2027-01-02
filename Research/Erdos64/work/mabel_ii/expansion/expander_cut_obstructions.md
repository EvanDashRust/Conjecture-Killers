# Two different losses for many true labels

2 January 2027 UTC. These examples clarify two limitations of [the many-label signed test](expander_cut_many.md) and the [full incidence forest](expander_cut_forest.md). The second construction requires an actual ordinary donor. No such graph of a stated order is asserted to exist here.

## 1. Even a free transverse pair can need a logarithmic loss

Take a full binary tree of height r. Its ordinary open part consists of its original sites. Adjoin a root label x by an edge to its root and two private labels at each leaf. Put x alone in one class and all leaf labels in the other. Every open degree is three and the graph is a tree. All transverse prices are \(r+2\) with no other choice at any pair. Hence the best transverse excess is \(-r-2\). The number of labels is \(2^{r+1}+1\). This example is unconditional as a finite graph and meets the numerical comparison guard whenever that guard exceeds the displayed graph's order. It has same-class proper prices as small as two.

## 2. Forcing the shortest pair itself

Let B be a fixed connected simple dyadic-free graph on v vertices with two distinct ports of degree two and all other sites of degree at least three. For this example use any such actual body; the claim is conditional on its availability. Let \(d\ge3\) be an integer. Take a bare x-to-y path of length d. At each of its \(d-1\) internal sites attach, by a single lead, a chain of d fresh disjoint copies of B, with one edge joining each consecutive pair. At its other end add a single lead to a fresh label \(h_j\) used only here. Put
\[
                  L=\{x,y,h_1,\ldots,h_{d-1}\},\qquad
                     A=\{x\},\quad H=L-\{x\}.
\]
All nonlabel sites form a connected graph Z and have degree at least three with these incidences kept. Every cycle lies in one copy of B. Each branch costs at least \(2d+1\) and at most \(dv+1\) from its starting station to its label, since each body contributes between 1 and \(v-1\), and there are \(d+1\) joining or leading edges. Thus over **all** proper prices between different labels,
\[
                   D=d,\qquad P\le(2v+1)d+2.
\]
Only x,y attain the minimum. Their only proper price is d, as a simple passage cannot visit a hanging branch and return at the same joint. In particular the excess there is \(-d\), despite \(z=0\).

The order is exactly \(2d+d(d-1)v\), which must be below N for a strict-order test. Whenever this guard permits the construction, the required negative correction at the prescribed shortest pair has order \(|L|=d+1\) at fixed small penalty on P. This necessity is specific to the prescribed pair. It does not exclude a stronger theorem selecting some other A-to-H pair.

## 3. A cycle of physical tests

Take d not a power of two. Take two copies of §2 sharing only x,y. Their true incidence graph has a four-cycle, with the two indices and the two shared actual labels. Yet in the physical graph every simple cycle either lies in one copy of B or consists of the two bare x,y paths, of length \(2d\). Neither type has a forbidden length. Each index still has the shortest proper price d, maximum \(O_v(d)\) and zero internal low sites. Only the individual orders need the numerical guard in the forest test.

Thus the full incidence forest and the shortest-pair signed bound cannot have a uniform sublinear loss in the number of labels merely by ignoring the availability of private two-port chains. A growing sharpness example using this mechanism would require both the donor and the corresponding strict comparisons. The examples are not globally minimal counterexamples. In particular many leaf labels here have degree one.
