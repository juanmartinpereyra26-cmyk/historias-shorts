# Los 5 niveles de un espía. Protagonista, esposa, hermano, vecino, amigo y escenas: INVENTADOS. Inspirado en la Stasi (Alemania comunista).
# Real: compromiso firmado y nombre falso de los informantes, uno cada 90 habitantes en 1989 (Archivo Federal alemán, bundesarchiv.de), cartas abiertas y micrófonos (bpb.de, bundesarchiv.de),
# toma de la sede y apertura de archivos (germanhistorydocs.org), Vera Lengsfeld y su marido informante (en.wikipedia.org/wiki/Vera_Lengsfeld, thedailybeast.com/the-spy-in-my-bed)
T=[
('hook','¡No abras la puerta! Ese hombre quiere convertirte en espía. Son cinco niveles. Y en el último... traicionas a quien más amas.'),
('casa','Vives con tu esposa, en un país de donde nadie puede salir. Tu hermano lo intentó. Y ahora... está preso.'),
('n1','Nivel uno: el informante. Firmas un papel y eliges un nombre falso. Solo tienes que escuchar a tu vecino.'),
('n1b','Una semana después, tu hermano vuelve a casa. ¡Y tu esposa te abraza!'),
('n1c','Pero una noche se llevan al vecino. Y su hija... te pregunta a ti dónde está.'),
('n2','Nivel dos: el cartero. ¡Abres cartas con vapor, las lees y las cierras! Nadie nota nada.'),
('n2b','Pero ya no puedes leer una carta de amor... sin buscar un culpable.'),
('n3','Nivel tres: el fantasma. Entras en casas vacías. Un micrófono en la lámpara. Otro en la pared.'),
('n3b','Escuchas besos, peleas, secretos. Y a tu mejor amigo... planeando escapar.'),
('n3c','Si callas, caes tú. Entonces hablas. Y él... desaparece.'),
('n4','Nivel cuatro: el jefe. ¡Ahora mandas tú! Auto, oficina, y tu propia red de espías.'),
('n4b','Tu esposa te sirve la cena. Y tú... revisas si hay un micrófono en el plato.'),
('n5','Nivel cinco: el traidor. Te dan una carpeta nueva. La abres. Y en la foto... está tu esposa.'),
('n5b','Puedes negarte. Pero conoces el precio. Y firmas.'),
('cae','Años después, el muro cae. ¡La gente abre los archivos! Y ella... pide el suyo.'),
('giro','Esto pasó de verdad, en la Alemania comunista. Una mujer abrió su carpeta para saber quién la espiaba. Era su marido.'),
('dato','Había un informante cada noventa personas. Ahora piensa... en toda la gente que conoces.'),
('fin','Mientras tanto, en otra casa, alguien golpea la puerta...'),
]
G=[(i,'k_'+i,t,None,0.28) for i,t in T]
