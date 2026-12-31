/* Closure certificate for rooted marks under two-terminal series and
 * parallel composition.  The final scans check every surviving pair
 * against the fixed tables, without inserting further states.
 * Build: cc -O3 check_sp_mark.c -o check_sp_mark
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef CAP
#define CAP 14
#endif
#ifndef BUD
#define BUD 4
#endif
typedef unsigned long long U;
#define BIT(i) ((U)1<<(i))
#define LIM (BIT(CAP+1)-1)
#define PM (BIT(CAP+3)-1)
#define F ((BIT(2)|BIT(6)|BIT(14)|BIT(30))&LIM)
#define FORB (BIT(2)|BIT(4)|BIT(8)|BIT(16)|BIT(32))
#define SY 14
static const int wt[SY+1]={1,0,0,0,0,0,0,-1,-1,-1,-1,-1,-1,-2,0};
static const U msk[SY+1]={1,6,60,114,120,16368,32736,2,12,56,240,992,32704,0,0};
static inline int good(U m){
    U neg[]={6,28,120,496,32736};
    if((m&60)==60||(m&16368)==16368)return 0;
    for(int i=0;i<5;i++)if((m&neg[i])==neg[i])return -1;
    return -2;
}
static inline U rej(U m) {
    U a=0;
    for(;m;m&=m-1)a|=F>>__builtin_ctzll(m);
    return a;
}
static inline U add(U m,U h){
    U d=0;
    if(!m||!h)return 0;
    for(;m;m&=m-1)d|=h<<__builtin_ctzll(m);
    return d&PM;
}
typedef struct {U p,l,r,L,R,d;int w,x,y;} State;
typedef struct {State s;U cl,cr,cL,cR,cp,cd;int a,b,sym,n,alive;} Entry;
#define MAXN 20000
#define MAXW 6
#define NB (BUD+MAXW+1)
static Entry H[MAXN];
static int next[4][NB][MAXN];
static int count[4][NB];
static int nh=0,total=0;
static long long tr=0;
static int verifying=0;
static void witness(int i){
    if(!i)return;
    Entry *e=&H[i]; State s=e->s;
    fprintf(stdout,"%d: %d %d sy %d n=%d w=%d dx=%d dy=%d",i,e->a,e->b,e->sym,e->n,s.w,s.x,s.y);
    fprintf(stdout," %llx %llx %llx %llx %llx %llx\n",s.p,s.l,s.r,s.L,s.R,s.d);
    witness(e->a);witness(e->b);
}
static void fail(int a,int b,int k,State s){
    printf("FAIL %d %d %d w=%d x=%d y=%d\n",a,b,k,s.w,s.x,s.y);
    witness(a);witness(b);fflush(stdout);exit(1);
}
static int contained(State a,State b){
    return !(a.p&~b.p)&&!(a.l&~b.l)&&!(a.r&~b.r)&&!(a.L&~b.L)&&!(a.R&~b.R)&&!(a.d&~b.d);
}
static void push(int a,int b,int k,State z){
    int dep=a?H[a].n+H[b].n:1;
    z.l&=LIM;z.r&=LIM;z.L&=LIM;z.R&=LIM;z.d&=LIM;
    if(z.w>MAXW)fail(a,b,k,z);
    if(z.w<-BUD)return;
    int code=z.x*2+z.y;tr++;
    for(int w=MAXW;w>=z.w;w--){
        int *ls=next[code][w+BUD];int c=count[code][w+BUD];
        for(int i=0;i<c;i++){
            if(contained(H[ls[i]].s,z))return;
        }
    }
    if(verifying){puts("NOT CLOSED");fail(a,b,k,z);}
    for(int w=z.w;w>=-BUD;w--){
        int *ls=next[code][w+BUD];int c=count[code][w+BUD],j=0;
        for(int i=0;i<c;i++){
            if(contained(z,H[ls[i]].s))H[ls[i]].alive=0,total--;
            else ls[j++]=ls[i];
        }
        count[code][w+BUD]=j;
    }
    nh++;
    if(nh>=MAXN){printf("TOO MANY\n");exit(4);}
    H[nh]=(Entry){z,rej(z.l),rej(z.r),rej(z.L),rej(z.R),rej(z.p),rej(z.d),a,b,k,dep,1};
    next[code][z.w+BUD][count[code][z.w+BUD]++]=nh;
    total++;
}
static void serial(int f,int g){
    Entry *p=&H[f],*q=&H[g];
    State x=p->s,y=q->s;
    if(x.w+y.w+1<=-BUD||p->cR&y.L)return;
    int junction=x.y&&y.x;
    U ban=p->cR|q->cL;
    U P=add(x.p,y.p);
    U l=x.L|add(x.p,y.l),r=y.R|add(y.p,x.r);
    U L=x.L|add(x.p,y.L),R=y.R|add(y.p,x.R);
    U d=add(x.d,y.p)|add(y.d,x.p)|add(x.L,y.r)|add(x.l,y.R);
    U h=add(x.l,y.p)|add(y.r,x.p);
    for(int k=junction?0:SY;k<(junction?SY:SY+1);k++){
        U a=msk[k];
        if(a&ban||x.w+y.w+wt[k]<=-BUD)continue;
        U u=add(x.p,a),v=add(y.p,a);
        State z={P,l|u,r|v,L|u,R|v,d|add(a,h),x.w+y.w+wt[k],x.x,y.y};
        push(f,g,k,z);
    }
}
static void parallel(int f,int g){
    Entry *p=&H[f],*q=&H[g];
    State x=p->s,y=q->s;
    if(x.w+y.w<=-BUD||p->cl&y.L||p->cL&y.l||p->cr&y.R||p->cR&y.r||p->cd&y.p||p->cp&y.d||add(x.p,y.p)&FORB)return;
    State z={x.p|y.p,x.l|y.l,x.r|y.r,x.L|y.L|add(x.p,y.r)|add(y.p,x.r),x.R|y.R|add(x.p,y.l)|add(y.p,x.l),x.d|y.d|add(x.l,y.r)|add(x.r,y.l),x.w+y.w,0,0};
    if(z.w>=-2){
        for(int v=0;v<=1;v++){
            int joint=v?(x.x&&y.x):(x.y&&y.y);
            U ban=rej(v?z.L:z.R);
            for(int k=joint?0:SY;k<(joint?SY:SY+1);k++){
                if(msk[k]&ban)continue;
                U out=((v?z.R:z.L)|add(z.p,msk[k]))&LIM;
                if(z.w+wt[k]>good(out)){printf("bad root %d output %llx cost %d\n",v,out,z.w+wt[k]);fail(f,g,k,z);}
            }
        }
    }
    push(f,g,-1,z);
}
static void ordinary(void){
    push(0,0,-1,(State){2,0,0,0,0,0,0,1,1});
    for(int i=0;i<4;i++)push(0,0,-1,(State){0,0,0,0,0,0,-BUD,i/2,i%2});
    for(int i=1;i<=nh;i++){
        for(int j=1;j<=i && H[i].alive;j++)if(H[j].alive){
            serial(i,j); if(i!=j)serial(j,i);parallel(i,j);
        }
    }
    printf("ordinary inserted=%d retained=%d\n",nh,total);
    verifying=1;
    tr=0;
    push(0,0,-1,(State){2,0,0,0,0,0,0,1,1});
    for(int i=0;i<4;i++)push(0,0,-1,(State){0,0,0,0,0,0,-BUD,i/2,i%2});
    long long pairs=0;
    for(int i=1;i<=nh;i++)if(H[i].alive){
        if(H[i].s.w>2)fail(i,0,-1,H[i].s);
        for(int j=1;j<=nh;j++)if(H[j].alive){
            pairs++;
            serial(i,j);parallel(i,j);
        }
    }
    printf("ordinary ordered pairs=%lld cover queries=%lld\n",pairs,tr);
    verifying=0;
    for(int i=0;i<4;i++){for(int j=0;j<NB;j++)printf(" %d",count[i][j]);puts("");}
}
#define ZBAD (BIT(1)|BIT(3)|BIT(7)|BIT(15))
static Entry *O;
static int no;
static void e_series(int i,int j){
    Entry *a=H+i,*b=O+j;
    State x=a->s,y=b->s;
    if(x.w+y.w+1<=-BUD||a->cr&y.L||add(x.p,y.L)&ZBAD)return;
    int joint=x.y&&y.x;
    U ban=a->cr|b->cL;
    U P=add(x.p,y.p);
    for(int k=joint?0:SY;k<(joint?SY:SY+1);k++){
        U d=msk[k];
        if(x.w+y.w+wt[k]<=-BUD||ban&d||add(x.p,d)&ZBAD)continue;
        State z={P,0,y.R|add(y.p,x.r|d),0,0,0,x.w+y.w+wt[k],0,y.y};
        push(i,0,k,z);
    }
}
static void e_parallel(int i,int j){
    Entry *a=H+i,*b=H+j;
    State x=a->s,y=b->s;
    if(x.w+y.w<=-BUD||a->cr&y.r||add(x.p,y.p)&FORB||add(x.p,y.r)&ZBAD||add(y.p,x.r)&ZBAD)return;
    State z={x.p|y.p,0,x.r|y.r,0,0,0,x.w+y.w,0,0};
    int joint=x.y&&y.y;
    for(int k=joint?0:SY;k<(joint?SY:SY+1);k++){
        if(add(z.p,msk[k])&ZBAD||add(z.r,msk[k])&F)continue;
        if(z.w+wt[k]>0)fail(i,j,k,z);
    }
    push(i,j,-1,z);
}

static void blinded_test(void){
    int seen=0,tally=0,max=0;
    U occ[5]={0};
    for(int i=1;i<=nh;i++)if(H[i].alive)for(int j=0;j<no;j++){
        State x=H[i].s,y=O[j].s;
        if(x.w+y.w+1<=0 || add(x.r,y.L)&F || add(x.p,y.l)&ZBAD)continue;
        int joint=x.y&&y.x;
        for(int k=joint?0:SY;k<(joint?SY:SY+1);k++){
            int w=x.w+y.w+wt[k];
            if(w<=0||add(x.r|y.L,msk[k])&F||add(x.p,msk[k])&ZBAD)continue;
            U p=add(x.p,y.p),r=y.R|add(y.p,x.r|msk[k]);
            U blocked=(r&(BIT(1)|BIT(3)|BIT(7)))|((p&(BIT(1)|BIT(2)|BIT(4)|BIT(8)))<<10);
            if(w>1||!(r&BIT(1))||!(p&BIT(2))){
                if(seen++<10)printf("unexpected blind w=%d p=%llx r=%llx a=%d b=%d k=%d\n",w,p,r,i,j,k);
            }
            if(w>max)max=w;
            occ[w]|=blocked;
            tally++;
        }
    }
    printf("blind positive=%d max=%d unexpected=%d masks=%llx %llx %llx %llx\n",tally,max,seen,occ[1],occ[2],occ[3],occ[4]);
    if(seen)exit(9);
}

static void double_test(void) {
    int seen=0,tally=0,max=-100,unpaid=-100;
    for (int i=1;i<=nh;i++)if(H[i].alive)for(int j=i;j<=nh;j++)if(H[j].alive){
        State x=H[i].s,y=H[j].s;
        if(add(x.r,y.r)&F||add(x.p,y.r)&ZBAD||add(y.p,x.r)&ZBAD)continue;
        int joint=x.y&&y.y;
        for(int k=joint?0:SY;k<(joint?SY:SY+1);k++){
            if(add(x.p|y.p,msk[k])&ZBAD||add(x.r|y.r,msk[k])&F)continue;
            int score=x.w+y.w+wt[k];
            U mask=add(x.p,y.p);
            tally++;if(score>max)max=score;
            if(!(mask&FORB)&&score>unpaid)unpaid=score;
            if(score>0&&seen<8){
                printf("double score=%d mask=%llx k=%d states %llx %llx %llx %llx costs %d %d\n",
                 score,mask,k,x.p,x.r,y.p,y.r,x.w,y.w);
                seen++;
            }
        }
    }
    printf("two exempt allowed series choices=%d max=%d\n",tally,max);if(max>0)exit(8);
}

int main(){
    ordinary();
    O=calloc(nh+1,sizeof(Entry));if(!O)return 7;
    no=0;
    for(int i=1;i<=nh;i++)if(H[i].alive)O[no++]=H[i];
    memset(count,0,sizeof(count));nh=total=tr=0;
    push(0,0,-1,(State){2,0,0,0,0,0,0,0,1});
    for(int i=0;i<2;i++)push(0,0,-1,(State){0,0,0,0,0,0,-BUD,0,i});
    for(int i=1;i<=nh;i++){

        for(int j=0;j<no&&H[i].alive;j++)e_series(i,j);
        for(int j=1;j<=i&&H[i].alive;j++)if(H[j].alive)e_parallel(i,j);
    }
    printf("one exempt inserted=%d retained=%d\n",nh,total);
    verifying=1;
    tr=0;
    push(0,0,-1,(State){2,0,0,0,0,0,0,0,1});
    for(int i=0;i<2;i++)push(0,0,-1,(State){0,0,0,0,0,0,-BUD,0,i});
    long long sp=0,pp=0;
    for(int i=1;i<=nh;i++)if(H[i].alive){
        if(H[i].s.w>1)fail(i,0,-1,H[i].s);
        for(int j=1;j<=nh;j++)if(H[j].alive){pp++;e_parallel(i,j);}
        for(int j=0;j<no;j++){sp++;e_series(i,j);}
    }
    printf("one exempt series=%lld parallel=%lld cover queries=%lld\n",sp,pp,tr);
    for(int i=0;i<2;i++){for(int j=0;j<NB;j++)printf(" %d",count[i][j]);puts("");}
    double_test();blinded_test();free(O);puts("all closure tests passed");return 0;
}
