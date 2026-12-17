"""Evalúa cortes circulares completos a partir de la cuña."""
import numpy as np
d=np.load('resultados/campos.npz')
a,x,r,t=[d[k] for k in 'axrt']
w=np.diff(np.linspace(0,1,17)**2)
area=np.pi*r**2
flujo=a[:,:,:,3]*a[:,:,:,4]
masa=(w@flujo)*area
p=w@a[:,:,:,2]
F=(w@(flujo*a[:,:,:,4])+p-101325)*area
i=np.where(x<.22)[0][-1]
g=np.where(x<.1)[0][-1]
if __name__=='__main__':
    print(i,g)
    print(np.column_stack([t,masa[:,g],masa[:,i],p[:,i],F[:,i],a[:,:,g,0]@w])[-6:])
    print(np.column_stack([x,a[-1,0,:,0],a[-1,0,:,1],a[-1,0,:,2]/1000])[i-2:i+50:2].round(3))
