# Projection with a menu, using its prices before differencing

30 December 2026 UTC. This extends [power-link projection](SignedTripodSaving.md) to arbitrary menus with a small-prime condition. The same argument with difference gcd at most two extends [the adjustable tail](adjustable_bare_tail.md) on the narrow rail. In the first result the gains need not generate the full odd part of a modulus.

## 1. A projection for private link menus

Take t disjoint physical paths of at most B sites each. Between different paths take links at distinct contacts, with at most h links per unordered pair of paths. At each link take any menu of paths at its two specified contacts, avoiding all the bin paths internally and with supports private across links. Prices are positive integers at most B, with no restriction on the number of options or the overlap at the same link. Write \(z=B/h\ge1,\ W_0=\lceil z^{.014}\rceil\), and assume
\[
                 \log_2(2Bt)\le z^{.0001}.
\]
Fractional h at least one is allowed. Suppose that for each link **no odd prime through** \(W_0\) divides every price of that link. Then the number of links in a dyadic-free union is
\[
                              O(t B z^{-.001}).                  \tag{1}
\]
For instance a common displacement of 15 between prices 6 and 21 cannot be used to assert this hypothesis, since both are divisible by three. The menu \(\{6,10,15\}\) does qualify although every two of its entries share a factor.

### Where the residue is corrected

Fix one representative price per link and its witnessing path. Repeat [the parent proof](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) with these representatives, taking \(n=t\) directly. Its small-core reduction is unnecessary since \(\log^3(2t)=o(z^{.004})\) as z grows. All estimates on contacts in the parent, turning length, and repeated pairs use only the price bound B, distinct contacts and the multiplicity cap h. A parent is an actual simple physical cycle at these choices. Keep the thresholds, classes and saved lists of §§2–3 of that proof, using the one representative in the price residue for a class.

Thus one gets a chain with \(K=\lceil z^{.120}\rceil\) active turns alternating with passive visits. There is a step W progression, \(2\le W\le W_0\), at the actual representative link prices. One provisional member from each of the external end lists fixes the residue of the chain modulo W independently of the eventual list entries. At the last active label, the incoming record has representative price congruent to p modulo W. The extension by two fresh links, one to a fresh passive label and one to a new active label, can be repeated \(2W_0\) times in that class. The turns match the incoming coordinate at every step modulo W and are on the corresponding sector. All these links have representative price p modulo W. At a new last label the new end list has the same external link price modulo W as the previous list. The cost of excluding visited labels remains \(O(hz^{.004}(K+W_0))=o(hz^{.990}/W_0^5)\) per step.

Write u for the odd part of W. Split \(u=u_0u_1\) into coprime factors, putting into \(u_0\) the full prime powers whose primes divide p. A representative in this class is zero modulo each prime of \(u_0\). By hypothesis the menu of each new link, on subtracting its representative, contains zero and generates the entire additive group modulo \(u_0\). Indeed a proper subgroup would require divisibility by one of those primes on every original price.

Take \(u_0-1\) two-link extensions. On just the **first link of each** vary the actual choice. Their differences attain every residue modulo \(u_0\). Starting with the singleton zero, each addition increases size by at least one until full, since otherwise the nonempty proper partial sumset would be invariant under a generating set. Choose the options giving chain residue one modulo \(u_0\). All endpoint coordinates are unchanged. Finally use at most \(u_1-1\) further extensions at the representative prices. Since \(2p\) is a unit modulo \(u_1\), their number can produce residue one on that factor. These last moves preserve residue one modulo **each prime** of \(u_0\), since their step is \(2p\). They need not preserve residue one modulo all of \(u_0\). The final residue a is therefore coprime to u, sufficient for the closing argument.

