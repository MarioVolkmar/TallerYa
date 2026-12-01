import json,sys
d=json.load(open(sys.argv[1],encoding='utf8'))
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,p+'.'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'.'+str(i))
    elif isinstance(o,str) and len(o)>3: print(p[1:],'=',o)
w(d,'')
