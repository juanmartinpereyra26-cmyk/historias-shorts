# LA BIBLIA: cómo hacer los videos perfectos

Para un chat nuevo que no sabe nada. Leela entera una vez, antes de tocar algo. Repositorio **público**: nunca escribir acá nombres, correos ni claves.
Reglas del canal, trato con el usuario y qué está publicado: `CLAUDE.md`. Si algo de acá contradice a `programa/README.md`, manda la biblia.

---

## 1. Qué es un video perfecto

Short vertical de 60-78 s, en español, contado en **segunda persona**: el que mira *es* el protagonista. Personajes 2D cabezones sobre decorados 3D, voz natural, un sonido para cada cosa que pasa.

**Miralos antes de empezar** (una hoja de cuadros alcanza: `ffmpeg -i video.mp4 -vf "fps=1/2.05,scale=150:-1,tile=12x3" -frames:v 1 hoja.jpg`):

| Video | Qué copiar | Qué dijo el usuario |
|---|---|---|
| `videos/39_niveles_cartel.mp4` | **Modelo principal.** Estructura, ritmo, medidores, final que vuelve a empezar | "hermoso" |
| `videos/34_everest_reloj.mp4` | Una regla que se rompe y un reloj que aprieta | "me encanta" |
| `videos/32_triatlon_dramatico.mp4` | Drama físico: calambres, ampollas, cansancio | "prime" |
| `videos/30_tyson.mp4` | Humor y golpes | "me encanta" |
| `videos/40_centella.mp4` | **Lo que NO hay que hacer** | "una basura, con respeto" |

**Por qué falló el 40**, aunque pasó todos los controles técnicos:
1. El usuario pidió *"ser Iron Man por un día"*: quería **jugar** con la armadura. Recibió un drama de rescate visto mil veces.
2. El héroe parecía un robot de juguete para nenes.
3. Nadie le contó la historia antes de dibujarla.

> La técnica no salva una mala idea. Los controles dicen si el video está bien *hecho*, no si es *bueno*.

---

## 2. El orden de trabajo

1. Entender qué **fantasía o miedo** hay detrás del pedido. Escribirlo en una frase: "quiere sentir que ___".
2. Buscar los datos reales y guardar las fuentes.
3. Escribir el guion y pasarle la prueba de la sección 4.
4. Si es un formato nuevo o una fantasía, **contarle la historia al usuario en 5 líneas** y esperar. Con el 39 se hizo y salió hermoso; con el 40 no. Si es un tema del estilo de siempre, seguir de corrido.
5. Generar la voz en segundo plano (es lo más lento) y dibujar mientras tanto.
6. Sonidos, hoja de control, render, controles finales.
7. Entregar el video por el chat con título y descripción. **Nunca publicar ni programar sin su OK.**

---

## 3. Elegir el tema

**Funciona:** temas reales y oscuros con un "¿y si fueras vos?" adentro. Guerra, crimen, supervivencia, encierro, dictaduras, accidentes límite, "los 5 niveles de ___".

**No funciona:** curiosidades tiernas o de comida (caramelo, papas, baile, pájaros), listas de sufrimiento minuto a minuto, versiones de películas, biografías contadas desde afuera.

Datos del canal al 1/1/2027: todos los videos se frenan entre 1.150 y 1.500 vistas. El que más lejos llegó, Corea (1.498), es también el que más se miró: **83,6 % de duración media**. Los demás rondan el 57-63 %. La meta es **70 % o más**. Es una sola cuenta con pocos videos: es una pista fuerte, no una ley.

Filtro rápido, tienen que dar sí las cuatro:
- ¿Se entiende en 2 segundos sin saber historia?
- ¿El que mira se imagina a sí mismo ahí?
- ¿Hay un giro real que casi nadie conoce?
- ¿Se puede dibujar con acción, y no con gente parada hablando?

**Personajes con dueño** (Iron Man, Goku, Mario…): no copiar ni nombre ni diseño. Inventar uno propio que conserve *lo que hace divertida la idea*. Decírselo al usuario en una línea, sin sermón.

**Fantasía = diversión primero.** Si el pedido es "ser X por un día": despertarte en su cuerpo, descubrir la casa y los juguetes, usarlos a lo grande, y recién después el precio y el giro. No cambiarlo por un drama genérico.

---

## 4. El guion perfecto

