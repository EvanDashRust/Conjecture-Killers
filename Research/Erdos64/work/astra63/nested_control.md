# What private varying ears and nearly full spine degree alone allow

**Countermodels.** A finite simple 2-connected subcubic dyadic-free graph can have a longest prescribed-end path P of arbitrarily large length m, with all but one of its internal vertices of degree three, and all but a fixed number of those sites supplied by different ends of private strictly shortening ears with these properties.

* Each of these external components has exactly two feet on P. Its passage set has two triples of consecutive prices, hence a unit step, a two-step change and difference gcd one.
* In the first family the number of different simple terminal lengths is at most **20**.
* In the second family each of the indicated nonexceptional menus has maximum at least three times its minimum, and the number of terminal lengths is \(O(\log m)\).

There are **many additional bivalents off P**. The number of defects in the whole graph is an essential hypothesis here. In particular the long ears have no power price. The full-degree power comparison prevents all these examples.

## Nested positions and exact path computations

Take a unit path with positions \(-n,\ldots,n\), with prescribed ends \(-n,n\). Join \(-i\) to i by one private network for each \(1\le i\le n\), sharing no interiors with P or each other. Write \(S=2i\) for the span. Its prices are \(S-a\), where a is one of the positive savings specified below.

A simple end-to-end path is the spine or uses precisely one such network. Take the outermost used network. All earlier and later spine portions are compulsory. Its two contacts therefore force the crossing, leaving no way to reach the inner portions as well. Likewise a simple cycle outside the individual networks takes one outermost network, then returns between its ends either by the intervening spine or by replacing one strictly inner span. Its price is exactly
\[
                         2S-a-b ,
\]
where b is zero or a saving from the inner network. This is also verified by cutting the two rails just outside any intervening level. P is longest and its full saving set is zero plus the union of all the individual savings. Every interior site except zero has its extra incidence. The graph is 2-connected because the outermost route plus the spine is a cycle, and the remaining paths can be added as ears.

For \(S<4096\) use just saving 1, with an ordinary private path of price \(S-1\), including a single chord at \(S=2\). The two possible cycle prices are \(2S-1\) and, for \(S\ge4\), \(2S-2\). Both miss the dyadics since S is even.

## Three residue choices

For \(S\ge4096\) choose \(r\in\{8,24,56\}\) so that
\[
           2S\notin r+\{0,8,24,56\}+\{0,1,2,3,4\}\pmod {128}.
\]
Indeed the ten unordered pair sums with repetitions from the four displayed residues have pairwise disjoint five-residue intervals beginning at them, modulo 128. So at most two candidate r are forbidden.

In the first family take savings in \([r,r+2]\cup[r+128,r+130]\). For the second put \(D=2^{\lfloor\log_2 S\rfloor}\). Partition \([D,2D)\) into sixteen intervals of equal length and let A denote the left endpoint of the one containing S. Take a and b to be the least integers congruent to r at least \(A/10\) and \(4A/5\), respectively. Use savings \([a,a+2]\cup[b,b+2]\). Since \(A\le S<17A/16\), the minimum price is at least \(A/5-130>128\) and at most \(S/4\), and the maximum is at least \(9A/10-128>3S/4\). The first family also has all these large-span prices above 128. The cycle formula with this S always gives more than 128. Each allowed inner saving is congruent to one of the four residues plus at most two. The prohibited sum rule therefore excludes all dyadic cycles of the displayed form.

Each first-family menu is among the same eighteen savings, in addition to 0 and 1. In the second family there are at most \(16\cdot3\cdot6\) savings per dyadic scale. A power price itself is impossible at a large span. Taking its own saving twice in the exclusion would rule out double that price. This last numerical test does not require an equal-priced inner rung.

## Literal realization

In either large-span family call the two starting savings a and b. Put \(g=6\) or \(7\). Join the left foot to a branch site by a path of length five, adding two disjoint triangle detours at its second and fourth edges. Join a second branch site to the right foot by a path of length \(g-5\). Between the branch sites use two internally disjoint paths of lengths
\[
                   S-a-2-g,\qquad S-b-2-g.
\]
The two triangles supply increments 0, 1, 2. All graph degrees are as claimed. The only cycles internal to this network are the triangles and the middle circuit, whose possible lengths for the two choices of g differ by two and exceed four. Choose a non-dyadic one. These graphs use actual unit edges.

Run [nested_control.py](nested_control.py) with assertions for [the finite checks](nested_control.txt). The script checks the residue rule, realizes sample networks physically at span 4096 and checks all nested sums through span 8192, then counts the savings through 262144. The general formulas above do not depend on a finite length cutoff.
