# A longest-path test excludes the residual spectrum of Pass 334

Let X be a finite simple connected graph with two distinct terminals s,t. Suppose that it contains **no square**, that every vertex other than s,t has degree at least three, and that its completion by the edge st is 2-connected. The completion is used only for connectivity, and is allowed to contain a square. The terminal degrees in X are unrestricted. Let L be the set of edge lengths of simple s,t paths in X.

**Finite computer-assisted result.** It is impossible that
\[
                       L\subseteq\{8,9,12,13,18,19,22,30,31\}.  \tag{1}
\]
This removes the residual menu of [Vivian 334 §8](https://github.com/EvanDashRust/Conjecture-Killers/blob/74ba7afe120ab807222247eacfb2aae17e61d569/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-334.md) and every nonempty sub-menu. There is no comparison-order premise, no assumption about other cycle lengths and no enumeration of the possible graphs X. In particular it applies to constructed bodies, admissible bodies and real nontrivial slots of [the realized grammar](realized_grammar.md), regardless of the price or size of their surroundings.

The method uses only the positions of a longest terminal path and necessary constraints on pairs and triples of external contacts. Other finite test sets can be substituted. Acceptance by this test is only a necessary condition for realization.

## An elementary spread of two

Under the hypotheses on X, if it has a vertex other than its terminals, its largest and smallest terminal lengths differ by at least two.

Suppose otherwise, taking a counterexample of minimum order. Let R be a shortest terminal path. If R is a single edge, every terminal path has length at most two. Every internal vertex is on a terminal path by 2-connectivity of the completion (use a cycle through the vertex and the terminal edge). Thus all internal vertices see both terminals. An edge between any two of them gives a three-edge path, while without such an edge the degrees are too small.

Hence R has an internal vertex. There are no chords of R, and every internal vertex needs a neighbor off R. Every connected component F outside R has at least two contacts on R, meaning different neighboring vertices there. With just one, deleting the contact would disconnect the completion. If there are exactly two, take F with all incidences to those contacts and only those edges and the internal edges of F. It too has 2-connected completion at its own contacts. Indeed after any single deletion every remaining part of F reaches a surviving contact, or the deletion would disconnect the original completion. The new graph is smaller since R has at least three vertices. Its terminal lengths differ by at most one by substitution on R, contradicting minimality.

For any contacts \(a<b<c\), ordered by R coordinates, take a tree joining them as leaves through F. This uses just one edge at each contact. The minimal such subtree is a subdivided tripod. For a pair u,v of its leaves let \(e_{uv}\) be the tree distance minus its R span. All three excesses are zero or one by substitution. Thus
\[
                    e_{ab}+e_{bc}-e_{ac}=2h
\]
with h the positive length of the middle leg. It follows that \(h=1,\ e_{ab}=e_{bc}=1,\ e_{ac}=0\). Any chosen path between two contacts internally in F belongs to such a tripod with any third contact, by approaching the interior at first hit. Four ordered contacts \(a<b<c<d\) are impossible. The same a,c route would have excess zero in the first triple and one in the triple \(a,c,d\).

With exactly three contacts, fix an a,c route and take any neighbor w of b in F. An approach via w shows w lies on the chosen route since its middle leg must have length one. Its position measured from a is \(b-a\) by the first pair excess, so w is the only such neighbor and it lies on every a,c route through F. Each component of \(F-w\) must meet exactly one of a,c. Meeting neither contradicts 2-connectivity of the completion and meeting both allows a route avoiding w. A component meeting a now has just a,w as its contacts, with its own 2-connected completion by the same deletion argument above. Every a,w path through it can be extended to b with wb, giving spread at most one. This contradicts minimality. The same argument applies on the c side. Thus F has just w. Its two-edge passage from a to c has excess zero, so it and the length-two R interval form a square. This finishes the proof.

## A finite list of possible witnesses

Let U be a proposed finite set containing L and let \(m=\max L\) be guessed from U. Index a longest simple s,t path P by \(0,\ldots,m\). Set
\[
                K=\{m-u:\ u\in U,\ u\le m\}.
\]
An outside route \((a,b,h)\) has ends \(a<b\) on P, misses P internally, uses no P edge and has length h. Every such route satisfies \(b-a-h\in K\), by substituting it in P. A chord is one owner. Every component outside P together with all its P incidences is one further owner. Every internal P position is a contact of at least one owner.

The following list of records is sufficient. Each record has two or three named contacts. Retain the preceding saving test on every displayed route.

* For a chord take one route of length one and span at least two.
* For a component with exactly two distinct contacts retain the two extreme prices between them. These are at least two, with difference at least two by the spread argument on that component with its two contacts.
* For a component with at least three distinct contacts, take **every** choice of a tripod joining three of its contacts as leaves inside that component. Each such record consists of the three pair distances. It is enough to enumerate three ordered contacts \(a<b<c\) and prices \(h_{ab},h_{bc},h_{ac}\) satisfying the saving test for which
\[
        v=(h_{ab}+h_{bc}-h_{ac})/2,\qquad
                   h_{ab}-v,\qquad h_{bc}-v
\]
are all positive integers. Use gaps of at least three between the contacts. Two contacts of the same component at distance one are impossible by longestness. At distance two they would have a length-two bypass, giving a square.

Every actual contact site of an owner can be named in one of its records. In particular every contact of a component with three or more contacts can be used with any other two by a connecting tree on the inside.

## Necessary tests between different owners

Take \((a,b,h),(c,d,j)\) from two records for different owners. Order them lexicographically, so \(a\le c\). They have disjoint open parts and are usable together in the following tests.

* When \(b\le c\), forward substitutions give \((b-a)+(d-c)-h-j\in K\). They can touch at one endpoint.
* When \(a<c<b<d\), using the first route, going backwards on P to c, then using the other route gives \(c-a+d-b-h-j\in K\).
* When \(c<b\), the routes together with the P segments joining a to c and b to d give a cycle of length \(h+j+c-a+|d-b|\). This cannot be four. Zero turns at common endpoints are allowed. Two copies of the same direct chord are not different owners.

Call different records compatible when these tests pass on every pair of their routes. The contacts of a chosen record stand for an actual witness inside its owner. Two different tripods from the *same* owner do not require these independent tests.

## How to bound unnamed contacts

Starting with the whole list, for each active record T form a set \(C(T)\) containing its named contacts. For a tripod add a position z only if for each of its three routes \((a,b,h)\) some active tripod names z and includes that very route triple \((a,b,h)\). The three witnesses can be different. No additional position is allowed for the other two record types.

This is an upper bound on all contacts of the owner of any physical T as long as all physical records are active. Indeed for any fourth contact take each of the three pair paths separately. An approach from the fourth contact through the connected open component up to first hit of the chosen pair path gives the required tripod. It has the same cost h on that pair, and the remaining two costs satisfy the same single-substitution tests.

Remove T if at any internal position \(z\notin C(T)\) no compatible active record names z. Such a z must be supported by a **different** owner. Its chosen record cannot equal T because it names z. Thus the removal preserves every physical record. Repeat through stabilization. All estimates here give the graph more options than might be simultaneously realizable.

## The final compatibility search

Keep a set of still-required internal sites and all active records compatible with the selected records. Start with every internal site and the final active list. Choose any still-required position z. Branch on all remaining records T naming z, removing \(C(T)\) from the required positions and retaining only records compatible with T. If no positions remain this branch passes. A position with no branch fails.

If X exists, a passing branch exists by induction. In a branch following actual witnesses, all sites of every selected owner have already been removed from the requirements. At z one can therefore take an actual witness of a new owner. This proves the necessity of the search, including when some unused records happen to have identical numerical data to selected ones. The depth is at most \(m-1\) because each choice removes its named position. This calculation uses no bound on the order of any exterior component.

## Reproduction and scope

Run `python -B check_live_path.py` with assertions enabled. The driver uses all nine possible maxima in (1), with the full allowed K at each. It branches at a position minimizing the current number of records naming it. For \(m=31\) it starts with 131 chord records, 2,602 two-price records and 19,914 tripod records. The first two simultaneous removals discard 14,714 and 740 records. The remaining 7,193 give no covering branch, with 677 search calls in total. No other maximum passes either. See [the receipt](check_live_path.txt). The use of supersets K makes the result simultaneous over **all** nonempty subsets in (1).

The script also takes a Petersen graph with one edge removed, a Heawood graph with one edge removed and two disjoint Petersen-minus-edge pieces in parallel with ordinary leads. It checks square exclusion, degrees and connectivity after each deletion and computes each literal path menu. All three square-free examples pass the necessary test. They are controls for the projection alone.

This gives a test of an output alphabet using no enumeration through the regional size bound. It forbids an individual menu that survived the cited finite comparison templates. The number of records still depends on the maximum price being tested. A successful projection does not certify a body, and the test gives no upper bound on the set of maxima that could need consideration.

The [independent replay](replay_live_path.py) generates the individual route costs from the full terminal lengths, enumerates the middle leg directly, and constructs all symbolic turns on the ordered endpoints of two chosen edges by testing each set of intervening spine sections for connectivity and degrees. It removes unsupported records asynchronously in reverse order, then branches in the opposite order. Run `python -B replay_live_path.py`. The [replay receipt](replay_live_path.txt) agrees on the list sizes, fixed-point sizes and failed covers for all nine maxima. This is a second finite implementation of the projection, with the same written graph reduction as the first.