### Estructura
| Parte | Segundos | Qué hace |
|---|---|---|
| **Gancho** | 0-7 | Una orden o pregunta con **acción ya empezada** + una promesa + una amenaza |
| **Quién sos** | 7-13 | Tres frases que te hacen querer al protagonista. Una razón humana (madre enferma, hijo, hambre) |
| **Escalones** | 13-55 | 3 a 5. Cada uno: **premio → peligro**. Cada uno más grande que el anterior |
| **Hilo emocional** | repartido | Un vínculo que vuelve 3 veces y empeora (la madre come → no quiere entrar → no podés ir a su entierro) |
| **Giro real** | 55-65 | Un hecho comprobado que da vuelta lo que creías |
| **Dato** | 65-70 | Un solo número fuerte, cerca del final |
| **Final circular** | últimos 5 | Vuelve a la primera imagen, con otra persona. Tiene que enganchar con el segundo cero |

### Reglas de escritura
- **Nada de números, fechas ni nombres difíciles en los primeros 12 s.** Ahí se va la gente.
- No abrir con "¿Sabías que…?", "En el año…" ni con saludos.
- Frases de 3 a 10 palabras. Una idea por frase. Una imagen por frase.
- Español neutro con **"tú"**. (Al usuario se le habla con voseo; en el video, "tú".)
- Después de cada cosa buena, un **"Pero…"**.
- Los signos dirigen la voz: `...` pausa y misterio, `¡!` golpe, `¿?` intriga. Usarlos a propósito.
- Números escritos con letras: "cuatro mil", no "4.000".
- 190-230 palabras en total. Más que eso suena apurado.
- Mostrar y no explicar: "en la heladera… solo hay agua" gana a "eres muy pobre".
- Nada de sangre en pantalla, ni instrucciones para dañar, ni glamour sin consecuencia.

### Tres frases que enganchan (referencia que mandó el usuario, 2/1)
Sale de un reel de Instagram sobre un video de "cómo sobrevivir a una bomba". Las cifras de ese reel las cuenta su autor, sin comprobar. Tomar la técnica, nunca sus frases, dibujos ni marca.
1. **Al principio, negar lo que todos creen:** "No te salva un búnker". Obliga a preguntarse "¿y entonces qué?". La respuesta llega más tarde, no en la frase siguiente.
2. **A mitad, nombrar algo sin decir qué es:** "Lo que casi nadie tiene..." y recién en la frase siguiente, "una radio". En pantalla: el hueco vacío con la forma del objeto, y después el objeto cae en su lugar.
3. **Al final, un envío con destinatario:** nunca "compártelo"; sí "mándaselo a la persona con la que...", ligado a la historia. Va justo antes de la frase que empalma con el principio.

Del dibujo: el objeto del gancho ya en movimiento en el primer cuadro, con una palabra gigante; una lista con casilleros vacíos que se van llenando; fondo oscuro con una sola luz cálida; cada escena dura 3 a 7 segundos pero siempre algo se mueve adentro.

### Cuatro fallas que matan un gancho (video de Diego Cabrera que mandó el usuario, 2/1)
Son consejos del autor, sin datos que los prueben. Revisar las cuatro antes de grabar la voz:
1. **Demora:** el tema tiene que entenderse en los primeros 2 o 3 segundos, por la voz o por el dibujo. Si la frase que explica el tema es la tercera, subirla.
2. **Confusión:** palabras de chico de 11 años. Si una frase se puede entender de dos maneras, cambiarla.
3. **No me importa:** siempre "tú", nunca "yo", y un miedo o deseo que el espectador ya tenga.
4. **Sin curiosidad:** mostrar la distancia entre lo que la gente cree y lo que pasó. Cada respuesta abre otra pregunta, hasta el final.

El gancho completo son 2 o 3 frases: primero el tema, después el contraste.

### Lo que tienen en común los virales de historia (11 textos leídos, 2/1)
Son pocos casos y los de 14 a 32 millones son de un canal gigante: pista, no ley. Comparados: Zack D. Films (Coliseo inundado 32 M, castigo del saco 18 M, sirvientes del faraón 14 M), un canal chico en segunda persona (hierro al rojo 510 mil, torre y espada 25-27 mil) y dos Pompeya en segunda persona (1.170 y 1.223).
1. **Arrancan con algo físico que le pasa a un cuerpo:** "El emperador te ata alas de bambú y tienes que volar de su torre". Sin año, sin lugar, sin "¿sobrevivirías?".
2. **Un solo objeto y una sola regla**, que se entienden sin saber historia (un saco, un hierro, una espada colgada). Los Pompeya flojos cuentan un día entero, hora por hora.
3. **Cada frase cambia la situación** ("entonces", "pero", "hasta que"). Ninguna frase es solo un dato.
4. **El "cómo funciona"** aparece a la mitad: el truco que nadie imagina.
5. **Comparaciones de la casa:** "como sacar la mano por la ventanilla del auto".
6. **Última frase: chiste seco** que da vuelta todo, sin pedir nada.

