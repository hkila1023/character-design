# usage (in the expressions folder): python character-design/scripts/check_mouth.py  -> lists var/*_full.png whose mouth area holds more than one mouth
# mouth area must hold ONE mouth: count non-skin pixels outside the biggest blob
import os,cv2,numpy as np,glob,sys
R={'shirube':(600,765,820,872),'toi':(415,770,625,872)}
def blobs(m):
    n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));H,W=m.shape
    return [(l==i,st[i]) for i in range(1,n) if st[i][4]>=5 and st[i][1]>0 and st[i][1]+st[i][3]<H]  # drop chin/glasses (edge-touching)
def extra(im,ch):
    x0,y0,x1,y1=R[ch];c=im[y0:y1,x0:x1].astype(int)
    d=np.abs(c-np.median(c.reshape(-1,3),0)).sum(2)
    st=blobs(d>60);mouth=max(st,key=lambda b:b[1][4])[0] if st else np.zeros(d.shape,bool)
    keep=cv2.dilate(mouth.astype(np.uint8),np.ones((9,9),np.uint8))>0
    w=[b for b,_ in blobs((d>30)&~keep)]
    return int(sum(b.sum() for b in w)),len(w)
# self-test: a faint old mouth on a clean picture must be caught
B=cv2.imread('out/toi_surprise_full.png');V=cv2.imread('var/toi_surprise_c_full.png')
assert extra(V,'toi')[0]==0 and extra(cv2.addWeighted(V,.6,B,.4,0),'toi')[0]>0
bad=[]
for f in sorted(glob.glob('var/*_full.png')):
    ch=os.path.basename(f).split('_')[0];e,k=extra(cv2.imread(f),ch)
    if e: bad.append(f'{f}: {e}px/{k}')
print(len(glob.glob('var/*_full.png')),'files; flagged',len(bad));print('\n'.join(bad))
