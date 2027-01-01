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
