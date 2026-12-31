# One logarithm by sampling the ends of one power word

31 December 2026 UTC. This is an alternative to [the trace argument](tuple_trace.md). It uses the linear density bound for dyadic-free graphs. It gives a single logarithm in the number of physical labels, also when the input labels have arbitrarily unequal degrees. The trace method is independent of that external density bound.

## 1. Claim

Use the actual private records of [the tuple setup](paid_tuple_walks.md#1-setup-and-bound). There are m records on K labels, with \(2\le q\le K\) distinct labels per record. We have a fixed cyclic list of pair prices of dyadic sum D, and a price available for every other pair, each fixed across the records. Prices are positive integers through P. As in that setup every path for a single step has open interior outside all labels. Different records are private outside the labels and share no edge. There is no physical requirement on the simultaneous use of two different steps of a record.

Let \(A\ge2\) be an upper bound on the edge-to-order ratio for the dyadic-free projection in §4. One may use an absolute A by [the linear density theorem](hub_links.md#packing-paths-of-a-given-number-of-links). Put
\[
 L=1+\lceil(q+1)\log_2 K\rceil,\quad
 B=14qP,\quad \sigma=(1024AqB^2)^{-1},\quad
 \delta=\left\lceil128q^2B^2/\sigma^3\right\rceil .
\]
Then
\[
                           m\le 4q^{2q+1}K L\delta.               \tag{1}
\]
For fixed q,P this is \(O(K\log(2K))\). The price profile can of course be chosen by thinning first. In particular it would not suffice to compare variable actual contacts as if they were one common label with a fixed transit.

## 2. A role of small support without equal marginal frequencies

Suppose (1) fails. We have \(m\le K^{q+1}\) by excluding q repetitions of one ordered tuple. Thin to disjoint actual label sets for different roles by random coloring, keeping at least \(m/q^q\) records.

For **each** role j assign each remaining record a companion role \(k\ne j\) as follows. In the fiber at a particular j label, peel a label of another role occurring on fewer than q of the remaining records, assigning its role as companion to those records as they are removed. This exhausts the fiber: otherwise a traversal of the q cyclic steps starting at the fixed label can use a fresh record at every step and end at that same label. It would give the forbidden cycle. Perform these classifications separately for each j on the same colored list, with no loss yet. Thin once to a common vector of companions, leaving at least \(m/q^{2q}\) records. Now **for each j** the pair with its companion has multiplicity at most q. A fixed pair could have been charged only at the one removal of that companion label within the particular fiber.

Let \(M_0\) be this new size. Assign each record to a role j where its label has largest degree in this list, and to the scale T, a power of two with this degree in \([T,2T)\). There are at most \(qL\) buckets. Write \(v_{j,T}\) for the number of label sites in role j with original degree in this scale. In particular
\[
                            \sum_{j,T} v_{j,T}T\le q M_0 .
\]
Discard buckets smaller than \(v_{j,T} T/(2q)\). At most half of the records are lost. Choose a remaining bucket of size \(M_1\ge M_0/(2qL)>2K\delta\).

Peel labels of current degree below \(\delta\) in this bucket, deleting at most \(K\delta\) records. In the final list of M records each surviving label has degree between \(\delta\) and \(2T\), without any claim that the two numbers are comparable. For the selected role j its support size s satisfies
\[
                    \delta/q\le s\le v_{j,T}\le4qM/T .             \tag{2}
\]
For the lower bound use any surviving label of the companion role k and the pair multiplicity at most q. The pair j,k will be designated as the chord.

## 3. A single walk

Use [the power-word construction](paid_tuple_walks.md#3-one-cyclic-word-and-its-random-walks) with this chord. It uses neither regularity nor any minimum-support condition on j. We have a word of \(\ell\le B\) steps with total price a power of two. It starts and ends at role j, with both the first and last step a designated chord step. Every positive-length part from any role back to itself includes such a step.

Start at a random role-j label with probability proportional to its current degree. At each step take a uniform record incident at the current label and traverse the step of that record. Write \(d(u)\) for the degree of label u. At every label time the marginal is \(d(u)/M\) within that role. Every record time is uniform on the M records. Running any portion in reverse, the conditional transitions obey the exact same uniform rule in reverse role order.

Each pair of different record times repeats a record with probability at most \(1/\delta\). Each pair of label times repeats a label with probability at most \(8q^2/\delta\), as follows. They must be of the same role i. Take a designated chord step between the two times. At this step any fixed pair \((a,c)\) of its two labels has joint probability at most \(q/M\). Write \(U(a,u)\) for the reverse transition from its initial side to the earlier label u in role i, and \(V(c,u)\) for the forward transition from its final side to u at the later time. These may include an identity transition. The collision probability is at most
\[
                  \frac{q}{M}\sum_u
                         \Big(\sum_a U(a,u)\Big)
                         \Big(\sum_c V(c,u)\Big).
\]
Each parenthesis is at most \(2T/\delta\) since, for instance,
\(\sum_a d(a)U(a,u)=d(u)\). The parenthesis on the j side sums over u to exactly s. Now use (2). Thus with probability at least \(15/16\) the walk is good, with **all** labels different, including the two end labels, and all its records different.

## 4. Sampling and projection

Independently include each of the s labels in role j in a set S with probability \(\sigma\), independently of the walk. Require a good walk with both ends in S and all internal labels outside S. Its probability, averaged over S, is at least
\[
                    (15/16)\sigma^2(1-\sigma)^{\ell-1}
                                  \ge 3\sigma^2/4.
\]

At each internal label time and each possible label u there, consider the conditional probabilities of hitting S at the two ends given that internal label, before imposing goodness. Each of these two probabilities is a function of S with mean \(\sigma\) and variance at most \(q\sigma/\delta\). In fact the last transition to the respective end, in the relevant direction, is along the chord. The conditional atom at any specified final label is at most \(q/\delta\), and the S choices are independent. Discard walks on which either of these two conditional probabilities exceeds \(2\sigma\) at any internal label. The expected loss is at most \(2(\ell-1)q/(\sigma\delta)\) by Chebyshev. Also discard samples with \(|S|>2\sigma s\), at cost at most \(1/(\sigma s)\le q/(\sigma\delta)\). The chosen \(\delta\) bounds the sum of these two losses by \(\sigma^2/4\). Thus some fixed S of the required small size retains walk probability mass at least \(\sigma^2/2\).

At this fixed S the retained mass using a prescribed internal label u at a specified time is at most
\[
                  4\sigma^2 d(u)/M\le 32 q\sigma^2/s .
\]
Indeed the two end events are conditionally independent given u in the unrestricted Markov walk. The retained event is a subset of their intersection at a label where both conditional bounds held. For any prescribed record at a given step the retained mass is at most \(1/M\le1/(s\delta)\) by its original marginal. This uses no independence between a record choice and either endpoint.

Greedily choose retained walks, blocking their internal labels and all their records across the list. Each selection deletes mass at most
\[
                  \ell^2\left(32q\sigma^2/s+1/(s\delta)\right)
                                 \le 33q\ell^2\sigma^2/s.
\]
This supplies at least \(s/(66q\ell^2)\) walks. All are simple paths after physical restoration. Their interiors miss S and are disjoint, since the internal labels differ and all records are private outside the label set.

Project each path to an edge on S. There are no loops or parallel edges, by goodness and the equal power length of the paths. Every dyadic cycle in the projection would lift simply at that power multiplier. Thus at most
\[
                               A|S|\le 2A\sigma s
\]
edges are possible, contrary to the preceding lower bound. This proves (1).
