import hashlib,os,sys
P,D=sys.argv[1],sys.argv[2]
def f(base,u):
    u=u.split('?')[0].lstrip('/')
    if u=='' or u.endswith('/'): u+='index.html'
    return os.path.join(base,u)
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest() if os.path.exists(p) else 'ABSENT'
same=0; out=[]
for l in open(P+'/MANIFEST.txt'):
    st,sha,u=l.split()[:3]
    ds=h(f(D,u))
    if ds==sha: same+=1
    else: out.append(f'DIFF {u} prod={sha[:12]} depot={ds[:12]}')
print('\n'.join(out)); print(f'identiques {same} / {same+len(out)}')
