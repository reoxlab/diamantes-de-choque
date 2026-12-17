"""Contrastes de las medidas archivadas y del modelo de gas ideal."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('scripts').resolve()))
from medir import medir,disco
from diagnostico import a,x,r,w,i,t,np,d
m=json.loads(Path('resultados/cifras.json').read_text())
def test_archivo():
    """Sin parámetros ni retorno. Comprueba que las cifras se recuperan de los campos."""
    for k,v in medir().items():assert np.isclose(v,m[k]),k
def test_malla():
    """Sin parámetros ni retorno. Verifica celdas por tiempo y positividad termodinámica."""
    assert a.shape[1]*len(x)+np.prod(d['b'].shape[1:3])==7456
    for c in (a,d['b']):
        assert np.isfinite(c).all() and (c[...,1:4]>0).all()
def test_sonico():
    """Sin parámetros ni retorno. Busca un cruce sónico en la sección de radio mínimo."""
    ma=a[-1,:,r==r.min(),0]@w
    assert ma.min()<1<ma.max()
def test_balance():
    """Sin parámetros ni retorno. Acota el desbalance relativo entre garganta y salida."""
    assert m['error_masa']<.04
def test_referencia():
    """Sin parámetros ni retorno. Contrasta el gasto con el límite isentrópico unidimensional en kg/s."""
    R=8314.462618/28.96
    gamma=1005/(1005-R)
    ref=np.pi*.025**2*1350000*np.sqrt(gamma/(R*1200))*(2/(gamma+1))**((gamma+1)/(2*(gamma-1)))
    assert abs(m['caudal_garganta_kg_s']/ref-1)<.08
def test_estabilidad():
    """Sin parámetros ni retorno. Limita el recorrido relativo del empuje en diez muestras."""
    assert m['variacion_empuje']<.05
def test_compresion():
    """Sin parámetros ni retorno. Exige sobreexpansión, desaceleración y aumento de temperatura y presión."""
    j=disco(a[-1])
    assert m['p_salida_Pa']<m['p_ambiente_Pa']
    assert m['Mach_antes']>1>m['Mach_despues'] and m['salto_K']>0
    assert a[-1,0,j+3,2]>a[-1,0,j-2,2]
