// Signed fixed-point arithmetic for one step of a Taylor transport.
#include <cuda_runtime.h>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#define CU(a) do{cudaError_t ok=(a);if(ok!=cudaSuccess){fprintf(stderr,"%d: %s\n",__LINE__,cudaGetErrorString(ok));abort();}}while(0)

#ifdef NDEBUG
#error Build with assertions enabled.
#endif
using ll=long long;
constexpr int SHIFT=22,BASE=1<<SHIFT,HEAD=11,CAP=144;
struct Pair {ll x,y;};
__device__ int fault;

__device__ inline int center(ll x,ll& c){
    c=(x+(BASE>>1))>>SHIFT;
    return int(x-c*BASE);
}
__device__ inline int divide(int x,int d,ll& t) {
    ll a=x+t*BASE;
    int v=int(a>=0?(a+d/2)/d:-((-a+d/2)/d));
    t=a-ll(v)*d;
    return v;
}
__device__ inline void normalize(int2 *dest,Pair *raw,int L,int d=1) {
    ll a=0,b=0;
    for(int i=0;i<L;i++){
        int u=center(raw[i].x+a,a),v=center(raw[i].y+b,b);
        dest[i]=make_int2(u,v);
    }
    if(a||b||dest[L-1].x||dest[L-1].y)atomicOr(&fault,1);
    if(d>1){
        a=b=0;
        for(int i=L-1;i>=0;i--){
            int2 e=dest[i];
            dest[i]=make_int2(divide(e.x,d,a),divide(e.y,d,b));
        }
    }
}

// A is the table of multipliers of width F+1. The indices into x are
// supplied as a list per output row. One row is assigned to each block.
__global__ void apply(const int2 *A, const int *idx,
                      const int2 *x, int2 *z,
                      int L, int K, int start, int only, int d) {
    __shared__ Pair t[CAP];
    int row=blockIdx.x, h=threadIdx.x;
    const int F=L-HEAD;
    ll a=0,b=0;
    if(h<L){
        for(int k=row*K;k<(row+1)*K;k++){
            int w=idx[k];
            if(w<0)break;
            const int2 *r=x+w*L;
            const int2 *c=A+k*(F+1);
            for(int p=h;p<=min(F+h,L-2);p++){
                int2 X=r[p],Y=c[F+h-p];
                a+=ll(X.x)*Y.x-ll(X.y)*Y.y;
                b+=ll(X.x)*Y.y+ll(X.y)*Y.x;
            }
        }
        t[h]={only? -a:a,only? -b:b};
    }
    __syncthreads();
    if(h==0)normalize(z+(start+row)*L,t,L,d);
}
__global__ void advance(const int2 *q, const int2 *in,
                        const int2 *cv,int2 *out,
                        int L,int a,int d,int skip){
    const int row=blockIdx.x, h=threadIdx.x,F=L-HEAD;
    if(row==skip){
        if(h<L)out[row*L+h]=make_int2(0,0);
        return;
    }
    __shared__ Pair t[CAP];
    __shared__ int2 tmp[CAP];
    if(h<L){
        int2 v=in[row*L+h],z=cv[row*L+h];
        t[h]={ll(v.x)*a-z.x,ll(v.y)*a-z.y};
    }
    __syncthreads();
    if(!h)normalize(tmp,t,L);
    __syncthreads();
    if(h<L){
        ll x=0,y=0;
        for(int p=h;p<=min(F+h,L-2);p++){
            int2 X=tmp[p],Y=q[row*(F+1)+F+h-p];
            x+=ll(X.x)*Y.x-ll(X.y)*Y.y;
            y+=ll(X.x)*Y.y+ll(X.y)*Y.x;
        }
        t[h]={x,y};
    }
    __syncthreads();
    if(!h)normalize(out+row*L,t,L,d);
}
__global__ void collect(int2 *acc,const int2 *v,int L){
    __shared__ Pair t[CAP];
    const int i=blockIdx.x*L,h=threadIdx.x;
    if(h<L)t[h]={acc[i+h].x+v[i+h].x,acc[i+h].y+v[i+h].y};
    __syncthreads();
    if(!h)normalize(acc+i,t,L);
}
__global__ void bound(const double* A,const double* q,const double* v,double* w,
                      int n,int skip,int pivot,int d,int a){
    __shared__ double u[128];
    int i=pivot>=0?pivot:blockIdx.x;
    int h=threadIdx.x;
    if(i==skip)return;
    double y=0;
    for(int l=h;l<n;l+=128)if(l!=pivot)y=__dadd_ru(y,__dmul_ru(A[i*n+l],v[l]));
    u[h]=y;
    for(int m=64;m>0;m>>=1){
        __syncthreads();
        if(h<m)u[h]=__dadd_ru(u[h],u[h+m]);
    }
    if(!h){
        y=u[0];
        if(pivot<0)y=__dmul_ru(q[i],__dadd_ru(y,__dmul_ru(double(abs(a)),v[i])));
        w[i]=__dadd_ru(__ddiv_ru(y,double(d)),1.);
    }
}
__global__ void accumulate(double* sum,const double* x,int n){
    int i=blockIdx.x*256+threadIdx.x;
    if(i<n)sum[i]=__dadd_ru(sum[i],x[i]);
}
// The only nonzero Jordan entry is (src+1,src). Add v[src]/z to v[src+1]
// after scaling the ordinary rows. The extra multiplier sits at q[n].
__global__ void chain(int2 *v, double *e, const int2 *q, const double *m,
                      int L, int n, int src) {
    __shared__ Pair t[CAP];
    const int h=threadIdx.x,F=L-HEAD;
    if(h<L){
        int2 r=v[(src+1)*L+h];
        ll a=r.x,b=r.y;
        for(int p=h;p<=min(F+h,L-2);p++){
            int2 X=v[src*L+p],Y=q[n*(F+1)+F+h-p];
            a+=ll(X.x)*Y.x-ll(X.y)*Y.y;
            b+=ll(X.x)*Y.y+ll(X.y)*Y.x;
        }
        t[h]={a,b};
    }
    __syncthreads();
    if(!h){
        normalize(v+(src+1)*L,t,L);
        e[src+1]=__dadd_ru(__dadd_ru(e[src+1],__dmul_ru(e[src],m[n])),1.);
    }
}

