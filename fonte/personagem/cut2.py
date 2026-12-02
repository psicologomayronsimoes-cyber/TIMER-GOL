# Recorta o novo personagem em camadas: corpo + perna do chute (perna direita dele, lado direito da tela)
import numpy as np, json
from PIL import Image
src=Image.open('/mnt/user-data/uploads/b9d1befd-image.png').convert('RGBA')
X0,Y0,X1,Y1=246,12,602,826          # enquadramento (px da imagem original)
im=np.array(src.crop((X0,Y0,X1,Y1)))
H,W=im.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
# perna: abaixo da barra do short, lado direito da tela
legcut=(xx>=420-X0)&(yy>=600-Y0)
legpiece=(xx>=420-X0)&(yy>=599-Y0)   # sobe um pouco por baixo do short (fica escondido atrás do corpo)
body=im.copy(); body[...,3]=np.where(legcut,0,body[...,3])
leg=im.copy(); leg[...,3]=np.where(legpiece,leg[...,3],0)
Image.fromarray(body).save('c2/body.png'); Image.fromarray(leg).save('c2/leg.png')
for n in ['body','leg']: Image.open(f'c2/{n}.png').save(f'c2/{n}.webp','WEBP',quality=90,method=6)
print('canvas',W,H)
