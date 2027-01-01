# A sharp reach bound for a dense third menu

1 January 2027 UTC. A finite result about a single target. It concerns independent integer choices, and can be used with the [graph interpretation](deficit.md#3-moving-windows-and-physical-use) on one actual cycle. In addition to the bounds below, the exact separator test remains available without any size hypothesis.

## 1. Exact dense range

Normalize the third menu D as in [shorter reach](reach.md#1-statement), with \(0,m\in D\subseteq[0,m]\) integers and gcd one. Let \(k=|D|-1\), \(r=m-k\) the number of holes. For any integer \(L>m\), let \(c_D(L)\) be the least number of interior sites whose deletion prevents a walk of positive D steps from 0 to L, always within \([0,L]\). These strictly increasing paths are purely numerical. They test the intersection at a single value of the **one** third menu. Always \(c_D(L)\le k\).

For \(r\ge1,\ m\ge\max(2r+2,9r-9)\),
\[
                 \boxed{\quad L\ge m+2r\quad\Longrightarrow\quad
                                      c_D(L)=k.\quad}                       \tag{1}
\]
The distance cannot be decreased by even one uniformly at these parameters. More generally for \(m\ge2r+2\), the [earlier general estimate](reach.md#3-cutting-from-both-sides) gives \(c_D(L)=k\) at \(L\ge m+3r-1\), and the proof below also excludes a smaller cut when \(L=m+t,\ t\ge2r,\ m>3t-4\). If r is zero use the complete-interval argument in [deficit §1](deficit.md#1-sharp-deficit-explicit-approach-length). All distances here are in units of the true difference gcd.

## 2. Where the two endpoint sets can lie

Suppose a cut of size at most \(k-1\) exists. By [the exact miss equivalence](deficit.md#2-exact-optimum-with-endpoint-constraints) take \(0\in U,V\subseteq[0,L]\) with
\[
                   L\notin U+V+D,\qquad |U|+|V|\ge t+r+2 .                \tag{2}
\]
Write \(H=[1,m-1]\setminus D\). Since the other list contains zero,
\[
       U=A\ \cup\ (L-X),\qquad V=B\ \cup\ (L-Y),
                  \qquad A,B\subseteq[0,t-1],\qquad X,Y\subseteq H.
\]
Both low sets contain zero. Write \(\alpha=|A|,\ \beta=|B|,\ x=|X|,\ y=|Y|\) and \(a=\max A,\ b=\max B\). We need three elementary inequalities.

1. \(\alpha\le x,\ \beta\le y\) if \(m\ge2r+2\). Indeed \(A+D\subseteq[0,L]\) avoids \(L-V\), so \(|A+D|-\alpha\le x+k-1<m\) by (2). Use [the finite expansion inequality](reach.md#2-integer-expansion-below-the-diameter) with \(S_k(x+k-1)=x\), since \(x\le r\le k-2\). Similarly for B. In the range of (1), the same inequalities can also be checked by the separate argument in §5 below.
2. \(X\cap B=Y\cap A=\varnothing\), and every nonnegative difference from \(X-B\) or \(Y-A\) lies in H. This follows immediately by using the corresponding high price \(L-h\) and the other low price in (2).
3. We have
\[
      |X\cap[1,b]|\ge x+\beta-r-1,\qquad
      |Y\cap[1,a]|\ge y+\alpha-r-1.                                     \tag{3}
\]
Indeed the elements of X above b, if present, give at least their number plus \(\beta-1\) distinct positive differences on subtracting B, all in H. If none are present use \(\beta\le r\). Interchange the sets for the second bound. The same proof works with any nonempty subsets \(A',B'\) of A,B and their respective cardinalities and maxima.

If \(t\ge2r\), neither X nor Y has any element above \(a+b\). For example if \(h\in Y\) exceeds \(a+b\), the \(\alpha\) different holes \(h-A\) are all strictly above b. Adding the first term of (3) already counts at least
\[
                         \alpha+x+\beta-r-1\ge t+1-y>r
\]
holes. The other direction is symmetric. This argument uses no assumption that U or V themselves are intervals.

## 3. Removing the upper overlap

Assume \(t\ge2r\) and \(m>3t-4\), with \(t\le3r-2\) as we may by the general estimate. In particular \(t<m\). Define
\[
     A'=A\cap[0,t-1-b],\qquad a'=\max A',\qquad u=|A\setminus A'|.
\]
Here \(0\in A'\). For every discarded a-value z, \(z+b\ge t\). Equality is impossible since \(m\in D\). Also \(z+b\le2t-2<L\). Hence \(L-z-b\) is a hole in H. These u holes are distinct and are all at least \(m-t+2>2t-2\ge a+b\). By §2 they belong to neither X nor Y. Thus
\[
                                   x+y\le 2r-2u .                         \tag{4}
\]

Put \(w=|A'|+\beta\). The first and second low intervals together have \(a'+b+2\le t+1\) places, counting them separately. Their \(|A'|,\beta\) locations and the respective complementary portions of Y and X are disjoint by §2. From (3) at these reduced ends,
\[
                    t+1\ge w+(x+y+w-2r-2).
\]
Yet \(w+x+y\ge t+r+2-u\) by (2), and using (4) gives
\[
                   2w+x+y\ \ge\ 2(t+r+2-u)-(2r-2u)=2t+4.
\]
Together these imply \(t\le2r-1\), impossible. This includes the case \(u=0\). For \(m\ge9r-9\) the condition \(m>3t-4\) holds throughout \(2r\le t\le3r-2\). This proves (1). For small r where the interval of t values is empty the earlier estimate suffices.

## 4. Extremal sets

For every \(m\ge2r+1\), use
\[
 \begin{gathered}
    H=[1,r-1]\cup\{2r-1\},\qquad D=[0,m]\setminus H,\qquad L=m+2r-1,\\
    U=\{0\}\cup(L-H),\qquad V=U\cup[r,2r-2].
 \end{gathered}
\]
The two consecutive largest integers are in D. Each sum of two high prices exceeds L. A high price with zero cannot hit L after a D-step. Subtracting an integer in \([r,2r-2]\) from a hole gives a negative number or another hole, so the mixed test also misses. Low sums are less than \(2r-1\). The cardinalities are \(r+1,2r\), giving combined deficit \(k-1\). This proves sharpness at the stated dense parameters.

For comparison, at \(m=3r\) use holes \(1,4,\ldots,3r-2\). At \(L=m+3r-2=6r-2\) take U and V both equal to the multiples of three from 0 to L. Then \(L\equiv1\bmod 3\) and every integer of that residue in \([0,m]\) is missing. Thus (2) holds at equality, with \(2r\) entries in each list. At \(m=3r+1\) use holes \(2,5,\ldots,3r-1\) and \(L=6r-1\) in the same way. At both parameters with \(r\ge2\) the general threshold \(m+3r-1\) is therefore optimal. The location of the cutoff can change even when the third menu is quite dense.

## 5. An elementary check of the low count in the very dense regime

When \(a<m\), the bound \(\alpha\le r\) uses no polynomial evaluation. Suppose \(\alpha>r\). Every integer from a through m is in \(A+D\), by trying \(\alpha\) different choices against only r holes. For \(0\le j\le a\), a missing sum at j or at \(m+j\) requires \(j\notin A\), since both endpoints of D are present. Nor can **both** be missing. That would require all the integers
\[
          j-u\quad(u\in A,\ u<j),\qquad
          m+j-u\quad(u\in A,\ u>j)
\]
to be in H. The two ranges are disjoint since \(a<m\), and their total count is \(\alpha>r\). Thus at most \(a+1-\alpha\) sums are missing over the whole range from 0 to \(m+a\), giving \(|A+D|-\alpha\ge m\), impossible. Likewise for B. This argument works in the entire strip of §3 with \(t<m\), and needs only the two endpoints of D and its number of holes.

## 6. Sharper range down to about three quarters

In fact (1) holds whenever
\[
                          m\ge\max(3r+2,4r-1).                              \tag{6}
\]
This gives the exact worst-case distance for \(k\ge(3m-1)/4\), with the additional small-r qualification in (6). We prove this saving in the threshold by counting descriptions of the holes themselves. For all \(L\) outside the strip \(2r\le t\le3r-2\) the earlier general result suffices. Thus \(t<m\). Use the sets of §2, and by replacing U,V by their intersection and union respectively assume \(U\subseteq V\). This preserves (2), since the sum of any element of the intersection and any element of the union occurs in the old sum. In particular \(X\subseteq Y,\ A\subseteq B\). Set
\[
     d=t-2r,\quad \rho=r-x,\quad \sigma=r-y,\quad
     h=|H\cap[t,m-1]|,\qquad
     u=|\{z\in A:z+b>t\}| .
\]
Equality \(z+b=t\) is impossible. Both \(\alpha,\beta\le r\), and (2) gives
\[
           \alpha+\beta\ge t-r+2+\rho+\sigma,\qquad
                        t\le3r-2-\rho-\sigma.                              \tag{7}
\]
Put \(w=|\{z\in A:z+b>m\}|\), and let \(w'\) count \(z\in B\) with \(z+a>m\).

### Some high hole is in Y

Suppose \(Y^+=Y\cap[t,m-1]\) is nonempty. Write \(Y^-=Y-Y^+\). With \(A'=A\cap[0,t-1-b]\) as before, the following subsets of H are disjoint:
\[
                          X\cap[1,b],\qquad Y^+-A' .
\]
The second lies strictly above b. Bound their sizes by (3) and ordinary integer addition respectively:
\[
     r\ge x+\beta-r-1+|Y^+|+\alpha-u-1
                         \ge t-|Y^-|-u .                                 \tag{8}
\]
There are u distinct holes \(L-z-b\) from the u discarded z, exactly w of them below t. At most \(r-|Y^-|\) are outside \(Y^-\). Thus at least d of them are in \(Y^-\) by (8). If \(d>0\), the w values of z that give low holes and at least d low images in \(Y^-\) are disjoint, the former being in A. All these positions belong to \([m-b+1,t-1]\): for the images use \(z\le t-1\). The number of sites there is at most \(2t-m-2\le2d-1\), yet \(w\ge d\). This proves impossibility for \(d>0\).

### No high hole is in Y

Here all of X,Y lie below t. If \(a+b\le m\), all u discarded values would give holes above or at t, so (4) and the contradiction in §3 apply. Suppose \(J=a+b-m>0\). Of the u holes, at most \(\sigma\) lie at or above t. Therefore \(u\le w+\sigma\), and symmetrically at most \(w'+\rho\) values of B give sums with a above t. Counting the rest in their low intervals gives
\[
        \alpha\le t-b+w+\sigma,\qquad
        \beta\le t-a+w'+\rho.
\]
By (7) this implies
\[
        w+w'\ge J+m-t-r+2\ge J+3+\rho+\sigma .                            \tag{9}
\]
The w and \(w'\) entries are subsets of the two integer intervals \([m-b+1,a]\) and \([m-a+1,b]\), each of size J. Under reflection about \((m+1)/2\) these full intervals agree. At a target \(m-j\) the total available positions after reflection fit in \(J+1+j\) places. Hence (9) guarantees \(m-j\in A+B\) for every \(0\le j\le\sigma\). Each gives the hole \(L-(m-j)=t+j\) of H. These \(\sigma+1\) holes are within \([t,m-1]\) by (6)–(7), contradicting the absence of any high hole in Y.

### Equality in (8) when \(t=2r\)

Now \(d=0\) in the first case. All u holes are high since \(a+b\le2t-2<m\). Thus \(u\le h\), \(|Y^-|\le r-h\) and (8) forces equality throughout. In particular
\[
            u=h,\quad |Y^-|=r-h,\quad
            x+y+\alpha+\beta=3r+2,\quad
            |X\cap[1,b]|=x+\beta-r-1.
\]
The last equality requires \(X_{>b}\ne\varnothing\) because \(\beta\le r\). It requires also
\[
                         X_{>b}-B=H,\qquad |X_{>b}|+\beta-1=r .          \tag{10}
\]
In particular \(\max X=\max H\ge t\). We can therefore use (8) with the two roles reversed too. The analogous statements hold including \(Y_{>a}-A=H\) and \(|Y_{>a}|+\alpha-1=r\). Both low portions contain every low hole and this portion is nonempty since \(h=u<\alpha\le r\). By (7) both \(\alpha,\beta\ge2\).

If either \(\alpha<r\) or \(\beta<r\), one of the difference formulas has both input sizes at least two. Equality in the integer sum bound forces arithmetic progressions of a common positive difference q. Indeed on two increasing lists, every monotone path across the rectangular array of sums visits as many different values as the whole sumset. Interchanging one horizontal and one vertical step shows that the two intervening entries coincide at every elementary square, hence every successive difference on both axes is the same. Thus H is a progression. In each of the two formulas the low input A or B is itself a progression of that step, even if the corresponding high input is a singleton, since reflection of H then suffices. Both A and B start at zero.

We have \(a+b=q(\alpha+\beta-2)\le4r-2\) and \(\alpha+\beta\ge r+2\), so \(q\le3\). The least hole is below q: it is a low hole belonging to Y, so subtracting the available q in A could not give a smaller nonnegative integer by §2. Thus \(\max H\le qr-1\). But \(u=h\ge1\) and the least discarded z of A has \(1\le z+b-t\le q-1\) because \(t-b\) is missing in this progression. The corresponding hole is at least \(m-q+1\). Thus \(m\le q(r+1)-2\le3r+1\), contrary to (6).

Finally \(\alpha=\beta=r\) entails \(x=y=r\) by the expansion inequality of §2. Hence \(4r=3r+2,\ r=2\). Then \(t=4,\ m\ge8\) and \(a+b\le6\). A high hole from an upper sum is at least \(m+4-a-b\ge6\), while \(\max H=\max X\le a+b\) by §2. Equality requires \(m=8,\ a=b=3\) and \(6\in X=H\). Subtraction of 3 in B gives \(3\in H=X\), contradicting \(X\cap B=\varnothing\). This proves (6).

The conclusion is still numerical. For any two chosen lists of cycle prices it applies at the specified residue and approach length, with the combined deficit strictly smaller than k. It gives no extra physical copy of a chosen slot.
