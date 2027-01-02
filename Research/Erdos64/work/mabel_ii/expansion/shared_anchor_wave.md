# A wave of adjustable ears anchored at prescribed path sites

2 January 2027 UTC. This concerns an ordinary path price at a fixed scale, with a choice of where to install one bounded network supplying k independent unit changes. It gives a large family of **actual short adjustable ears** when every path carrying such a network misses a prescribed band. Neither the original path nor the ears are assumed to be shortest.

## 1. Statement

Let X be a simple 2-connected dyadic-free graph of order \(n\le2N\), z sites below degree three, with strict numerical one-defect comparison below N. Use [guarded disjoint paths](radial_uniform_all.md#1-statement-and-order-convention), [bounded private networks](finite_private.md#1-local-lemma) at a fixed \(k\ge1\), and [the frontier rank calculation](expander_front_rank.md#1-lower-bound-for-any-edge-wave). Write \(\tau_s\) for the binary cycle-space codimension in X of the span of the simple cycles of lengths at most s, \(s\ge3\).

Take a true m-edge path P with different ends, and one of these setups.

* The ends are joined by a prescribed edge e outside P. Keep e as marker and test paths avoiding e. One can also take all paths between the prescribed ends when e is present.
* P is a proper passage through a full two-contact open set U in X, allowing the original low sites there. Thus only the ends of P are exterior labels. Use an actual path of length at most s between them outside U. Keep this path as the marker and test proper prices. For example when \(\tau_s=0\) a short such marker exists given any exterior bypass, by [the mixed incidence test](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece).

In the first setup the working open sites are all vertices except the two ends. The marker has no interior site there. In the second setup no open site of U can have an X neighbor in the marker interior. Thus in both cases every working open site has its full X incidence set inside the working graph with the two contacts.

Assume
\[
                 m\to\infty,\qquad
                1+z+\tau_s+s\ln(2n)=o(m).
\]
Call a test path adjustable if it traverses a bounded two-contact network of [the local lemma](finite_private.md#1-local-lemma), in which k independent unit changes are possible. The chosen network can vary with the path. Fix \(0<\eta<1/4\). If no interval of width k so realized lies in
\[
                              [m-\eta m,m+\eta m],
\]
then, with \(R=C_k s\lceil\ln(2n)\rceil\), there are
\[
                        \boxed{\Omega_{k,\eta}(m/R)}
\]
proper P ears, private off P **including the variable parts**, each of the following form.

1. Its tips have coordinate separation above \(\eta m\).
2. All its \(2^k\) indicated choices preserve the two tips, have prices at most R and are open off P in the working graph.
3. Their endpoint pairs form a forest on the true P sites. Each selected ear has one designated tip new at the time of its selection. There is no bound on the multiplicity of its other tip.

There are also \(\Omega_k(m)\) ears with distinct designated starts and with mutually disjoint **open adjustable networks**, allowing intersections of the other access paths in this latter list. At bounded original damage and polynomial m, the rank input may be taken at \(s=n^{o(1)}\) along the sequence by [the fixed exponent hierarchy](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) at successively smaller fixed exponents, or by the quantitative version under its own assumptions. In that setting the first count is \(m^{1-o(1)}\).

## 2. A short witness with one unblocked tip

We prove a local selection. Let D be blocked sites on P including both ends, Z any blocked working sites off P. Also specify a set B of sites to avoid in the **open adjustable network** alone. Suppose each of these three counts is at most \(\epsilon_k m\), with \(\epsilon_k>0\) sufficiently small. Then we can choose an adjustable simple path with

* one end in \(P-D\) and the other a different site of \(P\cup Z\),
* open part in the working graph off \(P\cup Z\),
* all the indicated unit options of cost at most R, with their open network also off B.

The bound R can cover the **entire number of vertices off P** in the union of one witness, its alternatives and the selected bounded network. The members of B need not be avoided by the other portions of the witness.

Start with the entire actual cycle P plus its marker. Add edges in waves, keeping the current subgraph F connected. Every added edge will have a witness from \(P-D\) to another site of \(P\cup Z\), open off \(P\cup Z\), using only working edges and of length at most js after j rounds. The two original portions of the cycle require no such invariant.

At a site v of F incident to a missing X edge consider any s-short simple X cycle making a mixed turn there, with old edge f and missing edge h. Skip v in D, in Z or on the marker. At each other such site use one mixed turn whenever available.

* If v is on P, take the cycle from v along h to the first new visit to \(P\cup Z\). If f is a P edge this visit exists before returning to v. Otherwise f has an old witness ending at v. Stop also at the first hit on that witness different from v. If this earlier stop is an interior hit, replace the part between v and the hit in that old witness by the new portion. It retains the unblocked end at v. If the stop is in \(P\cup Z\), the new portion alone works.
* If v is off P, f has an old witness W and v is internal to W. Follow the cycle along h to the first other site of W or a site of \(P\cup Z\). Such a stop exists since the other end of f is on W. On hitting W replace the indicated portion of W, reversing the new part if necessary. On hitting a new terminal outside W take the old approach to v from the unblocked P end of W, then the new part.

The last step works independently of which way f faces in W. At an old-terminal hit the replacement in W keeps both original ends, even when the hit is the unblocked end itself. Every new witness therefore has different ends and contains the whole inserted portion. Nothing outside the working graph is reached before a terminal, by the two-contact property. Insert just these portions, using only **previous-round** witnesses in the argument. This proves the invariant.

## 3. Why the wave must reach a private network

Write w for the order of F and b for the number of sites with a missing X incidence. At least \(b/2-1-\tau_s\) of those sites support some mixed turn in the full short list. Indeed the map taking the parity on the old F incidences at these sites has image of dimension at least \(b/2-1\), by [the incidence multigraph proof](expander_front_rank.md#1-lower-bound-for-any-edge-wave). Restricting to the short span loses at most \(\tau_s\). Each nonzero coordinate in that restricted image has a short generator with one old and one new edge at that site. Removing the forbidden bases costs at most \(|D|+|Z|+s+1\) coordinates. The new edge h at each surviving site is added, and counted at most twice. Consequently the edge gain in a round is at least
\[
                    b/4-(\tau_s+|D|+|Z|+s+2)/2 .              \tag{2}
\]

Fix a large constant A in terms of the private-network threshold \(C\) for k, for example \(A=100(C+1)\). For a sufficiently small fixed \(\lambda>0\) one must have \(b>\lambda w\) whenever \(w\le A m\) at large m. Otherwise F itself has at most \(z+b\) low sites, and P lies in a true 2-connected subgraph of F by the original marker. The guarded single-path estimate applied **in F** gives
\[
                  m\le C' w\left(\frac{2+z+b}{w}+\frac1N\right)^\delta .
\]
Choose \(\lambda\) sufficiently small to contradict this using \(w\ge m\) and \(N\ge n/2\). This use of the whole original path as seed allows a fixed number of blocked sites per unit of its length.

When \(w>A m\) and \(b\le\lambda w\), mark all missing sites, all original lows of F, all P and marker sites, and Z and B where present. By decreasing \(\lambda\) and then \(\epsilon_k\) the total is below \(w/C-1\). The local lemma gives a private bounded adjustable open set, avoiding every mark. Choose an edge at that set. Its witness under §2 has both ends outside the open set and traverses it between its two actual contacts. Replacing the whole transit by the k changes preserves simplicity and all restrictions, because the only entrances are the two contacts and all open sites are outside \(P\cup Z\). No additional labels are introduced.

If this step has not happened, (2) gives a fixed positive multiple of w new edges per round on taking \(\epsilon_k\) small. Every such F has \(O(w)\) edges by [the comparison partition](radial_cut_power.md#2-a-family-induction) and \(w\le n\). Thus this multiplicative growth must stop in \(O_k(\ln(2n))\) rounds. The cost of the final change and the order of its whole network are bounded in terms of k, so increasing \(C_k\) gives the stated R.

## 4. Preserve privacy and stop at previously used sites

First apply §2 repeatedly with Z empty. Put earlier designated starts in D and all earlier open adjustable networks in B. There are at most a bounded number of new marks per choice. Thus \(\Omega_k(m)\) starts are possible. Every resulting P ear must join P sites separated by more than \(\eta m\), since otherwise its options in place of that short P portion give the prohibited adjustable interval inside the band for \(R<\eta m\). This proves the last assertion of §1.

For the fully private count start again. Put all previously used P tips in D and all previously used ordinary sites off P in Z, including every chosen adjustable network and its terminals off P. Keep just the graph of the selected arms and their recorded networks, without additional ambient edges. Take \(B=\varnothing\). At each step we add at most R sites to Z and two sites to D. Thus at least
\[
                   J=\left\lfloor
                      \min(\epsilon_k,\eta)\, m/(10R)
                     \right\rfloor
\]
successive steps are possible. We may increase R by a fixed factor so the full number of added sites is covered. At each step the entire old Z has size at most \(\eta m/10\).

A step ending back on P creates a new connected open component of the selected graph off P, with at least one open site since a private network is used. A step ending at a site of Z adds to exactly one earlier such component. It cannot merge two components. This holds even with the alternative choices included, since the open adjustable network avoids Z and its poles are on the selected path. At each step with a P end already used, only the physical end itself can coincide, and components here are always counted **after** deleting P.

If a step starting at a new P site p ends at a vertex in an old component W, take **any** old P contact q of W. From the entry to W there is an actual simple path in the selected graph of cost at most \(|W|\) to q, open within W. This path need only exist for the chosen q. The fresh arm concatenates simply with it for every one of its options, meeting W only at the entry and meeting P only at p and q. We do not vary the old path. Since \(R+|W|<\eta m\), separation at most \(\eta m\) between p and q would give the forbidden interval by substitution on P. Thus p must be farther than \(\eta m\) from **every** old contact of that component. The two tips of the first associated P ear have the same separation by the preceding argument.

Consequently each component ever created has at most \(1+1/\eta\) different P contacts, and at most that many steps can be charged to it. There must be \(\Omega_\eta(J)\) original P-to-P steps. Keep only those. Their open supports are disjoint, and each of their endpoint pairs had a fresh P site when it was chosen. This proves the forest assertion and completes §1.

## 5. A constraint on orders

In this fully private list, two strictly interleaving pairs must have total tip displacement greater than \(\eta m\) for large m. Otherwise reverse between the inner tips, using both ears. Every option on the first, with any fixed indicated option on the second, lies inside the band because \(2R<\eta m\). One activated ear suffices for a contradiction. Similarly any collection of these steps fitted into the endpoint and paired-strip tests must respect the exclusion even when just one activated step is used.

This does not guarantee coverage at all parts of P. In particular a nested matching can yield many changes on a free path but only one on a terminal path of the rail with those matching edges. We have no implication here from the order of a weighted path to the number of its marked edges lying on a single cycle. A shared P hub can also receive many of the true ears.

[Finite checks](shared_anchor_check.py) and [receipt](shared_anchor_check.txt) test anchored first-hit transitions, disjoint extensions and the geometric charging of component growth.
