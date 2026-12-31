# Almost linear pressure from a circuit priced across many roles

31 December 2026 UTC. A finite counting argument. The input is a family of small private supports. In one such support it may be impossible to take two of the available passages at once. The walk used below takes at most one. Repetition is across actual different supports.

## 1. Setup and bound

Let Y be a set of K labels, actual sites of a simple graph with no dyadic cycle. Let \(2\le q\le K\). Each of m records gives q **distinct** labels in a specified order. Record interiors are pairwise disjoint off Y. In each record assume the following.

* For every successive pair of roles in the cyclic order there is a proper path, with endpoints the corresponding labels and interior off Y within this record. Its price in steps is \(p_i\) for the transition from role i to the next. All records give these same positive prices. Their total \(D=\sum p_i\) is a power of two at least four. At \(q=2\) the two role transitions may give different prices.
* For every two different roles there is also an available proper path of some fixed positive price for this pair. This is needed only for one pair chosen by the proof. A path already given by the first assumption suffices there. Take P an integer upper bound on all these prices.

Each indicated path may be traversed in either direction. We require that taking any one per record has the stated independence even if the price is one: no actual edge can be shared between two records. It suffices in particular that all prices be at least two, with the stated interior disjointness. The proof does not use simultaneous realizability within a record.

Use
\[
 b=\lceil\sqrt{\log_2 K}\rceil,\quad
 L=1+\lceil(q+1)\log_2 K\rceil,\quad
 B=L^{q+\binom q2},\quad \Gamma=4qB.
\]
Then
\[
                 m\le 16 q^q B\Gamma^7 (14qP)^2 K\,2^{3b}.        \tag{1}
\]
In particular for fixed q,P the order is \(K\,2^{O_{q,P}(\sqrt{\log(2+K)})}\). If just the cyclic prices are fixed, the remaining prices can be grouped at a further factor \(P^{\binom q2}\). More generally one may first group all prices and orderings by their finite number of possibilities.

## 2. Distinct neighbors of a small role

No ordered tuple occurs q times, since we could use a different record on each step of its circuit. This would give a simple cycle of length D, including when the two positions are joined by two independent passages. Thus \(m\le (q-1)K^q\le K^{q+1}\). Randomly color the labels with q colors and require each role to have its own specified color. Retain \(m_0\ge m/q^q\) records, using an averaging choice. Hence different roles always have different labels, even between records.

In this list take the frequency of each role-label occurrence and of each two-role pair of labels. Group records by the powers of two immediately below or equal to their respective frequencies, on every single role and role pair. All positive frequencies fall into at most L bins and there are at most B classes. Keep a class with at least \(m_0/B\) records. Write \(s_i\) for the selected frequency scale at position i, so all labels there occurred at least \(s_i\) and fewer than \(2s_i\) times in the list of size \(m_0\). Use \(s_{ij}\) similarly.

Peel any label now occurring fewer than \(s_i/(2qB)\) times at its position i, discarding the incident records. This loses at most \(m_0/(2B)\): initially at most \(m_0/s_i\) such labels can occur at i. For the surviving M records, let \(n_i,n_{ij}\) count the labels and label pairs at the corresponding positions. The uniform record distribution has marginal masses \(\pi_i(u)\) satisfying
\[
             \frac1{\Gamma n_i}\le\pi_i(u)\le\frac{\Gamma}{n_i}.
\]
Indeed \(M\le 2s_i n_i\) and \(s_i n_i\le m_0\le2BM\). Every pair multiplicity at i,j is at most \(4BM/n_{ij}\), by \(s_{ij}n_{ij}\le m_0\).

Fix a role j minimizing \(n_j\). For a given label z at j there cannot be a nonempty subfamily at z where every occurring label at each **other** role has at least q records in that subfamily. Otherwise start with any record at z and follow the original cyclic order, choosing at each step an unused record at the active label. The last step necessarily ends at z. The resulting cycle is simple by role separation and the use of different records, and has length D.

Peel within this fiber only for the following count. Each removed label away from j pays for at most \(q-1\) records. Summing over the j labels gives
\[
                   M\le(q-1)\sum_{i\ne j}n_{ij}.
\]
Thus some \(k\ne j\) has \(n_{jk}\ge M/(q-1)^2\). In the full list of M records the multiplicity of each such pair is at most \(4B(q-1)^2\le\Gamma^2\). Use this pair as the **chord**, of available price p. The word "chord" specifies this special transition and allows it to be between neighboring roles.

## 3. One cyclic word and its random walks

There is a cyclic word on the roles of step count \(\ell\le14qP\), total price a power of two, with the following properties.

* Its cut is at j and its first and last steps are chord steps.
* Every nonempty section from a role to the same role contains a chord step, also in repetitions of the word.

