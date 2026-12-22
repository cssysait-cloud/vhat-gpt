import sys,re,glob,os,itertools,statistics,html
def txt(f):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<main.*?</main>',s,re.S); s=m.group(0) if m else s
    s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    s=html.unescape(re.sub(r'<[^>]+>',' ',s)).lower()
    return re.findall(r"\w+",s)
def sh(w,n=5): return {' '.join(w[i:i+n]) for i in range(len(w)-n+1)}
d=sys.argv[1]
pages={os.path.basename(os.path.dirname(f)):txt(f) for f in glob.glob(d+'/depannage-*/index.html')}
S={k:sh(v) for k,v in pages.items()}
sims=[];mx=(0,None)
for a,b in itertools.combinations(S,2):
    j=len(S[a]&S[b])/len(S[a]|S[b]); sims.append(j)
    if j>mx[0]: mx=(j,(a,b))
from collections import Counter
cnt=Counter(x for v in S.values() for x in v)
own={k:sum(1 for x in v if cnt[x]==1)/len(v) for k,v in S.items()}
print(f"pages {len(S)} médiane {statistics.median(sims):.0%} max {mx[0]:.0%} {mx[1]} texte propre médian {statistics.median(own.values()):.0%}")
for k in sys.argv[2:]:
    kk='depannage-'+k
    m=max(len(S[kk]&S[o])/len(S[kk]|S[o]) for o in S if o!=kk)
    print(f"  {k}: mots {len(pages[kk])} propre {own[kk]:.0%} sim max {m:.0%}")
