"""Plot this episode against the age-window posts. Pure SVG for the GitHub report."""
from analyze import *
def plot():
    g=age_peers
    w,h=1000,540
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">',
         '<title>Public likes per view and total views at approximately ten hours</title>',
         '<rect width="100%" height="100%" fill="#111b2a" rx="16"/>',
         '<g font-family="Segoe UI,Arial,sans-serif" fill="#f1f6ff">']
    def txt(x,y,s,size=16,col="#c0cfdf",align='start',weight=400):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{align}" font-weight="{weight}">{s}</text>')
    def line(x,y,u,v,col="#2c3c52",dashed=False):
        dash=' stroke-dasharray="5 5"' if dashed else ''
        out.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" stroke-width="1.4"{dash}/>')
    gold='#ffcf62'
    blue='#68dbed'
    txt(48,47,'Watch the Clock  /  Likes and reach',29,'#ffffff',weight=700)
    txt(48,79,f"{len(g)} other Roblox TikToks from {len(unique(g))} creators at 6–14 hours   •   Each dot represents one post",18)
    top=5*math.ceil((max(r['likes_pct'] for r in g+[target])+1)/5)
    left=math.floor(math.log10(min(r['views'] for r in g+[target])))
    right=math.ceil(math.log10(max(r['views'] for r in g+[target])))
    def x(v):return round(93+838*(math.log10(v)-left)/(right-left),2)
    def y(v):return round(443-303*v/top,2)
    txt(92,118,'LIKES / VIEWS',14,blue,weight=700)
    for i in range(0,top+1,5):
        line(93,y(i),931,y(i))
        txt(76,y(i)+5,str(i)+'%',16,align='end')
    for i in range(left,right+1):
        line(x(10**i),140,x(10**i),443)
        txt(x(10**i),470,f'{10**i:,}',16,align='middle')
    txt(512,513,'VIEWS   /   Each grid step is 10× as many views',16,align='middle')
    mx=x(median(r['views'] for r in g))
    my=y(median(r['likes_pct'] for r in g))
    line(mx,140,mx,443,'#9bacc2',True)
    line(93,my,931,my,'#9bacc2',True)
    txt(932,118,'Dashed lines show peer medians',15,align='end')
    for r in g:
        out.append(f'<circle cx="{x(r["views"])}" cy="{y(r["likes_pct"])}" r="5.5" fill="{blue}" fill-opacity=".77" stroke="#111b2a"/>')
    px,py=x(V),y(target['likes_pct'])
    out.append(f'<circle cx="{px}" cy="{py}" r="9" fill="{gold}" stroke="#fff" stroke-width="2"/>')
    txt(px,py-37,'Watch the Clock',17,gold,'middle',700)
    txt(px,py-16,f"{V} views · {target['likes_pct']:.2f}%",16,gold,'middle')
    (ROOT/'reach.svg').write_text('\n'.join(out+['</g></svg>']),encoding='utf8')
if __name__=='__main__':plot()
