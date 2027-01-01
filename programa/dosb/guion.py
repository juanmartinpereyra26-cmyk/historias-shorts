# Las dos bombas (Tsutomu Yamaguchi, 1945). Fuentes: rnz.co.nz/news/top/569474, npr.org/2010/01/09/122394498, history.com/articles/the-man-who-survived-two-atomic-bombs, en.wikipedia.org/wiki/Tsutomu_Yamaguchi, mentalfloss.com/history/man-who-survived-hiroshima-and-nagasaki
T=[
('hook','¡Al piso! Sobrevives a la bomba atómica... y te subes al tren que va a la otra.'),
('sello','Hoy volvías a casa. Pero olvidaste tu sello... y regresas a buscarlo.'),
('avion','Miras al cielo. Un avión. Dos paracaídas. Y de golpe...'),
('flash','¡todo se vuelve blanco!'),
('oido','Silencio. Se te rompieron los tímpanos. Y te arde la piel.'),
('ciudad','Te levantas... y la ciudad ya no está.'),
('tren','Pero sale un tren. Y tú solo piensas en tu mujer y tu bebé.'),
('madre','Llegas tan vendado... que tu madre cree que eres un fantasma.'),
('trabajo','¿Y al tercer día? ¡Vas a trabajar! Y tú faltas por un resfrío.'),
('jefe','Le cuentas todo a tu jefe. Y no te cree. ¿Una sola bomba? ¿Una ciudad entera? ¡Imposible!'),
('otra','Y justo ahí... la ventana se pone blanca. Otra vez.'),
('nube','Y piensas: la nube... me siguió hasta aquí.'),
('escalera','Te salva una escalera de hormigón. Pero... ¿y tu familia? ¡Corre!'),
('vivos','¡Están vivos! ¿Sabes por qué? Habían salido a buscarte pomada para las quemaduras. Y se metieron en un túnel.'),
('giro','La primera bomba... los salvó de la segunda.'),
('real','Se llamaba Tsutomu Yamaguchi. Y vivió hasta los noventa y tres años.'),
('fin','¿La peor suerte del mundo... o la mejor? Porque aquella mañana, cuando miró al cielo...'),
]
G=[(i,'k_'+i,t,None,0.28) for i,t in T]
