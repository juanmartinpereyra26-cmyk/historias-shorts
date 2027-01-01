import json,re
T={q['id']:[re.sub(r'\W','',x[0].lower()) for x in q['w']] for q in json.load(open('tl.json'))}
for l,w in sorted(set(re.findall(r"W\('(\w+)','([^']+)'\)",open('mkcues.py').read()))):
    b,_,n=w.partition('#')
    if T[l].count(b)<=int(n or 0):print(l,w,T[l])
