"""Extrae campos por bloques en orden i rápido de blockMesh."""
import numpy as np
from caso import perfil,base
def leer(d,k):
    """Devuelve valores internos del campo k en el directorio d, con U en m/s."""
    s=(d/k).read_text().split('internalField',1)[1].split('\n(\n')[1].split('\n)')[0]
    return np.fromstring(s.replace('(','').replace(')',''),sep=' ').reshape(7456,-1)
def extraer():
    """Guarda tiempos positivos y centros de los anillos. Sin entradas ni retorno."""
    datos=[]
    tiempos=[]
    for d in sorted((p for p in base.iterdir() if p.name!='0' and (p/'Ma').exists()),key=tiempo):
        tiempos.append(float(d.name))
        datos.append(np.column_stack([leer(d,k) for k in ['Ma','T','p','rho','U']])[:,:6])
    x=[]; r=[]; bloques=[]; inicio=0
    a=np.array(datos,dtype='f')
    for i,(fin,radio,n) in enumerate(perfil[1:],1):
        ini,ri,_=perfil[i-1]
        dx=np.geomspace(1,3 if i==10 else 1,n)
        f=(dx.cumsum()-dx/2)/dx.sum()
        x.extend(ini+(fin-ini)*f)
        r.extend(ri+(radio-ri)*f)
        for m in ([16,32] if i>=9 else [16]):
            bloques.append(a[:,inicio:inicio+n*m].reshape(len(a),m,n,6))
            inicio+=n*m
    interior=np.concatenate(bloques[:9]+[bloques[10]],axis=2)
    exterior=np.concatenate([bloques[9],bloques[11]],axis=2)
    np.savez_compressed('resultados/campos.npz',t=tiempos,x=x,r=r,a=interior,b=exterior)
def tiempo(d):
    """Convierte el nombre del directorio d en segundos para la ordenación."""
    return float(d.name)
if __name__=='__main__':extraer()
