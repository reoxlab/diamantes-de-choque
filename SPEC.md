# SPEC — Diamantes de choque v1.0.0

## Contexto

Vídeo nuevo Reox Lab. Reel fuente: Instagram
`https://www.instagram.com/reel/DgIFoENxEbu/` de **4rchive.md**,
publicado 24 nov 2026 05:43 CST, leído por conector 14 dic 2026
16:24. Tema: arranque de un motor Raptor, con su solución 2D de
la tobera de nivel del mar (~1,3 m, relación de expansión 34)
arriba y el vídeo real de SpaceX abajo. La cámara se inunda, el
flujo se estrangula en la garganta y un frente de choque baja
por la campana; en régimen el escape sale a ~1/3 de atmósfera,
el aire empuja de vuelta, un choque se despega del labio y el
flujo cae de Mach ~5 a subsónico en el disco de Mach, donde el
gas se recalienta a ~3.400 K y brilla: el diamante de choque.

No usamos vídeo de SpaceX ni copiamos sus cifras: tobera
propia, simulación propia, cifras medidas en el repo.

**Agendado mié 7 abr 2027 19:00 CST en las 5 redes** (primer
hueco libre tras ala-delta-vortices, 6 abr; aprobado por
Francisco 14 dic 2026 16:25).

Repo: `/home/rixuko/diamantes-de-choque` en HAL (rama `dev`,
remoto `origin` Gitea `fpena/diamantes-de-choque`, espejo GitHub
`reoxlab/diamantes-de-choque`). Build en HAL tras su cola actual
(ventana-tejado-humo → vape-dormitorio → vecino-balcon-humo →
vecino-balcon-tres-pisos → ala-delta-vortices). Ojo: agy en HAL
sigue sin sesión como `rixuko`; ese login es de Francisco.

## La física

- Tobera campana diseñada para altura, encendida a nivel del
  mar: queda sobreexpandida, la presión de salida cae por
  debajo de la ambiente y el aire exterior empuja el chorro.
- Un choque oblicuo nace en el labio de la tobera, se refleja
  en el eje y, si la sobreexpansión es fuerte, cierra en un
  disco de Mach: choque normal donde el flujo pasa de
  supersónico a subsónico de golpe, con salto de presión y
  temperatura. El gas recalentado brilla: eso es el diamante
  que se ve en los escapes.
- El patrón se repite aguas abajo con diamantes cada vez más
  débiles hasta que el chorro se mezcla con el aire.
- **Valores a fijar en el repo**: geometría de la campana
  (diámetro de salida, relación de expansión), presión y
  temperatura de cámara, gas y γ; presión ambiente de nivel
  del mar. Todas las cifras se miden en el repo; prohibido
  copiar las del reel (170/250 bar, Mach 5, 3.400 K, 1,8 MN
  son suyas, no nuestras).

## Simulación: OpenFOAM en HAL

- OpenFOAM 14, `rhoCentralFoam` axisimétrico (cuña), arranque
  transitorio desde cámara en reposo: inundación, estrangulado
  en la garganta, frente de choque bajando por la campana y
  formación del disco de Mach hasta el régimen. Malla con
  refinamiento en la campana, el labio y el chorro.
- Visualización: temperatura o número de Mach en el plano
  axisimétrico, con el disco de Mach y los diamantes visibles;
  escala de color común entre fases. Nada de vídeo real de
  SpaceX: todo simulado y declarado.
- Medidos en el repo: Mach máximo en el chorro, presión de
  salida contra ambiente, posición del disco de Mach, salto de
  temperatura en el disco, empuje resultante. Tests de cordura:
  estrangulado en garganta (Mach 1), balance de masa,
  convergencia del régimen.
- Límites declarados: gas ideal con γ fijo, sin combustión ni
  química, axisimétrico (sin inestabilidades 3D ni separación
  asimétrica de la campana), paredes adiabáticas. Alternativa
  ligera si HAL se atasca: solver de Euler axisimétrico en
  Python, como el del reel, en Magi o SAL-9000.

## Esqueleto maestro

45,0 s, 1080×1920, 30 fps. Logo v2 circuito dorado en
cabecera desde el fotograma 0; pastilla «Modelado con
OpenFOAM»; español y unidades SI (m/s, Pa, K); una cifra por
plano; sin leyenda de crédito (la fuente queda solo en este
SPEC y el README); tarjeta de suscripción solo al final. La
simulación llena el cuadro 9:16 y la tobera va un poco más
grande en pantalla. Audio obligatorio, música propia CC0 1.0.

Fases: 0–3 s gancho, el chorro ya en régimen con el diamante
brillando y pregunta breve, cero código; 3–10 s referencia, la
cámara se inunda y el flujo se estrangula en la garganta;
10–20 s cambio, el frente baja por la campana y el chorro sale
sobreexpandido; 20–24 s núcleo, fragmento fijo de 1–6 líneas
clave (controlDict, frontera o termodinámica) más malla y
parámetros reales sobre la simulación; 24–36 s contraste,
presión de salida contra ambiente y el disco de Mach cerrando
el chorro, misma escala de color; 36–42 s veredicto; 42–45 s
tarjeta final.

## Entrega y publicación

- Entrega: `out/diamantes-de-choque-9x16-v100.mp4` (45,0 s) y
  portada t=30 s.
- Publicación mié 7 abr 2027 19:00 CST en las 5 redes, con
  #cfd en los textos (vídeo de fluidos). Crons se crean tras
  verificar: IG/Threads 7 abr 19:00; FB/YT y X programar
  mié 10 mar 2027 19:00/19:15. TikTok en tanda posterior.
- Repos se crean cuando llegue su turno; cada repo necesita el
  sí expreso de Francisco DESPUÉS de su aviso de control de
  riesgo.
