"""Proyecta los anillos de la cuña en un corte meridional con simetría axial."""
from diagnostico import a,x,r,d,np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from scipy.ndimage import map_coordinates
from pathlib import Path
from caso import perfil
import json
b=d['b']
oro='#CCA757'
blanco='#fff8eb'
vino='#80001E'
fondo='#131315'
logo=Image.open('logo-reoxlab-v2.png').convert('RGB').resize((132,132),Image.Resampling.LANCZOS)
@lru_cache(None)
def fuente(n,peso=700):
    """Devuelve Montserrat de n píxeles y peso variable, o DejaVu si falta."""
    ruta=Path.home()/'.fonts/Montserrat-Variable.ttf'
    if not ruta.exists():return ImageFont.truetype('DejaVuSans-Bold.ttf',n)
    f=ImageFont.truetype(str(ruta),n)
    f.set_variation_by_axes([peso])
    return f
def texto(draw,y,s,n,color=blanco,cx=540,peso=700):
    """Centra s en (cx,y) sobre draw, con color, tamaño y peso dados. No devuelve datos."""
    f=fuente(n,peso)
    while f.getlength(s)>960:
        n-=1
        f=fuente(n,peso)
    draw.text((cx,y),s,font=f,fill=color,anchor='mm')
colores=['131c30','204574','138999','56d9cb','ffe279','ff923e','e53b36','ff7790','ffefca','ffffff','ffffff']
paleta=np.array([list(bytes.fromhex(c)) for c in colores])
lut=np.array([np.interp(np.linspace(0,10,256),range(11),col) for col in paleta.T]).T.astype('uint8')
bordes=np.r_[0,np.geomspace(1,6,32).cumsum()]
bordes=.05+.3*bordes/bordes[-1]
radios=(bordes[1:]+bordes[:-1])/2
def radio(z):
    """Devuelve el radio local en metros para la coordenada axial z en metros."""
    return np.interp(z,*np.array(perfil).T[:2])
def indices(z,q):
    """Convierte posiciones axial y radial firmada en metros a coordenadas de la malla combinada."""
    h=np.abs(q)
    return np.array([np.where(h<=.05,np.minimum(h/radio(z)*16-.5,15.5),np.interp(h,np.r_[.05-.05/32,radios],np.arange(15,48))),np.interp(z,x,np.arange(len(x)))])
def unir(k):
    """Devuelve Mach y velocidades del instante k con relleno exterior bajo la pared."""
    return np.concatenate((a[k],np.pad(b[k],((0,0),(58,0),(0,0)),mode='edge')),axis=0)
campos=[unir(k) for k in range(len(a))]
@lru_cache(4)
def plano(inicio,escala):
    """Devuelve rejilla de muestreo y máscara sólida para origen en m y escala en px/m."""
    z,q=np.broadcast_arrays(inicio+np.arange(516)[:,None]*2/escala,(np.arange(540)-270)[None,:]*2/escala)
    return indices(z,q),(z<.22)&(abs(q)>radio(z))
@lru_cache(6)
def mapa(k,inicio,escala):
    """Devuelve mapa RGB a media resolución del instante k, con origen y escala de plano."""
    ind,pared=plano(inicio,escala)
    m=map_coordinates(campos[k][:,:,0],ind,order=1,mode='nearest')
    rgb=lut[np.clip(m*51,0,255).astype('uint8')]
    rgb[pared]=[26,26,31]
    return Image.fromarray(rgb)
def paso(n):
    """Devuelve índice temporal fraccionario para el fotograma n, con arranque ralentizado."""
    return np.interp(n/30,[0,2.99,3,10,15,20,24,26,36,42],[len(a)-1,len(a)-1,0,2.5,6,14,24,len(a)-1,len(a)-1,len(a)-1])
def trazas():
    """Devuelve segmentos animados por fotograma. Se integran velocidades locales con paso visual de 6 µs."""
    rng=np.random.default_rng(42)
    z=rng.uniform(0,.55,750)
    q=radio(z)*rng.uniform(-.98,.98,len(z))
    lista=[]
    for n in range(1260):
        k=round(paso(n))
        ind=indices(z,q)
        u,v=[map_coordinates(campos[k][:,:,j],ind,order=1,mode='nearest') for j in (4,5)]
        dz=u*6e-6
        dq=v*np.sign(q)*6e-6
        ok=(u>35)&((z>=.22)|(abs(q)<radio(z)))
        lista.append(np.column_stack([q,z,q+dq*.66,z+dz*.66])[ok])
        z+=dz
        q+=dq
        reinicio=(z>.57)|(z<0)|((z<.22)&(abs(q)>radio(z)))|(rng.random(len(z))<.014)
        z[reinicio]=rng.uniform(0,.31,reinicio.sum())
        q[reinicio]=radio(z[reinicio])*rng.uniform(-.98,.98,reinicio.sum())
    return lista
