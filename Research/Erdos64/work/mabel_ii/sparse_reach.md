# Exact uniform reach at every fixed third-menu size

1 January 2027 UTC. This sharpens the leading-order result in [shorter reach](reach.md) to an **exact integer formula** once the normalized diameter is sufficiently large for the number of choices. The proof below has an explicit sufficient range. It uses [Kneser's theorem](https://arxiv.org/abs/1303.3539), a jump-ordering argument and [three specific path constructions](sparse_models.md). It does not rely on an unproved classification of extremal numerical semigroups.

## 1. Result

Let D be the translated and gcd-normalized third menu, with \(0=\min D,\ \max D=m,\ \gcd D=1\). Put \(S=D-\{0\}\) (set difference), \(k=|S|\ge3,\ d=k-1\). The third menu thus has \(d+2\) choices in total. At a positive target L define the numerical cut \(c_D(L)\) as in [the directed separator test](deficit.md#2-exact-optimum-with-endpoint-constraints), using the positive steps S and no deletion charge at either terminal. Write \(m=qd+r,\ 0\le r<d\), and put
\[
     W_d(m)=
       \begin{cases}
              q(m-2)+1 & r=0,\\
              q(m-1)   & r=1,\\
              qm+r-1   & 2\le r<d .
       \end{cases}                                                     \tag{1}
\]
If \(m\ge10^6(d+1)^6\), the **largest L with \(c_D(L)<k\) over all D at these parameters is exactly \(W_d(m)\)**. The large constant and exponent are sufficient and are not claimed necessary. The case \(d=2\) holds at every \(m\ge4\) by [the separate exact proof](three_steps.md). At \(d=1\) the last miss is \((m-1)^2\) by [the two-step result](reach.md#4-worst-case-growth-and-a-sharp-sparse-test), for \(m\ge3\).

In particular let two other menus have prescribed prices with residual distance L after division by the third menu's difference gcd. Assume the residual is integral. At \(L>W_d(m)\) a combined deficit of at most \(k-1\) suffices. **Every one** of these k units of tolerance and the worst-case cutoff are sharp by [the exact cut equivalence](deficit.md). At smaller m one may use [the earlier general bound](reach.md), the [dense case](dense_reach.md) where applicable, or an exact cut for a given input. Formula (1) fails at some small m, for example \(d=3,m=7\), as the set \(\{0,1,5,6,7\}\) at \(L=14\) shows. Take both main lists equal to \(\{0,5,6,10,11,12\}\) for a miss with deficit three. Here (1) gives 12.

## 2. Representations with all steps

If L has a representation as a nonnegative sum of S using every step at least once, \(c_D(L)\ge k\). The elementary jump result for different sizes is [IMO 2009 Problem 6](https://www.imo-register.org.uk/2009-report.html), with an [inductive proof here](https://eulersolve.org/imo/2009/6/). For multiplicities use the reduction in [three steps §2](three_steps.md#2-a-useful-representation-suffices). As long as some size is repeated, take an unblocked repeated step first if possible. Otherwise a repeated step is blocked. Take the largest step first if free. If blocked take an unblocked step followed by the largest, choosing their sum unblocked by pigeonholing against the blocks outside the size set. In every case one passes at least as many blocked positions as the number of sizes exhausted. Apply induction to the remaining translated problem. In these numerical orderings a size can occur many times without giving multiple copies of the corresponding physical choice.

For the different-size argument itself, use induction and reserve the largest size. Write t for the sum of the rest. If t is free or the last obstacle, omit the last obstacle in the smaller problem. Should the resulting route land there, insert the reserved jump immediately before that landing and pass it. Otherwise append the jump. In the remaining case t and a later point are blocked. Of the paired stopping places obtained by subtracting each smaller size from t and from the total, one pair avoids all obstacles: these pairs are disjoint and straddle t. Reserve that smaller size too, and reach the first place by induction with the two high obstacles omitted. The largest jump and then the smaller reserved jump finish the order.

Write the remaining d generators below m as \(a_1,\dots,a_d\). If \(L>W_d(m)\) is a failure, the integer \(L-\sum_{s\in S}s\) is not representable even with repetitions and omissions. It is positive and greater than
\[
                            m^2/d-(d+4)m .                                \tag{2}
\]
Indeed (1) exceeds \(m^2/d-3m\). Consequently some residue modulo m has **no** nonnegative representation by the \(a_i\) of cost at most (2), for otherwise the remaining copies of m would give a representation. This implication is the only Frobenius input needed below.

## 3. Short relations and a rank-one record

Write \(A=\{0,a_1,\ldots,a_d\}\) in \(\mathbb Z/m\mathbb Z\), and \(B=8(d+1)\). First
\[
                                  |2BA|<(B+1)^2 .                         \tag{3}
\]
For if the cardinality were that large, set \(j=\lceil2m/(B+1)^2\rceil\). The sum of j copies of \(2BA\) fills the group. Otherwise its stabilizer H is proper, \(2BA\) meets at least two H-cosets since it generates and contains zero, and Kneser gives gain \(|2BA+H|-|H|\ge |2BA|/2\) per copy, a contradiction. Here one may apply Kneser successively in the quotient, where every partial sum has trivial stabilizer. The cost of the resulting representations is at most \(2Bjm\le4m^2/B+2Bm\), less than (2).

Choose c of largest additive order among the \(a_i\). Its order exceeds \(4B^4\): otherwise every residue is represented using at most \(4dB^4\) summands by reducing each coefficient modulo its order. This would cost less than (2). For each other \(a_i\), the \((B+1)^2\) pairs of coefficients in \([0,B]\) on \(c,a_i\) therefore give a collision by (3). Thus
\[
                     v_i a_i=u_i c\bmod m,\qquad
                     1\le v_i\le B,\quad |u_i|\le B .
\]
The second coefficient in the difference cannot be zero by the order of c. Record the group generated inside \(\mathbb Q\times(\mathbb Z/m\mathbb Z)\) by
\[
                    (1,c),\qquad (u_i/v_i,a_i)\quad(a_i\ne c).
\]
Call it \(\Gamma\). Its projection onto residues is surjective. The index of the subgroup generated by \((1,c)\) is at most B. We give the quantitative check since merely knowing finite index would be insufficient.

Adjoin the other generators one at a time. Each index multiplier in this process is at most B by its relation. At a first index \(q'>B\) we have \(q'\le B^2\). Modulo the subgroup generated by \((1,c)\), at least \(B+1\) different classes can be attained with at most B positive generator uses, allowing the empty word. In any finite group the nonnegative words in a generating set reach everything, and until then the ball grows at every step. Add 0 through B copies of \((1,c)\) to one such word per class. We obtain \((B+1)^2\) different group elements. Their first coordinates have magnitude at most \(2B^2\). They project to **different residues**: any nonzero difference \((x,0)\) would have \(q'(x,0)=j'(1,c)\) for a nonzero integer \(j'\) of magnitude at most \(4B^4\), impossible by the order of c. This contradicts (3). This injectivity on all words of length at most \(2B\) holds in the full group as well.

Scale the first coordinates to relatively prime integers \(t_i\), preserving sign. This is possible since the rational coordinate group is generated by finitely many rationals and contains one. Keep the name \(\Gamma\) for the scaled group. Let h be the order of its subgroup of first coordinate zero. For each nonzero \(t_i\) the subgroup generated by \((t_i,a_i)\) has index \(h|t_i|\): choose the first coordinate modulo \(|t_i|\), then among the h different lifts at that coordinate. Repeating the preceding \(B+1\) words and \(B+1\) translates, now by \((t_i,a_i)\), and using the same short-word injectivity gives
\[
                             h\max |t_i|\le B .                            \tag{4}
\]
This is an elementary construction on the given residues. In particular no approximation of the exact congruences by real equalities was made.

## 4. Cost in either direction of the integer coordinate

Put \(\alpha_i=a_i/m\), and
\[
       R_+=\max_{t_i>0}t_i/\alpha_i,\qquad
       R_-=\max_{t_i<0}(-t_i)/\alpha_i,\qquad R=R_++R_- ,
\]
using zero for an empty maximum. The integer coordinates lifting any given residue form a single class modulo \(m/h\). Indeed at a fixed first coordinate the residues form a coset of the order-h subgroup, and the map from the first coordinate to that quotient is onto.

We claim every residue has an actual nonnegative representative of cost at most
\[
                             m^2/(hR)+6B^2m.                                \tag{5}
\]
For a group element of first coordinate \(t\ge B^2\) with a positive direction, choose a generator attaining \(R_+\). Modulo this one generator, at most B summands suffice for the required class by (4). The coordinate of their sum has magnitude at most \(B^2\). Fill the nonnegative remaining difference by copies of the chosen generator. In units of m the cost is at most
\[
                              B+(t+B^2)/R_+ .
\]
Similarly for \(t\le-B^2\) use \(R_-\). If only one direction occurs, orient it positively and take t in \([B^2,B^2+m/h)\). If both occur take t in the closed interval
\[
                 \left[-\frac{mR_-}{hR},\ \frac{mR_+}{hR}\right].
\]
Its length is exactly \(m/h\). For \(|t|<B^2\), first set aside at most \(2B^2\) copies of any generator of negative coordinate. Subtracting these from the required element gives a coordinate in \([B^2,B^2+B]\) by stopping at the first crossing. Represent that remainder by the positive rule and add back the set-aside copies. All nonzero directional rates are at least one. These computations prove (5).

For
\[
                            \epsilon=1/(100(d+1)^2)
\]
we must therefore have
\[
                                  hR\le d+\epsilon.                         \tag{6}
\]
Indeed \(m>(6B^2+d+4)d(d+\epsilon)/\epsilon\) in the stated range, so violation of (6) places (5) below (2). Likewise \(4dB^4+d+4<m/d\) as used in §3.

## 5. Classifying the few possibilities

Write \(x=\max(0,\max t_i),\ y=\max(0,-\min t_i)\), orienting with \(x\ge1\). In this section include the zero element along with the d generators. There are at most h possible entries at each coordinate from \(-y\) through x. By (6), \(h(x+y)\le d\). Write \(j=d-h(x+y)\); then \(0\le j<h\) since \(d+1\le h(x+y+1)\).

At the extreme x at least \(j+1\) different residues occur. Their normalized values are separated by at least \(1/h\), so the smallest is at most \(1-j/h\). But every such value must be at least \(hx/(hx+j+\epsilon)\) by (6) and \(R_-\ge y\). For \(j>0\) this is strictly greater than \(1-j/h\), since \(h j(x-1)+j^2>(h-j)\epsilon\). Thus
\[
                               d=h(x+y).
\]
Only \(h-1\) entries are missing across all layers. The extreme x has just one entry, as its normalized value must be at least \(hx/(hx+\epsilon)>1-1/h\). If \(y>0\), the other extreme also has just one, so \(h=1\). But then y copies of the positive extreme and x of the negative have total coordinate zero and hence residue zero. The sum of their normalized prices lies strictly between \(x+y-1\) and \(x+y\), by (6). This is impossible. Thus \(y=0\), \(hx=d\), and all layers below x are full.

If \(h,x\ge2\), the layer \(x-1\) has a normalized price at most \(1/h\), but every price there must be at least \(h(x-1)/(hx+\epsilon)\). Hence \(h(x-1)\le x+\epsilon/h\), forcing \(h=x=2\). There are now just three cases.

1. **\(x=1,\ h=d\).** The zero layer gives all nonzero multiples of \(u=m/d\) below m. The one further price v satisfies \(v\ge md/(d+\epsilon)\). Thus S is the multiples model \(\{u,\ldots,du,v\}\) with v very close to m.
2. **\(h=1,\ x=d\).** Write \(\lambda\) for the normalized residue of the first layer. Each layer has the residue of the corresponding multiple of this generator. Hence \(d\lambda=j'-\delta\) for \(1\le j'\le d\) and \(0<\delta\le\epsilon/(d+\epsilon)\) by the d-th layer. For \(2\le j'<d\) the normalized value at \(d-1\) is
\[
                   1-j'/d-(d-1)\delta/d < (d-1)/(d+\epsilon),
\]
impossible. At \(j'=1\) we have the multiples model again, now with \(du<m,\ v=m\). At \(j'=d\) the entries are \(m-i b,\ 1\le i\le d\), with \(b=m(1-\lambda)\) a positive integer, \(db<m/2\). Including m gives the arithmetic progression model.
3. **\(h=x=2\).** Here \(d=4,\ m=2v\). The first layer is \(u,u+v\), where \(2/(4+\epsilon)\le u/m<1/2\). The second layer has the residue of \(2u\) modulo v and is at least \(4m/(4+\epsilon)\). Thus it is \(2u\) itself. Including the zero layer's v and the maximum m gives \(S=\{u,v,2u,u+v,2v\}\).

In each case \(\gcd S=1\) gives the coprimalities in [the model proof](sparse_models.md). Their size restrictions hold since m exceeds the displayed polynomial threshold and the large generator or progression length fractions have the listed bounds.

## 6. Exact optimization over the models

In the multiples model the last failure is \(\max((v-1)u,(u-1)v+(d-1)u)\). At \(du=m,\ v<m\) this is largest at \(v=m-1\), giving \(q(m-2)+1\). At \(du<m,\ v=m\), it is \((m-1)u\), no larger than \((m-1)\lfloor(m-1)/d\rfloor\). This latter bound is attained at \(m\equiv1\bmod d\), since \((q,qd+1)=1\).

In the progression model the last failure is
\[
         \left\lceil(m-1)/d\right\rceil (m-db)+(d-1)b .
\]
This is largest at \(b=1\), when it equals \(qm+r-1\) for \(r\ge2\). At \(r=0,1\) it is at most the respective multiples bound. The third model has last failure \(uv+v-u\), largest at \(u=v-1\), giving \(v^2-v+1\). This equals the claimed value in both possible residues 0 and 2 modulo four. Comparing all the values gives (1), with attained equality in every residue. The lower examples have last failures certified by missing first steps. This proves the result and supplies the exact additive correction for every fixed number of choices at sufficiently large m.
