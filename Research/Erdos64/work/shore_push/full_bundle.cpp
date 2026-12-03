#define main dimer_main_unused
#include "dimer_physical.cpp"
#undef main
extern "C" int scanf(const char*, ...);
struct Block {Match edge[15];int out[2][3];};
int main(){
    Block blocks[72];
    int n=0;
    if(scanf("%d",&n)!=1 || n!=72)return 1;
    for(int i=0;i<n;i++) {
        for(auto& e:blocks[i].edge)if(scanf("%d%d",&e.a,&e.b)!=2)return 2;
        for(auto& part:blocks[i].out)for(auto& v:part)if(scanf("%d",&v)!=1)return 3;
    }
    long long total=0,survive=0;
    for(int a=0;a<n;a++)for(int b=0;b<n;b++){
        Graph base;base.order=28;
        for(auto& e:blocks[a].edge)base.add(e.a,e.b);
        for(auto& e:blocks[b].edge)base.add(e.a+14,e.b+14);
        Triple left{{0,1,2}};
        do {
            Triple right{{0,1,2}};
            do {
                Graph h=base;
                bool hit=false;
                for(int i=0;i<3 && !hit;i++) {
                    hit=h.add_test(blocks[a].out[0][i],14+2*left[i]+1);
                    if(!hit)hit=h.add_test(blocks[a].out[1][i],21+2*right[i]+1);
                }
                total++;if(!hit)survive++;
            }while(permute(right));
        }while(permute(left));
    }
    printf("full pairs %lld avoiding C4/C8/C16 %lld\n",total,survive);
}
