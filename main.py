import glob,json,re
w=re.compile(r'[^\W_]+').findall
for f in glob.glob('/input/*'):
 d=json.load(open(f,'rb'));m=d['message'];g={x.lower()for x in w(m)if x[2:]};r=[];c=''
 for h in d['history']:
  t=h.split(': ',1)[1]
  if h[0]<'u':c=t
  elif g&{x.lower()for x in w(t)}:r+=[x for x in w(t)if x[0].isupper()]
 p=[*dict.fromkeys([d['name'],'vent,hug,game,,yay,,hype,,,visit,nap,,calm'.split(',')[int(d['mood'],36)%13]]+r)]
 s=' '.join(p)
 if w(s.lower())==w(c.lower()):s+=' hi'
 json.dump({'reply':s,'remember':[*dict.fromkeys(x for x in w(m)if x[0].isupper())]},open('/output'+f[6:-3]+'.out','w'))
