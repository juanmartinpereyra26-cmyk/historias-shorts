# Cómo se hace un Short

Estilo: personajes 2D cabezones en decorados 3D, subtítulos de una palabra, voz VoxCPM2.
`tyson/` es la plantilla (la de calidad mínima; los guiones y datos en `fuentes/`, el motor en `kit/`). Para un video nuevo, copia esa carpeta con otro nombre.

`S` es la carpeta de trabajo (el scratchpad de la sesión). Nada se renderiza dentro del repositorio.

1. **Armar el espacio:** `bash programa/restaurar.sh $S todo` (en segundo plano; baja unos 11 GB). Con `dibujo` en lugar de `todo` alcanza para lo visual.
2. **Tema:** `python3 yt/s.py "búsqueda"` lista Shorts por visitas. Verificar los datos con fuentes antes de escribir.
3. **Guion:** copiar `tyson/` a una carpeta nueva y cambiar `guion.py`: segunda persona, protagonista de gorra roja, gancho "¿Qué pasaría si...?", 45-60 s.
4. **Voz:** desde `$S/voz`: `PASOS=14 OMP_NUM_THREADS=4 nohup env/bin/python cont.py <proyecto> 1 <primera-última> ...` (ids de líneas del guion; 1 = cantidad de tomas). Continúa una toma real de Corea y por eso mantiene la misma voz. Sale en `<proyecto>/pasC/`, unos 3 min o más por tramo.
5. **Control de voz:** `cd $S; python3 sim.py '<proyecto>/pasC/*.wav'` (parecido 0,89 o más). Transcribir: `ffmpeg -i X.wav -ar 16000 -ac 1 ../t16.wav; python3 ../voz/as.py ../t16.wav`. Repetir el tramo que falle; copiar los buenos a `pas/`.
6. **Tiempos:** desde el proyecto: `../cbv/bin/python ../kit/voz2.py` crea `voz.wav` y `tl.json`.
7. **Dibujo y sonido:** `mk.py` genera `nuevo.js`, `planos.js` y `extra2.js`; `mkcues.py` los efectos. Luego `python3 mk.py; python3 arma.py; python3 mkcues.py; bash hoja.sh .6` y mirar `h1_*.jpg`.
8. **Render:** `cd $S; ./run_full.sh <proyecto>` en segundo plano (5-8 min) crea `salida.mp4`. Mirar una hoja de cuadros del resultado.
9. **Guardar:** `$S/guardar.sh <proyecto> NN_nombre.mp4 "mensaje"` copia, hace commit y push. Después enviar el video por el chat.

Si un cambio en `nuevo.js` no aparece, faltó correr `arma.py`. No imprimir enteros `kit/A.js`, `nuevo.js`, `planos.js`, `extra2.js`, `mk.py` ni `escenas.js`: tienen líneas larguísimas.

Revisar siempre: encuadres (personajes a ±1 m), rótulos dentro del cuadro, -14 LUFS, pico bajo -1 dBFS.

La referencia `papa/m_2_grave_misterio.wav` es sintética: no imita a ninguna persona real.

## Ganchos (primeros 2 segundos)
- Escribir 3 opciones distintas (dato imposible, pregunta, historia en marcha) y elegir una.
- Máximo 10 palabras. Nada de saludos ni "hoy te voy a contar".
- Nombrar algo concreto que se pueda ver y dejar una duda sin resolver.
- El dibujo ya se mueve en el cuadro 0 y muestra lo que dice la voz.
- No prometer nada que el video no cumpla, ni exagerar los datos.

## Calidad mínima (referencia: `tyson/`, videos/31_tyson.mp4; exigencias en CLAUDE.md)
- 45-60 s, unos 50 planos, un corte por segundo aprox.; cada plano con movimiento, reacción o chiste visual.
- Gancho en marcha desde el cuadro 0, un giro a mitad de video y final que engancha con el principio.
- Voz: transcribir cada tramo y volver a grabar el que suene mal; colas recortadas. Subtítulos de 118 px con palabras clave en color.
- Efectos propios para cada golpe de la historia, con silencios antes de los remates.
- Datos comprobados con fuentes; lo dudoso se cuenta como "decían que...".
- Antes de entregar: hoja de cuadros sin caras tapadas ni cortadas, transcripción correcta, -14 LUFS.
- Para gastar poco: copiar `tyson/`, cambiar solo guion, escenas, planos y efectos, y no releer el motor entero.
