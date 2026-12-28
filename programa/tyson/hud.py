import json
T={x['id']:x for x in json.load(open('../tyson/tl.json'))}
W=lambda l,w:next(a for x,a,b in T[l]['w'] if x.lower().strip('¡!¿?.,:')==w)
S=lambda l:T[l]['s'];E=lambda l:T[l]['e']
# tramos en el ring: [ini,fin,[t,vos,tyson]...]
K=[[0,E('hook'),[[0,100,100],[.3,65,100]]],
 [S('uno'),E('uno'),[[S('uno'),100,100],[W('uno','ya')+.12,0,100]]],
 [S('dos'),E('dos'),[[S('dos'),100,100],[E('dos')-.12,0,100]]],
 [S('mal'),E('mal'),[[S('mal'),100,100],[W('mal','mal'),0,100]]],
 [S('quin'),E('quin'),[[S('quin'),100,100],[W('quin','pegas')+.3,100,80],[W('quin','otra')+.1,100,60],[W('quin','octavo'),80,55],[W('quin','tumba'),15,55]]],
 [S('diez'),E('diez'),[[S('diez'),15,55],[(W('diez','y')+E('diez'))/2,15,0]]]]
HITS=[.3,W('uno','ya')+.12,E('dos')-.12,W('mal','mal'),W('quin','pegas')+.3,W('quin','otra')+.1,W('quin','tumba'),(W('diez','y')+E('diez'))/2]
json.dump(dict(K=K,HITS=HITS,N=round(json.load(open('../tyson/tl.json'))[-1]['e']*30)),open('h.json','w'))
