# Cómo se hace un Short

Estilo: personajes 2D cabezones en decorados 3D, subtítulos de una palabra, voz C.
`papa2/` es la plantilla más reciente (voz: `cb/papa2.py`). Para un video nuevo, copia esa carpeta con otro nombre.

1. `bash instalar.sh` (hace falta `ffmpeg`, `uv`, Node y Playwright con Chromium).
2. **Tema:** `python3 yt/s.py "búsqueda"` lista Shorts por visitas. Verificar los datos con fuentes antes de escribir.
3. **Guion:** `guion.py` (subtítulos) y una copia de `cb/hanoi.py` (texto hablado, con ¡! y ...). Unos 45-50 s.
4. **Voz:** desde `cb/`: `../cbv/bin/python hanoi.py 0` y `... 1` a la vez (unos 10 min). Sale en `cb/h/`.
5. **Tiempos:** desde la carpeta del video: `../cbv/bin/python voz.py`, y `python3 asr.py` para revisar la dicción.
6. **Dibujo:** `escenas.js` (decorados y personajes) y `planos.js` (planos ligados a palabras). Luego:
   `python3 gen.py && node_modules/.bin/esbuild src.js --bundle --format=iife --outfile=b.js --log-level=error`
7. **Vista previa:** `node r.js sheet .45 A` deja un cuadro por plano en `sA/`.
8. **Sonido:** `python3 mix.py` (necesita `cortes.json`, que crea `r.js`).
9. **Render:** `node r.js full` (5-8 min) y montaje:
   `ffmpeg -y -f concat -i l.txt -i mix.wav -c:v copy -af "loudnorm=I=-14:TP=-2.5:LRA=11,aresample=192000,alimiter=limit=0.78:level=false:attack=2:release=60,aresample=48000" -ar 48000 -c:a aac -b:a 224k -shortest -movflags +faststart salida.mp4`

Revisar siempre: encuadres (personajes a ±1 m), rótulos dentro del cuadro, -14 LUFS, pico bajo -1 dBFS.

La voz usa Chatterbox (Resemble AI, licencia MIT), que añade una marca de agua inaudible.
La referencia `papa/m_2_grave_misterio.wav` es sintética: no imita a ninguna persona real.

## Ganchos (primeros 2 segundos)
- Escribir 3 opciones distintas (dato imposible, pregunta, historia en marcha) y elegir una.
- Máximo 10 palabras. Nada de saludos ni "hoy te voy a contar".
- Nombrar algo concreto que se pueda ver y dejar una duda sin resolver.
- El dibujo ya se mueve en el cuadro 0 y muestra lo que dice la voz.
- No prometer nada que el video no cumpla, ni exagerar los datos.

## Calidad mínima (referencia: `papa2/`, videos/02_papa.mp4)
- 40-48 s, 25-30 planos, un corte cada 1-2 s; cada plano con movimiento, reacción o chiste visual.
- Gancho en marcha desde el cuadro 0, un giro a mitad de video y final que engancha con el principio.
- Voz: 2-3 tomas por frase, elegir con `voz.py`; colas recortadas. Subtítulos de 118 px con palabras clave en color.
- Efectos propios para cada golpe de la historia, con silencios antes de los remates.
- Datos comprobados con fuentes; lo dudoso se cuenta como "decían que...".
- Antes de entregar: hoja de cuadros sin caras tapadas ni cortadas, transcripción correcta, -14 LUFS.
- Para gastar poco: copiar `papa2/`, cambiar solo guion, escenas, planos y efectos, y no releer el motor entero.
