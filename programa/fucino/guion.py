# La batalla naval del lago Fucino (año 52, emperador Claudio). El espectador, su compañero, los gestos y abrazos: PUESTA EN ESCENA.
# Real: saludo "los que van a morir", respuesta "aut non" ("o no"), lo toman como perdón y no pelean; duda si matarlos a fuego y hierro; salta del trono y corre rengueando por la orilla,
# con amenazas y promesas; el tritón de plata que sale del lago por una máquina y toca la señal: Suetonio, Claudio 21. Balsas con guardias y catapultas, cerros llenos, 19.000 hombres, pelean con valor y los
# sobrevivientes son perdonados: Tácito, Anales 12.56. Resumen: nationalgeographic.com/history/history-magazine/article/roman-mock-naval-sea-battles-naumachia, en.wikipedia.org/wiki/Ave_Imperator,_morituri_te_salutant
# Ojo: la respuesta exacta cambia según el manuscrito ("aut non" o "avete vos"). La frase solo consta en este episodio (Suetonio y Dion Casio).
T=[
('hook','Te suben a un barco, te dan una espada y te avisan: hoy mueres, para divertir al emperador. Pero un chiste malísimo... lo arruina todo.'),
('regla','No eres soldado. Eres un condenado. Y la regla es simple: si no peleas, mueres. Y si peleas... también.'),
('gente','Los cerros están llenos, como un estadio. Y tú... eres el partido.'),
('agua','Miras el agua. ¿Y si saltas? Imposible. Hay soldados en balsas por toda la orilla. Y sus catapultas... te apuntan a ti.'),
('saludo','Entonces pasas frente al emperador. Y miles de voces gritan a la vez: ¡los que van a morir te saludan!'),
('chiste','Silencio. El emperador sonríe... y contesta: o no.'),
('duda','¿O no? ¿Cómo que... o no? ¡Los perdonó! Bajan las espadas, se abrazan... y nadie pelea.'),
('furia','Al emperador se le borra la sonrisa. Piensa en matarlos a todos. Con fuego.'),
('corre','Pero salta del trono y sale corriendo por la orilla, cojeando, a los gritos. ¡El hombre más poderoso del mundo... persiguiendo barcos!'),
('triton','Y entonces, del fondo del lago, una máquina levanta una estatua de plata. Y la estatua... toca la trompeta.'),
('pelea','Se acabó el chiste. Peleas. Y todos pelean con tanto valor... que a los que quedan vivos, los perdona de verdad.'),
('dato','Pasó hace casi dos mil años. Y esa frase que el cine le regala a los gladiadores... solo está registrada una vez: ese día.'),
('fin','Mándaselo a tu amigo, el de los chistes malos. Porque un día...'),
]
G=[(i,'k_'+i,t,None,0.28) for i,t in T]