Pompeya está quemado en español (39 videos en una sola búsqueda) y ya tenemos el 23: no hacer otro sin un ángulo nuevo.
**Tema propuesto:** la batalla de condenados en el lago Fucino (año 52): saludan al emperador "los que van a morir", él contesta "o no", creen que los perdonó y se niegan a pelear (Suetonio, Claudio 21; 19.000 hombres según Tácito, Anales 12.56). La respuesta varía según los manuscritos.

### Prueba antes de seguir (todas tienen que dar sí)
- [ ] Leída sola, ¿la primera frase te obliga a escuchar la segunda?
- [ ] ¿En el segundo 3 ya hay algo moviéndose?
- [ ] ¿Cada escalón sube la apuesta?
- [ ] ¿Se puede borrar alguna frase sin que se note? Borrarla.
- [ ] ¿La última línea pega con la primera?
- [ ] ¿Esta historia la viste mil veces? Cambiar el ángulo.
- [ ] ¿Cumple la frase "quiere sentir que ___" del paso 1?
- [ ] ¿Cada dato presentado como real tiene fuente?

### El guion modelo completo (video 39)
```python
# Los 5 niveles de un cartel mexicano. Cartel, chico, madre, amigo y escenas: INVENTADOS. No se nombra ningún cartel real.
# Real: sueldos (nómina atribuida al CJNG, ejecentral.com.mx), campo sin teléfonos (sobrevivientes, elimparcial.com), 17% muertos y 20% presos en 10 años (estimación, Science 2023, csh.ac.at),
# cabaña y alguien cercano (tvazteca.com), "elijan un camino diferente" (carta de Zambada, nmas.com.mx)
T=[
('hook','¿Quieres dinero fácil? ¡Sube a la moto! Pero cuidado... este juego tiene cinco niveles. Y ninguno tiene salida.'),
('casa','Tienes diecisiete años. Tu madre está enferma. Y en la heladera... solo hay agua.'),
('n1','Nivel uno: el halcón. Te dan un teléfono y una moto. Solo tienes que mirar y avisar.'),
('n1b','Esa noche... tu madre come.'),
('n1c','Pero si te duermes un minuto, el culpable eres tú. Y los rivales... ya conocen tu cara.'),
('n2','Nivel dos: el sicario. Cuatro mil pesos por semana. ¡Ahora, en el barrio, todos te saludan!'),
('n2b','Pero no es respeto. Es miedo.'),
('n2c','Te llevan a un campo y te quitan el teléfono. Y de tus compañeros... no vuelven todos.'),
('n3','Nivel tres: el comandante. Tienes hombres a tu cargo. ¿Y el aumento? Dos mil pesos más.'),
('n3b','Por ese dinero, ahora vas primero. Y si uno de los tuyos falla... pagas tú.'),
('n4','Nivel cuatro: el jefe de plaza. ¡Una ciudad entera es tuya! Casa, camionetas, oro.'),
('n4b','Le compras una casa a tu madre. Y ella... no quiere entrar.'),
('n4c','Te buscan los rivales. Los militares. Y tu mejor amigo... que quiere tu puesto.'),
('n5','Nivel cinco: el capo. Más dinero del que puedes contar. ¡Ganaste el juego!'),
('n5b','Pero no puedes ir a un restaurante. Ni al entierro de tu madre.'),
('n5c','Duermes escondido en una cabaña... hasta que alguien cercano los lleva hasta ti.'),
('giro','¿Y el premio? A uno de los capos más grandes de México le dieron cadena perpetua. Y a los jóvenes les dijo: elijan un camino diferente.'),
('dato','De cada cien que entran, en diez años... diecisiete están muertos. Y veinte, presos.'),
('fin','Mientras tanto, en tu barrio, una moto frena al lado de otro chico...'),
]
G=[(i,'k_'+i,t,None,0.28) for i,t in T]
```
Arriba del archivo va siempre un comentario: qué es **inventado**, qué es **real** y de dónde salió. En la descripción también se aclara. Nunca presentar algo inventado como si hubiera pasado.

---

## 5. El dibujo perfecto

