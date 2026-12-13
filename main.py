import os
for f in os.listdir(p:="/input/"):
 with open(p+f) as i: d=i.read().split()
 if not d: continue
 T,k,o=int(d[0]),1,[]
 for _ in range(T):
  R,C=int(d[k]),int(d[k+1]);k+=2;g="".join(d[k:k+R]);k+=R
  s,e=g.find("S"),g.find("E");q,v=[(s,0)],{s};a=-1
  while q:
   p,z=q.pop(0)
   if p==e:a=z;break
   r,c=divmod(p,C)
   for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
    nr,nc=r+dr,c+dc
    if 0<=nr<R and 0<=nc<C:
     np=nr*C+nc
     if g[np]!="#"and np not in v:v.add(np);q.append((np,z+1))
  o.append(str(a))
 with open("/output/"+f[:-3]+".out","w") as w:w.write("\n".join(o)+"\n")
