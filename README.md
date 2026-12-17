# Diamantes de choque · Reox Lab v1.1.0

Se calcula el arranque de una tobera de 0,22 m de longitud con una garganta de 50 mm de diámetro y una salida de 100 mm. La relación de áreas es 4. Se fija una presión total de 1,35 MPa y una temperatura total de 1 200 K en la alimentación. Al inicio se tiene aire en reposo a 101 325 Pa y 300 K en todo el dominio.

## Modelo y discretización

Se resuelven las ecuaciones de Euler con el módulo `shockFluid` de OpenFOAM 14 en HAL. Se considera aire ideal de masa molar 28,96 kg/kmol y calor específico a presión constante de 1 005 J/(kg K). La razón de calores específicos es 1,39992, redondeada a 1,4 en las condiciones de entrada. Se imponen paredes adiabáticas con deslizamiento, presión ambiente en el contorno radial y gradiente axial nulo en la frontera de descarga.

Se utiliza una cuña de 4° con 7 456 celdas y una sola capa azimutal. El perfil de la campana se interpola por tramos entre los puntos de `scripts/caso.py`. Se distribuyen 16 anillos en la tobera y se agregan 32 en el exterior. El espaciamiento axial es de 2,5 mm en la garganta, 3,33 mm antes del labio y 3,75 mm en el primer tramo del chorro. El dominio termina a 0,92 m de la entrada y a 0,35 m del eje.

Se emplea el esquema de Kurganov con reconstrucción de van Leer y Euler explícito en el tiempo. Se guardan campos cada 100 µs. En `resultados/campos.npz`, las matrices a y b corresponden al interior y al anillo exterior. Los índices indican tiempo, radio, posición axial y variable. Se guardan, en orden, Mach, temperatura, presión, densidad y velocidades axial y radial en el Sistema Internacional.

## Medición y alcance

Se integra el flujo másico sobre anillos de sección circular. Para el empuje se suma el flujo axial de cantidad de movimiento y la fuerza debida a la diferencia de presión respecto al ambiente. Se utiliza la última sección de centros de celda dentro de la tobera, a 1,67 mm del labio. Se compara el caudal con el valor isentrópico unidimensional de 3,092 kg/s para las condiciones totales impuestas.

Se identifica el disco por el primer cruce descendente de Mach 1 aguas abajo del labio en el anillo más próximo al eje. Se toma el punto medio entre centros y se mide la temperatura a 2,5 pasos axiales a cada lado. El espesor numérico y la posición del choque dependen de la malla. El máximo de Mach se busca en todo el dominio exterior al plano de salida en el último instante.

El color representa el número de Mach, adimensional, en una escala fija de 0 a 5. Se refleja la cuña respecto al eje. Se interpolan colores entre tiempos y se desplazan trazadores con la velocidad calculada y un paso visual de 6 µs por fotograma. El perfil U corresponde a la componente axial. La velocidad de reproducción cambia durante el arranque.

Se omiten la combustión, la química, la viscosidad y la radiación. La simetría impide resolver inestabilidades tridimensionales y separación asimétrica. La escala de color no mide luminosidad. La estabilidad temporal del empuje no garantiza la convergencia espacial del disco. Queda pendiente una comparación con una malla más fina y con datos experimentales.

## Reproducción

Desde la raíz se requiere Bash, OpenFOAM 14 en `/opt/openfoam14`, Python 3 con NumPy, SciPy, Pillow, pytest y ParaView, Xvfb y FFmpeg con libx264. Para reproducir la tipografía se usa `~/.fonts/Montserrat-Variable.ttf`. El archivo de música propia CC0 1.0 se lee de `~/musica-reoxlab/reoxlab-tema-epica-45s-norm.wav`.

```bash
bash scripts/correr.sh 14
python3 scripts/campos.py
xvfb-run -a python3 scripts/inspeccion.py
python3 scripts/medir.py
python3 -m pytest -q
python3 scripts/render.py
bash scripts/verificar.sh
python3 scripts/publicacion.py
python3 -m pytest -q
```

Con los campos archivados se puede comenzar en `medir.py`. Para regenerar la inspección de ParaView se requiere el caso completo. Los tiempos de OpenFOAM se conservan localmente y se excluyen de Git.

## Resultados a los 10,00 ms (re-corrida v1.1.0)

Re-corrida en HAL con OpenFOAM 14, paso adaptativo con Courant máximo 0,5
(máximo registrado 0,504) hasta 10 ms, frente a los 4 ms con paso fijo de
la v1.0.0. Se obtiene una presión media de salida de 42 243 Pa frente a los
101 325 Pa impuestos en el ambiente. El máximo del chorro es Mach 4,208.
En el eje se pasa de Mach 4,17 a 0,53 entre los puntos de muestreo. La
temperatura aumenta de 274,91 K a 1 013,71 K. La diferencia de 738,80 K se
calcula antes de redondear ambas temperaturas.

Se mide un empuje de 3 185 N. El caudal en la garganta es de 3,014 kg/s y
en la salida se obtienen 2,998 kg/s. La discrepancia relativa entre las dos
secciones es de 0,52 %. El promedio de Mach ponderado por área alcanza
1,044 en la sección a 98,75 mm de la entrada.

Entre 9,1 y 10,0 ms se obtiene un recorrido del empuje de 1,91 % respecto
a su media. En cambio, el primer cruce sónico NO converge: en esa ventana
final se desplaza de 3,75 a 56,25 mm del labio (oscilación de 52,5 mm,
frente a 15,0 mm entre 3,55 y 4,00 ms en la v1.0.0), y el último instante
lo sitúa a 22,5 mm. La posición y el salto térmico corresponden al último
instante de un transitorio oscilante; no se afirma un régimen estacionario
del disco. Queda pendiente evaluar malla más fina y datos experimentales.
