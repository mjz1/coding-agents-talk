"""cut.py SRC OUT x0 y0 x1 y1 : crop a box, make the background outside the icon transparent, trim, save PNG."""
import sys
from collections import deque
from PIL import Image
import numpy as np
def cut(src,out,box,tol=48,pad=6):
    im=Image.open(src).convert('RGB').crop(box); a=np.asarray(im).astype(int)
    bg=np.median(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]),axis=0)
    near=np.abs(a-bg).sum(axis=2)<tol
    H,W=near.shape; o=np.zeros((H,W),bool); q=deque()
    for x in range(W):
        for y in (0,H-1):
            if near[y,x] and not o[y,x]: o[y,x]=True; q.append((y,x))
    for y in range(H):
        for x in (0,W-1):
            if near[y,x] and not o[y,x]: o[y,x]=True; q.append((y,x))
    while q:
        y,x=q.popleft()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            ny,nx=y+dy,x+dx
            if 0<=ny<H and 0<=nx<W and near[ny,nx] and not o[ny,nx]: o[ny,nx]=True; q.append((ny,nx))
    rgba=np.dstack([a,np.where(o,0,255)]).astype(np.uint8)
    inside=(~o)&near; rgba[inside,:3]=255
    ys,xs=np.where(~o)
    if len(ys)==0: return None
    y0,y1,x0,x1=max(ys.min()-pad,0),min(ys.max()+pad,H),max(xs.min()-pad,0),min(xs.max()+pad,W)
    Image.fromarray(rgba,'RGBA').crop((x0,y0,x1,y1)).save(out); return (x1-x0,y1-y0)
if __name__=='__main__':
    print(cut(sys.argv[1],sys.argv[2],tuple(map(int,sys.argv[3:7]))))
