# Small residue representatives below a three-halves order threshold

31 December 2026 UTC. Written companion to [short terminal activation](cheap_terminal_marker.md), with all its fixed-price matching, low-loss, gap and transversal hypotheses. The new argument changes the **length scale** to the maximum at the specified terminals. It pays for repeated branching by physical order and does not need a linear bound on the longest arbitrary path.

## 1. Result

Use the same finite simple 2-connected G, terminal and low sites as in [the short activation theorem](cheap_terminal_marker.md#1-the-statement), and the same fixed J and green edges. Write p for the longest simple path between the specified s,t, and fix \(0<\theta<1/2\). Suppose
\[
                        p\to\infty,\qquad |G|=O(p^{1+\theta}).
\]
Then the shortest s,t path traversing a whole green piece has length \(o(p)\). In particular every fixed modulus has representatives of every residue at lengths \(o(p)\), with only one fixed-size two-contact piece varied. Neither the degree nor the number of such pieces is bounded in advance.

## 2. Physical scale in the recuts

Assume a green lower bound \(\delta p\) instead. Use p in place of L in the tests of the preceding proof. At every test the terminal maximum is at most p. This is immediate initially. At a child any terminal path lifts at the parent by the same substitution as in [Section 5](cheap_terminal_marker.md#5-two-smaller-tests-inside-the-current-test), whether or not the path has a green edge. Thus the bound holds inductively. Also the ambient circumference is at most \(2p\), by two disjoint approaches from s,t to a longest cycle, with trivial approaches at hits. These are exactly the scale requirements for the bounded-loss distance estimate. Every use of the internal price gap estimate is on a test of terminal maximum at most p. The selected base P can therefore have length between \(\eta p\) and \(2\eta p\) as before.

A disjoint collection of ears of cost \(\gtrsim p\) now has size \(O(p^\theta)\) by order alone. Thus the initial cut \(Z_0\) of Section 2 has size \(O(p^\theta)\), and the invariant (1) of Section 3 starts exactly as there. At cutoff Z the projection cost is \(O(|Z|\log p)\), since power prices are at most \(|G|\). All uses of \(|Z|=o(p)\) below have a fixed power saving.

Choose constants \(\kappa>0,\xi\) such that
\[
                      \theta+\kappa<\xi<1-\theta ,
\]
and set \(q=\lceil p^{\theta+\kappa}\rceil\). Each of the two rounds now seeks q disjoint approaches of **individual** length at most \(\eta p\). If unsuccessful and rank less than \(2q\), cut at fewer than \(2q\) vertices. Otherwise a minimum-cost system of \(2q\) paths has cost at least \(q\eta p\), since at least q of its paths are long. The same flow dual gives a length l and nonnegative tolls with
\[
                   l\ge\eta p/2,\qquad \sum_v\theta_v\le 2 ql .
\]
Remove sites of toll greater than \(l p^{\xi-1}\), costing \(O(qp^{1-\xi})\). Every remaining approach has length at least \(c_\eta p^{1-\xi}\) because
\[
             h+(h+1)l p^{\xi-1}\ge l .
\]
Consequently every disjoint family of proper ears visiting the surviving targets has size \(O(p^{\theta+\xi})\) by order alone. Use the marked-path transversal and erase the exceptional joints exactly as in Section 4 of the preceding proof. The new cut has size at most
\[
        O\big((1+|Z|)\log p+p^{1+\theta+\kappa-\xi}
                              +p^{\theta+\xi}\big).
\]
Both exponents are strictly below one. Thus two recuts still contradict the colored-joint count by the increase of the label incidences. In particular one of these rounds gives the desired q approaches.

## 3. Large branching at an actual old label

Assign each of the q different joints the path of the invariant to an original label of \(Z_0\). Some one actual label z is used at least \(c p^\kappa\) times. Keep one corresponding child test \(Y_i\) for each of those joints. Their site sets are disjoint except at z. If z was on the base P, the child path lifts alone. Otherwise use any one different child as the partner and its genuine minimum \(o(p)\), valid uniformly by the same bounded-loss argument. Every child has a green path and inherits the lower bound
\[
                            (\lambda-5\eta)p
\]
at parent lower bound \(\lambda p\), since the base costs at most \(2\eta p\), at most two approaches cost \(\eta p\) each, and the possible partner minimum is \(o(p)\). The direct case is impossible. These estimates are uniform over tests in any fixed number of levels. A failure on a sequence of tests would itself be a failure of the same estimates with at most three new missing stars and the original fixed marks.

Choose a depth b with \(\kappa b>\theta\), and take \(\eta=\delta/(20b)\). Each leaf of this tree has at least \(\delta p/2\) edges on a simple green path. At each branching the children may share a vertex but no edge. In fact on deleting the at most b previously shared vertices from the vertex set of each leaf, these residual leaf sets are disjoint: two leaves first diverge at a pair of children with just their common z possibly shared. Their total order is at least \(\Omega(p^{1+\kappa b})\), a contradiction. This proves the statement, with the fixed-modulus conclusion by [terminal runs](terminal_runs.md) as before.

The order exponent arises from the two competing costs \(q p^{1-\xi}\) and \(p^{\theta+\xi}\). The argument by itself gives no saving at \(\theta=1/2\). It does not assume that the successively selected collections of green edges are disjoint before the actual split. All inherited tests lie inside the initial physical graph.
