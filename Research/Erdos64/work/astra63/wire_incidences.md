# Actual first-incidence tests in the other wire

Continue in the finite setting of [cut compensation](cut_compensation.md), with cut \(\{e,f,g\}\), marker e and nonbare real slots f,g. All their joins are consequently ordinary. The following tests need no preexisting identification, and allow either shore to be a singleton. The projections count every affected cycle. No assumption on the number of other slots is needed.

## A test at every child

Choose any child Y in f, one of its terminal sites p (the other is r), and either internal edge px at p. Write py for the other edge. At least one of the following holds, with the powers possibly different.

1. A physical cycle **inside Y** through p has length \(D-1\).
2. B has a terminal path of length \(D-1\) through f, using px in Y.
3. B has a terminal path of length \(D-3\) through f, using py in Y.

In particular, if no cycle in the first alternative exists, there are two simultaneous directional requirements at p, from prescribing x and prescribing y. In the second case the actual Y price cannot be lowered by one, and in the third it cannot be raised by one. This is by independent substitution on the original terminal route.

**Proof.** Delete g and use a single marker edge. Add one fresh terminal \(p'\) to Y, adjacent to p and x. Transfer the old external f incidence at p to \(p'\). This edge is ordinary. The newly internal p is full, as is \(p'\) after attachment. The graph is simple, has order \(n+1-m<n\) and the usual degrees at the deleted g anchors. Here m is the open order of g. At a singleton shore the two surviving incidences are the unit marker and the lead to f.

A new internal dyadic must use both \(p'p\) and \(p'x\). Opening it gives a p,x path of length \(D-2\) in Y, distinct from the edge px. Restoring px gives the first outcome. Otherwise compare the new \(p',r\) passages to old \(p,r\) passages.

* Starting via p gives increment one.
* Starting via x and avoiding p gives increment zero. Replace \(p'x\) by px.
* Starting via x and then visiting p forces \(p',x,p,y\) at the beginning since p has just the neighbors x and y in Y. Drop the first two edges for increment two, with py the initial old edge.

At the opposite terminal of Y the same rule works by reading a path in reverse. Every u,v passage in the comparison has increment minus one via e or zero, one or two via f. The common interval from g may therefore be trimmed to \([a+1,2a+c-2]\), with excess \(c-4\ge-3\) and nonempty by \(w\ge5\). The smaller ordinary interval argument forces a dyadic. If it is not internal it uses e,f. Its net increment is minus one or plus one since zero would already have been dyadic in H. Removing the two original marker units yields the specified second or third outcome.

## Two consequences

For an arbitrary site x of Y different from p,r, the test implies a more invariant restriction:
\[
  L_Y(x,r)\subseteq L_Y(p,r)\quad\Longrightarrow\quad
                 (2+L_Y(p,x))\cap\mathcal D\ne\varnothing .
\]
Indeed if the conclusion fails, attaching \(p'\) as above gives no internal dyadic and every new through price equals some old price plus one, by the inclusion. This is exactly the forbidden positive shift, with the former join to \(p'\) still ordinary. No rerouting is claimed between two fixed incidence choices inside Y.

If \(L_Y(p,r)\) is the entire interval between its extremes and no cycle of length \(D-1\) passes p, then **some shortest and some longest** p,r paths of Y have the same initial edge. For otherwise the two nonempty supports of initial edges would be opposite singletons. Prescribe px from the longest support. Option 2 would require a shortest path using px, and option 3 a longest path using py. Both are impossible. In particular this conclusion applies for every terminal at which the two stated local conditions hold.
