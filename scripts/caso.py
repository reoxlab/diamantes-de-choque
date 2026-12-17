"""Construye una cuña de cuatro grados. Longitudes en metros."""
from pathlib import Path
import math, shutil
perfil=[(0,.05,0),(.04,.05,8),(.08,.029,10),(.095,.025,4),(.105,.025,4),(.13,.034,7),(.16,.043,8),(.19,.048,8),(.22,.05,9),(.52,.05,80),(.92,.05,56)]
base=Path('casos/chorro')
def crear():
    """Escribe malla y fronteras en base, sin argumentos ni retorno. El eje colapsa dos vértices."""
    shutil.copytree('scripts/base',base,dirs_exist_ok=True)
    (base/'0').mkdir(exist_ok=True)
    puntos=[]
    bloques=[]
    caras={k:[] for k in ['entrada','pared','exterior','salida','frente','fondo','eje']}
    for i,(x,r,n) in enumerate(perfil):
        puntos.append((x,0,0))
        for radio in [r,.35]:
            for signo in [-1,1]:
                puntos.append((x,radio,signo*radio*math.tan(math.pi/90)))
        if not i:continue
        for j in range(1+(i>=9)):
            a=(i-1)*5
            b=a+5
            v=[a,b,b+1,a+1,a,b,b+2,a+2] if not j else [a+1,b+1,b+3,a+3,a+2,b+2,b+4,a+4]
            bloques.append('hex (%s) (%d %d 1) simpleGrading (%s %d 1)'%(' '.join(map(str,v)),n,32 if j else 16,3 if i==10 else 1,6 if j else 1))
            for k,ids in [('frente','0321'),('fondo','4567'),('eje' if not j else '','0154'),('exterior' if j else 'pared' if i<=8 else '','3762'),('entrada' if i==1 else 'pared' if i==9 and j else '','0473'),('salida' if i==10 else '','1265')]:
                if k:caras[k].append('('+' '.join(str(v[int(t)]) for t in ids)+')')
    tipos=dict(frente='wedge',fondo='wedge',eje='empty',pared='wall')
    m='vertices ( '+' '.join('(%g %.12g %.12g)'%p for p in puntos)+' );\nblocks (\n'+'\n'.join(bloques)+'\n);\nboundary (\n'
    for k,c in caras.items():m+=k+' { type '+tipos.get(k,'patch')+'; faces ('+' '.join(c)+'); }\n'
    (base/'system/blockMeshDict').write_text(cabecera('blockMeshDict','dictionary')+m+');\n')
    for k,d,val,ent,sal in [('U','velocity','(0 0 0)','zeroGradient','zeroGradient'),('p','pressure','101325','totalPressure; psi psi; gamma 1.4; p0 uniform 1350000; value uniform 1350000','fixedValue; value uniform 101325'),('T','temperature','300','totalTemperature; psi psi; gamma 1.4; T0 uniform 1200; value uniform 1200','inletOutlet; inletValue uniform 300; value uniform 300')]:
        s=cabecera(k,'volVectorField' if k=='U' else 'volScalarField')+f'dimensions [{d}];\ninternalField uniform {val};\nboundaryField\n{{\n'
        for zona in caras:
            tipo=dict(entrada=ent,pared='slip' if k=='U' else 'zeroGradient',salida='zeroGradient',exterior=sal).get(zona,tipos.get(zona))
            s+=f'{zona} {{ type {tipo}; }}\n'
        (base/'0'/k).write_text(s+'}\n')
def cabecera(nombre,clase):
    """Devuelve el encabezado ASCII de OpenFOAM para el objeto y la clase indicados."""
    return f'FoamFile\n{{ format ascii; class {clase}; object {nombre}; }}\n'
if __name__=='__main__':crear()
