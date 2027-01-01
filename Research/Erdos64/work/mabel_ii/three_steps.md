# Exact reach for a third menu of four choices

1 January 2027 UTC. This solves the next small-cardinality case after [two steps](reach.md#4-worst-case-growth-and-a-sharp-sparse-test). The tail proof uses elementary residue calculations and Kneser's theorem. The small finite range uses [reproducible exact checks](check_three_steps.py). No numerical walk below is interpreted as a repeated traversal of an actual slot.

## 1. Statement

Put \(D=\{0,a,b,m\}\), \(0<a<b<m\), \(\gcd(a,b,m)=1\), and
\[
                         W(m)=\left\lceil (m-1)^2/2\right\rceil .
\]
For **every** \(L>W(m)\), given any two forbidden sites strictly between 0 and L, there is an increasing path from 0 to L using positive steps in D and avoiding both. Thus for \(L>m\) in this range the minimum internal vertex cut is exactly three, by removing the three first steps for the upper bound. At \(m\ge4\) some D fails at \(L=W(m)\).

Equivalently in [the third-menu test](deficit.md#1-sharp-deficit-explicit-approach-length), with \(|C|=4\), normalize by \(g=\gcd C\) to diameter \(m=\max C/g\) after subtracting the minimum. Choose actual prices on the other two lists with integral residual L in these units. Combined deficit **at most two** suffices at the displayed distance. A miss would give an internal vertex cut of size at most two. Conversely the worst-case cut gives actual numerical price sets with that deficit bound by [the exact construction](deficit.md#2-exact-optimum-with-endpoint-constraints).

## 2. A useful representation suffices

If L has a representation as a sum of positive steps including **all three different** step sizes, some order of the summands avoids both forbidden sites. This is the three-size case of an extension of [IMO 2009 problem 6](https://www.imo-register.org.uk/2009-report.html) to multiplicities. We give all the needed arguments here. With two distinct sizes in the multiset one forbidden site can be avoided, and with one size no deletions are allowed.

For the all-distinct case at three sizes, a forbidden site can be the first partial sum in at most two of the six orders, or the second in at most two. The only possible coincidence of a first and second value is \(c=a+b\) for the largest step c. If that value is blocked, the two orders with c in the middle have disjoint interior partial sums and avoid this value. Otherwise two sites exclude at most four orders. At two distinct sizes the statement for one site is immediate.

Now induct on the total number of steps, with h distinct sizes and at most \(h-1\) blocked sites. If some repeated size is available as a first step, take it. All h sizes remain, so use induction after translation. Otherwise a repeated size is blocked. If the largest size is available take it first. This passes a blocked site, so the possible loss of one distinct size is paid. Finally if the largest size c is blocked, take an unblocked size u followed by c. Some u makes \(u+c\) unblocked since the number of unblocked sizes exceeds the number of blocked sites outside the size set. These two steps pass at least one blocked site if c is repeated and at least two if it is not, since then a different repeated size was blocked. In both cases the number of different sizes lost is at most the number of blocked sites passed. This proves the induction, also allowing an empty remaining list. The same extension step works at arbitrary h with the general distinct-size result.

## 3. When all six two-term residues are different

Assume \(m\ge38\) until §6. In \(\mathbb Z/m\mathbb Z\) set \(A=\{0,a,b\}\). Suppose \(|2A|=6\). Let \(j=\lceil(m-1)/5\rceil\). Then \(2jA\) is the whole group. Otherwise let H be its proper stabilizer, of size h. By [Kneser's theorem](https://arxiv.org/abs/1303.3539), applied successively in the quotient where all partial sums have trivial stabilizer,
\[
                       |2jA|\ge h+j(|2A+H|-h).
\]
The last gain is at least five. For \(h=1\) this is immediate. For \(h\ge3\) the image of 2A has at least three members since A contains zero and generates, and 2A cannot fill the quotient. Indeed with only two images, the images of A would already be those two and form a subgroup. For \(h=2\), if two elements of A had the same image they would differ by \(m/2\), giving equal doubles modulo m. Thus A has three images, and 2A has at least four since equality again would give a subgroup. This proves the gain and gives a contradiction to properness.

Hence any residue is obtained by a sum of a,b costing at most \(2j(m-1)\). Also
\[
                   W(m)\ge 2m-3+2j(m-1)\ge a+b+2j(m-1).
\]
For the first inequality use \(j\le(m+3)/5\) and \(m\ge38\). For \(L>W(m)\) choose that residue representation for \(L-a-b-m\). Its cost may exceed this target by less than m, so cannot exceed it at all. Add copies of m to make up the difference. Restoring \(a,b,m\) proves the assertion by §2.

## 4. The exceptional residues

A coincidence among \(0,a,b,2a,a+b,2b\) modulo m gives at least one of
\[
  a+b=m,\quad b=2a,\quad m=2a,\quad m=2b,\quad
  2(b-a)=m,\quad 2b=m+a .
\]
This follows just by taking pairwise differences. We cover these even when several hold.

**Sum.** If \(a+b=m\), then \(\gcd(a,b)=1\). Every integer greater than \(ab-a-b\) is a nonnegative sum of a and b, by taking the unique coefficient of a between zero and \(b-1\) in the right residue. Since \(W(m)\ge ab+m\), apply this to \(L-a-b-m\).

**Difference.** If \(m=2t,\ b=a+t\), then \(1\le a<t,\ (a,t)=1\). Take \(2\le i\le t+1\) so \(ia\equiv L\bmod t\). If \(i=2\), increase it to \(t+2\). Then
\[
               L=ia+zt,\qquad 3\le i\le t+2,\quad z\ge t-3\ge4
\]
by \(W(2t)=2t^2-2t+1\). Choose \(e=1\) or 2 of the i copies of a to turn into b, taking \(e\equiv z\bmod2\). The remaining positive even number of t's gives m steps. This uses all three types.

**A double.** Write the positive sizes as \(u,2u,v\), with \((u,v)=1\). When \(v<u\), \(m=2u\) and \(W(m)\ge uv+2u\). The two-size residue argument just used on \(L-3u-v\) gives the result. Now take \(v>u\). Write
\[
                        L=i u+j v,\qquad 0\le i<v.
\]
We have \(j\ge1\), since \(W(m)\ge(v-1)u\), using \(u\le\lfloor m/2\rfloor,\ v\le m\). At \(i\ge3\) we can use all three sizes. At \(j>u\) replace \(i,j\) by \(i+v,j-u\) and again use all three.

When \(j=u\), L is \((v+i)u\). Two paths use only multiples of u, one visiting the odd internal multiples and one visiting the even internal multiples, using jumps of size u and \(2u\). A third takes v, then i copies of u, then the remaining \(u-1\) copies of v. Its internal vertices are never multiples of u, by coprimality. This case has \(u>1\), as \(u=1,\ i<v,\ j=1\) would give \(L<2v<W(m)\).

Finally \(j<u\) and \(i\le1\) would give \(L\le u+(u-1)v\le W(m)\). To verify the second inequality at \(m=2t\) use \(u\le t,\ v\le 2t-1\) unless \(v=m\), when \(u\le t-1\). At \(m=2t+1\) use \(u\le t,\ v\le m\). For \(i=2,\ j<u\), take the two orders of \(2u\) and the entire string of v's, and also u followed by that string followed by u. Internal vertices lie in three distinct residues \(0,u,2u\) modulo v. Here \(v>2\). In all these cases the three paths are internally disjoint.

## 5. Three consecutive terms of an arithmetic progression

Suppose \(a=m-2h,\ b=m-h\). Here \((h,m)=1\). Choose \(j\in[3,m+2]\) with \(L+jh\) divisible by m. Define \(n=(L+jh)/m,\ r=2n-j\). Then
\[
               L=nm-jh=na+rh .
\]
When \(r\ge3\), take n steps in the progression. Their deficits from m in units of h can be \(0,1,2\), with all three used, since \(3\le j\le2n-3\). This uses §2.

At \(r=2\), two orders use a single m at the start or end, all other steps a. The third has a b at each end and all remaining steps a. Their interior residues modulo a are \(2h,0,h\), distinct. Indeed \(r=2,\ j\le m+2\) and \(2L=aj+2m>2W(m)\) imply \(a>2\), and \((a,h)=1\).

Otherwise \(r\le1\). If \(j<m\) then \(2L=aj+mr\le(m-2)(m-1)+m\le2W(m)\) for even m. For odd m equality in this last estimate would require both \(j=m-1\) and \(r=1\), impossible by parity. All other possibilities satisfy \(2L\le2W(m)\) for odd m also. Therefore \(j=m+e,\ e=0,1,2\), and
\[
                       L=(n-h)m-e h.
\]
Write \(z=n-h\ge3\), since \(L>W(m)\). At \(e=2\) use the corresponding three orders from the upper end of the progression, a first or last among m steps and b at both ends. The internal residues are \(0,-h,-2h\) modulo m.

For \(e\le1\), necessarily \(r+e\ge1\), since otherwise \(2L=(m-2h)(m+e)+mr\le m^2-2m\). So \(r,e\) are zero or one with at least one equal to one. Use lower paths of n steps, all a except for one b if \(r=1\). Use upper paths of z steps, all m except for one b if \(e=1\).

* At \(r=0,e=1\) take the pure lower path and both endpoint orders of the upper path. The internal deficits of the former in units of h from m per step are \(2,4,\ldots,m-1\), whereas the latter two have deficits 0 and 1.
* At \(r=1,e=0\) take the pure upper path and both endpoint orders of the lower path. The internal lower deficits, odd for b first and even for b last, lie between 1 and \(m-1\). The upper ones are zero.
* At \(r=e=1\) take both endpoint orders of the lower path and place the single b in the **interior** of the upper path. The lower internal deficits run through the odd and even entries of \([1,m]\), respectively. Equality modulo m with an internal upper price can occur only at deficit one or m on the lower paths. At one this price is b itself and the upper path starts with m. At m the price is \((z-1)m\), which the upper path misses since b precedes its last step.

The two endpoint orders of a one-b path are disjoint internally: before reaching the last step the partial sums at equal step number differ by h, and at unequal numbers they differ by a nonzero multiple of a or m plus or minus h. Here \(a>h\) in these three cases, from \(aj+mr>2W(m)\), \(j\le m+1,\ r\le1,\ m\ge38\). All residue comparisons use coprimality of h and m. This completes the disjointness checks.

## 6. Finite part and sharpness

For \(3\le m<38\) the [checker](check_three_steps.py) enumerates all triples and each residue modulo m. A shortest nonnegative representation of each residue using a and b needs at most \(m-1\) steps, by erasing a repeated residue. If this cost is c, all lengths of the form \(a+b+m+c+jm,\ j\ge0\), work by §2. At all remaining lengths strictly above \(W(m)\) the checker uses exact split-vertex flow with an independent cut check. This is a finite set covering all missing initial cases, without a sampled stopping rule. The [receipt](check_three_steps.txt) covers 6,709 menus, 191,016 infinite residue tails and 461 remaining flow tests. The further finite controls on the higher ranges check arithmetic identities and explicit path orders. They are separate from the general proof.

For every \(m\ge4\) put \(u=\lfloor m/2\rfloor\), and take \(v=m\) for odd m, \(v=m-1\) for even m. Use positive sizes \(u,2u,v\). At odd m we have \(W(m)=(v-1)u\). Any representation has its v count divisible by u, hence zero. At even m we have \(W(m)=(u-1)v+u\). A representation needs at least \(u-1\) copies of v by reduction modulo u. Thus it cannot use \(2u\). In both cases at most two first steps are possible and deleting their endpoints suffices. This gives sharpness for every m shown.
