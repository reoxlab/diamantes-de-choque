"""Prepara borradores locales con los valores archivados. No realiza envíos."""
from pathlib import Path
import json
def generar():
    """Lee el JSON en SI y escribe seis textos sin argumentos ni valor de retorno."""
    m=json.loads(Path('resultados/cifras.json').read_text())
    p=f"{m['p_salida_Pa']/1000:.1f}".replace('.',',')
    salto=round(m['salto_K'])
    mach=f"{m['Mach_max']:.1f}".replace('.',',')
    mm=f"{m['disco_m']*1000:.1f}".replace('.',',')
    empuje=f"{m['empuje_N']/1000:.2f}".replace('.',',')
    redes={
        'Facebook Página':f'¿Por qué se forman diamantes en el escape de una tobera? Se midieron {p} kPa a la salida, mientras que la presión ambiente es de 101,3 kPa. El aire comprime el chorro y en el choque se obtiene un aumento de {salto} K. #Física #Toberas',
        'Instagram':f'Diamantes de choque en una tobera de 10 cm de diámetro de salida. El color indica el número de Mach. En el último instante se obtiene un máximo de Mach {mach} y se mide un aumento de {salto} K a través del choque. #MecánicaDeFluidos #ReoxLab',
        'Threads':f'¿Qué ocurre cuando la presión del chorro es menor que la del aire que lo rodea? En esta tobera se obtienen {p} kPa a la salida. El aire comprime el chorro y el gas se recalienta {salto} K al atravesar el choque. #Física',
        'YouTube':f'Diamantes de choque | ¿Cuánto se calienta el gas en una tobera?\n\nSe calcula el arranque de una tobera axisimétrica con aire ideal y sin combustión. En el último instante se localiza el cruce de supersónico a subsónico a {mm} mm del labio y se mide un salto de {salto} K. El empuje estimado es de {empuje} kN. #DinámicaDeFluidos #ReoxLab',
        'X':f'Diamantes de choque. Se miden {p} kPa a la salida de la tobera frente a 101,3 kPa en el ambiente. Al atravesar el choque, el gas se recalienta {salto} K. #Física',
        'TikTok':f'¿Cuánto se calienta el gas cuando se frena en un choque? En esta simulación se mide un aumento de {salto} K. Los colores indican el número de Mach. #Ciencia #ReoxLab'}
    salida='# Diamantes de choque · Borradores para revisión de Francisco\n\nFecha de referencia del SPEC para las seis fichas · miércoles 7 de abril de 2027, 19:00 CST. TikTok queda para una tanda posterior sin hora confirmada. No se ha programado ninguna publicación.\n'
    for red,cuerpo in redes.items():
        texto=cuerpo+' #cfd\n\nModelado con OpenFOAM · Música propia CC0 1.0'
        if red=='X':assert len(texto)<=280
        salida+=f'\n## {red}\n\n{texto}\n'
    Path('diamantes-de-choque-texto-publicacion.md').write_text(salida)
if __name__=='__main__':generar()
