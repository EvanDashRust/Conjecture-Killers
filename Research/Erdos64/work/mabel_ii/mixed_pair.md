# Two adjustable pairs on the same simple cycle need not suffice

1 January 2027 UTC. This is an obstruction to the **numerical** implication one might try in [the short-exit test](iteration.md#5-when-matching-is-sparse). It includes the two-contact geometry at distinct hubs. It does not construct a dyadic-free minimum graph.

Take an even integer \(m\ge 10\) that is not a power of two. Use a cycle on \(x_0,\ldots,x_{m-1}\) and two more sites y,z. Join even x sites to y and odd x sites to z. The resulting simple graph is 3-connected. Deleting two rim sites leaves a rim portion with at least two successive sites, joining y,z, and all other survivors on the rim meet one of them. With one deleted hub the rim remains connected after one other loss. With both hubs deleted use the rim. Opening one rim edge as marker gives a 2-degenerate graph by peeling the rim from the resulting path ends. All the nonspecial sites were cubic.

Give every rim step cost one. At each y edge use a menu A. At each z edge use B. For convenient powers q and R put
\[
\begin{split}
       q&=2^{\lceil\log_2(m^2)\rceil},&
       h&=q/2-2m,&
       A&=\bigcup_{j=1}^{m}[jq,jq+h],& p&=mq+h,\\
       R&=2^{\lceil\log_2(16mp)\rceil},&
       k&=R/2-4p,&
       B&=\bigcup_{j=1}^{m}[jR,jR+k],& P&=mR+k .
\end{split}
\]
Use integer points and all independent choices. Both lists have powers and consecutive pairs at their minima, gaps including the first \(o(p)\) or \(o(P)\), and linearly many starts of every fixed run. Every subinterval I of the full range of either list has size of intersection at least
\[
       |I|/2-O(q+m^2)\quad\text{or}\quad
       |I|/2-O(R+mp)
\]
respectively. Indeed pay two incomplete periods, then the deficit in each of at most m complete periods. The losses are little-oh of the individual maxima. The best interval excesses are \(h-q\) and \(k-R\), still \(o(p)\) and \(o(P)\) in absolute value. None of these estimates is claimed to furnish the finer genuine signed decay in units of its own minimum. One can make the ratios of the errors to the maxima decrease faster by changing the number of periods.

Yet every simple circuit, even in the completion, avoids every dyadic.

* A circuit on the rim alone has price m.
* A circuit using exactly one extra site uses exactly two of its menus and between one and m rim edges. Modulo its period q or R the sum is strictly between zero and that period. Its price is above the period, so it is not a power of two.
* A circuit through both must use exactly two A and two B edges. The offset besides the two multiples of R is positive and at most \(2k+2p+m<R\). Again a dyadic is impossible. This test includes actual four-arm circuits with disjoint successive turn intervals.

For example the four sites at positions \(0,1,2,3\) permit the x turns \(01,23\) and the hub pairings \(02,13\). This is one simple circuit with all four choices free. Two choices at each of two price scales are not a substitute for three at one scale without a condition on the deficits. The larger two menus have no entry below R, which is far above p.

The real-order comparisons, true pole geometry and clipping of the research problem are not inputs to this example. Its high prices in particular exceed this small skeleton's logical scale by much too much to be an actual maximizing opening. It is a control on using an isolated piece of such a proof. [Exact checks](check_iteration.py) verify both the skeleton and the prices.
