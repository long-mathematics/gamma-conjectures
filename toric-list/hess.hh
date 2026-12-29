#include <algorithm>
#include <cstdint>
using u64=std::uint64_t;
using u32=std::uint32_t;

static void charpoly_hessenberg(nmod_poly_t f, nmod_mat_t input) {
    const u64 p=input->mod.n;
    int n=input->r;
    if(p>=(1UL<<27) || n>256) std::abort();
    // All storage is initialized. Clear only the part needed for each invocation.
    static u32 A[256][256], mul[256], P[257][257];
    for(int i=0;i<n;++i) for(int j=0;j<n;++j) A[i][j]=nmod_mat_entry(input,i,j);
    for(int k=1;k<n-1;++k){
        int pivot=k;
        while(pivot<n && !A[pivot][k-1]) pivot++;
        if(pivot==n) continue;
        if(pivot!=k){
            for(int j=0;j<n;j++) std::swap(A[k][j],A[pivot][j]);
            for(int i=0;i<n;i++) std::swap(A[i][k],A[i][pivot]);
        }
        const u64 inv=n_invmod(A[k][k-1],p);
        bool changed=false;
        for(int i=k+1;i<n;++i){
            mul[i]=inv*A[i][k-1]%p;
            if(!mul[i]) continue;
            changed=true;
            const u64 v=mul[i], hi=(v<<32)/p;
            A[i][k-1]=0;
            for(int j=k;j<n;++j){
                const u64 x=A[k][j];
                const u64 r=x*v-((x*hi)>>32)*p;
                u32 y=A[i][j]+2*p-r;
                if(y>=p)y-=p;
                if(y>=p)y-=p;
                A[i][j]=y;
            }
        }
        if(changed)for(int i=0;i<n;++i){
            u64 s=A[i][k];
            for(int j=k+1;j<n;++j)s+=u64(A[i][j])*mul[j];
            A[i][k]=s%p;
        }
    }
    P[0][0]=1;
    for(int k=0;k<n;++k){
        u64 v[257]={};
        for(int j=0;j<=k;++j)v[j+1]=P[k][j];
        u64 z=1;
        for(int i=k;i>=0;--i){
            u64 g=A[i][k]*z%p;
            if(g)for(int j=0;j<=i;++j)v[j]+=(p-g)*P[i][j];
            if(!i || !A[i][i-1])break;
            z=z*A[i][i-1]%p;
        }
        for(int j=0;j<=k+1;++j)P[k+1][j]=v[j]%p;
    }
    nmod_poly_zero(f);
    for(int j=0;j<=n;++j)nmod_poly_set_coeff_ui(f,j,P[n][j]);
}
