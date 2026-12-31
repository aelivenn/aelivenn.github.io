import re
G={'chant':{'song','singing','dawn song','flight song','full song'},'appel':{'call'},'vol':{'flight call','nocturnal flight call','nocturnal flightcall','flightcall'},'alarme':{'alarm call','alarm','mobbing','mobbing call','alarm calls'},'petit':{'begging call','begging calls','begging'},'detresse':{'distress call','distress'},'parade':{'displaying','display','courtship','courtship song','courtship call','display flight','mating','copulation','mating call'},'tambour':{'drumming'},'bec':{'bill clapping','bill clattering','bill-clapping'},'ailes':{'wing beats','wingbeats','wing sounds','wing clapping'}}
INV={v:k for k,s in G.items() for v in s};NEUTRE={'hatchling or nestling','adult','male','female','juvenile','social call'}
def cat(b):
    p=[x.strip().lower() for x in re.split('[,;]',b or '') if x.strip()];p=[x for x in p if x not in NEUTRE or len(p)==1]
    s={INV.get(x) for x in p};return s.pop() if len(s)==1 and None not in s else None
