# From the open editor, opens each AI Magic menu item, records whether a Demo page appears, and goes back. Generates nothing.
# Usage: demo_timeline.py <run dir> "<item>|<item>…"
import sys
R0,I=sys.argv[1],sys.argv[2].split('|'); sys.argv=['x',R0,'none','x','0','0']; exec(open(R0+'/tools/demo_walk.py').read().split("if sys.argv[2]=='list'")[0])
T=time.time(); norm=lambda s:' '.join((s or '').split())
def editor(a): return any(e.get('label')=='Export' for e in a)
def leave():
  for _ in range(6):
    a=vis(src())
    ad=[e for e in a if e.get('name')=='promotionAppVC.ExtendedTouchAreaButton.closeButton']
    if ad: x,y,w,h=box(ad[0]); tap(x+w//2,y+h//2); time.sleep(1); continue
    if editor(a) : return True
    nn=[e for e in a if e['t']=='Button' and e.get('label')=='Not Now']
    b=nn or sorted([e for e in a if e['t']=='Button' and BACK.search((e.get('name') or '')+(e.get('label') or '')) and box(e)[1]<420 and 0<=box(e)[0]<90 and box(e)[2]<90],key=lambda e:box(e)[1])
    if not b: return False
    x,y,w,h=box(b[0]); tap(x+w//2,y+h//2); time.sleep(1.2)
  return editor(vis(src()))
if not leave(): print('not in editor'); shot('tl-stuck'); sys.exit()
for it in I:
  if time.time()-T>75: print('time, next:',it); break
  def item():
    return [e for e in vis(src()) if (e.get('name') or '').startswith('MenuImageCell.UILabel') and norm(e.get('label'))==it]
  c=item()
  if not c:
    m=[e for e in vis(src()) if norm(e.get('label'))=='AI Magic' and box(e)[1]>740]
    if not m: rq('POST',S+'/wda/dragfromtoforduration',{'fromX':340,'fromY':780,'toX':60,'toY':780,'duration':0.1}); time.sleep(1); m=[e for e in vis(src()) if norm(e.get('label'))=='AI Magic' and box(e)[1]>740]
    x,y,w,h=box(m[0]); tap(x+w//2,y+h//2-10); time.sleep(1.2); c=item()
  if not c: print(it,'NOT FOUND'); continue
  x,y,w,h=box(c[0]); tap(x+w//2,y+h//2); time.sleep(3); v=vis(src()); shot('tl-'+re.sub(r'\W+','_',it))
  d=next((e.get('label') for e in v if e.get('name')=='shortcutDemo.UILabel.title'),None)
  r={'item':it,'demo':d,'texts':[norm(e.get('label')) for e in v if e['t'] in('StaticText','Button') and e.get('label')][:8]}; r['back']=leave()
  open(R+'/timeline-results.jsonl','a').write(json.dumps(r,ensure_ascii=False)+'\n'); print(it,'| demo:',d,'|',r['texts'][:6],'|',r['back'],f'{time.time()-T:.0f}s',flush=True)
  if not r['back']: break
