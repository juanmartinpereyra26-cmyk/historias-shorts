# El secuestrador que salto del avion (D. B. Cooper, 24/11/1971, vuelo 305, Estados Unidos)
# Real: la nota guardada sin leer creyendo que era un telefono, rescate de 200.000 dolares y 4 paracaidas, pasajeros liberados que creian en una falla mecanica, segundo despegue rumbo a Mexico,
#   escalera trasera abierta en vuelo, noche, lluvia y zapatos de vestir (agente Larry Carr, FBI), algo atado a la cintura (Tina Mucklow), FBI cerro en 2016, 5.800 dolares hallados por un nino en 1980 a orillas del Columbia
#   (fbi.gov/history, wikipedia D. B. Cooper, history.com, rollingstone.com, historylink.org)
# Interpretacion: lo de los 4 paracaidas y el rehen. Paracaidas de practica cosido: fuentes secundarias (citizensleuths, howstuffworks).
# Inventado: caras, gestos, dialogos de fondo, el final en otro avion. Nadie sabe quien era ni si sobrevivio.
T=[
('hook','Le pasas una nota a la azafata. Ella la guarda: cree que es tu teléfono. Pero la nota dice... tengo una bomba.'),
('pide','Pides una fortuna. Y cuatro paracaídas.'),
('truco','¿Por qué cuatro? Para que crean que saltarás con rehenes... y nadie se atreva a darte uno roto.'),
('baja','Aterrizan y te traen todo. Los pasajeros bajan tranquilos: creen que fue una falla.'),
('vuela','Y tú ordenas... ¡despegar otra vez!'),
('solo','Encierras a la tripulación. Te atas el dinero al cuerpo. Y abres la escalera de la cola... ¡en pleno vuelo!'),
('salto','Es de noche. Llueve. Y llevas zapatos de oficina. Saltas.'),
('giro','Pero uno de tus paracaídas era de práctica. Estaba cosido: jamás se iba a abrir.'),
('busca','Te buscan cuarenta y cinco años. Y solo aparece un fajo de billetes... que un niño encuentra junto a un río.'),
('fin','¿Moriste esa noche? Nadie lo sabe. Quizás hoy, en otro avión...'),
]
G=[(i,'k_'+i,t,None,0.28) for i,t in T]
