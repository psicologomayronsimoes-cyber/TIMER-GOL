import numpy as np
from PIL import Image
im=Image.open('/mnt/user-data/uploads/5dce5e5b-image.jpg').convert('RGB')
cx,cy,r=377.2,366.6,34.6
S=8
big=im.crop((int(cx-r-2),int(cy-r-2),int(cx+r+3),int(cy+r+3)))
ox,oy=int(cx-r-2),int(cy-r-2)
big=big.resize((big.width*S,big.height*S),Image.LANCZOS)
a=np.array(big).astype(float)
h,w,_=a.shape
yy,xx=np.mgrid[0:h,0:w]
d=np.hypot(xx-(cx-ox)*S,yy-(cy-oy)*S)
m=np.clip((r*S-d)/(1.2*S),0,1)
out=np.dstack([a,m*255]).astype(np.uint8)
o=Image.fromarray(out)
R=int(r*S); c=(int((cx-ox)*S),int((cy-oy)*S))
o=o.crop((c[0]-R,c[1]-R,c[0]+R,c[1]+R)).resize((200,200),Image.LANCZOS)
o.save('ball.png',optimize=True)
p=Image.new('RGBA',(220,220),(23,107,69,255)); p.alpha_composite(o,(10,10)); p.save('ballprev.png')
