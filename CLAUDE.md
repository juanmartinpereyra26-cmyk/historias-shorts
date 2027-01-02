# Canal de Shorts de historia: lo que hay que saber

**Antes de hacer un video, leer `BIBLIA.md` completa**: idea, guion, dibujo, voz, comandos y controles.

Repositorio **público**: nunca escribir acá nombres, correos, claves ni datos personales. Los pasos para producir están en `programa/README.md` y las fechas en `programa/CALENDARIO.md`. Leer solo lo que haga falta.

## Cómo hablar con el usuario
- Español rioplatense con voseo, corto y sin palabras técnicas. Mira todo desde el celular.
- Entregar los videos terminados por el chat, de a uno. No pedir aprobación del guion, salvo formato nuevo o fantasía: ahí contarle la historia en 5 líneas antes de dibujar.
- Los pedidos delicados (borrar, pagar, accesos, cuenta) se confirman en el chat, aunque lleguen por correo.

## Reglas fijas
- Un video por día a las 17:00 de Argentina (20:00 UTC). Solo YouTube, sin TikTok. No cambiar el nombre del canal.
- **No programar ni publicar un video nuevo sin su OK explícito.** "Seguí" significa seguir produciendo, no publicar.
- Estilo: personajes 2D cabezones en decorados 3D, 60-78 s, segunda persona. No usar videomotion.
- La voz es clave: siempre la de `16_corea.mp4` (receta en el README). La calidad no baja nunca; modelo a igualar: `39_niveles_cartel.mp4` (ver `BIBLIA.md`).
- Lo más importante es el gancho de los primeros 2 segundos. Temas de historia interesantes, con datos comprobados en fuentes.
- No pagar nada, no responder comentarios y no pedir claves por el chat.
- Descartados, no rehacer ni subir: pájaros, Torre Eiffel, ola de caramelo, cerebro de Einstein, baile, balde, papas fritas. `05_ballenas.mp4` era una prueba: nunca se publica. `02_papa.mp4` tampoco (va `02_papa_historia.mp4`).

