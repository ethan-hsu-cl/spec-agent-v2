# Checks the Home entries demo_walk.py does not cover: the big buttons and the AI-Powered Creation cards. Usage: demo_rest.py <run dir>
import sys; sys.argv_skip=sys.argv[2].split('|') if len(sys.argv)>2 else []
R0=sys.argv[1]; sys.argv=['x',R0,'none','x','0','0']; exec(open(R0+'/tools/demo_walk.py').read().split("if sys.argv[2]=='list'")[0])
T=time.time()
def check(n,x,y):
  tap(x,y); time.sleep(3); v=vis(src()); shot('rest-'+re.sub(r'\W+','_',n))
  d=next((e.get('label') for e in v if e.get('name')=='shortcutDemo.UILabel.title'),None)
  r={'entry':n,'demo':d,'texts':[e.get('label') for e in v if e['t'] in('StaticText','Button') and e.get('label')][:8]}; r['back_ok']=back('home')
  open(R+'/rest-results.jsonl','a').write(json.dumps(r,ensure_ascii=False)+'\n'); print(n,'| demo:',d,'|',r['texts'][:5],'|',r['back_ok'],f'{time.time()-T:.0f}s',flush=True)
tab('Home'); [drag(250,740) for _ in range(3)]; time.sleep(1)
for s,n in () if sys.argv_skip else ((2,'Video Edit by Chat (big)'),(3,'AI Video Enhance (big)')):
  e=next(e for e in src(True) if (e.get('name') or '').endswith(f'bigShortcutSlot{s}')); x,y,w,h=box(e); check(n,x+w//2,y+h//2)
done=set(sys.argv_skip)
for i in range(8):
  if time.time()-T>75: print('time'); break
  a=src(True); hd=[box(e)[1] for e in a if e.get('label')=='AI-Powered Creation']
  if not hd or not 160<hd[0]<480: drag(600,350); time.sleep(1); continue
  y0=hd[0]; c=[(e.get('label'),box(e)) for e in a if e['t']=='StaticText' and y0+60<box(e)[1]<y0+215 and e.get('label')]
  n=[q for q in c if q[0] not in done and q[1][0]>=0 and q[1][0]+q[1][2]<=393 and q[0]!='All']
  if n: done.add(n[0][0]); b=n[0][1]; check('card: '+n[0][0],b[0]+b[2]//2,y0+90)
  else:
    k=[q[0] for q in c]; rq('POST',S+'/wda/dragfromtoforduration',{'fromX':340,'fromY':y0+100,'toX':80,'toY':y0+100,'duration':0.1}); time.sleep(1)
    if k==[q for q in done if q in k]: print('cards seen',k)
print('done',done)
