import sys,re,json,subprocess,urllib.parse as u
def go(url):
    h=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36','-H','Accept-Language: es-MX,es;q=0.9','-b','CONSENT=YES+1',url],capture_output=True,text=True).stdout
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',h);return json.loads(m[1]) if m else print('sin datos',len(h),url)
def walk(o,k,out):
    if isinstance(o,dict):
        if k in o:out.append(o[k])
        for v in o.values():walk(v,k,out)
    elif isinstance(o,list):
        for v in o:walk(v,k,out)
    return out
for q in sys.argv[1:]:
    url=q if q.startswith('http') else 'https://www.youtube.com/results?hl=es&gl=MX&search_query='+u.quote(q)
    d=go(url);print('##',q)
    if not d:continue
    R=[]
    for s in walk(d,'shortsLockupViewModel',[]):
        a=s.get('accessibilityText','');m=re.search(r'(\d[\d.,]*)\s*(mil(?:lones)?(?: de)?|M|K)?\s*(?:millones|de)?\s*(?:de )?(?:vistas|visualizaciones|views)',a);n=0
        if m:
            x=m[1];k=m[2] or '';n=float(x.replace(',','.')) if k and not re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+',x) else float(re.sub(r'[.,]','',x))
            n*=1e6 if 'millon' in k or k=='M' else 1e3 if k in('mil','K','mil de') else 1
        R.append((n,a[:125]))
    for n,a in sorted(set(R),reverse=True)[:9]:print(int(n),'|',a)
    if not R:print('keys',list(d)[:6],[r.get('text') for r in walk(d,'alertRenderer',[])][:2])
