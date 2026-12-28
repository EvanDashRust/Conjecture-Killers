# Single bodies already decide the feedback question

Here \(J,\delta\) are the actual regional parameters. Use [the first-failure reduction](first_bad_slot.md), in particular \(H=\lceil 1+2J(1+1/\delta)B\rceil\). For a body P put
\[
                  Y_P=2+L(P),\quad p_P=\max Y_P=m_P+1 .
\]
Write \(m_P\) throughout for the charged maximum, independently of any unrestricted minimum order. Use the same licensed \(\gamma>\delta\) for the small-term calculations.

## A sufficient finite test with no word enumeration

Take a positive integer s and
\[
        k_s=\left\lceil(1+\gamma)(s+1)/(\gamma-\delta)\right\rceil ,
       \qquad J\ge 1+s k_s+s/\delta.                             \tag{1}
\]
A regional round at these \(J,\delta\) and the following single-body check suffice for universal slot control. Check that every full body in the range
\[
             s< m_P\le H
\]
has in \(Y_P\) an interval of excess at least \(\delta p_P\). One may limit this test to bodies such that **every immediate outgoing slot** satisfies the regional test, since those include the terms of a first failure. The lower threshold is intentionally s here, strictly smaller than J. This test is sufficient. It may fail even if all actual slot occurrences in one minimum are harmless.

Indeed in a word of candidate terms call \(m_i>s\) large and all others small. If the large terms have \(\sum_{\rm large}(m_i+1)\ge s/\delta\), their interval sum bridges every small diameter and the grade follows, as in [the calculation for words](first_bad_slot.md#proof-that-the-checks-suffice). If there are at least \(k_s\) small terms, reserve s smallest unit pairs and apply the same calculation with s in place of r. Otherwise
\[
            p=1+\sum_i m_i \le 1+ s k_s+s/\delta\le J .
\]
So a first failure is impossible. The cutoff s can be taken unbounded without using a numerical global \(\gamma\). For \(s\ge3\), choose \(\gamma=2/s,\ \delta=1/s\) by the [three-edge margin](full_third.md), taking J from (1) anew.

## Qualitative sharpening

At fixed \(0<\delta<\gamma\), one can instead take
\[
                     J=C_{\gamma,\delta}s\log(2s)
\]
for a sufficiently large constant. An explicit alternative now follows from [the ordinary count](explicit_slot_loss.md). To see this, take all the small terms with maxima at most s. The [logarithmic amplification theorem](logarithmic_amplification.md#physical-conclusion-with-arbitrary-sizes) on these genuine through spectra gives a full interval with excess at least \(\gamma\sum_{\rm small}m_i-C s\log(2s)\), enlarging the constant. Translating the sums by the charge does not change the endpoint losses. Thus if their total mass is a sufficiently large constant times \(s\log(2s)\), it covers its own required charge including the extra unit. Otherwise the same two cases with the large terms give the assertion.

## A necessary and sufficient structural alternative

Under the marked fixed-data theorem and regional reduction, the following are equivalent.

1. There is one choice of rational \(J\ge1,\delta>0\) for which **all words of admissible full body menus** pass the physical slot test, using the strict order comparison on the individual bodies.
2. The terminal maxima of all admissible full bodies are bounded.
3. The physical orders of all admissible full bodies are bounded.

Indeed (1) places every outgoing slot of every actual body inside the fixed class. The regional round terminates at those data and [even-set averaging](first_bad_slot.md#proof-that-the-checks-suffice) bounds every \(m_P\) by H. This gives (2), and (2) implies (3) by the explicit terminal order bound. Under (3) choose s beyond all maxima. Then the finite single-body check is empty. Choosing J by the displayed size criterion proves universal word control. This argument also shows that one may prescribe any fixed rational \(\delta\in(0,\gamma)\) for the existence question. It identifies the quantifier on the whole class. The full-word test ranges over all admissible spectra regardless of whether those words occur in a specified minimum.

In particular, if this self-consistency fails at every choice, then necessarily \(N=\infty\). For every fixed small \(\delta>0\) as above and **every sufficiently large s**, there is an actual full 2-connected body, all its own outgoing slots compliant at the chosen regional data, with
\[
  s<m_P\le H(J,\delta),\qquad
  \max_{[a,b]\subseteq Y_P}(b-2a)<\delta p_P .
\]
This holds on the logarithmic scale J of the preceding section, or on the explicit scale (1). This requires a single true body with the stated obstruction. All its internal vertices except its two terminals have degree at least three. With \(N=\infty\), the two-lead completion of this very body contains a dyadic, hence \(Y_P\) contains a dyadic, regardless of the failure of a full interval. For each finite multiset the same actual ring test holds with the legal joins.

One may take \(\delta\) decreasing to zero slowly to obtain *arbitrarily poor proportional excess*. At fixed \(\delta\) the smallest singleton failure beyond s by **body order**, now allowing the stronger singleton check on all smaller bodies as needed, has another property. Every proper full subbody with charged maximum exceeding s passes the singleton test. In particular, among those of equal smallest order one can minimize edges. Then every pair of adjacent vertices of degree at least four whose connecting edge can be deleted while retaining 2-connectivity must have that edge on **every** longest terminal path. Otherwise deleting that edge preserves the maximum and can only remove intervals, giving a smaller failure in the tie-break. Thus all such deletable high-high edges form a linear forest on any one longest route.

## Limit of the result

If N is finite, boundedness of the strict comparison class holds automatically. Under \(N=\infty\), existence of arbitrarily large two-defect bodies is a separate problem. The need to exclude this specific family to guarantee the all-word certificate remains. A proof just for first failures at a fixed price scale or an arithmetic countermodel with extra physical bivalents does not settle that family.
