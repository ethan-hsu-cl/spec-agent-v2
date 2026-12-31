# Scrolls Home to AI-Powered Creation and across its cards until 「Create with Veo3.1」 shows; opens nothing. Usage: find_veo.py <run dir>
import sys
R0=sys.argv[1]; sys.argv=['x',R0,'none','x','0','0']; exec(open(R0+'/tools/demo_walk.py').read().split("if sys.argv[2]=='list'")[0])
if not shown('Mine'): print('not on a tab page:',[e.get('label') for e in vis(src()) if e.get('label')][:8]); shot('veo-blocked'); sys.exit()
tab('Home'); [drag(250,740) for _ in range(3)]; time.sleep(1)
for i in range(12):
  a=src(True); hd=[box(e)[1] for e in a if e.get('label')=='AI-Powered Creation']
  if not hd or not 160<hd[0]<480: drag(600,350); time.sleep(1); continue
  y=hd[0]; c=[(e['label'],box(e)) for e in a if e['t']=='StaticText' and e.get('label') and y+60<box(e)[1]<y+215]; print(c)
  if any('Veo' in l and 0<=b[0] and b[0]+b[2]<=393 for l,b in c): shot('veo-card'); print('FOUND'); break
  rq('POST',S+'/wda/dragfromtoforduration',{'fromX':320,'fromY':y+100,'toX':120,'toY':y+100,'duration':0.1}); time.sleep(1)
