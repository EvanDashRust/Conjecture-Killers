# A power-of-two difference gcd on a pair of available ports

29 December 2026 UTC. Written graph argument. The gcd here is taken over **differences** of through lengths. One pair may be chosen after the available sites are known.

**Theorem.** Let J be a finite simple 2-connected graph with no 4-cycle and no 8-cycle. Let A contain at least two distinct vertices. Suppose no two degree-two vertices outside A have a common neighbor in J. Then there are different x,y in A such that the lengths of simple x,y paths in J are nonconstant and the gcd of their differences is a power of two, including one.

Call the bivalent sites in A available and the other bivalent sites marked. Higher-degree sites of A may be used as terminals too. All length statements refer to J. For a 2-connected logical cell with any nonbare slot the analogous conclusion for two available sites is immediate since some simple path between them goes through that edge and the slot can change its price by one.

## A consequence of the clean-strand argument

We use [clean strands with no exceptional bivalent](clean_strands.md#decomposition-and-clean-pieces). For this special case only, the condition about a path of length six between marked sites is unnecessary. To verify this point, a network completed to a 2-connected graph by the edge joining its two poles has the following property. Suppose all bivalents other than its two poles are marked, no two marked sites have a common neighbor, there is no square or octagon and all through lengths agree modulo some h>2. Then the network is a path of at most three edges.

Indeed a maximal chain with marked internal bivalents has length at most three and chains longer than one form a matching when viewed as skeleton links, by the common-neighbor test alone. In a deepest nonseries opening all links are such chains. Parallel alternatives must agree in length, impossible by simplicity and the matching condition. In a rigid opening every link interior to a band satisfies 2w=0 modulo h by the band argument there, so is stretched. Connectedness of each band and the matching condition leave just two sites per band with one stretched rung. The local completion is K4 and all links at the rung ends except the rung are bare units. At the first terminal, switching the entrance and taking the rung forces h to divide its length. Thus h=3 and every rung has length three. One band gives a square and successive bands give an octagon. This is exactly the no-exception proof and uses no six-step marked path. In particular a nonpath in this setting has difference gcd one or two.

If at most two bivalents of J are available, choose two sites of A including all its available bivalents. Applying this consequence to J with those poles proves the theorem. Henceforth there are at least three available bivalents.

## A deepest nonseries skeleton

If J is a cycle of length r, at least half its sites are available since no two marked sites have cyclic displacement two. As in [the rim switches](ShortRimQuotients.md#1-hub-marks-and-the-surviving-switches), two available sites occur at displacement floor((r-1)/2), giving difference one or two.

Otherwise root the reduced SPQR tree at a **real edge** and take a deepest nonseries skeleton K. It is a bundle of at least three parallel links or a simple 3-connected graph. The ordinary links, other than the link toward the root, expand into actual strands of positive integral lengths with all internal sites bivalent in J. The remaining link expands into a two-pole network P in J, possibly just one edge. Both its poles lie in K and its open interior misses the strands and K. All skeleton vertices have degree at least three in J. These are the usual SPQR properties at a nonseries node. In particular every interior site of P lies on a through path and its pole-edge completion is 2-connected. The complementary network at any one link has the same completion property.

Call a link available if its open interior contains an available bivalent. At least two links must be available in a counterexample. If all such bivalents lie in a single link, the complementary network has only marked internal bivalents and is not a path, as the nonseries skeleton provides at least two alternatives there. The clean-strand consequence gives through variation of gcd one or two. Extend these alternatives to two available bivalents of the single link by two disjoint paths to its poles. Such paths exist by 2-connectivity, and cannot first enter the complementary network except at the poles. They extend every alternative by the same cost. This proves the assertion.

If P has no available bivalent, the same argument applied to P itself shows it must be a pure marked strand of at most three edges, since there are two available bivalents off P. Count it as an ordinary strand in this case. Otherwise P is available. When selected, represent it by any fixed through path containing a chosen available bivalent. When not selected, use any one through path. All nonavailable links are now pure strands of length at most three and all nonavailable strands longer than one form a matching. For parallel links, in particular, at most one can be nonavailable of length greater than one.

## Restriction from a pair on different links

Choose two distinct available links e,f, a site x internal to e and a site y internal to f, both available bivalents. Use the above representative for P. If this terminal pair fails the theorem, some odd prime p divides all differences of its lengths, taking any odd prime if the lengths are constant. Then

    p divides the length of every unselected link,
    p divides l_e-2t for x at position t along the strand e,
    and the analogous assertion holds on f.                     (1)

Here lengths and positions can also be measured on the chosen representative of P.

In the bundle case, for each third link compare the four paths leaving x and entering y via their two possible poles, using the third link when the poles differ. Adding the two cross choices and subtracting the same-pole choices gives twice the third length. Since p is odd this proves the first assertion. The rest follows by comparing individual paths.

In the rigid case subdivide e and f at x and y and add xy. This is a new simple 3-connected skeleton. After deleting at most two old vertices, the surviving old graph is connected by projection and the two subdivisions still reach an old vertex together since e and f differ. After deleting x and at most one old vertex use connectivity of K with one vertex and one edge lost, and likewise for y. After deleting both x,y use connectivity of K-e-f. No proper three-edge cut can contain xy. Both shores would contain old vertices, and projecting back to K would give an edge cut of size at most two.

All x,y paths avoiding the added edge have congruent weights modulo p by actual expansion. By [the interior-link lemma](interior_weights.md) twice each unselected weight is zero modulo p. This gives the first assertion in (1). The old endpoints of e can each reach either old endpoint of f in K-e-f, using a trivial path at a common vertex. All these paths cost zero modulo p. Comparing the resulting x,y paths gives the remaining assertions.

## Choosing the pair

Suppose that every pair fails. Any nonavailable strand of length one or two already contradicts (1). So every nonavailable strand has length three.

First suppose at least one such strand exists. Then all the primes in (1) must equal three. For every available ordinary strand e, selecting it with any different available link gives

    3 divides l_e-2t for every available position t of e.        (2)

An even length at least four is impossible since the positions immediately on either side of its midpoint cannot both be marked and give differences plus or minus two. For an odd length the two central positions give differences plus or minus one, so both must be marked. Length three is then not available. At an odd length at least seven, the two positions giving differences plus or minus five must be available by their distance two from the central marked positions. This violates (2). Thus the only possible available ordinary lengths are two and five.

With at least three available links, one can omit an available ordinary strand when choosing the pair, contradicting the first part of (1) since neither two nor five is divisible by three. If exactly two links are available, K cannot be rigid. Indeed |E(K)|-2>=3|V(K)|/2-2>|V(K)|/2 when |V(K)|>=4, whereas the remaining length-three strands form a matching. Thus K is a bundle with exactly one further strand, of length three. An available ordinary length five makes an octagon with it. Two ordinary lengths two make a square. In the remaining case one available ordinary length two and P comprise the available links. There must be at least two available bivalents in P since the length-two strand has only one. The complementary lengths two and three differ by one and extend to those bivalents by disjoint paths as above. This too is impossible.

Finally suppose every link is available. There are at least two ordinary strands. Choose one of least ordinary length h. Length two is impossible by using a pair on two other links. For even h>=4 the midpoint-neighbor argument supplies a position with difference plus or minus two, contradicting (1) when selected. Length three directly supplies a position with difference plus or minus one. Hence h is odd and at least five.

Leave this shortest strand out of the pair. Take another ordinary strand of length l>=h and one further link. It suffices to choose an available position t on the length-l strand with gcd(h,l-2t)=1, contradicting (1).

* For l even the two midpoint neighbors again suffice.
* For l=h or l=h+2, use positions (l-h)/2+2 and (l-h)/2+4, both internal. Their differences are h-4 and h-8, each coprime to h.
* For odd l>=h+4 choose t in [1,h] with l-2t congruent to 2 modulo h. Then t+2 is also internal and the corresponding difference is congruent to -2.

In each case the two indicated positions are two edges apart and cannot both be marked. This proves the theorem.

## Scope

The argument does not assert a single pair of paths differing by a power of two, only the stated gcd. For fixed bounded order this suffices to combine repeated menu types in a balanced projection. An unbounded-order statement would need a separate cost or repetition estimate. Higher-degree sites of A did not have to be bivalent inside the cell.
