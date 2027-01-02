"""smear.py FRAMES_FOLDER: print the shots and odd frames whose in-between picture would smear (render those too). Score each in-between frame by how much the two motion-warped neighbours disagree; high = smear. Small, runs in under a minute."""
import sys,glob,re,collections,cv2,numpy as np
S=sys.argv[1]
g=collections.defaultdict(dict)
for f in glob.glob(f'{S}/*.png'):
    m=re.search(r'/(\w+?)_(\d+)\.png',f); g[m[1]][int(m[2])]=f
dis=cv2.DISOpticalFlow_create(1); cv2.setNumThreads(1)
for s,d in sorted(g.items()):
    k=sorted(d); R=[]; im={}
    for a,b in zip(k,k[1:]):
        if b-a!=2: continue
        A,B=[cv2.resize(cv2.imread(d[x]),(304,540),interpolation=3) for x in (a,b)]
        ga,gb=[cv2.cvtColor(x,6) for x in (A,B)]; f,w=dis.calc(ga,gb,None),dis.calc(gb,ga,None)
        y,x=np.mgrid[0:540,0:304].astype('f4')
        P=cv2.remap(A,x-f[...,0]/2,y-f[...,1]/2,1); Q=cv2.remap(B,x-w[...,0]/2,y-w[...,1]/2,1)
        e=np.abs(P.astype(float)-Q).max(2); R.append((round(float((e>50).mean()*1000),1),a+1))
    hit=[n for r,n in R if r>45]
    if hit: print(s,' '.join(map(str,hit)), file=sys.stderr if '-v' in sys.argv else sys.stdout)
    if '-v' in sys.argv and R: print(s,'max',max(R),'mean',round(sum(r for r,_ in R)/len(R),1))