Choose a power W with
\[
                 2p(D+4p)\le W<4p(D+4p),
\]
and \(1\le s\le2p\) congruent to \(W/D\) modulo \(2p\). This quotient is integral. Then
\[
               W=sD+2pt,\qquad 2s\le t\le2(D+4p).
\]
Take s repetitions of the original cycle, each viewed as its two simple arcs between j and k. At **every** joint between consecutive such arcs, including the cyclic closing one, insert one or more two-step trips on the chord, each returning to its origin. Use t trips in all. This is a word prescribing transitions; an immediate reversal between roles need not return to the same label. Cut inside a trip \(k,j,k\). Sections containing no designated chord are subarcs of a single original arc, proving the second assertion. Finally
\(\ell=sq+2t\le2pq+4(D+4p)\le14qP\).

In any prescribed section, given a current label u in role i, choose uniformly from its incident records in the M-list. Traverse the step in that record and proceed from its label in the next role. Make each choice conditional just on the current label, with no restrictions yet on repetitions. These transition matrices carry \(\pi_i\) exactly to the next marginal, in either direction. Put
\[
                                 \rho=\Gamma^5 K/M .
\]
Two bounds will be useful.

1. At every step the probability of any specified record conditional on the previous choices is at most \(\Gamma K/M\le\rho\).
2. In any section containing a designated chord, from **any** starting distribution, every final label has probability at most \(\rho\). Indeed for a chord step from role a to role c the transition entry is at most \(\Gamma^3 n_a/M\) by the pair multiplicity. Consequently the distribution just after it is at most \(\Gamma^4 n_a n_c/M\) times \(\pi_c\), coordinate by coordinate. This domination propagates unchanged along every remaining transition. At a final role i, use
\[
                  \frac{\Gamma^5 n_a n_c}{M n_i}
                   \le \frac{\Gamma^5 K}{M},
\]
since one of a,c is the minimal role j. No cost per additional transition was incurred.

In a walk on \(l=2^t\ell\) steps, starting at the cut with a prescribed label, call it good when all labels, **including** the final label, are distinct and the records are distinct. The probability of failure is at most \(l^2\rho\). A repetition of a label can occur only at equal roles and the intermediate section contains a chord. Apply bound 2 conditional on the label at the earlier time. Use bound 1 for a repeated record. The two pair counts sum to \(l^2\).

## 4. Endpoint decay by doubling the price

For \(l_t=2^t\ell\), let \(\mu_t\) be the maximum, over initial and final labels at j, of the probability that the walk of length \(l_t\) from the specified initial label is good **and** ends at the specified final label. We claim
\[
                    \mu_t\le 2l_t^2\Gamma^2\rho\,\mu_{t-1}
                    \qquad(t\ge1).                               \tag{2}
\]

Fix the two labels and, if possible, one reference good walk between them. A different good realization with the same ends cannot avoid both the internal labels and the records of the reference. Otherwise we have two internally disjoint physical paths of equal power price \(2^tW\), forming a simple dyadic cycle. This reasoning applies to the reference itself by counting it as hitting its own records. No good realization means probability zero.

Two observations justify the probability estimate. Any nonempty prefix, and any nonempty suffix, contains a chord by the location of the cut. Hence a specified terminal label has probability at most \(\rho\) on either such piece, even without goodness. For a **long** piece of at least half the steps we have a different bound when requiring goodness within that piece.

* A long suffix ends with a whole aligned walk of length \(l_{t-1}\), so the probability of goodness and the specified end is at most \(\mu_{t-1}\), for any initial distribution of the suffix.
* A long prefix starts with such an aligned walk. The subprobability of its good first half at each end label there is at most \(\mu_{t-1}\), hence it is dominated by \(\Gamma n_j\mu_{t-1}\pi_j\). Propagate this domination along the rest of the prefix, dropping any further goodness restrictions. Its mass at a specified end label in role i is at most \(\Gamma^2(n_j/n_i)\mu_{t-1}\le\Gamma^2\mu_{t-1}\).

For an internal-label hit, specify the time and the reference label. The two resulting pieces are nonempty, and one is long. Use the long-piece bound for that piece and the \(\rho\) bound for the other. The product is an upper bound because, at the specified joining label, the constraints of goodness **between** the two pieces can be dropped. For a record hit, specify the step and the reference record. Its labels on both sides are then fixed by the roles. This step pays the factor \(\rho\) by bound 1. Of the steps before and after it, one side has at least \(l_t/2\) steps since \(l_t\) is even. Use the long-piece bound there, with no further factor needed on the other side. The union bound over both sorts of hit proves (2).

If \(\rho>1/(2l_b^2)\) then \(M<2l_b^2\Gamma^5K\). Otherwise from every start at least half the probability is good, so by (2)
\[
          1/2\le K\mu_b\le K(2l_b^2\Gamma^2\rho)^b.
\]
Using \((2K)^{1/b}\le 2^{b+1}\) and \(l_b=2^b\ell\), we get in either case
\[
                    M\le8\Gamma^7 K\ell^2\,2^{3b}.
\]
Together with \(M\ge m/(2q^q B)\) this proves (1).

The proof only uses simple cycles in the physical graph. The random walk is an auxiliary distribution, and a walk that repeats any record or label is never used as a route. In the doubling argument the two paths can encounter the same **role** many times, with different actual labels at those visits.
