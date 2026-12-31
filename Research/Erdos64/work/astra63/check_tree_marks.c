/* Integer discharging over arbitrary bare trees.
 * Compile next to check_sp_mark.c and tree_mark_values.h
 *     cc -O3 check_tree_marks.c -o check_tree_marks
 */
#include <stdlib.h>
#define main build_sp_tables
#define free(p) ((void)(p))
#include "check_sp_mark.c"
#undef main
#undef free
#include "tree_mark_values.h"
#if CAP != 14 || BUD != 4
#error fixed certificate requires CAP=14 and BUD=4
#endif
enum {LOW=254, NCH=sizeof(charges)/sizeof(charges[0])};
static int t[256][256];
static int small(U a,U b){return !(rej(a)&b);}
static int bill(int a,int b){
    if((a|b)&~LOW||!small(a,b)){puts("invalid incidence");exit(1);}
    return t[a][b];
}
static void tables(void) {
    int n=0,root=0,join=0,least=0;
    for(int a=0;a<=LOW;a+=2)for(int b=0;b<=LOW;b+=2)if(small(a,b)){
        if(n>=NCH)exit(1);
        t[a][b]=charges[n++];
        if(!a&&t[a][b]<least)least=t[a][b];
    }
    if(n!=NCH||least< -1460)exit(2);
    for(int a=0;a<=LOW;a+=2)for(int b=a;b<=LOW;b+=2)if(small(a,b)){
        for(int c=b;c<=LOW;c+=2)if(small(a|b,c)){
            int val=bill(a,b|c)+bill(b,a|c)+bill(c,a|b);
            if(val>0)exit(3);
            root++;
        }
        for(int d=0;d<=1;d++)for(int m=0;m<=LOW;m+=2){
            int out=((a|b)<<d)&LOW, in=(m<<d)&LOW;
            if(!small(a|b,in)||!small(out,m))continue;
            if(bill(a,b|in)+bill(b,a|in)>bill(out,m))exit(4);
            join++;
        }
    }
    printf("tree values=%d triples=%d transmissions=%d min empty=%d\n",n,root,join,least);
}
static void links(void){
    int count=0,high=0,best=99999,smallest=99999;
    long long tried=0;
    for(int i=0;i<no;i++){
        State s=O[i].s;
        if(s.p&BIT(1))continue;
        count++;
        int high_mask=32768-128;
        int hlink=!s.w&&((s.l&high_mask)==high_mask)&&((s.r&high_mask)==high_mask);
        if(hlink)high++;
        for(int h=0;h<=LOW;h+=2)if(small(h,s.L|s.l)){
            U u=add(h,s.p);
            for(int k=0;k<=LOW;k+=2)if(small(k,u|s.R|s.r)){
                int margin=bill(s.l&LOW,h)+bill(s.r&LOW,k)-1000*s.w;
                if(hlink&&margin<smallest)smallest=margin;
                if(!hlink&&margin<best)best=margin;
                if(margin<(hlink?-6:164)){
                    printf("bad link %d, h=%d k=%d margin=%d\n",i,h,k,margin);exit(5);
                }
                tried++;
            }
        }
    }
    printf("through links=%d high=%d contexts=%lld margins=%d,%d\n",count,high,tried,best,smallest);
}
static void one_arm(void){
    int w[]={0,0,0,0,-1,-1,-1,-1,-1,-1,-2,0,0,-1,-1,-1,-1,-1,-2};
    int s[]={6,114,120,32736,2,12,56,240,992,32704,0,60,16368,6,28,120,496,32736,0};
    int lo=999999,n=0;
    for(int i=0;i<19;i++)for(int h=0;h<=LOW;h+=2)if(small(h,s[i])){
        int m=bill(s[i]&LOW,h)-1000*w[i];if(m<lo)lo=m;n++;
    }
    if(lo<140)exit(6);
    printf("unary rows=19 contexts=%d least=%d\n",n,lo);
}
int main(void){
    if(build_sp_tables())return 1;
    tables();
    links();one_arm();
    free(O);puts("tree tests passed");return 0;
}
