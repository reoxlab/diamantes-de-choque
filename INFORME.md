# Control de entrega · Diamantes de choque v1.0.0

Se preparó el montaje en Magi, en la rama local `dev`. El HEAD verificado de los entregables es `5b4cc1675adeea5e565ec286a275995709a5a15f`, anterior al commit que incorpora este informe. Se ejecutó Graphify en modo de código y se excluyó su directorio de Git. No se realizaron envíos a repositorios remotos ni se programaron publicaciones. La redacción queda para revisión de Francisco.

## Cálculo y desviaciones

Se obtuvo «No route to host» al conectar por SSH a HAL (192.168.1.115). La conexión persistente tampoco respondió. Se utilizó la instalación de OpenFOAM 13 en Magi con el módulo `shockFluid`. Por lo tanto, no hubo transferencia por rsync ni ejecución con OpenFOAM 14. Se adaptaron los diccionarios y la inspección del proyecto local de nariz supersónica.

En el ensayo con condiciones estáticas se observó una entrada supersónica. Se cambió a presión y temperatura totales. Una segunda corrida con paso de 0,4 µs se interrumpió a 2,496 ms. Se reinició desde reposo con paso fijo de 0,25 µs y gradiente nulo en la descarga axial. Se conservaron los últimos tiempos locales y sólo se archivaron los campos de la corrida completa de 4 ms.

Se verificó la malla con `checkMesh` y se guardaron 80 tiempos positivos. El máximo del número de Courant registrado fue 1,946. El parámetro maxCo del diccionario queda inactivo con paso fijo. Se verificaron positividad, gasto y estabilidad temporal del empuje. Queda pendiente evaluar la sensibilidad al paso de tiempo y a la resolución espacial. Se inspeccionó el corte final en ParaView antes de codificar. Se obtuvo Mach 4,16387 tanto en ParaView como en los campos extraídos. En el núcleo técnico se muestra la malla de la campana con tres líneas de controlDict.

## Medidas

Se muestran 42,0 kPa de presión media de salida y 101,3 kPa de presión ambiente impuesta. Se obtuvo Mach 4,2 como máximo del chorro y un incremento de 690 K en el choque. El perfil de velocidad axial incluye la recirculación. El color representa Mach y los trazadores siguen la velocidad local con tiempo de animación independiente.

Se obtuvo Mach 1,044 en la garganta y un desbalance de caudal de 0,53 %. Se estimó un empuje de 3,195 kN con una variación de 2,55 % entre 3,55 y 4 ms. En ese intervalo el cruce de Mach 1 se desplazó de 3,75 a 18,75 mm del labio. Se presenta el último instante del transitorio. No se afirma que la posición del disco haya convergido. Los valores sin redondear se guardan en `resultados/cifras.json`.

## Control audiovisual

Se utilizó el tema propio CC0 1.0 en su variante epica, índice 0 del hash MD5 del nombre del proyecto. Se conservan los resultados de ffprobe y volumedetect en `resultados/`. La portada se tomó del fotograma 900 antes de comprimir. Se siguió la indicación de entregar los archivos en la raíz y preparar los seis textos sin agendarlos.

Se verificaron 1 350 fotogramas H.264 a 1 080 × 1 920 píxeles y 30 fps. Las pistas de vídeo y audio duran 45,000 s. Se obtuvo audio AAC estéreo a 48 kHz con volumen medio de −16,3 dB y máximo de −0,9 dB. El MD5 del MP4 es `410d2ca949c976edb0a4ceabc6a621d6`.

Se extrajeron y revisaron los PNG a 0, 6, 22, 30, 39 y 43,5 s. Se revisó también el perfil a los 33 s tras ampliar su escala hasta −500 m/s. Se ejecutó `python3 -m pytest -q` con resultado `9 passed`.
