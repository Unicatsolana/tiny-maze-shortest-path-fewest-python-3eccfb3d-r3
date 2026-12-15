import glob,re
n,=glob.glob('/input/*')
w=open(f"/output{n[6:-3]}.out",'w').write
for g in re.split('\d.*',open(n).read())[2:]:
 W=g.find('\n',1);g+='#'*W;s,e=map(g.find,'SE');f=p={s};d=0
 while f and{e}-f:f,p={y for x in f for u in(1,-1,W,-W)if g[y:=x+u]>'#'}-p,f;d+=1
 w(f"{(d,-1)[not f]}\n")