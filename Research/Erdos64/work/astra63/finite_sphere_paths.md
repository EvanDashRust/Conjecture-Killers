# Finite forcing on distance spheres by adding common tips

31 December 2026 UTC. This gives a completely finite proof of [the fixed-sphere theorem](sphere_paths.md) and strengthens it to incomplete coverage with a loss independent of the number of final labels. It gives a polynomial bound in the number of tips at each fixed height, with an explicit recursion for the height dependence, without a stationary law, a sumset theorem or an order-minimality comparison. Its bounds grow very quickly.

## 1. The stronger statement

Let r and k be positive integers. There are explicit \(e_r>0\), independent of k, and \(L(r,k)\le (k+1)^{C_r}\) with the following property. Take a simple path with n sites in any finite simple graph containing no simple cycle of length \(4,8,16,\ldots\). At some sites take one arm to any of at most k specified tips outside the path, subject to these rules.

* Each arm has length between one and r, and after its initial site misses the path.
* The arms follow an oriented rooted forest toward its roots, the specified tips. Every site on the path has level zero. Each arm step increases level by one, with levels consistent at meetings. Thus two arms that meet have arrived by the same number of steps and coincide from then onward.

If \(n>L(r,k)\), fewer than \((1-e_r)n\) positions can have such arms. In particular any simple path inside the sphere of **exact** distance r from a set of at most k vertices has at most \(L(r,k)\) sites. For that application use a fixed parent on a shortest route to the set from each site at positive distance, stopping at the first set visit. Levels on the selected routes can be taken as r minus the distance.

The sphere condition cannot be replaced by membership in the ball with no other hypothesis. On a long path of length divisible by three add a private arm of length three to one common root at every third position, including the ends. All path positions are within distance four, while every cycle length is divisible by three. The reason this example falls outside the arm hypothesis at the intervening sites is that a route to the root must revisit the original path.

## 2. A finite line calculation

Suppose n positions carry colors from at most k names, some sites possibly blank. Color a has weight \(h_a\) in \([1,r]\). Suppose no run of consecutive sites all of one nonblank color has length greater than a fixed integer J. Put
\[
 \eta=\frac1{200(J+1)},\quad
 m=256\lceil\log_2(k+1)\rceil/\eta^2,\quad
 P=\text{least power of two at least } 8kr+2J+2,\quad B=P16^m .
\]
Assume \(n\ge 2B\) and at most \(\eta n\) sites are blank.

There is a cyclic list of distinct nonblank colors, allowing a two-color circuit, with a choice of one price on each step from a to b of the form
\[
            h_a+(j-i)+h_b,\qquad 0<j-i\le B,                       \tag{1}
\]
where the two positions have those two colors in either order. The chosen prices sum to a power of two. The positions used in this numerical statement may repeat. We will realize the actual paths in §3.

**A balanced block.** Among consecutive disjoint B-site blocks, ignoring any last partial block, some one has blank density at most \(2\eta\). Subdivide it for m levels into sixteen equal children per step. For each block write p for the vector of color densities **including** a blank coordinate. Its entropy \(H(p)=-\sum p_i\log p_i\), with natural logarithms and the continuous convention at zero, is between zero and \(\log(k+1)\) by concavity. At each subdivision the parent entropy less the average child entropy is the average over child vectors v of
\[
  \sum_i\big(v_i\log(v_i/p_i)-v_i+p_i\big)
     \ge \frac12\sum_i \frac{(v_i-p_i)^2}{v_i+p_i}
     \ge \frac14\|v-p\|_1^2.
\]
Zero parent coordinates are omitted. The first inequality follows from the second derivative \(1/t\) of \(t\log t\) on the interval between the two entries, then continuity at zero. The second uses Cauchy–Schwarz.

At some level the average entropy drop is at most \(\log(k+1)/m\). A parent with one child at distance at least \(\eta\) in the displayed norm contributes at least \(\eta^2/64\) to that drop. Such parents occupy at most one quarter of the level. The fraction with blank density above \(4\eta\) is at most one half. Keep a parent of neither kind, of length \(16b\), with \(b\ge P\) a power of two.

Select all nonblank colors appearing in **every** child of that parent. Colors absent from one particular child cost at most \(\eta\) of the parent mass, by the displacement bound in that child. Blank and unselected positions therefore number at most \(20\eta(16b)\). There are at least two selected colors: a single one would have to miss at least \(\lfloor16b/(J+1)\rfloor\) sites by the run bound, more than this allowance.

**Three positions.** Number this parent starting from one. Write \(H=\sum_a h_a\) on the selected colors and put \(d=4b-H\). Then \(3b\le d<4b\). In the first \(3d\) sites, some triple
\[
                              i,\quad i+d,\quad i+2d
\]
consists only of selected colors, by the d disjoint choices and \(20\eta(16b)<d\). Both open gaps contain whole children and hence all selected colors.

