# Paid connections in dense ordered paths without a girth hypothesis

29 December 2026 UTC. This extends the [finite high-girth method](finite_paid_tree.md) for payments at the ends of a crossing. A partial occupation measure for a walk replaces the indicator of the possible prices. The last step keeps a simple physical path even when short cycles are abundant.

## The pair statement

Fix \(\delta>0\) and positive integers \(d,a,b\) with
\[
                   a+b=2c+d,\qquad
           c\text{ a power of two},\qquad \nu_2(c)\ge\nu_2(d).
                                                                    \tag{1}
\]
In fact the same proof works with \(2c\) any positive integer whose residue modulo each positive integer t, after adding some multiple of \(2d\), agrees with the residues of arbitrarily large powers of two.

There are n vertex-disjoint physical path bins of at most B sites each, in two classes 0 and 1. A record joins distinct tips in opposite classes at actual price d. Each tip occurs at most once. A record can instead supply a path to a label of H at cost a from its role 0 tip, or cost b from its role 1 tip. The two payments of **one** record need not be compatible. All through paths miss all bins internally, and each payment may only additionally use the other tip of that same record. All record supports are private off the bins and H. Neither the bin sites nor the through routes meet H. No payment visits another label before its endpoint.

**Theorem.** Suppose \(B\to\infty\), the multiplicity of every original bin pair is \(o(B)\) uniformly and at least \(\delta Bn\) records are present. Then there are \(\Omega(n)\) simple paths of a common power length between labels, allowing a closed simple cycle at a common label. Each meets H just at its ends, is supported on a bounded number of bins, and the family is disjoint off H. The common length lies in \([B,C B]\) for some fixed C. All constants may depend on the fixed data. In particular in the dyadic-free physical comparison of order at most N, \(|H|=\Omega(n)\) by [fixed-power projection](two_direction.md#two-local-comparisons).

We first find just one such path, with a fixed bound on the number of bins used. This suffices. After finding one, discard all records incident with its bins, including bins of unused tips of its paying records. This costs \(O(B)\) records. Repeat at density threshold \(\delta/2\) until a fixed positive multiple of n paths has been found. There are only boundedly many powers in the indicated price range. All incidence thinning below can be redone separately for each selected path. A fixed positive multiplicity fraction in place of \(o(B)\) is also allowed if sufficiently small in terms of the data, by the same final collision bound.

## 1. Removing common lattice factors

Put \(\lambda=\delta/4\), with \(\delta\le1/2\) without loss. Choose \(\epsilon_0=\lambda/8\) and an integer \(P>8/\lambda\). We allow a small fixed \(\tau>0\) depending on \(\lambda\), specified below. We obtain a common modulus t bounded independently of B. A bin now means one residue class of original tips modulo t within an original bin. Distances are physical, so a gap is \(t|x-y|\) with normalized integer coordinates in a range of length at most \(W=B/t\). These new bins may interleave physically. We will ensure visits to distinct **original** bins.

After discards, all bins have degree at least \(\lambda W\). Except at a proportion at most \(\tau\) of incidences, their bins are good. Good means no residue modulo any \(2\le p\le P\) contains more than \(1-\epsilon_0\) of its normalized coordinates.

Indeed start at \(t=1\) and use the potential
\[
               \#\{\text{remaining records}\}
                    -\lambda W\#\{\text{remaining bins}\}.
\]
It starts at least \(3\delta Bn/4\). Peel deficient bins together with their records. If the desired conclusion fails, some one p witnesses failure at bins carrying at least \(\tau/P\) of the incidences. Split **all** bins into residue classes modulo p, multiplying t by p and dividing W by p. At a witnessed bin keep just the dominant class and discard all other records there. This saves at least \(\lambda W/2\) in the bin charge. The lost records number at most \(\epsilon_0(W+1)\le\lambda W/4\) there for large W. Other splits cost nothing. Thus the potential increases by at least a fixed positive multiple of \(Bn\) since each such bin has at most \(W+1\) incidences. The potential never exceeds \(Bn\). Hence only boundedly many rounds are possible. This proves the claim and justifies using \(W\to\infty\) throughout.

Pass to fixed t if needed. The construction and all bounds below permit the maximum over its finitely many possible values.

## 2. A bounded occupation measure

Use the uniform directed record e entering a bin and the nonbacktracking walk choosing uniformly one outgoing record f other than the reverse of e. Distinct parallel records are counted separately. The uniform directed-record distribution is stationary. The reversed walk, reversing arrows as well, has the same transition law. For each step put
\[
          w(e,f)=d+\text{distance of the two tips at that turn}.
\]
These integers are positive, at most \(2B\), and unchanged on reversal. From a starting arrow \(e=e_0\), let \(S_0=0\) and \(S_j\) be the sum of the first j costs, through the choice of \(e_j\). Let \(r_j\) be the role of the bin just left at this last step. Define, for \(i=0,1\) and integral x,
\[
                   U_e^i(x)= B\sum_{j\ge1}
                       \Pr_e(S_j=x,\ r_j=i).
\]
This is a formal walk count. To turn such a walk into a half-path we will use just the **payment** at the last step, in place of the last d. The direction of the final arrow thus specifies a tip used for that payment.

There is \(C_0=C_0(\lambda)\) such that in either time direction, from any starting arrow, the expected number of indices \(j\ge0\) with \(S_j\) in an interval of length A is at most
\[
                             C_0(1+A/B).                         \tag{2}
\]
Each turn has conditional probability at least one half of advancing at least \(\lambda B/8\), since at most \(2\lambda W/8+1\) normalized tips are closer. After first entry use this probability until leaving the interval. At most \(1+8A/(\lambda B)\) such large advances can start within it. This proves (2) by conditional expectation. In any one class of indices modulo m the corresponding estimate is \(1+C_0(1+A/B)/m\), since the full set of visit indices is consecutive.

Every exact last cost has conditional probability at most \(2/(\lambda W-1)\), since a tip distance occurs at most twice from the present contact. By (2) applied to the \(S_{j-1}\)'s in \([x-2B,x]\), we have
\[
                     0\le U_e^i(x)\le C_1=C_1(\lambda,t).
\]
Use \(U_e=(U_e^0,U_e^1)\). For \(x>2B\) the recursion
\[
                            U_e(x)=\mathbb E_f U_f(x-w(e,f))
\]
holds, because no one-step termination then contributes. Squaring and summing, with stationary e, yields
\[
    \sum_{x>2B} \mathbb E_{e,f}
         \| U_e(x)-U_f(x-w(e,f))\|^2 \le 4B C_1^2.               \tag{3}
\]
Indeed through any finite upper cutoff the summand equals the expected squared norm on the successor minus that at the start, by conditional expectation. Stationarity cancels the overlapping ranges after translation, with at most \(2B\) low positions left to charge. The inequality follows on increasing the cutoff.

## 3. Mass at a prescribed residue

Choose \(J=32t\). Take a power D with the odd part of t dividing \(D-2c\) and D divisible by the two-part of t, and sufficiently large that
\[
                 s=(D-2c)/2> (J+4)B .
\]
Then \(2d k\equiv D-2c\pmod t\) has a solution k by (1). More generally in the variant following (1) choose the indicated recurring power residue modulo t. Choose odd residues
\[
                   j_0=1,\qquad j_1=2k-1\pmod {2t}
\]
and choose classes \(\rho_0,\rho_1\) modulo \(2t\) with
\[
            \rho_i\equiv d j_i\pmod t,\qquad
                         \rho_0+\rho_1\equiv D-2c\pmod{2t}.
\]
Write \(I=[s-JB,s+JB]\). We show the following, before imposing any small-error hypothesis from (3). For all but \(1/20\) of the directed starts e, writing i for the entered bin's role,
\[
                  \sum_{\substack{x\in I\\x\equiv\rho_i\ (2t)}}
                           U_e^i(x)\ \ge\ \epsilon_0 B .          \tag{4}
\]

For any individual walk there are at least ten j with \(j\equiv j_i\pmod {2t}\) and \(S_{j-1}\) in the interval \(I'\) obtained from I by trimming \(3B\) at both ends. The cumulative prices at these indices increase by at most \(4tB\) per jump and diverge. The first eligible index has \(S_{j-1}\le4tB\), below \(I'\) whenever \(s>(J+4t)B\), which we assume from now on. All such j are odd, so \(r_j=i\).

For each of the two possible index classes, average over stationary starts the number of such visits whose incoming arrow \(e_{j-1}\) enters a bad bin. Reverse time at \(j-1\) separately for each j. The bad-bin condition is now on the initial bin of a uniform reversed arrow. With that arrow fixed, \(S_{j-1}\) has the distribution of the price after \(j-1\) reversed transitions. Summing, the expectation is therefore at most
\[
                      \tau\big(1+C_0(1+2J)/(2t)\big)
                          \le \tau(1+33C_0).
\]
Using both classes gives an upper bound even when the choice of class depends on the start. This is why \(\tau\) can be fixed **before** t. Choose it small enough that the sum is less than \(1/20\). Except on a proportion \(1/20\) of starting arrows, the expected number of these bad visits from the given start is at most one.

At every such visit to a good bin, at least \(\epsilon_0/2\) of the available exits give the desired class \(\rho_i\), conditionally on the past. Indeed \(S_{j-1}\equiv(j-1)d\pmod t\), and the normalized gap can have either parity with this probability by goodness modulo two. The resulting price \(S_j\) stays in I. Summing these conditional bounds proves (4).

## 4. Smoothing at a dyadic scale

We will choose s and D to satisfy (4) together with near-invariance of \(U_e^i\) on I modulo \(2t\), for most e. Here are the quantitative details of the latter test.

Fix a sufficiently small constant \(\alpha>0\) depending only on \(\epsilon_0\), with \(40\alpha<\epsilon_0\) and \(20\alpha<1/100\). Let \(\sigma>0\) be sufficiently small, chosen later. Let \(I^*\) be I enlarged at each end by \(K B\), with K a sufficiently large constant depending only on \(\lambda,J\). Require \(\min I^*>2B\). Call a directed turn accurate if
\[
          \sum_{x\in I^*}\|U_e(x)-U_f(x-w(e,f))\|^2
                                      \le\sigma B .
\]

Choose sufficiently many powers D having the required residue, beginning sufficiently far above \((K+J+4t+4)B\) that the resulting \(I^*\)'s are disjoint. Every required power residue occurs with bounded gaps of exponents, by the odd-part period. All D may be taken in \([B,C_2 B]\) for a fixed \(C_2=C_2(\lambda,t,\alpha,\sigma,K)\). By (3) at some such scale the probability of an inaccurate turn is at most \(\alpha^4\). Fix that scale. In all but an \(\alpha^2\) proportion of the bins weighted by incidences, the conditional inaccurate fraction at a uniform incoming incidence and its random exit is at most \(\alpha^2\). In any such bin at most an \(\alpha\) proportion of incoming tips have more than an \(\alpha\) fraction of inaccurate exits.

Consider a good bin passing these tests, with m contacts. Keep incoming tips having at most an \(\alpha\) fraction of inaccurate exits and with at least \(4\alpha m\) contacts on each side. At most \(10\alpha m\) contacts are discarded for B large. Write X for the set of retained normalized positions. It has at least \(\lambda W/2\) elements and difference gcd one. Otherwise a prime p dividing all differences satisfies \(p\le P\) by the range bound W and the cardinality of X, contrary to goodness.

For a retained incoming arrow e and another retained incoming arrow f at normalized gap z there are two common accurate exits, one before both and one after both. Indeed each side has at least \(4\alpha m\) choices before excluding inaccurate ones. Comparing through those exits gives translations in both signs. Using the triangle inequality in the counting \(\ell^2\) norm, on \(I^*\) trimmed at each side by \(4B\),
\[
                 \|U_e(\cdot)-U_e(\cdot\pm2tz)\|_2
                                  \le 4\sqrt{\sigma B}.            \tag{5}
\]
In detail, the common exit gives error at most \(2\sqrt{\sigma B}\) comparing \(U_e(x)\) with \(U_f(x\pm tz)\), since the two successor costs differ by precisely that shift. The opposite exit compares back with the same signed shift. These are comparisons of two-component functions.

For fixed e, the available z's are the absolute differences of X from its position. Every integer of absolute value at most \(3J W\) is a sum of at most \(M=M(\lambda,J)\) signed such differences. To see this, subtract e's coordinate from X to form Y and let h be the largest absolute value in Y. Thus \(|Y|\ge\lambda W/2\), \(h\ge\lambda W/5\) for large W, and the differences of Y generate the residues modulo h. On a shortest walk to a desired residue with increments \(Y-Y\), translates of Y at even positions are disjoint modulo h. Otherwise shorten the walk. Y has at least \(|Y|/3\) distinct residues, so the walk takes \(O(1/\lambda)\) steps. Each step uses two signed terms. Lift to the desired integer by boundedly many further signed h terms. This proves the assertion.

Take \(K\ge2M+10\). Telescoping (5) thus controls comparison across every shift divisible by \(2t\) of absolute value at most \(2JB\), on I, with error at most \(4M\sqrt{\sigma B}\). For either component i and any class \(I_\rho\) of I modulo \(2t\), this gives
\[
               \sum_{x\in I_\rho}
                     (U_e^i(x)-\overline U_e^i)^2
                                  \le 32 M^2\sigma B,             \tag{6}
\]
where the bar averages over the class. Indeed sum the squared comparisons over the at most twice-class-size relevant shifts and divide by twice the class size. The shell width K was chosen independently of \(\sigma\) and the final selection of D.

## 5. A positive probability at one exact price

For the chosen scale take a record directed into bin role 0 such that both e and its reverse \(\bar e\) satisfy (4) and (6). Such a record exists by the union bound over the two incidences, since the bad-bin fraction is at most \(\tau\), and the accuracy and tip losses have the small bounds above. Consider two independent walks starting with these arrows. Reflect \(x\mapsto2s-x\) between \(I_{\rho_0}\) and \(I_{\rho_1}\). Their common size is at most \(34B\), so (4), (6) and Cauchy–Schwarz give
\[
  \sum_{x\in I_{\rho_0}} U_e^0(x)U_{\bar e}^1(2s-x)
                      \ge \epsilon_0^2 B/34-32 M^2 \sigma B
                      \ge c_3 B
\]
by choosing \(\sigma\) small enough, for some fixed \(c_3>0\). Dividing by \(B^2\), the sum of the probabilities over the two stopping indices is at least \(c_3/B\). The event is that the final roles are 0 and 1 respectively and the two prices \(S_j,S'_{j'}\) lie in the indicated classes with sum \(D-2c\).

