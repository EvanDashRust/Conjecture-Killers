/* Evaluate literal Heawood walk witnesses over all grounded prime-cyclic signs. */
typedef unsigned int U;
#ifdef _WIN32
#define EXPORTED __declspec(dllexport)
#else
#define EXPORTED
#endif

/* A form ID is unoriented: all tests below ask only whether its sum is zero. */
static int value(int id, const signed char *forms, int *seen, int *values,
                 int generation, const int *x, int prime) {
    if (seen[id] != generation) {
        int v=0;
        for (int j=0;j<8;j++) v+=forms[8*id+j]*x[j];
        values[id]=v%prime;
        seen[id]=generation;
    }
    return values[id];
}

EXPORTED int check(int prime, int nr, int nw, const signed char *forms,
                   const int *starts, const int *conditions, const int *permitted,
                   int *seen, int *values, int *unresolved, int capacity,
                   int *claimed_by_walk, int *tested) {
    int limit=1,found=0;
    for(int i=0;i<8;i++)limit*=prime;
    for(int code=1;code<limit;code++) {
        int x[8],u=code,first=0;
        for(int j=0;j<8;j++){
            x[j]=u%prime;u/=prime;
            if(!first && x[j]) first=x[j];
        }
        if(first!=1)continue;
        (*tested)++;
        int remaining=(1<<nr)-1;
        for(int w=0;w<nw && remaining;w++) {
            int applicable=permitted[w]&remaining;
            if(!applicable) continue;
            int j=starts[w],end=starts[w+1];
            if(value(conditions[j++],forms,seen,values,code,x,prime))continue;
            while(j<end && value(conditions[j],forms,seen,values,code,x,prime))j++;
            if(j==end) {
                claimed_by_walk[w]+=__builtin_popcount((unsigned)applicable);
                remaining^=applicable;
            }
        }
        if(remaining) {
            if(found<capacity){unresolved[2*found]=code;unresolved[2*found+1]=remaining;}
            found++;
        }
    }
    return found;
}
