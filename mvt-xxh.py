import struct
M=(1<<64)-1
P1=11400714785074694791; P2=14029467366897019727; P3=1609587929392839161; P4=9650029242287828579; P5=2870177450012600261
def rotl(x,r): return ((x<<r)|(x>>(64-r)))&M
def rnd(acc,inp):
    acc=(acc+inp*P2)&M; acc=rotl(acc,31); return (acc*P1)&M
def merge(h,acc):
    acc=rnd(0,acc); h^=acc; return (h*P1+P4)&M
def xxh64(data,seed=0):
    n=len(data); p=0
    if n>=32:
        v1=(seed+P1+P2)&M; v2=(seed+P2)&M; v3=seed&M; v4=(seed-P1)&M
        while p+32<=n:
            v1=rnd(v1,struct.unpack_from('<Q',data,p)[0]); v2=rnd(v2,struct.unpack_from('<Q',data,p+8)[0])
            v3=rnd(v3,struct.unpack_from('<Q',data,p+16)[0]); v4=rnd(v4,struct.unpack_from('<Q',data,p+24)[0]); p+=32
        h=(rotl(v1,1)+rotl(v2,7)+rotl(v3,12)+rotl(v4,18))&M
        h=merge(h,v1); h=merge(h,v2); h=merge(h,v3); h=merge(h,v4)
    else:
        h=(seed+P5)&M
    h=(h+n)&M
    while p+8<=n:
        k=rnd(0,struct.unpack_from('<Q',data,p)[0]); h^=k; h=(rotl(h,27)*P1+P4)&M; p+=8
    if p+4<=n:
        h^=(struct.unpack_from('<I',data,p)[0]*P1)&M; h=(rotl(h,23)*P2+P3)&M; p+=4
    while p<n:
        h^=(data[p]*P5)&M; h=(rotl(h,11)*P1)&M; p+=1
    h^=h>>33; h=(h*P2)&M; h^=h>>29; h=(h*P3)&M; h^=h>>32
    return h
def xxh64_hex(text):
    return format(xxh64(text.encode('utf-8'),0),'016x')
