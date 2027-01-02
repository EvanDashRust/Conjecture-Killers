# Where the expensive arms must occur on a long punctured geodesic

2 January 2027 UTC. The [common divisor](radial_apex_modulus.md) can be used at all original positions of an entire short piece, by freezing the sites of the few pieces containing exceptions. In one alternative we recover true full two-contact decorations at the end of the offered paths. The prefix to a decoration is fixed and may not be dropped from the test for its least power. In the other alternative some individual components must carry many exterior contacts even if their internal through prices are unbounded.

## 1. Statement at a growing turn

Use the [fresh-position hypotheses](radial_apex_fresh.md#5-application-at-polynomial-turns) in a 2-connected X of order \(n\le2N\) with at most one original low site. In particular the deletion of a vertex y leaves a geodesic P of length \(D\ge n^a\) between two neighbors of y, for fixed \(a>0\). Assume the inputs there, the [local price and unit conclusions](radial_local_prices.md), the [large-modulus service with losses](../../astra63/damaged_gcd_service.md), the [strict gap estimate](radial_jump_gap.md) and its local comparison inputs. In the quantitative versions one can use \(\Psi(n)\) under the stated additional hypotheses.

Use powers rounded down, increasing small thresholds if necessary. Take
\[
                 B=D^{1/5},\qquad T=\lfloor B^{1/3}\rfloor,
                     \qquad H=\lfloor B^{2/3}/100\rfloor .
\]
In all estimates below r, s and R comprise the original unit and rank thresholds and the enlargement \(O(s\ln(2n))\) for the fresh test. We may take them all at most \(D^\nu\) for any fixed sufficiently small \(\nu>0\), by choosing the input powers accordingly. We use \(\nu<1/100\). Write \(r_*\) for an upper bound including large fixed multiples of them. All orders here are true physical orders.

For a component W off P and y, call a path **ordinary** if its two different ends are P sites and its nonempty interior is in W. Count all such paths regardless of the other contacts of W. Call W large for this test if one of those prices exceeds T. Take the interval I in the middle third of P supplied by the modulus result at a sufficiently large fixed initial k, covering the constant required by the fresh test and 2000. Then at least one of the following holds.

* At least \(cD\) sites of I see large components. At almost all these sites every incident component sees y by [the actual exit theorem](radial_apex_fresh.md). Every large one so encountered satisfies
\[
           \boxed{1+z_W+(1+k_W)r_*\gtrsim T ,}                  \tag{1}
\]
where \(z_W\) counts degree below three **inside W alone**, and \(k_W\) counts its distinct P contacts. Thus the number of true incidences from such a W to P and y together is \(\gtrsim T/r_*\). No bound on its physical order or actual maximum price relative to T is assumed.
* There are \(\Omega(D)\) different genuine full two-contact pieces between sites \(v_i\) and y. Their ordinary open interiors are pairwise disjoint, they meet one another only at y, and they have fixed approaches of cost \(0\le u_i\le C B^2\) on one underlying rail to \(v_i\), as specified in §4. For the actual full through menus \(A_i\) of the two-contact pieces,
\[
              \boxed{\min A_i\le r_*,\quad
                \min\{p\text{ a power of two}:p\in u_i+A_i\}
                                          \ge c'D.}             \tag{2}
\]
Here powers 1 and 2 are allowed. Each displayed minimum is attained. In particular the terminal maxima are at least \(c'D/2\) for large D. All intervals in \(A_i\) through cost \(D/100\) have width \(O(r_*)\). Nonetheless at every cap \(D_0\) between \(D^{1/2}\) and \(c''D\) the ordinary lists through \(10D_0\) have width \(\gtrsim D_0\), a unit pair and at least \(D_0^{1-\rho}\) different prices for every separately fixed \(\rho>0\) at large order. The constants \(c,c',c''>0\) can be chosen fixed.

These are a structural alternative and a cost criterion. The second case does not prove an upper bound on the least power in a full terminal body without its shift.

## 2. Few contacts make a long ordinary excursion impossible

Take a large W with a fresh contact x, measured inside I, and suppose \(1+z_W+(1+k_W)r_*=o(T)\) along a sequence. There is another P contact v with a proper ordinary price above \(T/2\) at x,v. If x is an end of a long witness use it directly. Otherwise join x inside W to the first open hit on that witness and take the longer continuation.

There is a simple x,v path of length \(O((1+k_W)r_*)\) outside W with no other W sites used. For small P separation use P. Otherwise sample positions on the P portion toward the other end, starting from each end in turn, at distances \(10j r_*\) for \(1\le j\le k_W+1\). Here take integral \(r_*\) large enough for the displacement and price bounds in [the nearby-contact test](radial_apex_modulus.md#2-access-to-y-at-every-position), and use this construction only at separation above \(100(1+k_W)r_*\). Each sampled site gives a short access to y from a P position within \(r_*\), otherwise missing P. On each side these tips are different, so at least one per side misses the list of W contacts. Thus each chosen access avoids W. Their open portions are disjoint, since a meeting there would join their tips off y in fewer steps than the separation on P. The two P segments up to those tips and the two accesses now give the claimed bypass.

Use W with x and v, only retaining edges incident with W. Take its through core K at x,v. Every proper price is unchanged. The low count in K is \(O(1+z_W)\). Before trimming, retaining W alone already pays all losses except possibly the two poles. Each new loss in K requires a hanging part containing an old loss, by the strict one-joint test, or having at least \(N-1\) ordinary vertices. At most four such large charges occur by \(n\le2N\). Distinct joints use different parts. This is a charge for actual losses in W, without imposing a bound on the degree of a label.

Add the actual short bypass to K to obtain \(X'\). This graph is 2-connected. Indeed every point of K lies on a proper x,v transit, and adjoining the bypass to each of those paths gives cycles sharing the entire bypass, including its edge in the direct case. The order is at most n, and its low count, allowing all internal sites of the bypass, is \(o(T)\). Its simple cycles are genuine X cycles. Its only contacts to the interior of K from the bypass are x,v. Use [the proper-gap estimate](radial_jump_gap.md#1-statement) in \(X'\) on the connected open core, whose true exterior has just those two labels. The scale \(C(z(X')+|X'|^c)\) and exterior price are both \(o(T)\) by taking c small. The proper minimum is therefore \(o(T)\) by the estimate with \(a=0\). At the first price reaching \(T/4\) its predecessor is smaller, so the first such price is at most \(T/2+o(T)\).

Hence [the short unit test](radial_local_differences.md#5-ordinary-counts-extremes-and-unit-changes) at this attained price yields two proper x,v choices differing by one and costing at most \(10T\). For large D this is below B. These are real ordinary P ears from x, so both prices must agree with the same P span modulo g. The contradiction proves (1) uniformly by the sequence criterion. Every contribution to \(z_W\) other than the possible original low site has an actual exterior incidence, proving the asserted lower count of incidences. The number of nonfresh starts in I is \(o(D)\) by [the fresh-position estimate](radial_apex_fresh.md#5-application-at-polynomial-turns).

## 3. Many short-through owners can be grouped on one real rail

Suppose the first alternative in §1 fails for a sufficiently small fixed c. Work in I. Tile P there by disjoint blocks of H **sites**, leaving a final remainder. Keep the unit edges between the blocks. Ignore every block containing a modulus exception. This costs
\[
                   O(H B^2(r+B^2)+H)=o(D)
\]
sites by the chosen powers. No assertion of congruence will be used on these blocks.

Within each other block keep the rail segment, all nonlarge components W whose P contacts are nonempty and lie entirely in this block, and **all** their incidences to P and y. Include also direct block-site edges to y. The only meetings between different retained graphs are at y. Exclude the at most four of order reaching N after counting y. These cost \(O(H)\) further sites of P. In each genuine remaining comparison count its low sites except y, allowing both block endpoints to count as low. The sum of these counts is
\[
                                \le cD+o(D).
\]
Indeed missing P incidences beyond the large owners can only affect a margin of T positions at either block end. Every nonlarge W has P contact span at most T by geodesicity in the deletion. The total margin and endpoint count is \(O(D(T+1)/H)=o(D)\). Every retained open star in W is full apart from the one possible original low.

Remove y. Every transit between the two block ends has length at most \(H(T+1)<B\). To see this split at all P visits. Each ordinary excursion has cost at most T, the unmodified steps have cost one, and the P visits are all different. By the common divisor test **every** such transit agrees in length modulo g with the original \(H-1\) steps. In particular no assumption of divisibility for large untested prices in a component is needed.

Pass to the through core of each of these block tests before restoring y. Apart from \(O(cD)+o(D)\) exceptions summed over all tests, every internal bivalent admits a direct y edge or a private full decoration meeting the core only at that bivalent and ending at y. Indeed each part hanging from the through core has one sole joint and lies wholly off P since the entire original segment belongs to the core. Its open ordinary sites have all their true stars, including the incidences to y, by the component selection. A part without y incidence must contain a low site by strict comparison. Charge also a part with a low site instead of using it for a decoration. All other such parts are true full two-contact regions with the joint and y as labels. No part in this calculation can have an additional contact on another rail.

Apply [damaged large-modulus service](../../astra63/damaged_gcd_service.md#large-modulus) at g to the actual core and these private decorations. The core has a 2-connected completion by the edge between its ends. Each test with y used for the comparison has strict order and is dyadic-free. Service provides a true chosen transit of length \(w_i\ge H-1\) and power arms to y at internal positions. The total loss over the pieces is at most
\[
                             110\sum_i w_i/g+O(cD)+o(D)
\]
including both endpoints. Each supplied arm uses a bare portion of the core and then one full decoration, possibly just that decoration or a direct edge. There are at most matched-pair conflicts in disjoint unused parallel alternatives. Otherwise the arms are private except at y. In particular they avoid the chosen through path after their station. This is the support rule in [the clean assignment](../../astra63/large_gcd_service.md#assigning-the-arms) used inside the damaged result.

Build one rail on all of I with these transits, using the original portions in the omitted blocks and all the old unit connectors. For its actual length M we have \(M\ge |I|-1\ge D/201\) eventually. The unserved cost from omitted regions and unit connectors is \(o(D)\). Thus for \(g\ge2000\) and sufficiently small fixed c, there are at least \(0.9M\) stations with the described offers.

## 4. Least powers at the **same** last piece

At each assigned station i fix its actual bare approach of length \(u_i\) to the base \(v_i\) of its last decoration. The approach meets the whole decoration only at that base. The decoration is the actual open piece with those two contacts \(v_i,y\) and its incident edges, or just a prescribed edge. In particular for every cost in its true through menu \(A_i\), the same approach realizes that cost plus \(u_i\) on an arm. For two different conflict groups the **entire** available supports are private off y and the rail. A decoration at a bare bivalent of the chosen route is used only at that bivalent. For a spare offer the final decoration is inside its unused branch, and different unused branches are disjoint off their poles.

The bare approach in a block has length at most \(4B^2\). Indeed in the completed through core every cycle costs at most \(2B\) by two disjoint approaches from the poles and taking the longer arc, or at most \(B+1\) for a cycle using the added edge. In a two-connected graph of circumference at most \(2B\), a shortest route between two sites costs at most \(2B\). At consecutive visits of such a route to any prescribed path between those sites, the coordinate displacement on that path is at most \(2B\), by closing a real cycle or using the one common edge. Summing gives the asserted path bound, also if the completion edge is artificial. This last test prices no artificial path as a transit in the block.

Choose the **least** power in \(u_i+A_i\) at every station using the fixed bare prefix. There is one by the service witness. For prices at most \(M/100\) the [two-image proof](radial_long_chain.md#3-a-common-count-of-the-offers) uses a power U between \(4M/100\) and \(8M/100\). A conflict group of size two loses at most one image and other images are distinct by the real paths to y. Thus there are at most \(2(1.08M+1)/3\) such prices. Of the remaining stations keep one per conflict group. This yields \(\Omega(M)\) disjoint genuine last decorations with shifted least powers above \(M/100\). None can be a direct edge as \(4B^2+1=o(D)\). Thus these are the full two-contact pieces of (2).

For every such piece the minimum unshifted price is at most s. Indeed parity of the actual incidences from \(v_i\) into its open part is nonzero on the X cycle space by the other incident rail or approach edge and 2-connectivity. A simple s-short cycle witnessing that parity traverses the open part between its two labels, since the actual stars have all been retained. There is no forced lower bound on the power at a different bare approach.

## 5. No early long interval on any of the same pieces

Let the original P coordinate of the **first** end of the block at i be q. There is a fixed approach from \(P_q\) to \(v_i\), along the chosen transit to its station and then via the bare prefix. Its length a is at most \(B+4B^2\). It is disjoint from the open decoration and y. It can use P sites only in this block. A short exterior route from \(v_i\) to y avoiding the decoration consists of this approach in reverse, the P portion toward a position at \(q-10r_*-H\), and the short connector from [the near times](radial_apex_modulus.md#2-access-to-y-at-every-position). The latter can be taken at some coordinate within \(r_*\) of this position and at price at most \(r_*\). It is otherwise off P and y, and misses every component used within the block because its tip is outside the block. This is a true exterior of price \(O(B^2+r_*)\).

Suppose \(A_i\) contains an interval beginning at l of width at least \(10r_*+10\) through \(D/100\). Take a power \(\Pi\) in \([D/16,D/8)\), and target the P position
\[
                        j_0=q-\Pi+a+l+4r_* .
\]
All quantities can be taken integral. This position is strictly inside P and at least \(D/25\) steps before the tested block at large D. Use another short y connector, ending on P at j within \(r_*\) of \(j_0\) and costing \(e\le r_*\). Then
\[
                         \Pi-(q-j+a+e+l)
                                     \in[2r_*,5r_*].
\]
Use the connector, the original P steps from j to q, the fixed approach to \(v_i\) and the chosen decoration price correcting this shortfall. The connector misses the complete block test except possibly for y and meets P only at j. The approach can use no earlier P positions than q, and the variable passage uses a private open part. Thus this gives a genuine simple dyadic cycle. This proves the stated interval bound. It does not say a particular unit change on a through path is realizable together with a change on an unused alternative.

For \(D_0\ge D^{1/2}\) through \(c''D\) take \(c''\) small enough that the maximum in each unshifted \(A_i\) exceeds \(D_0\). By [the proper jump gap](radial_jump_gap.md#1-statement) the least price reaching \(D_0/4\) is below \(D_0\), since the true exterior charge \(O(B^2+r_*)=o(D_0)\) and the minimum is at most s. Apply [the proper local counting and unit results](radial_local_prices.md#5-at-a-price-cap-with-an-arbitrarily-large-maximum) at that attained scale. The arbitrary small exponent in the rank input can be chosen again for this calculation, independently of the earlier fixed powers, to obtain the claimed \(D_0^{1-\rho}\) count.

Finally all the full last decorations have genuine traversals of length \(\gtrsim D\), disjoint after removing their y ends. By [the disjoint path estimate](radial_uniform_all.md#1-statement-and-order-convention) the second alternative therefore costs
\[
                       n\gtrsim D^{\,1+1/(1-\delta)}
\]
under that extra input. This volume condition alone is weaker than the signed-distance rate at the whole turn. The extra conclusion is the simultaneous description of actual private arms, their true low-price spectra, their forbidden intervals and their least powers after the prescribed shifts. Neither a uniform bound on those powers nor elimination of the large-owner alternative follows.

Run `python -B radial_apex_arms_check.py` with NetworkX. [The script](radial_apex_arms_check.py) and [receipt](radial_apex_arms_check.txt) check 5,600 tripod inequalities, 200 actual core-plus-bypass graphs and 5,000 angular target placements on synthetic fixtures. These checks address individual geometric steps. They do not certify the imported service theorem or the unrestricted conclusion.