- **Un plano por cada golpe de texto.** El 39 tiene 52 planos en 78 s: uno cada 1,5 s. Ninguno pasa de 3 s.
- **El primer cuadro es la tapa**: una cara grande, algo viniendo hacia la cámara, colores fuertes. Nada de fundidos desde negro.
- **Variar siempre**: plano general → cara → objeto en la mano → pantalla simple con una cifra. Nunca dos iguales seguidos.
- **Todo se mueve**: cámara que avanza, pelo, humo, luces, papeles. Ningún cuadro congelado.
- **La cara cuenta la emoción.** Cambiarla dentro del mismo plano (sonrisa → susto).
- **El color cuenta el momento**: cálido cuando ganás, azul oscuro cuando tenés miedo, rojo cuando se pudre.
- **Medidor arriba** (DINERO / VIDA / NIVEL, o reloj, oxígeno, pulso). Uno sube y otro baja. Hace que se queden a ver cómo termina.
- **Subtítulos**: una palabra por vez, al 79 % de la altura. Amarillo = premio, rojo = peligro. **Nunca tapan una cara.**
- **El héroe tiene que imponer**: hombros anchos, cabeza más chica que la de un nene, metal oscuro, pocas luces, ojos finos. Evitar verde flúor, formas redondas y ojos grandes. Mirarlo solo, en grande: si parece un juguete, rehacerlo.
- Cada escenario con 3 capas: algo cerca, el personaje, y fondo con profundidad.

---

## 6. La voz perfecta

La voz es lo que más le importa al usuario. Siempre la de `videos/16_corea.mp4`: natural, misteriosa, nada robótica. Es sintética y no imita a nadie. **No clonar la voz del usuario ni la de ninguna persona.**

- Se genera **de a tramos largos** (3 para todo el guion), nunca frase por frase: así la entonación fluye.
- Parecido con la de Corea: **0,90 o más**. Menos que eso, otra toma.
- Escuchar con el transcriptor cada palabra. Si una sale mal, escribirla como suena en la lista de reemplazos de `voz/cont.py` (ej.: `Navy SEAL` → `Neivi Sil`). El subtítulo sigue mostrando la palabra correcta.
- Velocidad `SPD=1.13`, pausas `GAP=.2`.

---

## 7. El sonido perfecto

- **Todo lo que se ve, suena**: pasos, moto, puerta, moneda, viento.
- Golpe grave en cada palabra clave y en cada cambio de nivel.
- **Silencio de la música** justo antes de la frase más dura (lista `quiet`).
- Latidos en la tensión. Ambiente de fondo siempre (viento, calle, sala).
- La música acompaña, la voz manda. Volumen final -14 LUFS.

---

## 8. Paso a paso, con los comandos

`R` = esta carpeta del repositorio. `S` = carpeta de trabajo temporal del chat; **tiene que llamarse `scratchpad`**.

### 8.1 Instalar (una vez por chat)
```bash
bash $R/programa/restaurar.sh $S dibujo
```
```bash
bash $R/programa/restaurar.sh $S voz
```
La primera tarda segundos y alcanza para dibujar. La segunda baja unos 11 GB: dejarla en segundo plano. Se puede repetir si se corta.

### 8.2 Crear el video copiando el modelo
```bash
cd $S && cp -a nivel MIVIDEO && cd MIVIDEO && rm -f tl.json voz.wav mix.wav salida.mp4 pas/* pasC/*
```
Archivos que se editan (los demás se generan solos, no tocarlos):

| Archivo | Qué lleva |
|---|---|
| `guion.py` | El texto: `('id','frase')` por bloque, y las fuentes en el comentario |
| `shots.js` | Los planos, uno por línea |
| `ay3.js` | Personajes, objetos y medidores. `NVV` = valores de cada medidor por bloque: `id:[dinero,vida,nivel]` |
| `sets.py` | Los decorados 3D |
| `mkcues.py` | Los sonidos, atados a la palabra que se dice |
| `ens.py` | `RO` = palabras rojas, `YE` = palabras amarillas. Para no usar medidores, sacar la línea `W=` y su uso |
| `arma.py` | `GR` = color y luz de cada decorado nuevo |

Cambiar los `id` del guion obliga a cambiarlos en `shots.js`, `mkcues.py` y `NVV`.

