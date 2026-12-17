"""Compone 1 350 fotogramas en RGB y los entrega a FFmpeg por tubería."""
from vista import *
import hashlib,subprocess,sys
slug='diamantes-de-choque'
musica=['epica','ambiente','pulso'][int(hashlib.md5(slug.encode()).hexdigest(),16)%3]
m=json.loads(Path('resultados/cifras.json').read_text())
segmentos=trazas()
def cifra(v):
    """Devuelve v redondeado a una décima con coma decimal."""
    return f'{v:.1f}'.replace('.',',')
def guion(t):
    """Devuelve título, pie y anotación para el segundo t usando medidas del caso."""
    for fin,tit,pie,nota in [
        (3,'¿Cuánto se calienta el gas?','Se mide el salto de temperatura',''),
        (6.7,'Arranque de la tobera','El gas entra en la cámara','Cámara'),
        (10,'La garganta limita el caudal','El flujo se vuelve sónico','Garganta'),
        (14,'El frente avanza','El gas se expande en la campana','Campana'),
        (17,'El chorro sale al aire','La presión cae al expandirse','Salida'),
        (20,'El aire comprime el chorro','Las ondas se inclinan hacia el eje','Labio'),
        (24,'Dentro de la simulación','Cuña axisimétrica  ·  7 456 celdas',''),
        (26,'¿Dónde se frena el gas?','Se comparan las presiones',''),
        (29,'Presión media de salida',cifra(m['p_salida_Pa']/1000)+' kPa','Salida'),
        (32,'Diamantes de choque','Presión ambiente  ·  '+cifra(m['p_ambiente_Pa']/1000)+' kPa','Aire'),
        (36,'El choque cierra el chorro','En el eje, el flujo pasa a subsónico','Disco de Mach'),
        (39,'Mach máximo del chorro','Mach '+cifra(m['Mach_max']),''),
        (42,'El gas se recalienta','+'+str(round(m['salto_K']))+' K en el choque','Disco de Mach')]:
        if t<fin:return tit,pie,nota
def dibujar(n):
    """Devuelve la imagen del fotograma n. La interpolación temporal se limita al color."""
    t=n/30
    im=Image.new('RGB',(1080,1920),vino if t>=42 else fondo)
    h=ImageDraw.Draw(im)
    im.paste(logo,(285,0))
    texto(h,68,'REOX LAB',56,oro,588,800)
    h.rounded_rectangle((261,135,819,199),32,fill=vino if t<42 else fondo)
    texto(h,166,'Modelado con OpenFOAM',34)
    if t>=42:
        texto(h,788,'¡Suscríbete!',112,oro,540,800)
        texto(h,955,'Ciencia y tecnología sin humo',51)
        texto(h,1150,'@reoxlab',74,oro)
        return im
    tit,pie,nota=guion(t)
    texto(h,294,tit,66)
    inicio,escala=(0,4300) if 3<=t<10 else (.06,3300) if 10<=t<14 or 20<=t<24 else (.14,3650)
    k=paso(n)
    j=int(k)
    img=mapa(j,inicio,escala)
    if k>j:img=Image.blend(img,mapa(j+1,inicio,escala),k-j)
    panel=img.resize((1080,1032),Image.Resampling.BILINEAR)
    p=ImageDraw.Draw(panel,'RGBA')
    for u,v,w,y in (segmentos[n]*escala+[540,-inicio*escala,540,-inicio*escala]).astype(int):
        if 0<=v<1032:
            p.line((u,v,w,y),fill=(255,255,245,170),width=3)
    labio=(.22-inicio)*escala
    for signo in [-1,1]:
        puntos=[(540+signo*radio(z)*escala,(z-inicio)*escala) for z in np.linspace(inicio,.22,140)]
        p.line(puntos,fill='#665843',width=19)
        p.line(puntos,fill='#ffda8b',width=6)
    if 20<=t<24:
        for z in x[x<.22]:
            ancho=radio(z)*escala
            p.line((540-ancho,(z-inicio)*escala,540+ancho,(z-inicio)*escala),fill=(255,255,255,135),width=2)
        for num in range(-15,16):
            p.line([(540+num*radio(z)*escala/16,(z-inicio)*escala) for z in x[x<.22]],fill=(255,255,255,128),width=1)
        p.rounded_rectangle((85,582,960,997),28,fill=(19,19,21,242),outline=oro,width=2)
        texto(p,657,'controlDict',40,oro,522)
        f=ImageFont.truetype('DejaVuSansMono.ttf',47)
        lineas=[s for s in Path('scripts/base/system/controlDict').read_text().splitlines() if s.startswith(('solver ','endTime ','deltaT '))]
        for l,s in enumerate(lineas):p.text((152,728+l*77),s,font=f,fill=blanco)
    if nota:
        z={'Cámara':.034,'Garganta':.10,'Campana':.17,'Salida':.22,'Labio':.22,'Aire':.255,'Disco de Mach':.22+m['disco_m']}[nota]
        y=int((z-inicio)*escala)
        u=540 if nota=='Disco de Mach' else 540-int(escala*radio(z))-6
        if nota=='Aire':u=275
        p.line((84,y+70,205,y+70,u,y),fill=blanco,width=3)
        p.ellipse((u-7,y-7,u+7,y+7),fill=blanco)
        p.text((77,y+85),nota,font=fuente(37),fill=blanco,stroke_width=3,stroke_fill=fondo)
    if 32<=t<36:
        # Perfil sobre el eje, alineado con la coordenada vertical de la simulación.
        p.rounded_rectangle((748,labio-140,946,998),18,fill=(16,17,23,220))
        texto(p,labio-98,'U axial (m/s)',25,blanco,846)
        for velocidad in (-500,0,1500):
            px=808+velocidad*.070
            p.line((px,labio-28,px,972),fill='#6a737d',width=2)
            texto(p,labio-55,str(velocidad),19,blanco,px-3 if velocidad<0 else px+4)
        pts=[(808+.070*vel,(z-inicio)*escala) for z,vel in zip(x,a[-1,0,:,4]) if labio-28<(z-inicio)*escala<972]
        p.line(pts,fill=oro,width=5)
    im.paste(panel,(0,370))
    h.rectangle((0,370,1079,373),fill=oro)
    texto(h,1460,pie,66 if t>=26 else 48,oro,510)
    texto(h,1556,'Mach',33,blanco,167)
    im.paste(Image.fromarray(lut[None]).resize((602,17)),(291,1548))
    for l in range(6):texto(h,1590,str(l),25,blanco,291+120*l)
    return im
def producir():
    """Codifica sin archivos intermedios y propaga errores del codificador. Sin argumentos ni retorno."""
    wav=Path.home()/f'musica-reoxlab/reoxlab-tema-{musica}-45s-norm.wav'
    cmd=f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i {wav} -t 45 -c:v libx264 -threads 5 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {slug}-9x16-v100.mp4'
    proc=subprocess.Popen(cmd.split(),stdin=subprocess.PIPE)
    for n in range(1350):
        im=dibujar(n)
        if n==900:im.save(slug+'-portada.png')
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    if proc.wait():raise RuntimeError('Falló FFmpeg')
if __name__=='__main__':
    if 'previa' in sys.argv:
        for n in [0,180,660,900,1170,1305]:dibujar(n).resize((270,480)).save(f'/tmp/dc{n}.png')
    else:producir()
