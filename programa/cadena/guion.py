# Los 5 niveles de la cadena de mando. Protagonista, Lucas, hijo, misión y cifras de bajas: INVENTADOS. No es ningún ejército ni guerra real.
# Real: escuadra de unos 9 con sargento, compañía de más de 100 con capitán, brigada de miles con coronel; los jefes escriben a las familias (AR 638-8 y usar.army.mil, casualty support);
# Stanislav Petrov, 26/9/1983: cinco misiles en pantalla, avisó falsa alarma (history.com, en.wikipedia.org/wiki/Stanislav_Petrov). Se discute cuán decisivo fue: por eso "quizás".
T=[
('hook','¡Al suelo! Un segundo más, y no lo cuentas. Bienvenido al ejército: cinco niveles. Y cuanto más subes... menos duermes.'),
('casa','Tienes dieciocho años. En tu casa falta dinero. Y tu madre, al despedirte... no te suelta la mano.'),
('n1','Nivel uno: el soldado. Botas nuevas, un casco, y una sola regla: obedecer.'),
('n1b','Te gritan, corres, te caes. Pero a tu lado está Lucas. ¡Y se ríe de todo!'),
('n1c','Primera misión. Una sola orden: avancen. Vuelves tú... y Lucas no.'),
('n2','Nivel dos: el sargento. ¡Ahora gritas tú! Nueve soldados te siguen a todas partes.'),
('n2b','Sabes el nombre de todos. Y a todos... les prometes que van a volver.'),
('n3','Nivel tres: el capitán. Más de cien personas esperan tu voz.'),
('n3b','Eliges el camino equivocado. Y esa noche... escribes cartas a once madres.'),
('n4','Nivel cuatro: el coronel. ¡Miles a tus órdenes! Ya no hay barro. Hay mapas, café y fichas.'),
('n4b','Mueves una ficha. Se apaga una luz. Y ya no sabes... cómo se llamaban.'),
('n5','Nivel cinco: el general. ¡Medallas, aviones, un país entero te saluda!'),
('n5b','Firmas la próxima orden sin mirar. Pero en la lista hay un apellido... el tuyo. Es tu hijo.'),
('giro','Una vez, alguien rompió la cadena. Un oficial soviético vio cinco misiles en su pantalla. Tenía que dar la alarma. Y dijo: es un error.'),
('dato','Tenía razón. No venía nada. Si obedecía sin pensar... quizás hoy no estarías aquí.'),
('fin','Mientras tanto, en un cuartel, otro chico se ata las botas. Y alguien grita...'),
]
G=[(i,'k_'+i,t,None,0.28) for i,t in T]