We may restrict both stopping indices to a constant bound \(K_0\), losing at most \(c_3/(2B)\). Indeed uniformly over starting arrows,
\[
                 \sum_{j>K_0}\Pr_e(S_j\le C_2 B)
\]
is arbitrarily small for sufficiently large fixed \(K_0\). Among the first j steps the number with cost at least \(\lambda B/8\) dominates a binomial with parameters \(j,1/2\) by sequential coupling. At most \(8C_2/\lambda\) such steps are allowed. The binomial lower tail through this fixed cutoff is summable in j. Multiply the displayed sum by \(C_1/B\), the uniform bound on the other walk's total stopping mass at the required complementary price. Use this for each of the two tails.

## 6. Simplicity and the physical total

For fixed \(j,j'\le K_0\) first reveal all choices except the two final outgoing records. Count the central record once. The chance of a repeated **original bin** on these two growing paths together is \(o(1)\). Indeed each next choice hits any specified old original bin in at most \(o(B)\) ways by the original multiplicity assumption, and has at least \(\lambda W-1\) equiprobable options. Conditional on the revealed choices, the probability of the exact total is at most \(2/(\lambda W-1)=O(1/B)\), by the last-step distance bound on one walk after fixing the other. Consequently trajectories with any such earlier repetition contribute \(o(1/B)\), even at this exact price.

Next forbid either last record from pointing to an already visited original bin. To estimate each of these two errors, reveal its offending last record first, with probability \(o(1)\) of a forbidden choice. The other last record still gives the \(O(1/B)\) bound on the exact price. Finally the two last records point to bins of opposite original roles, so these two new bins cannot coincide. Summing over the fixed number of index pairs still loses only \(o(1/B)\). This extra last-choice estimate matters since the desired event itself has probability of order \(1/B\).

Take a surviving pair of walks. Use the central record through its two contacts. On each side use the complete bin intervals and subsequent record passages, except at the last record where the indicated payment replaces its crossing. The full price is
\[
              d+(S_j-d+a)+(S'_{j'}-d+b)
                          =2c+ S_j+S'_{j'}=D .
\]
All bins including the extra bins at the two endpoints are physically distinct. No record is used twice, and no segment in a bin crosses a second segment needed elsewhere. This remains true even though entire intervals include original tips from some discarded coordinate classes. Thus the result is a simple opening or a real cycle, as claimed.

The proof is a finite counting argument. It provides no conclusion for arbitrary multiplicity comparable with B, and makes no claim that a dense family of unrelated connectors has the two prescribed physical payments. No formal verification is asserted.
