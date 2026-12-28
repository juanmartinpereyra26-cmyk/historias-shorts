const V=o=>({n:'vos',...o});
const SH=[
['hook',0,1,(t,d,p)=>{COL=0;scene('dorm',{p:[0,1.7,-1.2],l:[0,1.9,-9]},t,[V({x:-.2,z:-5,e:'wide'})])}],
['calle',0,1,(t,d,p)=>{COL=0;scene('via',{p:[0,1.7,0],l:[0,2.1,-9]},t,[V({x:-.7,z:-5}),{n:'ro1',x:.9,z:-6.5},{n:'ro2',x:-1.6,z:-8}])}],
['explota',0,1,(t,d,p)=>{COL=.9;scene('via',{p:[0,1.6,0],l:[0,3.4,-9]},t,[V({x:0,z:-5}),{n:'pan',x:1.3,z:-6}])}],
['nube',0,1,(t,d,p)=>{COL=1;PIE=0;scene('oscu',{p:[0,1.7,0],l:[0,2.6,-9]},t,[{n:'voa',x:-.7,z:-5},{n:'r1a',x:.9,z:-6}]);lapi()}],
['horas',0,1,(t,d,p)=>{COL=1;PIE=1.1;scene('oscu',{p:[0,2.9,0],l:[0,3,-9]},t,[{n:'voa',x:0,z:-5,y:1.15}])}],
['techos',0,1,(t,d,p)=>{CAE=p;COL=1;scene('int',{p:[0,1.7,-1],l:[0,2,-9]},t,[V({x:-1,z:-5})]);CAE=0}],
['elige',0,1,(t,d,p)=>{PIE=.1;scene('puerta',{p:[0,1.7,-.5],l:[0,2.2,-9]},t,[{n:'voa',x:0,z:-5},{n:'p1a',x:1,z:-7}]);lapi(.8)}],
['peor',0,1,(t,d,p)=>{COL=1;PIE=1.1;SUR=p;scene('alba',{p:[0,2.9,0],l:[0,3.2,-9]},t,[{n:'voc',x:0,z:-5,y:1.15}])}],
['ceniza',0,1,(t,d,p)=>{COL=.95;scene('lejosn',{p:[0,6,4],l:[0,7,-40]},t,[])}],
['forma',0,1,(t,d,p)=>{COL=1;scene('lejos',{p:[0,6,4],l:[0,7,-40]},t,[])}],
['yeso',0,1,(t,d,p)=>{corteS(t,p)}],
['fin',0,1,(t,d,p)=>{scene('excav',{p:[0,1.7,0],l:[0,2.1,-9]},t,[{n:'arq',x:.9,z:-5.5},V({x:-.8,z:-5})]);at(540,1500,()=>figa(),0,.8)}]];