If two successive sites of this triple have different colors, retain them as the extremes. Place one occurrence of each other selected color strictly between them. Visit the positions in increasing order and return directly to the initial one. Otherwise all three have one color. Retain just the two outside positions and include one occurrence of every other selected color between them. The increasing order is already a closed circuit of color names. In either case the horizontal travel is \(2d\) and each selected color contributes its weight twice. The total of (1) is \(2d+2H=8b\).

## 3. Improving heights, with all actual intersections checked

Fix a bound J on the length of every monochromatic run throughout the following process. We supply it in §4. Keep a set Z of at most k actual named sites off the line, initially the roots. Stop every available arm at its first hit in Z, giving its position the color of this site, of weight the level of that site. Every interior misses **all** of Z. At two different colors the stopped arms are disjoint: if they met the shared continuation would make their first named site identical.

For each unordered pair of different colors and each displacement \(s=1,\ldots,B\) consider the actual passages (1). Each consists of two stopped arms and the intervening line interval. It has length at most \(B+2r\), with no other named site. Greedily pack passages of that type with disjoint open interiors, stopping upon reaching
\[
                  R=1+k(B+2r).
\]
Classify a type reaching R as abundant. In each other type keep the union of all open sites used in its maximal packing. The union A of the latter sets satisfies
\[
                     |A|\le W=k^2 B R(B+2r).
\]
No disjointness is asserted between the different packings. A passage of a nonabundant type always has an open site in A.

Temporarily blank any site whose stopped arm has an open site in A. Also blank the positions within B line steps of a line site in A. Retain the original blanks. Two remaining nonblank sites of different colors at displacement through B must now give an abundant type, since their actual passage misses A internally. If the number of blanks is still at most \(\eta n\), §2 gives a circuit whose every price has an abundant type. Use the original packed passages to realize these prices successively. The earlier open parts use fewer than \(k(B+2r)\) sites, and each such site conflicts with at most one member of the next packing. Thus there is always a choice disjoint from those interiors. The passages meet just at the prescribed names, so they give a simple physical cycle, including for a two-color circuit using two passages. The temporary blanks were used only to choose the types and need not be avoided in the realization. The price sum \(8b\) contradicts the hypothesis.

Consequently when
\[
                    n\ge\max\{2B,4(2B+1)W/\eta\},
\]
and at most \(\eta n/4\) sites were originally blank, more than \(\eta n/2\) arms must have met A **in their stopped interiors**. Indeed the line neighborhoods cost at most \((2B+1)W\). Restore the temporary blanks and add to Z all of A outside the line. Every affected arm becomes shorter by at least one and remains positive in length, while no other length increases. The number of labels is now at most \(k+W\). The gain \(\eta n/2\) is uniform in k. We did not count the partners of the affected sites as shortened arms.

## 4. Closing the finite recursion

For height one, any consecutive run of arms ending at the same tip has at most two positions, by a square. Use \(J_1=2\). Suppose that \(L(j,k)\) has already been supplied for all \(j<r\) and all k. To bound a run ending at the same site at height r put \(d_r=D-2r\) where D is the first power of two strictly above \(2r\). At separation \(d_r\) the two paths in such a run must already have met at height \(r-1\). Otherwise they and their intervening line interval form a simple D-cycle. Thus the height-\((r-1)\) names along the run repeat at period \(d_r\), so there are at most \(d_r\) such names. Cutting back every arm one step and using the induction gives the bound \(L(r-1,d_r)\) on the run length. At lower heights this bound is supplied by the previous monochromatic run estimates. We may therefore take
\[
                       J_r=\max(J_{r-1},L(r-1,d_r)).
\]
This applies at every stage of §3, since the stopped paths to a common label are still in the original forest at exactly its prescribed height.

Use \(J=J_r\) and \(\eta=1/(200(J+1))\), and take \(e_r=\eta/4\). For clarity the following gives one explicit integer \(L(r,k)\). Start at \(k_0=k\), and take \(q=\lceil2r/\eta\rceil\) rounds. With \(k_i\) in place of k compute \(B_i,W_i\) as in §§2–3 and set \(k_{i+1}=k_i+W_i\). Use
\[
 L(r,k)=\left\lceil\max_{0\le i<q}
                    \{2B_i,4(2B_i+1)W_i/\eta\}\right\rceil .
\]
For a line above that length with at most \(e_r n\) original blanks, §3 would lower the summed length of the arms by more than \(q\eta n/2\ge rn\), impossible. For fixed r the values J and \(1/\eta\) are constants. The number of subdivision levels is \(O_r(\log(k+1))\), hence B, R and W are polynomially bounded in \(k+1\). The number q of rounds is independent of k. Composing those polynomial bounds q times therefore gives the stated power bound. The same proof only tests dyadics through a bound given by the recursion, and the obstruction is always a simple cycle.

The argument controls a fixed arm height bound. It gives no uniform estimate independent of that height and does not compare the orders of two possible counterexamples.
