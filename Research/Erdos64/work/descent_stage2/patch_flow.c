/* Exact arbitrary-cut decision for finite simple subcubic graphs. See PROOFS.md.
 * Return the first successful root, -1 if none, -2 if allocation/input fails.
 * A positive answer includes the original (untwinned) branch set in chosen.
 */
#ifdef _WIN32
/* The pinned Lean Windows distribution ships the CRT import libraries but
 * omits standard C headers. These are the four standard CRT declarations. */
typedef __SIZE_TYPE__ size_t;
extern void *calloc(size_t, size_t);
extern void free(void *);
extern void *memcpy(void *,const void *,size_t);
extern void *memset(void *,int,size_t);
#define EXPORT __declspec(dllexport)
#else
#include <stdlib.h>
#include <string.h>
#define EXPORT
#endif

typedef struct { int *heads, *to, *next, *capacity, used; } Network;

static int arc(Network *net, int u, int v, int value) {
    int j = net->used;
    net->to[j] = v; net->next[j] = net->heads[u]; net->heads[u] = j;
    net->capacity[j] = value;
    net->to[j+1] = u; net->next[j+1] = net->heads[v]; net->heads[v] = j+1;
    net->capacity[j+1] = 0;
    net->used += 2;
    return j;
}

EXPORT int patch_root(int n, int m, const int *edges, int *chosen) {
    if (n <= 0 || m < 0 || m > 3*n/2) return -1;
    int order=2*n+1, sink=2*n, size=8*m+6*n;
    int *memory=calloc((size_t) (3*order+4*size+2*n), sizeof(int));
    if (!memory) return -2;
    int *head=memory, *queue=head+order, *back=queue+order;
    int *to=back+order, *next=to+size, *initial=next+size, *cap=initial+size;
    int *degree=cap+size, *forbid=degree+n;
    Network net={head,to,next,initial,0};
    for (int i=0;i<order;i++) head[i]=-1;
    for (int j=0;j<m;j++) {
        int u=edges[2*j], v=edges[2*j+1];
        if (u<0 || v<0 || u>=n || v>=n || u==v || ++degree[u]>3 || ++degree[v]>3) {
            free(memory); return -2;
        }
        arc(&net,u,n+v,4); arc(&net,n+v,u,1);
        arc(&net,v,n+u,4); arc(&net,n+u,v,1);
    }
    for (int v=0;v<n;v++) {
        arc(&net,v,sink,2*(3-degree[v]));
        arc(&net,n+v,sink,3-degree[v]);
        forbid[v]=arc(&net,n+v,sink,0);
    }
    for (int root=0;root<n;root++) {
        memcpy(cap,initial,(size_t)net.used*sizeof(int));
        cap[forbid[root]]=4;
        int flow=0;
        while (flow<4) {
            memset(back,0xff,(size_t)order*sizeof(int));
            int left=0,right=0;
            queue[right++]=root; back[root]=-2;
            while (left<right && back[sink]==-1) {
                int u=queue[left++];
                for (int e=head[u];e!=-1;e=next[e]) {
                    int v=to[e];
                    if (cap[e] && back[v]==-1) {
                        back[v]=e; queue[right++]=v;
                        if (v==sink) break;
                    }
                }
            }
            if (back[sink]==-1) {
                for (int v=0;v<n;v++) chosen[v]=(back[v]!=-1 && back[n+v]==-1);
                free(memory); return root;
            }
            int delta=4-flow;
            for (int v=sink;v!=root;) {
                int e=back[v]; if (cap[e]<delta) delta=cap[e]; v=to[e^1];
            }
            for (int v=sink;v!=root;) {
                int e=back[v]; cap[e]-=delta; cap[e^1]+=delta; v=to[e^1];
            }
            flow+=delta;
        }
    }
    free(memory); return -1;
}
