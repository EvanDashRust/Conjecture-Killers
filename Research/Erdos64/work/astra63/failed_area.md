# Growth inside the unbounded failed part

Use the fixed true-slot and order-comparison hypotheses of [true slot gate](true_slot_gate.md). Its first and second conclusions are applied as sparse-family statements, without a rate. This note uses the uniform patch extraction from [weighted carrier cut](weighted_carrier_cut.md) with the hereditary circuit mean of [nested success](nested_success.md).

Choose a family of failing original hanging sides, private off the sparse cut C, with accesses from distinct sources of the fixed-end longest physical P. Initial logical access lengths are bounded. In each define T to consist of the entry x and **all** the failed logical blocks, with bridges included. It is connected and distinct from the successful children hanging from it. A contact to C is an actual slot. A maximal successful side hanging directly from a T site may have unbounded order. Work on a contrary family of at least \(\rho m\) records, for fixed positive \(\rho\).

## What the gate excludes in T

Outside a negligible set of records every edge in T is bare. Moreover for each fixed positive integer K there is no 2-connected patch in a failed block with the following property: simple passages between **every** pair of distinct patch sites offer a translated menu of diameter at most K and difference gcd one or two. Indeed for the failed block with its specified entrance, and any other vertex in it, there are disjoint links from these two vertices to two distinct patch sites, allowing trivial links and trimmed to first hits. They exist by 2-connectivity. The patch prices then give the same menu for that pair with its own translation. Select one offending block per record and apply the block version of [true slot gate](true_slot_gate.md). A fixed witness anywhere in T therefore costs only \(o(m)\) original records.

By diagonal thinning one may exclude every such patch through some threshold \(K_i\to\infty\), omitting \(o(m)\) records. Choose a nondecreasing slowly diverging integer allowance f so that \(f(c)\le K_i\) at every possible circumference c up to the order of the current logical graph. For example, for each j pick the last index with \(K_i<j\), and start allowing j beyond the largest order through that index. Make the successive starts strictly increasing. Thus no eligible patch of [weighted carrier cut](weighted_carrier_cut.md) can lie wholly in T. This use of eligibility needs only the contained all-pairs menu and the absence of nonbare failed edges.


## Pressure at every fixed price threshold

Fix a cutoff H. Flag each site of T having a successful child, not included in T, of first-hit maximum exceeding H. Count flags by **sites**, with no multiplicity at the site. Then there is \(\epsilon_H>0\) such that except at \(o(m)\) records,
\[
                     \#\{\text{flags}\}\ \ge\epsilon_H\,|V(T)|.
\]
More generally, for any threshold \(s_i\to\infty\) we may simultaneously require that every site set \(U\subset T\) with \(|U|\ge s_i\) has
\[
 \#\{\text{flagged sites in }U\}
     +\#\{v\in U:\ v\text{ has a T neighbor outside }U\}
                    \ \ge\epsilon_H\,|U|.                       \tag{1}
\]
This statement concerns unbounded portions of the failed part. It does not bound \(\epsilon_H\) away from zero as H increases.

To prove (1) take a positive subfamily of exceptions at one H and select one such U per record. Form a single logical region of all selected induced sets together with the following additions.

* Keep C and the actual contacts to C; mark and forbid C. Include and forbid each original entry that occurs in the region, and count it as damaged.
* At the selected sites include all maximal successful children directly attached there whose first-hit maximum is at most H, with their true contact slots to C. Mark and forbid all flags and all indicated T boundary sites.

After these operations every other site retains its full logical star from the host. In particular an arbitrary number of omitted large children at one joint cost only that joint. Distinct records have no old incidence between their open sides except through C. At a selected entry nothing is assumed about the rest of its star. Every origin in A present in the region is already among the forbidden sites.

The total order n dominates \(\sum |U|\gg m\), and the combined damage and forbidden bill is at most \(O(m)+2\epsilon_H\sum |U|\). The word 'combined' allows a site to be charged once for each role.


Use the uniform patch lemma at fixed lower logical circumference \(r>2H+2\), choosing \(\epsilon_H\) smaller than a quarter of its tolerance for the already fixed f. The resulting eligible 2-connected patch avoids all forbidden sites. After deleting C, the only attachments of a restored successful child are at its one joint. A 2-connected patch must therefore be inside T or inside one restored child including its joint. In such a child every nonbridge block with the chosen entrance and one exit admits a passage of at least half the logical circumference by the two-link test. The central-block description in [true slot partner](true_slot_partner.md) accounts also for an initial bridge or singleton center. Thus the child cannot contain a patch of the required circumference. Inside T every 2-connected patch lies in one failed block, already excluded. This proves (1).

The entire T has growing order after thinning by the bounded-witness argument in [true slot patterns](true_slot_patterns.md). Indeed otherwise select a deepest failure and include the bounded part up to that block in the bounded pattern together with the original access. This gives the first conclusion. In particular a deepest failed nonbridge block of diverging circumference cannot be isolated as an unmarked growing bare block with just sparse successful sides at its internal sites. At such a deepest nonbridge, (1) either sees many sites bearing successful sides of large first-hit price or many attachments to the remaining failed bridge trees.

There is also a local path bound. In a deepest failed block, on any strand of interior bivalents away from its entry the unary argument in [failed depth projection](failed_depth_projection.md) applies. Choose W, V, D or R as there, using stems trimmed at first hits of the short test paths. On a large cycle or long strand every tested connector can be taken in the block away from the entrance. Hence there is a uniform bound on such bivalent runs in all but \(o(m)\) original records. Large circumference of that block then needs many internal vertices branching in the block itself. This does not settle arbitrary large circumference with the flagged sites of (1).
