# Obtaining one actual short switch from one signed relation

1 January 2027 UTC. Unlike [the dense-sum proof](expander_palette.md), this argument needs only one signed value per permitted trial. It may vary from one trial to another. The same proof can force a particular signed value if that one is always represented.

## 1. An adaptive batch

At each step let V be the then available list of positive integer switches of size at most R. After selecting one, the list may change arbitrarily, subject to a persistent condition. Actual selections have independently realizable binary choices, with all common outside contacts fixed. Take a nonempty target set of positive integers T. Assume that at each continuing trial, some \(x\in T\) is a signed sum of at most k current offers, allowing repetitions.

Within
\[
                     \lceil 16 k\ln(4Rk)\rceil                    \tag{1}
\]
actual selections there are **two realizations of the selected batch differing by some member of T**. A structural stop on an earlier trial is also permitted. Indeed keep the actual integer subset sums S of the selected list, starting at \(\{0\}\). Until a desired pair exists,
\[
       S\cap(S+x)=\varnothing\qquad(x\in T).
\]
For \(d(y)=|(S+y)\setminus S|\) use symmetry and subadditivity by the symmetric difference triangle inequality. Therefore at least one actual positive summand v of the current signed expression satisfies \(d(v)\ge |S|/k\). Select that positive switch and replace S by \(S\cup(S+v)\). Its size increases by a factor at least \(1+1/k\). At the number m in (1) this would give
\[
                  |S|\ge \exp(m/(2k))>1+mR,
\]
impossible since \(S\subseteq[0,mR]\). The two genuine variants can be used as the zero and positive choices of a single effective switch, at their actual absolute costs. No negative price has been installed. To demand another such switch start a fresh batch. This proof allows a fixed singleton T, the interval \([A,B]\), or any specified union of positive scales.

If the virtual representations are only modulo M, work with exact lifts when \(kR+\max T<M\), or use the same argument on residues to achieve a residue difference. In the latter version one cannot assert a price difference bounded by \(\max T\).

## 2. Other scales

Suppose \(T\subseteq[1,D]\), all individual prices are \(O(R)\), and the scales \(2^jD\le R\) supply the medium offers of [the progression lemma](expander_multiscale_switches.md#1-adaptive-arithmetic). Suppose the original available positive offers have common gcd H at every step. Use (1) only to produce the \(1000D\) initial short positive switches. They need not be equal. Each is a difference of two actual sums of H-multiples and hence itself an H-multiple. Its two realizations may overlap in their selected indices. Disjoint **batches** ensure the independent choices required by the bounded-step lemma. The total number of actual supports is \(O(D k\log(2Rk)+D\log(2R))\). If the medium scales are themselves available only in signed form at count k, replace each such use by a fresh batch (1). The corresponding bound is \(O(Dk\log^2(2Rk))\), retaining the full offers at the final residue step.

More generally, start with a short switch bound D and a list of intervals \([a_i,b_i]\) such that \(b_1\le cD\), both endpoints increase, and each interval has an available effective positive switch at each fresh request. Put \(b_{s+1}=R\ge b_s\) at the largest needed scale. After the initial \(O_c(D)\) short effective switches one has a progression with step \(h\le D\) and at least \(100 b_1\) steps. At scale i use \(\lceil 200 h b_{i+1}/a_i\rceil\) effective switches. Group them into blocks of at most h with summed price divisible by h, wasting fewer than h. Each group contributes at most \(h b_i\), so the translates merge on the h grid. Their total contribution is at least \(100 h b_{i+1}\). This advances to the next scale. The effective switch count is \(O_c(D+D\sum_i b_{i+1}/a_i)\).

This estimate charges coarse scale gaps explicitly. For example if only d and multiples of \(D\gg d\) are available with \(\gcd(d,D)=1\), at least \(D-1\) copies of d are necessary to attain all residues modulo D. An arbitrary single value in \([A,B]\) does not provide all intermediate magnitudes.