struct Layer {
    int2* data;
    int* idx;
    int K;
};
struct GPU{
    int n,L,F,B;
    Layer layers[4];
    int2 *in,*out,*sum,*z,*t,*cv,*q;
    double *A,*qabs,*err,*next,*total;
} g;
template<class T> void reserve(T*& p,int m) {CU(cudaMalloc((void**)&p,m*sizeof(T)));}
template<class T> void push(T*p,const void*x,int m){CU(cudaMemcpy(p,x,m*sizeof(T),cudaMemcpyHostToDevice));}
template<class T> void pull(void*x,T*p,int m){CU(cudaMemcpy(x,p,m*sizeof(T),cudaMemcpyDeviceToHost));}
extern "C" void fixed_start(int n,int L,const double* W){
    assert(n>0 && n<=704 && L<=CAP && L>HEAD);
    g.n=n; g.L=L; g.F=L-HEAD;g.B=(L+31)/32*32;
    for(int2** p:{&g.in,&g.out,&g.sum,&g.z,&g.t,&g.cv,&g.q})reserve(*p,(n+1)*L);
    for(double** p:{&g.err,&g.next,&g.total,&g.qabs})reserve(*p,n+1);
    reserve(g.A,n*n); push(g.A,W,n*n);
}
extern "C" void fixed_layer(int j,int K,const int *I,const int* A){
    assert(j>=0 && j<4 && K>0 && K<=g.n);
    auto &v=g.layers[j];
    v.K=K;
    int m=(j==3?1:g.n)*K;
    for(int i=0;i<m;i++)assert(I[i]<g.n);
    if(v.idx){CU(cudaFree(v.idx));CU(cudaFree(v.data));}
    reserve(v.idx,m); reserve(v.data,m*(g.F+1));
    push(v.idx,I,m);push(v.data,A,m*(g.F+1));
}
extern "C" void fixed_step(int start,int b,int order,int src,const int* Q,const double* Qabs,
                            int *V,double *E,int *term,double *Et){
    int L=g.L,n=g.n,B=g.B;
    int code=0;
    CU(cudaMemcpyToSymbol(fault,&code,sizeof(code)));
    assert(b>=0 && order>0 && order+b<4096 && start<n);
    push(g.q,Q,(n+1)*(g.F+1));push(g.qabs,Qabs,n+1);
    push(g.in,V,n*L);push(g.sum,V,n*L);
    push(g.err,E,n);push(g.total,E,n);
    auto l=g.layers;
    for(int j=1;j<=order;j++){
        int d=start>=0?j+b:j,a=b+1-d;
        apply<<<n,B>>>(l[0].data,l[0].idx,g.in,g.z,L,l[0].K,0,0,1);
        apply<<<n,B>>>(l[1].data,l[1].idx,g.z,g.t,L,l[1].K,0,0,1);
        apply<<<n,B>>>(l[2].data,l[2].idx,g.t,g.cv,L,l[2].K,0,0,1);
        advance<<<n,B>>>(g.q,g.in,g.cv,g.out,L,a,d,start);
        bound<<<n,128>>>(g.A,g.qabs,g.err,g.next,n,start,-1,d,a);
        if(src>=0)chain<<<1,B>>>(g.out,g.next,g.q,g.qabs,L,n,src);
        if(start>=0){
            apply<<<1,B>>>(l[3].data,l[3].idx,g.out,g.out,L,n,start,1,j);
            bound<<<1,128>>>(g.A,g.qabs,g.next,g.next,n,-1,start,j,0);
        }
        collect<<<n,B>>>(g.sum,g.out,L);
        accumulate<<<(n+255)/256,256>>>(g.total,g.next,n);
        std::swap(g.in,g.out);std::swap(g.err,g.next);
    }
    CU(cudaGetLastError());
    CU(cudaDeviceSynchronize());
    CU(cudaMemcpyFromSymbol(&code,fault,sizeof(code)));
    assert(!code);
    pull(V,g.sum,n*L);pull(E,g.total,n);
    pull(term,g.in,n*L);pull(Et,g.err,n);
}
