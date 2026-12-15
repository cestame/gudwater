# Splits r1-r4.jpg into a sticker-free bottle (rN_plain.jpg) and a sticker layer (rN_stk.png). Run from the repo root.
import cv2, numpy as np, sys
from scipy import ndimage
for n in '1234':
    im=cv2.imread(f'r{n}.jpg'); h,w=im.shape[:2]
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    white=(im.min(axis=2)>222)&(hsv[...,1]<40)
    roi=np.zeros_like(white); roi[294:748, 20:w-20]=True
    m=(white&roi).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    m=ndimage.binary_fill_holes(m).astype(np.uint8)
    lab,k=ndimage.label(m); sizes=ndimage.sum(m,lab,range(1,k+1))
    objs=ndimage.find_objects(lab)
    ok=[]
    for i,sl in enumerate(objs):
        y0,y1=sl[0].start,sl[0].stop; x0,x1=sl[1].start,sl[1].stop
        if sizes[i]>600: ok.append(i+1)
    keep=np.isin(lab,ok)
    m=cv2.dilate(keep.astype(np.uint8),np.ones((5,5),np.uint8))
    # plain bottle: fill masked pixels column-wise from clear glass above/below
    out=im.astype(np.float32).copy()
    for x in range(w):
        col=m[:,x].astype(bool)
        if not col.any(): continue
        ys=np.arange(h); good=~col; good[:265]=False; good[825:]=False
        if good.sum()<2: continue
        for c in range(3):
            out[col,x,c]=np.interp(ys[col],ys[good],out[good,x,c])
    blur=cv2.GaussianBlur(out,(0,0),2.5)
    mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
    plain=(out*(1-mm)+blur*mm).clip(0,255).astype(np.uint8)
    cv2.imwrite(f'r{n}_plain.jpg',plain,[cv2.IMWRITE_JPEG_QUALITY,88])
    a=(cv2.GaussianBlur(keep.astype(np.float32),(0,0),0.8)*255).clip(0,255).astype(np.uint8)
    rgba=np.dstack([im,a]); ys,xs=np.where(keep); 
    cv2.imwrite(f'r{n}_stk.png',rgba)
    print(n, keep.sum(), ys.min(),ys.max(),xs.min(),xs.max())
