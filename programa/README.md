# Cómo se hace un Short

> La guía completa y actualizada es `../BIBLIA.md`. Si algo se contradice, manda la biblia.

Estilo: personajes 2D cabezones en decorados 3D, subtítulos de una palabra, voz VoxCPM2.
**`tyson/` es la plantilla y `videos/30_tyson.mp4` el modelo a igualar: al usuario le encantó.** Para un video nuevo, copiar esa carpeta con otro nombre (el motor está en `kit/`) y seguir "La receta de Tyson", más abajo.

`S` es la carpeta de trabajo (el scratchpad de la sesión). Nada se renderiza dentro del repositorio.

1. **Armar el espacio:** `bash programa/restaurar.sh $S todo` (en segundo plano; baja unos 11 GB). Con `dibujo` en lugar de `todo` alcanza para lo visual.
2. **Tema:** `python3 yt/s.py "búsqueda"` lista Shorts por visitas. Verificar los datos con fuentes antes de escribir.
3. **Guion:** copiar `tyson/` a una carpeta nueva y cambiar `guion.py`: segunda persona, protagonista de gorra roja, gancho "¿Qué pasaría si...?", 45-60 s.
4. **Voz:** desde `$S/voz`: `PASOS=14 OMP_NUM_THREADS=4 nohup env/bin/python cont.py <proyecto> 2 <primera-última> ...` (ids de líneas del guion; 2 = cantidad de tomas, para elegir la mejor de cada tramo). Continúa una toma real de Corea y por eso mantiene la misma voz. Sale en `<proyecto>/pasC/`, unos 4-5 min por toma.
5. **Control de voz:** `cd $S; python3 sim.py '<proyecto>/pasC/*.wav'` (parecido 0,89 o más). Transcribir: `ffmpeg -i X.wav -ar 16000 -ac 1 ../t16.wav; python3 ../voz/as.py ../t16.wav`. `as.py` a veces entiende mal; para confirmar una palabra dudosa, `voz/as2.py` es más preciso (modelo aparte de unos 600 MB: `mkdir -p $S/wsm; curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C $S/wsm`). Repetir el tramo que falle; copiar los buenos a `pas/`.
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

## Calidad mínima (referencia: `tyson/`, videos/30_tyson.mp4)
- 45-60 s, 25-32 planos, un corte cada 1-2 s; cada plano con movimiento, reacción o chiste visual.
- Gancho en marcha desde el cuadro 0, un giro a mitad de video y final que engancha con el principio.
- Voz: transcribir cada tramo y volver a grabar el que suene mal; colas recortadas. Subtítulos de 118 px con palabras clave en color.
- Efectos propios para cada golpe de la historia, con silencios antes de los remates.
- Datos comprobados con fuentes; lo dudoso se cuenta como "decían que...".
- Antes de entregar: hoja de cuadros sin caras tapadas ni cortadas, transcripción correcta, -14 LUFS.
- Para gastar poco: copiar `tyson/`, cambiar solo guion, escenas, planos y efectos, y no releer el motor entero.

## La receta de Tyson (seguirla tal cual)
48 s, 13 frases cortas, 32 planos. Mirar `tyson/guion.py` y el video antes de escribir.

**Historia**, en este orden:
1. **Gancho (0-2 s):** "¿Qué pasaría si pelearas... contra Mike Tyson?". El guante ya viene a la cámara, enorme, en el cuadro 0.
2. **Quién es:** un dato que lo agranda (campeón a los 20) y otro que nadie espera (ofreció 10.000 dólares por pelear contra un gorila).
3. **Te toca a vos:** "¡Suena la campana!", el golpe con números concretos y lo que le pasa a tu cuerpo, en pocos segundos.
4. **Alivio con humor:** "Pero no te sientas mal": a un profesional le fue casi igual.
5. **Giro real y emotivo:** alguien en quien casi nadie creía (Buster Douglas) logra lo imposible.
6. **Final:** pregunta directa ("¿Y tú? ¿Cuántos segundos aguantarías?") con una imagen que repite la del comienzo, para que el video enganche en bucle.

**Voz:** la de Corea, continuada con `cont.py`. Es lo que más cuida el usuario: nunca robótica.
- Tramos de 8 a 15 s con varias frases seguidas. No grabar frase por frase, no acelerar y no pegar pedazos dentro de una frase.
- La emoción se escribe en el guion: "..." para la pausa antes del remate y "¡!" solo en dos o tres frases. Los números van en letras.
- Dos tomas por tramo; queda la que transcribe perfecto y más se parece (0,89 o más; en Tyson dieron 0,90-0,93).
- No clonar la voz del usuario: dijo que no.

**Dibujo:** cabezones 2D con gorra roja para el protagonista, en decorados 3D; un lugar o encuadre distinto cada 1-2 s; golpes con acercamiento y sacudida; números grandes en pantalla cuando la voz los dice. En `mk.py`, `RO` son las palabras clave en rojo y `YE` en amarillo: cambiarlas en cada video. Los colores de cada decorado están en `arma.py`.

**Datos:** cada número con su fuente anotada arriba de `guion.py`. Si no se puede confirmar, se suaviza o se saca.

**Antes de entregar:** hoja de cuadros de todo el video y tiras ampliadas de los primeros 2,4 s y los últimos 2 s. Se entrega terminado por el chat y no se publica sin OK.
