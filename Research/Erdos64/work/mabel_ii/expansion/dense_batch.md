# Linear dependence on the number of signed terms

1 January 2027 UTC. In [the adaptive shift transfer](expander_palette.md), a short signed calculation may use many repetitions of a large physical price. To avoid paying twice for this number of repetitions, look for a dense **interval of the subset-sum set** before interpolating. The interval may be translated far from zero. No difference of two prices is assumed to be available as a physical choice.

## 1. Finite extraction

Let \(0<c\le1\), and let R and k be positive integers. At each round we may choose any one positive integer from a set \(V\subseteq[1,10R]\). Its binary contribution to the final sum is zero or that integer. All such later binary choices must be available independently for the selected list. The set of offers may change after each selected round. Suppose every current list has at least \(cR\) different integers in \([-R,R]\) representable as signed sums of at most k members of V, with repetitions allowed. Stop immediately on an allowed structural alternative if one occurs.

For sufficiently large R depending on c, a list of
\[
                    O_c(k\ln(2kR))
\]
actual selections suffices for an arithmetic progression of subset sums with positive step \(h\le 8/c\) and width at least \(100R\). Any fixed constant in place of 100 is allowed. If, in addition, every current list has gcd H, we can ensure step H. A bounded step statement alone will be useful even if some exterior choices change the gcd.

In one batch let S be the subset sums of the actual offers selected in that batch. If **no** interval of diameter \(2R\) contains at least \(cR/2\) elements of S, take the virtual set Z just supplied by the hypothesis. Then
\[
                \sum_{x\in Z}|(S+x)\cap S|
                     \le |S|\max_{w\in S}|[w-R,w+R]\cap S|
                     < |S||Z|/2.
\]
Consequently some signed sum x moves more than half of S out of itself. By subadditivity and symmetry of \(d(x)=|(S+x)\setminus S|\), one real offer v satisfies \(d(v)>|S|/(2k)\). Select v and replace S by \(S\cup(S+v)\). At each failure of the local density test the cardinality therefore increases by a factor at least \(1+1/(2k)\). After j steps it is at most \(1+10Rj\). These two bounds require success within \(O(k\ln(2kR))\) steps. For instance \(j=\lceil100k\ln(20kR)\rceil\) is impossible without success, using \(\ln(1+1/(2k))\ge1/(4k)\).

Retain only the subset sums in a successful interval. After subtracting the least retained sum we get a set containing zero with width at most \(2R\), cardinality at least \(cR/2\), and gcd at most \(8/c\) for large R. Here subtracting the least sum means using that actual sum as the batch baseline. No physical passage is reversed by the subtraction.

## 2. Interpolation and corrections

Make a sufficiently large constant number of batches and use a constant-sized sublist sharing one gcd h. For instance put \(b=\lceil 10^5/c\rceil\) and use \(b\lceil8/c\rceil\) batches to get b of a common gcd. With each retained list divided by h, its maximum is at most \(J=2R/h\), and summed excess cardinality is at least \(K=bcR/4\). The sum of the individual widths W satisfies \(W\ge K\). The [unequal-size interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) gives the full central interval with endpoint losses \(12JW/K\). Restoring h gives width greater than \(100R\). Increasing b by a constant factor gives any required fixed multiple of R. Unused batches can be held at any one fixed choice.

In the common gcd case H divides h. Use the [online residue growth](../linear_switches.md#2-obtaining-the-exact-required-step-online) modulo h with at most h additional actual offers. This allows every required residue at a total cost at most \(10hR\). Enlarge b at the start so that the interval is long enough to absorb this error and the required final width. There is no dependence on k in the number of batches.

## 3. Different geometric scales

Suppose a current list supplies at least \(cD\) signed values in \([-D,D]\) at cost k signed terms, and at every dyadic multiple \(2^j D\le R\) it has an offer between \(2^jD/3\) and \(10\cdot2^jD\). Then [the formal translate argument](expander_palette.md#2-enlarge-the-signed-count-without-paying-for-it) yields a fixed positive fraction of R signed values, at cost \(k+O(\ln(2R))\), up to a fixed factor on the tested interval and number of terms. To keep the interval \([-R,R]\) literally, in the case \(D\le R/10\) use separated centers only through \(R-D\), retaining the center at zero. In the other case use the initial values. No direction on the actual path needs to be switched yet.

There is also a version with many missing small scales. Suppose the signed values are supplied at some \(d\le D\), with at least one nonzero value when \(d\le D/10\), and only the scales from D upwards in the preceding paragraph are known. Use a fixed positive-density subset of \([-d,d]\) containing zero by adding zero. It has an extreme of absolute value at least \(cd/4\) as in [the small-input check](shared_palette_review.md#4-the-small-scale-edge-case). Take virtual translates of that whole set spaced by an integer multiple of that extreme between \(3d\) and \(4d\), using either sign. Until reaching D this costs at most \(O_c(kD/d)\) terms per value, with repeated prices permitted, and gives \(\Omega_c(D)\) distinct signed sums in \([-D,D]\). For \(d>D/10\) simply keep the original set. A set given at scale \(d>D\) also gives one at D for at most twice the cost by taking differences from a fixed entry in a most populated D-window. Thus the number of actual steps needed is
\[
           O_c\big((k\max(1,D/d)+\ln(2R))\ln(2kR)\big)            \tag{1}
\]
if d has the indicated lower bound throughout the stages. The current scale d may otherwise vary freely. This is linear up to logarithms in the virtual repetition factor.

[The station lemma](theta_prices.md) is one source of such signed values. If exterior labels are used, a common gcd need not hold. The bounded-step statement in §1 still applies. An independent residue argument is required before making any prescribed dyadic test with a nonzero baseline.