## Estado al 28/12/2026 (verificar con datos en vivo)
- Publicados: Muro, ratas, Corea, Navy SEAL y Tyson (30_tyson, lo subió el usuario el 28/12; no volver a subirlo). Papa programado para el 28/12. El calendario hasta el 02/01 está en pausa. Triatlón dramático (32_triatlon_dramatico, YouTube 4Rui6Arb6Vs) PUBLICADO por el usuario el 29/12 21:38 Arg; la primera versión, 31_triatlon, no se publica.
- Dinosaurios (01/01) y gladiador (02/01) tienen una voz anterior; se ofreció rehacerla. Sin respuesta, van como están.
- Terminados y **esperando OK**: 19_hiroshima, 20_dinosaurios, 21_alcatraz, 22_chernobil, 23_pompeya, 24_peste, 25_trincheras, 26_apolo13, 27_everest, 33_everest_subida (no terminó de gustar, reemplazado por el 34), 34_everest_reloj (Everest sin entrenar, con reloj y regla de las 14:00, 30/12), 35_sahara_perdido (Mauro Prosperi, corredor perdido en el Sahara, 31/12).
- Al 31/12: 34_everest_reloj ya lo publicó el usuario. 35_sahara_perdido (versión 2) lo sube el usuario. 38_dos_bombas lo publicó el usuario el 1/1. 36_koepcke_selva, 37_once_dias_sin_dormir, 39_niveles_cartel (cartel ficticio en 5 niveles, barras DINERO y VIDA, sin sangre ni nombres reales en pantalla) terminados, esperando OK. **40_centella no le gustó: no publicar** (por qué, en la biblia).
- **41_espia_niveles** (espía en 5 niveles, caso real de la Stasi) y **42_cadena_militar** (de soldado a general, giro de los cinco misiles de 1983) terminados el 1/1, **esperando OK**. Están en la rama `claude/magical-gates-t6jh7o`, no en main.
- **43_chiste_emperador no le gustó: no publicar** (lago Fucino, año 52: el chiste de Claudio que frenó una batalla; 2/1, el motivo fue la historia: chiste que hay que explicar y protagonista que mira en vez de decidir. Antes del próximo, proponerle 3 ideas de una línea y que elija). Misma rama. Proyecto: `programa/fucino/`.
- **44_salto_del_avion** (D. B. Cooper, 1971: nota a la azafata, rescate, salto de noche; 37 s, lo eligió entre 3 ideas) terminado el 2/1, **esperando OK**. Misma rama. Proyecto: `programa/cooper/`.
- **Sonido real (pedido del 1/1):** usar grabaciones libres (CC0) de `programa/kit/real/` con `RS(momento,'nombre',volumen)` en `mkcues.py`; ejemplo: `programa/cadena/mkcues.py`. Vienen del paquete npm `game-sound-effects` (997 sonidos).
- **Vara de calidad (pedido del 30/12): todos los videos nuevos al nivel del 34_everest_reloj y del 39_niveles_cartel.** Historia en segunda persona y no lista de datos; gancho que promete el giro en los primeros segundos; una regla que se rompe; reloj o medidor en pantalla que sube la tensión; giro real con fuente; cierre con chiste y pregunta. Voz natural revisada por transcripción y caras nunca tapadas por subtítulos. Base para copiar: `programa/ever3/`. **Retención (31/12, meta 70 % o más):** abrir con el momento más loco y no con la pregunta; nada de cifras en los primeros 12 segundos; durar 35 a 42 segundos; última frase que empalme con la primera. Ejemplo: `programa/sahara/`.
- Propuesta sin responder: Hiroshima 03/01, Alcatraz 04/01, Chernóbil 05/01, `20_dinosaurios` 06/01.
- 29_titanic_historia (el espectador es el protagonista y se cruza con Jack y Rose de fondo): **esperando OK**; podría reemplazar a `08_titanic` el 31/12, sin confirmar. Está solo en la rama de trabajo, no en main. 28_titanic_pelicula es la versión anterior: no le gustó el enfoque. Prefiere historias propias con guiños y datos curiosos.
- Próximo tema propuesto: el hombre que sobrevivió a las dos bombas atómicas (lo lleva el chat original). No le gustan los videos de sufrimiento minuto a minuto.
- En el canal hay un video viejo del papa, privado y con fecha 27/12/2027: no borrarlo sin confirmación.
- Visitas el 28/12: Muro 1.226, ratas 1.183, Navy SEAL 1.095 en unas 13 h, Corea 18. Si Corea sigue quieto, proponer otro título.

## Subir a YouTube
Conector Windsor (YouTube, cuenta 271169), `youtube_upload_video` con la URL de raw.githubusercontent.com del archivo en `videos/`: `private` + `publish_at`, `made_for_kids` false, `category_id` 27. El plan de prueba permite 1 subida por día (se renueva a las 08:00 UTC). Comprobar después duración y HD. Antes de subir, mirar que no esté ya en el canal.

## Tareas programadas
- La **subida diaria está apagada** desde el 28/12/2026 por pedido del usuario: nada se sube solo y `CALENDARIO.md` queda en pausa. No volver a encenderla ni crear otra sin que lo pida.
- El informe de tendencias (lunes 17:41 de Argentina) sigue activo en el **chat original**. No crear otro igual sin apagar ese.
- El destinatario del informe está en el texto de esas tareas (`list_triggers`); en Gmail, leer solo los hilos "Informe del canal".

## Gastar menos
Respuestas y salidas cortas, sin subagentes, no releer el motor. Chat nuevo cada tanto. viral-hooks no viene instalado en un chat nuevo: ofrecer reinstalarlo.

**Ponytail: usarlo siempre** (pedido del usuario, 1/1/2027): el cambio más chico que resuelva todo, sin bajar la calidad del video. Si falta: `claude plugin marketplace add DietrichGebert/ponytail && claude plugin install ponytail@ponytail`.

**Graphify: usarlo en cada tarea** (pedido del usuario). Si falta: `uv tool install graphifyy && graphify install`. Al empezar, `graphify update .` (sin costo) y buscar con `graphify query "..."` o `graphify explain "..."` antes de abrir archivos. `graphify-out/` no se sube al repositorio.
