import json,re
src=open('gfull.py').read()
ns={}; exec(src,ns)
S,C=ns['S'],ns['C']
bg={};
for k in S:
    m=re.search(r'<svg class="bg".*?</svg>',S[k],re.S).group(0)
    bg[k]=m
pics={}
for q in C:
    for i in '12': pics[q['i']+i]=ns['frame'](q['i']+i,q['c'],q['d'],'x').replace('left:84px;top:330px','left:0;top:0')
notes={k:re.search(r'<aside>(.*?)</aside>',v,re.S).group(1) for k,v in S.items()}
json.dump(dict(bg=bg,pics=pics,notes=notes,C=C),open('cv/d.json','w'),ensure_ascii=False)
