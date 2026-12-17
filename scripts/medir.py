"""Medidas del último instante y estabilidad en la ventana final."""
from diagnostico import a,d,x,t,w,g,i,p,F,masa,np
import json
def disco(c):
    """Devuelve índice previo al primer cruce descendente de Mach 1 en el eje para un campo c."""
    m=c[0,:,0]
    return int(np.where((x[:-1]>.22)&(m[:-1]>1)&(m[1:]<=1))[0][0])
def medir():
    """Devuelve indicadores en SI. Se muestrea a 2,5 pasos axiales de cada lado del cruce."""
    c=a[-1]
    j=disco(c)
    ventana=F[-10:,i]
    pos=[(x[disco(h)]+x[disco(h)+1])/2-.22 for h in a[-10:]]
    antes,despues=c[0,[j-2,j+3]]
    return dict(t_s=t[-1],Mach_max=max(c[:,i+1:,0].max(),d['b'][-1,:,:,0].max()),
        Mach_garganta=w@c[:,g,0],p_salida_Pa=p[-1,i],p_ambiente_Pa=101325,
        disco_m=pos[-1],oscilacion_m=np.ptp(pos),Mach_antes=antes[0],Mach_despues=despues[0],
        T_antes_K=antes[1],T_despues_K=despues[1],salto_K=despues[1]-antes[1],
        empuje_N=F[-1,i],variacion_empuje=np.ptp(ventana)/ventana.mean(),
        caudal_garganta_kg_s=masa[-1,g],caudal_salida_kg_s=masa[-1,i],
        error_masa=abs(masa[-1,g]/masa[-1,i]-1))
if __name__=='__main__':
    with open('resultados/cifras.json','w') as f:json.dump(medir(),f,default=float,indent=2)
