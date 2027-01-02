# Total variation of the least price through a site

2 January 2027 UTC. This removes the factor-two condition for single excursions of a least outside-visiting path in [Vivian 953](https://github.com/EvanDashRust/Conjecture-Killers/blob/e85edbcb05fc55155d2a3614ec7261773b459c67/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-953.md). The proof is a path exchange with a choice of the shortest crossing between two lists of **common sites**. It does not require two edge-disjoint paths splitting two marked edges. The stronger statement controls all thresholds at once.

## 1. The theorem

Let G be a finite undirected graph with nonnegative edge costs, and let s,t be distinct connected terminals. For a site v write \(\mu(v)\) for the minimum cost of a **simple** s,t path containing v, or infinity if absent. Let \(d=\mu(s)=\mu(t)\). On any simple s,t path \(P=(v_0,\ldots,v_l)\) of cost p one has
\[
 \boxed{\ d+\sum_{j=1}^l(\mu(v_j)-\mu(v_{j-1}))_+
       =d+\tfrac12\sum_{j=1}^l|\mu(v_j)-\mu(v_{j-1})|
       \ \le\ p.\ }                                           \tag{1}
\]
The equality is telescoping at equal endpoint values. All measured prices are finite on P. This also applies to edges by subdivision with a new internal site carrying their measurement, splitting the cost arbitrarily into nonnegative parts.

For proper crossings between actual classes A and B, with no intermediate labels or direct label-label edges, combine just the A labels at s and B labels at t for this calculation. Keep original incidence data, allowing parallel edges. Every simple s,t path restores a proper crossing at the actual ends. Equation (1) holds for the ordinary sites with d at both ends. It does not use the price through any particular original label as that end value. Additive end charges can be included on the incident edges when nonnegative. Arbitrary pair-dependent shifts require the distinct qualification in §5.

## 2. A stronger form for an ordered list of sites

Take any ordered subsequence \(x_1,\ldots,x_k\) of different sites of P, \(k\ge1\). For each successive pair set
\[
          b_j=\min\{\mu(v):v\in P[x_j,x_{j+1}]\}.
\]
We prove
\[
                     p\ \ge\
                  \sum_{i=1}^k\mu(x_i)-\sum_{j=1}^{k-1} b_j .   \tag{2}
\]
Taking one site at each successive local maximum of the age sequence (one per plateau) gives (1), since its rises are the successive gains over the intervening minima and the initial d. The constant case needs just one site. In particular any three sites x,z,y in this order obey
\[
                         \mu(x)+\mu(y)\le p+\mu(z).
\]

Induct on k for all paths. At one site use the definition of its age. If an intervening minimum equals one of its two endpoint ages, remove that endpoint. This does not decrease the right side of (2): a neighboring pair of minima is replaced by their minimum, and the canceled endpoint equals one of them. At an end just cancel equal terms. Thus assume both ends of each intervening segment have strictly greater age than its minimum.

Let q be the least intervening minimum, attained at z between the first and last designated sites. Take a simple path Q of cost q through z. Every site of Q has age at most q. In particular none of the designated sites belongs to Q, and every common site between the first and last on P has age exactly q.

## 3. Two orders on the common sites

Call the common sites strictly between \(x_1\) and \(x_k\) in P order the middle list. The rest are the outside list. Both are nonempty since z is in the middle and s,t are outside. Partition P into blocks between consecutive common sites in **P order**. At least two blocks contain designated sites. For a block I containing a nonempty group of these sites, let \(e_I\) be their expression on the right of (2), taking just the group and its own internal intervening minima, **minus q**. Put \(e_I=0\) at an empty group.

Between successive nonempty groups the intervening minimum is q, since some common site occurs there. Therefore the full target in (2) is \(q+\sum_I e_I\). Each nonempty group is smaller than k.

Assign to a block I the reduced cost \(p(I)-e_I\). If I contains a group and has ends u,v, replace the part of Q between u and v by I in the appropriate direction. This is simple: the open part of I misses Q. On that new path the group has the same intervening minima, possibly in reverse order. By induction, writing \(q[u,v]\) for the cost **along Q**,
\[
                   q-q[u,v]+p(I)\ge q+e_I .
\]
So the reduced cost of a nonempty block is at least \(q[u,v]\). Every block has nonnegative reduced cost, including the empty ones.

Now choose a pair of common sites x,y in different lists minimizing \(q[x,y]\). Take one with the fewest intervening Q edges at a tie. These are consecutive common sites in **Q order**. Otherwise an intervening common site in either list gives a no-more-expensive pair with fewer edges. Write \(l=q[x,y]\). The P segment between x and y is a union of whole blocks. It contains at least one block with endpoints in different lists. Every such block necessarily contains a designated site since it crosses the first or last of them. Its reduced cost is at least the Q distance of its ends and hence at least l. Thus
\[
                    p(P[x,y])-\sum_{I\subseteq P[x,y]}e_I
                                           \ge l .             \tag{3}
\]

Replace this P segment by the Q part between x,y. Again the result is simple, this time because the open part of the Q segment misses P. A nonempty proper subset of the groups has been removed. Indeed x or y is in the middle, and the other lies before the first or after the last designated site. The remaining designated sites form a prefix or suffix of the original list. Their internal minima are unchanged. Applying the induction to them gives
\[
                      p-p(P[x,y])+l\ge
                              q+\sum_{I\not\subseteq P[x,y]}e_I.
\]
Add (3) to prove (2). No simultaneous installation of the two sorts of replacements is required. In particular the crossing of indices in V953's control is allowed.

## 4. All low hulls, with no factor-two guard

Take \(a\ge d\) and \(F_a=\{v:\mu(v)\le a\}\). Let m be the least price of a path visiting its outside, assuming one exists. This is the least finite site age strictly above a. If P makes r nonempty excursions outside \(F_a\), choose a site of maximum age \(h_i\) on each, and let \(b_i\le a\) be the actual intervening minima. Then
\[
               p\ge\sum h_i-\sum b_i
                    \ge m+(r-1)(m-a),\qquad
               r\le\left\lfloor\frac{p-a}{m-a}\right\rfloor.   \tag{4}
\]
It follows that **every** least outside-visiting path makes exactly one excursion, and the same holds throughout the outside-visiting window
\[
                                m\le p<2m-a .                  \tag{5}
\]
This conclusion holds however small \(m-a>0\) is. It does not imply that all paths of such prices leave the hull. The hull can contain high paths.

More precisely, if P minimizes cost through any one of its sites, then the maximum age on it is p. Equality in (1) forces the ages to be weakly increasing up to that site and weakly decreasing thereafter. All strict superlevel sets on P are single intervals or empty. For any two different sites of maximum age every intervening site has that same age. Thus a minimum outside path has one excursion **simultaneously for every lower threshold** at which it leaves the respective hull.

The bound is sharp at many excursions. Take a series chain of r edges of cost one, with a private bypass of length \(1+h\) in parallel at each (unit physical edges, \(h\ge1\)). At \(a=d=r\) the path using all bypasses has price \(r+rh\), and \(m=r+h\). At any even \(h\ge4\) with \(h+2\) not a power, this is even a simple dyadic-free chain. All cycles are within one block. The internal subdivision sites have degree two.

## 5. Exact physical transfers and fixed shifts

For a two-pole opening with the exterior bank of V953, apply (5) to the **original** hull. The two F flanks of any path in (5) are disjoint, so its price is a genuine sum of one inside price and the cost of an access pair in F. Conversely any such combination gives a simple outside-visiting route. In particular
\[
               m=\min_{Z,c\ne d}
                    \big(\min\mathcal L_Z(c,d)+\tau_{cd}\big)    \tag{6}
\]
without any upper bound on a relative to m. Here Z ranges over outside components with at least two contacts and \(\tau_{cd}\) is the actual least combined cost in F as in [AccessCosts](AccessCosts.md). Uses of d as a contact in (6) are local to that display. The same statement holds at a two-color opening for compatible contact pairs with the least disjoint cost to opposite labels. A minimizing path uses both an actual minimum inside price and an actual minimum pair of flanks. Replacing either by a cheaper choice would decrease m. At \(a=T-u-1\) for the original bank the window extends by at least \(W+1\) integer steps beyond m because \(m-a\ge W+2\).

In [WindowProduct](WindowProduct.md) with arbitrary shifts, let \(A_0=T-u-1\) and let \(\mu_*\) be the least adjusted price **visiting the outside**. Suppose the physical hull at \(a=A_0-L\) has a low path and a path visiting the outside. All prices visiting the outside are high, since \(p>a\) implies \(p+e>A_0\). Let \(m\) be their least physical price. Then \(m\ge\mu_*-U\). For a window of outside adjusted prices through \(\mu_*+\Delta\), (5) applies if
\[
              \mu_*+\Delta-L <2(\mu_*-U)-a
             \quad\Longleftrightarrow\quad
              \Delta+2(U-L)<\mu_*-A_0 .                         \tag{7}
\]
For example \(\Delta+2(U-L)<W+2\) suffices. Neither a ratio threshold for hull closure nor a lower bound of m above twice a is required. In this case use all the product and rank conclusions for **outside offers** in that window, with \(D=\mu_*-U-a\) and the stated order of selections. When the hull is already known closed to high prices, outside offers are exactly the high offers. The old stronger guard in WindowProduct is sufficient but unnecessary.

## 6. Checks and limitations

[The path checker](check_variation.py) computes actual ages over all simple paths on the connected graph atlas through seven vertices, then uses weighted and series examples. It checks the exchange construction including tied zero costs. [A smaller independent search](probe_exchange.py) uses integer weights on two path orders with private edge copies, over all orders through six common sites. The direct proof does not require distinct edge copies. A numerical inequality about minimum prices along one route gives neither a high crossing outside a hull covering the entire graph nor a bound on the total number of levels in the actual host.

## 7. Every site in one owner, not just the first price

In the same root test take **any** ordinary v of finite age above a, in the particular component Z off \(F_a\). For different contacts x,y of Z, let \(\mu^Z_{xy}(v)\) be the least price of a proper x,y passage in Z through v. Use infinity if none exists. Then
\[
                       \boxed{\mu(v)=
                \min_{x,y}\big(\tau_{xy}+\mu^Z_{xy}(v)\big).}    \tag{8}
\]
At proper two-color ends retain the compatible pairs and use the opposite-color access cost. This formula holds for every a below the given age and at least d. Indeed any minimum witness for v is unimodal, hence makes just one excursion at a. It enters **this** component. The true outside flanks and true inside passage through v can be separately minimized at those same contacts. Conversely every finite option on the right lifts through v. In particular deleting all sibling owners leaves the whole age profile of Z unchanged. This works simultaneously as a statement of individual minima, without requiring disjoint optimal choices for different sites.

There is an exact sweep in increasing age. At the next new age m above a, every new vertex lies on an actual shortest proper passage inside its own outside component at a pair with \(\tau_{xy}+d^Z_{xy}=m\). All open sites on this chosen excursion have age m. Conversely all such shortest excursions supply only sites of the new layer. No larger physical path collection or tie-break needs to be enumerated to decide the next vertex set, although the two disjoint access costs have to be computed correctly. The same formula applies to specified edges outside the induced hull by the alternating site and edge version.
