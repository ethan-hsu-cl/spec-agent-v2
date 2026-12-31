# Opens each Home / AI Magic feature on the iPhone, records whether a Demo page appears, and goes back.
# Read-only: never generates, never ticks 「Don't show again」. Usage: demo_walk.py <run dir> list magic|home | walk magic|home <from> <to>
import base64,json,os,re,sys,time,urllib.request
U='http://127.0.0.1:8200'; R=sys.argv[1]; APP='com.cyberlink.ios.powerdirector'
def rq(m,p,b=None,t=40):
  r=urllib.request.Request(U+p,method=m,data=json.dumps(b).encode() if b is not None else None,headers={'Content-Type':'application/json'})
  return json.load(urllib.request.urlopen(r,timeout=t))
S='/session/'+rq('GET','/status')['sessionId']
def src(fast=False):
  import xml.etree.ElementTree as E
  x=rq('GET',S+'/source?format=xml&excluded_attributes=index,traits'+(',visible,accessible' if fast else ''))['value']
  return [e.attrib|{'t':e.tag[15:]} for e in E.fromstring(x).iter()]
def shown(label):
  v=rq('POST',S+'/elements',{'using':'predicate string','value':f"label == '{label}' AND visible == 1"})['value']
  return bool(v)
def vis(a): return [e for e in a if e.get('visible')=='true']
def tap(x,y): rq('POST',S+'/wda/tap',{'x':x,'y':y})
def box(e): return tuple(int(float(e[k])) for k in('x','y','width','height'))
def drag(a,b): rq('POST',S+'/wda/dragfromtoforduration',{'fromX':197,'fromY':a,'toX':197,'toY':b,'duration':0.1})
def shot(n): open(f'{R}/screenshots/{n}.png','wb').write(base64.b64decode(rq('GET',S+'/screenshot')['value']))
def tab(n):
  for e in vis(src()):
    if e.get('label')==n and box(e)[1]>740: x,y,w,h=box(e); tap(x+w//2,y+h//2); time.sleep(1.5); return True
def cells(a):
  o={}
  for e in a:
    n=e.get('name') or ''
    if e['t']=='Cell' and n.startswith('launcher.collectionViewCell'):
      X,Y,w,h=box(e); ti=next((q.get('label') for q in a if (q.get('name') or '').endswith('UILabel.itemTitle') and X-2<=box(q)[0]<=X+w and Y-2<=box(q)[1]<=Y+h),'')
      o[n]=(ti,X,Y,w,h)
  return o
def listing(kind):
  tab('AI Magic' if kind=='magic' else 'Home'); seen={}
  for _ in range(2 if kind=='magic' else 1): drag(250,740)
  last=None
  for i in range(14):
    a=src(); c={k:v for k,v in cells(a).items() if v[0]}
    heads=[e['label'] for e in vis(a) if 'eader' in (e.get('name') or '') and e.get('label')]
    for k,v in c.items(): seen.setdefault(k,v[0])
    if list(c.items())==last: break
    last=list(c.items())
    if kind=='home':
      rq('POST',S+'/wda/dragfromtoforduration',{'fromX':340,'fromY':490,'toX':40,'toY':490,'duration':0.1}); time.sleep(1.2)
      if i>=2: break
    else: drag(650,330); time.sleep(1)
  json.dump(seen,open(f'{R}/{kind}.json','w'),indent=1); print(len(seen)); [print(k.split('.')[-1],'|',v) for k,v in seen.items()]
def find(k,kind):
  for d in ((650,330),(330,650)) if kind=='magic' else ((340,40),(40,340)):
    for _ in range(9):
      c=cells(src(True)).get(k)
      if c and 100<c[2]+c[4]//3<720 and 0<=c[1]<370: return c
      if kind=='magic': drag(*d)
      else: rq('POST',S+'/wda/dragfromtoforduration',{'fromX':d[0],'fromY':490,'toX':d[1],'toY':490,'duration':0.1})
      time.sleep(.9)
BACK=re.compile(r'back|close|cancel|dismiss|btn_x|xmark',re.I)
def back(kind):
  for _ in range(4):
    if shown('Mine'): return True
    a=vis(src())
    b=[e for e in a if e['t']=='Button' and BACK.search((e.get('name') or '')+(e.get('label') or '')) and box(e)[1]<420 and 0<box(e)[2]<90]
    if not b: break
    x,y,w,h=box(sorted(b,key=lambda e:(box(e)[1],box(e)[0]))[0]); tap(x+w//2,y+h//2); time.sleep(1)
  rq('POST',S+'/wda/apps/terminate',{'bundleId':APP}); rq('POST',S+'/wda/apps/launch',{'bundleId':APP}); time.sleep(6)
  shot(f'relaunch-{int(time.time())}')
  tab('AI Magic' if kind=='magic' else 'Home'); return False
def walk(kind,a,b):
  tab('AI Magic' if kind=='magic' else 'Home')
  if kind=='home':
    for _ in range(3): drag(250,740)
  T=time.time(); L=list(json.load(open(f'{R}/{kind}.json')).items())[a:b]
  for i,(k,t) in enumerate(L,a):
    c=find(k,kind)
    if not c: print(i,t,'NOT FOUND',flush=True); continue
    tap(c[1]+c[3]//2,c[2]+c[4]//3); time.sleep(2); v=vis(src())
    if not any(e.get('name')=='shortcutDemo.UILabel.title' for e in v): time.sleep(2); v=vis(src())
    nn=[e for e in v if e['t']=='Button' and e.get('label')=='Not Now']
    if nn: x,y,w,h=box(nn[0]); tap(x+w//2,y+h//2); time.sleep(2); v=vis(src())
    demo=next((e.get('label') for e in v if e.get('name')=='shortcutDemo.UILabel.title'),None)
    tr=any(re.fullmatch('try it now',(e.get('label') or ''),re.I) for e in v)
    n=f'{kind}-{i:02d}-{k.split(".")[-1]}'; shot(n)
    tx=[e.get('label') for e in v if e['t'] in('StaticText','Button') and e.get('label')][:9]
    r={'i':i,'entry':t,'cell':k,'demo':demo,'try_it_now':tr,'texts':tx,'shot':n}; r['back_ok']=back(kind)
    open(f'{R}/{kind}-results.jsonl','a').write(json.dumps(r,ensure_ascii=False)+'\n'); print(i,t,'| demo:',demo,'| try:',tr,'|',tx[:6],'| back',r['back_ok'],f'{time.time()-T:.0f}s',flush=True)
if sys.argv[2]=='list': listing(sys.argv[3])
else: walk(sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
