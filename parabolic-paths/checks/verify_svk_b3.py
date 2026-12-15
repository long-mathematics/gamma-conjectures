"""Verify all type B3 coordinate flags. Requires svk.py and verify_svk.py."""
from itertools import product
from verify_svk import SVK, window, line, scale, shift, choices, certify

def B3():
    A=SVK('B3')
    A.check()
    P=[0,40,41,44,45,46,47,8,25,38,39,31,
       3,34,4,1,17,2,10,42,15,13,32,33,
       37,23,29,20,14,7,36,11,18,22,21,35,
       28,19,24,12,26,27,43,6,5,30,9,16]
    O=line((0,0,0))
    # Convert doubled orthogonal weights to fundamental-weight coordinates.
    def weight(x,y,z):
        return ((x-y)//2,(y-z)//2,z)
    spin1={weight(-1,y,z):1 for y,z in product([-1,1],repeat=2)}
    spin2={weight(1,1,z):1 for z in [-1,1]}
    U2={(1,0,0):1,(-1,1,0):1}
    Tdual={**U2,(0,-1,2):1,**O}
    spin3a={scale(-1,u):1 for u in Tdual}
    spin3b=shift([Tdual],(0,0,-1))[0]
    odd=window([O],1,-2,-1)+[spin1]+window([O],1,0,2)
    og=window([O,U2,spin2],2,-2,1)[1:]+[line((0,2,0))]
    even=window([O],3,-3,-1)+[spin3a,spin3b]+window([O],3,0,2)
    inc=window(og,1,-1,0)
    Y={(1,):odd,(2,):og,(3,):even,(1,2):inc,(1,3):window(even,1,-1,1),
       (2,3):window(og,3,-1,0),(1,2,3):window(inc,3,-1,0)}
    targets={1:[4,2,5,3,1,6],2:[6,8,5,7,4,9,3,10,1,11,2,12],3:[6,3,7,4,5,2,8,1]}
    for J in choices(3):
        _,q=certify(A,P,J,A.CX(Y[J]))
        if len(J)==1:
            assert [i+1 for i in q]==targets[J[0]]
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Assertions must be enabled")
    B3()
