/* Verify the local discharging certificate on ordinary and exceptional
 * networks. Build alongside rigid_mark_values.h and check_sp_mark.c:
 * cc -O3 check_rigid_marks.c -o check_rigid_marks
 */
#include <stdlib.h>
#define main build_sp_tables
#define free(p) ((void)(p))
#include "check_sp_mark.c"
#undef main
#undef free
#include "rigid_mark_values.h"
#if CAP != 14 || BUD != 4
#error fixed certificate requires CAP=14 and BUD=4
#endif
#define NEL(a) (sizeof(a)/sizeof((a)[0]))
enum { NC=NEL(cats), NM=1<<15, WIDTH=NC*NC };
static int g[NC][NM], index_of[NM], nenv[NC], ctx[NC][WIDTH];
static int done[NC][NM], absent;
static void die(const char *reason){puts(reason);exit(2);}
static int compatible(int a,int b){return !(rej(a)&b);}
static int portion(int i,int other1,int other2){
    int h=cats[other1]|cats[other2];
    if(!done[i][h]){
        done[i][h]=1;
        ctx[i][nenv[i]++]=h;
    }
    return g[i][h];
}
static void stars(void){
    int triple=0,total=0;
    for(int a=0;a<NM;a++)index_of[a]=-1;
    for(int i=0;i<NC;i++){
        int a=cats[i];
        if(a<0||a>=NM||index_of[a]>=0||a&1)die("bad category");
        index_of[a]=i;
    }
    absent=index_of[0];
    if(absent<0)die("missing empty category");
    for(size_t k=0;k<NEL(table);k++){
        int a=table[k][0],h=table[k][1],s=table[k][2];
        if(a<0||a>=NM||index_of[a]<0||h<0||h>=NM||!s||s>100||s< -100)die("bad row");
        int i=index_of[a];
        if(g[i][h])die("duplicate value");
        g[i][h]=s;
    }
    for(int i=0;i<NC;i++)for(int j=i;j<NC;j++)for(int k=j;k<NC;k++){
        int a=cats[i],b=cats[j],c=cats[k];
        if(!compatible(a,b)||!compatible(a|b,c))continue;
        if(portion(i,j,k)+portion(j,i,k)+portion(k,i,j)>0)die("star failure");
        triple++;
    }
    for(int i=0;i<NC;i++)total+=nenv[i];
    for(size_t k=0;k<NEL(table);k++)
        if(!done[index_of[table[k][0]]][table[k][1]])die("unused row");
    for(int j=0;j<nenv[absent];j++){
        if(g[absent][ctx[absent][j]]< -24)die("absent incidence failure");
    }
    printf("categories=%d nonzero=%d stars=%d environments=%d\n",NC,(int)NEL(table),triple,total);
}
static int paired(State s,int i,int j,int target){
    U a=rej(s.L),b=rej(s.R);
    for(int ih=0;ih<nenv[i];ih++){
        int h=ctx[i][ih];
        if(a&h)continue;
        U skip=b|rej(add(h,s.p));
        int t=target-g[i][h];
        for(int jh=0;jh<nenv[j];jh++){
            int q=ctx[j][jh];
            if(g[j][q]<t&&!(skip&q))return 0;
        }
    }
    return 1;
}
static int accepts(State s){
    int target=20*s.w+8-48*!!(s.p&BIT(1));
    for(int i=0;i<NC;i++)if(!(cats[i]&~s.l))
        for(int j=0;j<NC;j++)if(!(cats[j]&~s.r))
            if(paired(s,i,j,target))return 1;
    return 0;
}
static int rooted(U p,U r,int w,int blind,int debit){
    int target=20*w+8-48*!!(p&BIT(1))-20*debit;
    for(int i=0;i<NC;i++)if(!(cats[i]&~r)){
        int ok=1;
        for(int ih=0;ih<nenv[i];ih++){
            int h=ctx[i][ih];
            if(g[i][h]>=target||!compatible(h,r))continue;
            if(!blind&&(add(p,h)&ZBAD))continue;
            ok=0;break;
        }
        if(ok)return 1;
    }
    return 0;
}
static void verify_blind(void){
    int count=0,cost=0;
    if(!rooted(BIT(1),0,0,1,0))die("bare at blocking corner");
    if(!rooted(0,0,-2,1,0))die("low at blocking corner");
    for(int i=1;i<=nh;i++)if(H[i].alive)for(int j=0;j<no;j++){
        State x=H[i].s,y=O[j].s;
        if(x.w+y.w+1< -1||add(x.r,y.L)&F||add(x.p,y.l)&ZBAD)continue;
        int joint=x.y&&y.x;
        for(int k=joint?0:SY;k<(joint?SY:SY+1);k++){
            int w=x.w+y.w+wt[k];
            if(w< -1||add(x.r|y.L,msk[k])&F||add(x.p,msk[k])&ZBAD)continue;
            U p=add(x.p,y.p),r=(y.R|add(y.p,x.r|msk[k]))&LIM;
            count++;
            if(rooted(p,r,w,1,0))continue;
            if(!(p&BIT(2))||!rooted(p,r,w,1,1))die("blocking corner failure");
            cost++;
        }
    }
    printf("blocking branch choices=%d using a price-two debit=%d\n",count,cost);
}
static void two_exempt(void){
    for(int i=1;i<=nh;i++)if(H[i].alive)for(int j=i;j<=nh;j++)if(H[j].alive){
        State x=H[i].s,y=H[j].s;
        if(add(x.r,y.r)&F||add(x.p,y.r)&ZBAD||add(y.p,x.r)&ZBAD)continue;
        int joint=x.y&&y.y;
        for(int k=joint?0:SY;k<(joint?SY:SY+1);k++){
            if(add(x.p|y.p,msk[k])&ZBAD||add(x.r|y.r,msk[k])&F)continue;
            if(x.w+y.w+wt[k]>=0)die("two exempt bound");
        }
    }
}
int main(void){
    if(build_sp_tables())die("network closure");
    stars();
    for(int i=0;i<no;i++)if(!accepts(O[i].s)){
        State s=O[i].s;
        printf("ordinary row %d w=%d p=%llu l=%llu r=%llu L=%llu R=%llu\n",i,s.w,s.p,s.l,s.r,s.L,s.R);
        die("ordinary matching failure");
    }
    int ne=0;
    for(int i=1;i<=nh;i++)if(H[i].alive){
        State s=H[i].s;
        if(s.w>0||!rooted(s.p,s.r,s.w,0,0))die("exceptional matching failure");
        ne++;
    }
    printf("ordinary=%d exceptional=%d\n",no,ne);
    verify_blind();two_exempt();free(O);puts("all rigid checks passed");
    return 0;
}
