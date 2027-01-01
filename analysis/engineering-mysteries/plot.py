"""Compare eight weekly examples with the other listed posts, on a log scale."""
from analyze import read, ROOT
from math import log10

rows = read('weekly-comparison.csv')
topics = ['Dam to electricity', 'Pilot sleeping quarters', 'Space station leak', 'Warship evolution',
          'Duct tape vs. dam leak', 'Lifting a house', 'Double-decker bus', 'Bottle projector']
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="696" viewBox="0 0 1100 696" role="img">',
       '<title>Views of eight selected Shorts versus other uploads on the same channels</title>',
       '<rect width="1100" height="696" rx="14" fill="#0e2030"/>',
       '<g font-family="Segoe UI,Arial,sans-serif" fill="#f0f6ff">']
teal, gold, gray = '#65decb', '#ffce69', '#bbcfdf'


def label(x,y,txt,sz=17,clr=gray,weight=400,align='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{clr}" font-weight="{weight}" text-anchor="{align}">{txt}</text>')


def x(views):
    return round(309+(log10(float(views))-3.6)*134,2)


def dot(cx,cy,color):
    svg.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{color}"/>')


label(42,52,'How far did each Short travel beyond its channel?',32,'white',700)
label(42,86,'YouTube public views on January 1, 2027   /   Eight engineering picks from the usecos weekly top 20',19)
dot(50,130,teal)
label(70,136,'Median of 3–11 other uploads',18,teal)
dot(400,130,gold)
label(420,136,'Selected Short',18,gold)
label(1055,136,'Multiple of median',17,gray,600,'end')
for power,caption in [(4,'10K'),(5,'100K'),(6,'1M'),(7,'10M')]:
    xx=x(10**power)
    svg.append(f'<path d="M{xx},185 V584" stroke="#375268" stroke-width="1.4"/>')
    label(xx,176,caption,16,gray,400,'middle')
for i,(r,topic) in enumerate(zip(rows,topics)):
    y=212+49*i
    a,b=x(r['other_median']),x(r['views'])
    label(41,y+6,'#'+r['rank'],17,gray,600)
    label(92,y+6,topic,18,'white',600)
    svg.append(f'<path d="M{a},{y} H{b}" stroke="#789aac" stroke-width="3"/>')
    dot(a,y,teal)
    dot(b,y,gold)
    label(b+14,y+6,f"{int(r['views'])/1e6:.1f}M",17,gold,600)
    label(1053,y+6,f"{float(r['ratio']):,.1f}×",18,'white',700,'end')
label(42,624,'Each grid step is 10×. Ranks are from December 31. View counts were refreshed afterward.',17)
label(42,655,'These examples were selected for high views. Upload ages differ. The multiples cannot forecast a new post.',17)
(ROOT/'outliers.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf8')
