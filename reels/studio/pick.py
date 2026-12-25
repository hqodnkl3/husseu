"""يختار صفحات كتاب عشوائية بدون تكرار ويوازن بين الأبواب.
python3 pick.py <مجلد الكتاب> <عدد> [--take]   (--take يسجلها كمستعملة)
المجلد يحوي b1.pdf و b2.pdf، ولا يُرفع إلى المستودع."""
import sys,re,json,random,os,collections
import pymupdf
d,n=sys.argv[1],int(sys.argv[2]);idx=os.path.join(d,'pages.json');led=os.path.join(os.path.dirname(os.path.abspath(__file__)),'used_pages.json')
if not os.path.exists(idx):
    out=[]
    for b in('b1','b2'):
        ch=0
        for i,p in enumerate(pymupdf.open(f'{d}/{b}.pdf')):
            t=p.get_text();a=re.search(r'ARC-(\d\d)\.(\d\d)',t)
            if a: ch=int(a[1])
            v=[l['uri'] for l in p.get_links() if 'youtu' in l.get('uri','')]
            area=sum(abs(pymupdf.Rect(x['bbox'])) for x in p.get_image_info())/abs(p.rect)
            out.append(dict(book=b,i=i,ch=ch,code=a[0] if a else None,video=v[0] if v else None,draw=len(p.get_drawings()),img=round(area,2),chars=len(t)))
    json.dump(out,open(idx,'w'))
P=json.load(open(idx));used=set(json.load(open(led))) if os.path.exists(led) else set()
ok=[p for p in P if p['ch'] and f"{p['book']}:{p['i']}" not in used and (p['img']>.05 or p['draw']>60) and p['chars']>150]
cnt=collections.Counter(p['ch'] for p in P if f"{p['book']}:{p['i']}" in used);res=[]
while len(res)<n and ok:
    c=min({p['ch'] for p in ok},key=lambda c:(cnt[c],random.random()));p=random.choice([p for p in ok if p['ch']==c])
    res.append(p);ok.remove(p);cnt[c]+=1
if '--take' in sys.argv: json.dump(sorted(used|{f"{p['book']}:{p['i']}" for p in res}),open(led,'w'))
print('متبقي',len(ok),'من',len(P));[print(json.dumps(p,ensure_ascii=False)) for p in res]