### 8.3 Voz, en segundo plano
```bash
cd $S/voz && PASOS=14 OMP_NUM_THREADS=4 env/bin/python cont.py MIVIDEO 1 hook-n1c n2-n4 n4b-fin
```
Los tramos son `primerId-últimoId`, sin huecos ni repetidos, de unos 30 s cada uno. Tarda 15-20 minutos por tramo. Revisar:
```bash
cd $S && python3 sim.py 'MIVIDEO/pasC/*.wav'
```
```bash
cd $S && cbv/bin/python voz/as2.py MIVIDEO/pasC/*.wav
```
El transcriptor lee solo los primeros 29 s de cada archivo: cortar en partes lo más largo. Copiar las tomas elegidas a `MIVIDEO/pas/` y unir:
```bash
cd $S/MIVIDEO && SPD=1.13 GAP=.2 ../cbv/bin/python ../kit/voz2.py
```
Eso crea `voz.wav` y `tl.json` (en qué momento se dice cada palabra).

### 8.4 Dibujar mientras la voz se hace
```bash
cd $S/MIVIDEO && python3 ../kit/prov.py
```
Inventa tiempos provisorios y una voz de ruido. Sirve para probar. **Nunca sacar el video final con eso**: borrar `tl.json` y `voz.wav` y unir la voz real.

Armar y ver un cuadro de cada plano:
```bash
bash armar.sh && python3 ../kit/ck.py && bash hoja.sh 0-1
```
Si no dice nada raro, está bien. Mirar `h1_1.jpg` … de a una; los cuadros sueltos quedan en `sA/`. Si algo no aparece:
```bash
node r.js sheet 0-1 A 2>&1 | grep -aE "Error|^ +at " | cut -c1-120 | head -5
```
Probar el sonido antes del render, porque un sonido mal escrito lo corta entero:
```bash
python3 ../kit/mix.py 2>&1 | tail -4 | cut -c1-250
```

### 8.5 Render final
```bash
cd $S && bash run_full.sh MIVIDEO
```
De 3 a 10 minutos, en segundo plano. Sale `MIVIDEO/salida.mp4`, 1080×1920 a 30 cuadros.

### 8.6 Guardar
```bash
cd $S && bash guardar.sh MIVIDEO 41_nombre.mp4 "Video 41: tema"
```
Copia el video y las fuentes al repositorio y los sube. El espacio de trabajo se borra solo: **lo que no se guarda, se pierde**.

---

## 9. Chuleta para dibujar

Un plano: `['id', desde, hasta, (t,d,p)=>{ … }],`
`desde`/`hasta` = palabra del texto en minúscula, `0` = principio, `1` = final. Palabra repetida: `'te#1'` es la segunda. `t` = segundos desde que empezó, `d` = duración, `p` = avance de 0 a 1.

```js
['casa',0,'tu',(t,d,p)=>{scene('cocina',{p:[0,1.5,L(-1,-1.8,io(p))],l:[0,1.4,-9]},t,[{n:'p1',t,x:0,z:-5,e:'tired',m:'flat'}]);tag('17 AÑOS',t-.2,{y:420,z:80})}],
```

- `scene(decorado,{p:[x,y,z] cámara, l:[x,y,z] adónde mira, r:giro, f:lente},t,[personajes])`
- `man(quién,{…})` dibuja un personaje 2D. Opciones: `e` ojos (`half wide sad tired closed mad dot`), `m` boca (`smile flat sad o`), `b` cejas, `tilt`, `lx ly` mirada, `l:[x,y] r:[x,y]` manos, `sit`, `walk`, `noleg`, `nosh`, `sweat`
- `at(x,y,()=>{…},giro,tamaño)` ubica. Pantalla de 1080×1920, centro en 540.
- Ritmo: `L(a,b,k)` va de a hasta b, `io(k)` suave, `bk(k)` con rebote, `cl(k)` limita a 0-1, `R(n)` azar fijo
- Fondo: `cie(c1,c2)` degradé, `rayos`, `nvRay(c1,c2,t)`
- Impacto: `temb(t,fuerza)` tiembla, `flash(k,rgb)`, `velo(color,fuerza)`, `lineas`, `chispa`, `vapor`, `niebla`
- Formas: `el` óvalo, `rrE` rectángulo redondeado, `limb` brazo o pierna, `tag` cartel, `nvT` texto
- 3D en `sets.py`: `box(G,ancho,alto,prof,material,x,y,z)`, `cyl(G,radio1,radio2,alto,material,x,y,z)`, luz con `pt`, material `M({color})`

