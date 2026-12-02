import numpy as np, json
from PIL import Image
from scipy import ndimage
im=np.array(Image.open('/mnt/user-data/uploads/5dce5e5b-image.jpg').convert('RGB')).astype(float)
H,W,_=im.shape
mn=im.min(2)
light = mn>215
# background = light region connected to border
lab,n=ndimage.label(light)
border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
bg=np.isin(lab,list(border))
fg=~bg
# remove top gray line artifacts: keep largest fg components
lab2,n2=ndimage.label(fg)
sizes=ndimage.sum(fg,lab2,range(1,n2+1))
keep=[i+1 for i,s in enumerate(sizes) if s>400]
fg=np.isin(lab2,keep)
yy0,xx0=np.mgrid[0:H,0:W]
fg&=(xx0>185)&(xx0<420)&(yy0>8)&(yy0<408)
bg=~fg
# alpha: inside opaque; band near bg -> color-to-alpha from white
near=ndimage.binary_dilation(bg,iterations=2)&fg | (bg & ndimage.binary_dilation(fg,iterations=1))
a=np.where(fg,1.0,0.0)
ca=np.clip((255-mn)/90.0,0,1)
a=np.where(near,ca,a)
a=np.where(bg & ~near,0,a)
rgb=im.copy()
safe=np.maximum(a,1e-3)[...,None]
un=(im-255*(1-a[...,None]))/safe
rgb=np.where(near[...,None],np.clip(un,0,255),im)
rgba=np.dstack([rgb,a*255]).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W]
alpha=rgba[...,3]>0
# regions
ball=(xx>=343)&(yy>=326)
leg=(xx>=304)&(xx<343)&(yy>=313)
arm=(xx<256)&(yy>=128)&~((xx>228)&(yy<160))
def save(mask,name):
    out=rgba.copy(); out[...,3]=np.where(mask,out[...,3],0)
    return out
body=alpha&~ball&~leg&~arm
ys,xs=np.where(alpha&~ball)
x0,y0,x1,y1=xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3
print('char bbox',x0,y0,x1,y1)
S=3
meta={'scale':S,'box':[int(x0),int(y0),int(x1),int(y1)]}
for name,m in [('body',body),('leg',leg&alpha),('arm',arm&alpha)]:
    o=Image.fromarray(save(m,name)).crop((x0,y0,x1,y1))
    o=o.resize((o.width*S,o.height*S),Image.LANCZOS)
    o.save(f'{name}.png',optimize=True)
# ball: circular
bys,bxs=np.where(alpha&ball)
bx0,by0,bx1,by1=bxs.min(),bys.min(),bxs.max()+1,bys.max()+1
cx,cy=(bx0+bx1)/2,(by0+by1)/2; r=max(bx1-bx0,by1-by0)/2
print('ball',bx0,by0,bx1,by1,r)
b=Image.fromarray(save(ball&alpha,'ball')).crop((bx0,by0,bx1,by1))
b=b.resize((256,256),Image.LANCZOS)
# circular clean mask
yy2,xx2=np.mgrid[0:256,0:256]; d=np.hypot(xx2-127.5,yy2-127.5)
m=np.clip((127.5-d)/1.5,0,1)
ba=np.array(b).astype(float); ba[...,3]=np.minimum(ba[...,3],m*255)
Image.fromarray(ba.astype(np.uint8)).save('ball.png',optimize=True)
meta['ball']=[int(bx0),int(by0),int(bx1),int(by1)]
json.dump(meta,open('meta.json','w'))
# preview composite on green
c=Image.new('RGBA',((x1-x0)*S,(y1-y0)*S),(23,107,69,255))
for n in ['body','leg','arm']: c.alpha_composite(Image.open(n+'.png'))
c.save('preview.png')
# preview parts separately
w=(x1-x0)*S;h=(y1-y0)*S
c2=Image.new('RGBA',(w*3,h),(255,212,71,255))
for i,n in enumerate(['body','leg','arm']): c2.alpha_composite(Image.open(n+'.png'),(i*w,0))
c2=c2.resize((c2.width//2,c2.height//2)); c2.save('parts.png')
