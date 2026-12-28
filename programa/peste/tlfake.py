import json,re
exec(open('guion.py').read())
d=json.load(open('../pompe/tl.json'));print(json.dumps(d)[:300])