Lo más rápido y seguro: buscar en los `shots.js` o `nuevo.js` de `nivel`, `centella`, `ever3`, `sahara`, `hiro` y `cherno` un plano parecido, copiarlo y cambiarlo. No releer el motor entero: gasta muchísimo.

**Sonidos** (`mkcues.py`). `S['id']` = comienzo del bloque, `W('id','palabra')` = cuándo se dice; repetida: `W('id','palabra',1)`.
- Con volumen: `AT(t,sonido(),volumen)`; sonidos: `whoosh boom thud bell harp horn coin pop ding knock clang crowd heart noise`
- Listos: `hit` golpe, `lat` latidos, `paso` pasos, `viento`, `aire` ambiente, `pub` multitud, `expl` explosión, `sire` sirena, `moto`, `frena`, `rotor` helicóptero, `tic` reloj, `pitido`, `grieta`, `lvl(t,n)` sube de nivel, `menos` algo se pierde
- `quiet` = momentos sin música

---

## 10. Control final: si uno falla, no se entrega

**Se ve** (hoja de cuadros cada 2 segundos)
- [ ] Ningún cuadro vacío, negro o con piezas sueltas en el aire
- [ ] Ninguna cara tapada por subtítulos, medidores o carteles
- [ ] El primer cuadro frena el dedo
- [ ] El protagonista se reconoce en todos los planos
- [ ] El último cuadro pega con el primero

**Se oye** (`ffmpeg -i salida.mp4 -af ebur128=peak=true -f null -`)
- [ ] Volumen entre -15 y -13,5 LUFS, pico por debajo de -1 dB
- [ ] Todas las palabras del guion salen en la transcripción del video terminado
- [ ] Parecido con Corea de 0,90 o más

**Se siente** (lo que faltó en el 40)
- [ ] ¿Es lo que pidió el usuario, o es lo que salió más fácil?
- [ ] ¿Lo mirarías entero si no lo hubieras hecho vos?
- [ ] Puesto al lado del 39, ¿está a la altura? Si no, arreglar **antes** de mostrarlo

---

## 11. Entregar

Mandar el archivo por el chat con:
- **Título**: `¿Qué pasaría si …? 😳` o `Los 5 niveles de …`. Menos de 60 letras, un emoji.
- **Descripción**: dos líneas que den intriga, qué es real y qué inventado, fuentes, y al final `#historia #curiosidades #shorts`
- **Hora**: 17:00 de Argentina, un solo video por día.

Hablarle corto, con voseo y sin palabras técnicas. Decir con honestidad lo que no se pudo comprobar. Si no le gusta, no defender el video: preguntarse qué quería sentir y proponer otra versión.

---

## 12. Errores que ya pasaron

| Qué se ve | Por qué | Arreglo |
|---|---|---|
| "palabra X no está" y la palabra está | El dibujo no compiló y quedó el anterior | Ver el error con el comando de 8.4 |
| Un cambio no aparece | No se volvió a armar | `bash armar.sh` |
| No sale ningún cuadro | Falta `a.html` | Copiarlo de `nivel/` |
| `nan` o `init is not defined` | `voz.wav` está en silencio o vacío | Rehacerlo con `prov.py` o con la voz real |
| El render se corta al principio | Un sonido no existe o está mal escrito | Probar `mix.py` antes |
| `'palabra#1'` no anda en `mkcues.py` | Ahí se escribe distinto | `W('id','palabra',1)` |
| Python falla sin motivo | Un archivo propio se llama como uno de Python (`re.py`) | Cambiarle el nombre |
| `nubP` rompe el plano | Necesita una función como cuarto dato | Usar `nubO` |
| ffmpeg rechaza `-ss .2` | Le falta el cero | `-ss 0.2` |
| La espera de un proceso no termina nunca | `pgrep` se encuentra a sí mismo | `kill -0 NÚMERO` |
| Falta `numpy` al armar | Otro Python | Usar `/usr/bin/python3` |
| No deja subir al repositorio | Hay cambios más nuevos | `git pull --rebase` y subir de nuevo |
| El chat se llena y se corta | Se imprimieron archivos enormes | Cortar siempre: `cut -c1-150`, `head -15`; imágenes de a una |

---

## 13. Nunca

- Publicar, programar, responder comentarios, pagar o borrar algo sin su OK.
- Bajar la calidad para terminar antes.
- Cambiar la fantasía que pidió por un drama genérico.
- Dibujar al protagonista como un juguete.
- Inventar un dato y presentarlo como real.
- Copiar personajes con dueño, o la voz de una persona.
- Pedir claves o códigos por el chat.