The number of new links and turns remains \(O(W_0)\) and their new prices are at most B per link. Thus the common progression window, the counts in the simple end graph and the final thinning of [§5 of the power-link proof](SignedTripodSaving.md#5-extracting-a-simple-end-graph) are unchanged. In particular for each of W consecutive even logical lengths k there is a simple physical cycle with its available prices including every integer of residue \(ak\bmod W\) inside \([kKD/8,kKD/2]\), where \(D=\lfloor Bz^{.002}\rfloor\). The largest of these k is less than twice the smallest. For a dyadic P in the common interval prescribe
\[
            k\equiv a^{-1}P\pmod u,\qquad
            k\equiv0\pmod{W/u}.
\]
These prescribe an even residue modulo W since W is even in the construction. One of the k works, and the large P is divisible by \(W/u\). Thus \(ak\equiv P\bmod W\). A selected path in a fresh link has exactly its old tips and cannot meet any other support internally. Each extension is used only once on one circuit. This proves (1).

## 2. A tail for arbitrary low-gcd menus

Use [the maximizing stopping rail](adjustable_bare_tail.md#1-conclusion). Keep the score conditions, common actual tips, disjoint full supports, protected ends and domain there. A designated return of price p still uses its whole-slot maxima. Replace the two adjustable routes by an arbitrary finite menu of proper paths of prices at most p whose **difference gcd** is one or two. The routes can be different, and none of the individual pairs of prices need differ by one or two.

Write \(F_g(T)\) for the maximum possible number of such records with \(p\ge T\). We still have
\[
                      F_g(T)=O(n T^{-\xi}\log^{10}(2n)),
              \qquad \xi=\kappa/10^6,                         \tag{2}
\]
where \(0<\kappa<1/10\) is the common saving exponent in that setting.

Only the following changes in [the proof](adjustable_bare_tail.md) are needed.

* For the two-bin estimate in its §2, take the same interval transversal and the same designated choices. Every retained menu qualifies for (1) with multiplicity one, since an odd common prime on all prices would divide their differences. Retain physical bins of size at most \(4D\). The bound on \(\log_2(2Bt)\) holds by \(D^\xi\ge\log^5(2n)\). Thus the inter-bin loss becomes \(O(nD^{2\beta-.001})\), using \(\beta=\kappa/1000\) throughout this argument. The saving exceeds \(2\xi\).
* At the small bins in §3 the same reasoning costs \(O(nD^{-.001})\). Include **every** offered price for a one-record passage at a node. Its menu has difference gcd at most two, so the doubled count still applies by parity normalization and the extra reserved unit.
* Apply the same cuts and the same comparison with \(F_g(D^{1+\xi}/2)\). A cut site discards at most one record including all its witnesses. Each proper witness staying off S has its open part in one component off \(A\cup S\), unless it is a chord. Hence the disjoint contact hulls preclude any such witness entering the upgraded component of another record. There is no multiplicative cost for retaining all the old options.
* In a paired detour the changes at just one traversed rung include all differences in its menu. Thus the increment set containing zero has gcd one or two. This is exactly the input of [the batch lemma](batch_gains.md#1-an-integer-lemma). No single small change is needed for the price equation at the packet ends. The bound for repeated gains uses only the designated returns and the enlarged menus at the nodes.

Finally \(L^{110}H=O(nD^{110\xi-\beta})=O(nD^{-2\xi})\) with \(H=nD^{-\beta}\), \(L=\lceil D^\xi\rceil\). The same decreasing induction proves (2).

## 3. When a bare two-terminal region qualifies

Take a family of proper bare returns of lengths at least T on this rail. For each suppose we have a private bare two-terminal graph between its tips containing the return, entirely off A otherwise, every edge lying on a through path and with the complete graphs disjoint including tips. Consider all these actual through paths, avoiding the protected sites. If their lengths have difference gcd one or two, take the maximizing path in each graph for designation and use (2). Thus in a bank of size \(nT^{-o(1)}\) with \(\log n=T^{o(1)}\), after losses \(nT^{-\Omega(1)}\) **every such graph is exact or has all lengths in a single class modulo some integer greater than two**. The modulus can depend on the graph.

In particular take regions with all internal bare stars restored by private D or W attachments to one vertex per region as in [short strands](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path), under those comparison hypotheses. That theorem would reduce every exceptional graph to a path of at most three steps. Thus no such growing family exists.

The first projection does not by itself imply (2) under just a gcd condition on prices. In heavy pairs the proof also needs controllable differences on a horizontal terminal passage. A concrete additional consequence using prices alone concerns a matching of bare returns of span at least d and prices at most \(d/8\). Take physical bins of \(B=\lfloor d/4\rfloor\) sites, with \(t=O(n/d)\), losing ends and protected portions as appropriate. Restrict to pairs with multiplicity at most \(B/z\) for \(z\to\infty\) satisfying the logarithm bound. If each retained link has such a private menu, the records lacking a common odd prime divisor through \(W_0\) cost \(O(nz^{-.001})\). Otherwise a surviving link at a light pair must have a small odd prime common to its allowed prices. There can be different primes at different links.

The [finite controls](check_menu_projection.py) and [receipt](check_menu_projection.txt) test the unimodular residue choice on concrete mixed composite moduli. These tests do not check the geometric or growing-sequence inputs.
