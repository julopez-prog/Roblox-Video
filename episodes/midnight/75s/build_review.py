"""Build the portable script, study and source browser with Python and markdown2."""

from pathlib import Path
from html import escape
import csv
import re

from markdown2 import markdown

here = Path(__file__).resolve().parent
repo = here.parents[2]
study = repo / "analysis" / "town70"
address = "https://github.com/julopez-prog/Roblox-Video/blob/main/"


def render(text, directory):
    html = str(markdown(text, extras=["tables"]))

    def href(match):
        link = match.group(1)
        if link.startswith("https://"):
            return match[0]
        file = (directory / link).resolve()
        if file.is_dir():
            file = file / "README.md"
        assert file.is_file(), file
        return 'href="' + address + file.relative_to(repo).as_posix() + '"'

    return (
        re.sub(r'href="([^"]+)"', href, html)
        .replace("<table>", '<div class="scroller"><table>')
        .replace("</table>", "</table></div>")
    )


def md(file):
    return render(file.read_text(encoding="utf8"), file.parent)


def csvrows(file):
    with file.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


plan = csvrows(here / "beat-plan.csv")
source = (here / "SCRIPT.md").read_text(encoding="utf8")
body, notes = source.split("## Direction for review")
beats = body.split("\n### ")[1:]
assert len(beats) == len(plan) == 19
clock = 0
chapters = []
for i, (beat, row) in enumerate(zip(beats, plan), 1):
    assert int(row["in_frame"]) == clock
    clock = int(row["out_frame_exclusive"])
    stamp, text = beat.split("\n", 1)
    utterances = re.findall("“(.*?)”", text)
    assert sum(len(x.split()) for x in utterances) == int(row["words"])
    assert abs(float(stamp.split("–")[1].split(" ")[0]) * 30 - clock) < 0.001
    content = render(text.strip(), here)
    cls = "beat reveal" if i == 9 else "beat"
    chapters.append(
        f'<article id="beat{i}" class="{cls}"><header><span>{stamp}</span><b>{escape(row["action"])}</b></header><div>{content}</div></article>'
    )
assert clock == 2250 and sum(int(r["words"]) for r in plan) == 214
assert [
    sum(int(r[f"target_{name}_frames"]) for r in plan) for name in ["group", "close"]
] == [990, 293]
links = []
for r in csvrows(study / "posts.csv"):
    h = r["group"] == "H"
    key = "Higher" if h else "Lower"
    who = escape(r["handle"])
    cells = [
        f'{int(r["pair"]):02d}',
        f'<span class="{r["group"]}">{key}</span>',
        f'<a href="{escape(r["tiktok"])}" target="_blank" rel="noreferrer">@{who}</a>',
        escape(r["subject"].replace("-", " ")),
        f'{int(r["likes"]):,}',
        f'{int(r["views"]):,}',
        f'{float(r["seconds"]):.1f}',
        f'{float(r["cpm"]):.1f}',
        f'{float(r["group_pct"]):.0f}%',
        f'{float(r["shares_per_1000"]):.2f}',
        f'<a href="{escape(r["index"])}" target="_blank" rel="noreferrer">Index</a>',
    ]
    links.append(
        f'<tr data-g="{r["group"]}"><td>' + "</td><td>".join(cells) + "</td></tr>"
    )

assert len(links) == 70
page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Watch the Clock | Script review</title>
<style>
*{box-sizing:border-box}html{scroll-padding-top:76px}body{margin:0;color:#172039;background:#faf9f5;font:17px/1.57 "Segoe UI",Arial,sans-serif}
main,.bar,.mast{max-width:1000px;margin:auto;padding:0 27px}a{color:#214abd;text-underline-offset:3px}
nav{position:sticky;top:0;background:#101934;color:white;z-index:10}.bar{display:flex;gap:25px;overflow:auto;white-space:nowrap;align-items:center;height:58px;font-weight:650;font-size:14px}
nav a{color:white;text-decoration:none}nav a:hover,nav a:focus{color:#ffcf42;text-decoration:underline}
nav b{color:#ffcf42;margin-right:auto;letter-spacing:2px}.hero{background:#273fb0;color:white}.mast{display:flex;justify-content:space-between;align-items:center;padding-block:43px}.mast svg{width:21%;max-width:174px}
.mast small,article span,.badge,article p strong{font-size:13px;font-weight:800;letter-spacing:1px;font-variant-numeric:tabular-nums}
.mast small{color:#ffdb5d}.mast h1{font-size:clamp(32px,6vw,66px);line-height:1.04;letter-spacing:-2px;margin:10px 0 18px}.mast p{margin:0}
section{margin:48px 0 66px}h1,h2,h3{line-height:1.15;letter-spacing:-.6px}h1{font-size:36px}h2{margin-top:40px;font-size:27px}h3{margin-top:33px}
#script{margin-top:24px}.controls{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:15px 0 26px}
button,input,select{font:inherit;font-size:15px;border:1px solid #aeb3bc;background:#fff;color:#142347;border-radius:6px;padding:9px 13px}
button{cursor:pointer;font-weight:650}button[aria-pressed=true]{background:#172039;color:white}.controls a{font-weight:600;font-size:15px}.badge{padding:4px 9px;background:#ffda56}
article{display:grid;grid-template-columns:205px 1fr;border-top:1px solid #c9cdda;gap:10px;padding:25px 0;break-inside:avoid}
article header{display:grid;align-content:start;gap:3px}article span{color:#3654af}article header b{line-height:1.25}
article p{margin:0 0 9px;font-weight:550;font-size:19px;line-height:1.45}article p strong{color:#2442a2;margin-right:6px}
article p:has(em){font-size:16px;font-weight:400;color:#53607b;margin:14px 0 0}em{font-style:normal}.dialogue article p:has(em){display:none}
.reveal{border-top:4px solid #b92b39}.reveal header span,.reveal p strong{color:#af1b2d}
#cast,#study,#sources,#methods{padding-top:12px;border-top:4px solid #253d96}
#cast h3:nth-of-type(-n+6){border-left:10px solid #2858db;padding-left:14px}
#cast h3:nth-of-type(2){border-color:#f47d22}#cast h3:nth-of-type(3){border-color:#f5c21e}#cast h3:nth-of-type(4){border-color:#399457}#cast h3:nth-of-type(5){border-color:#7647bf}#cast h3:nth-of-type(6){border-color:#b41f30}
.scroller{overflow:auto;margin:20px 0}table{border-collapse:collapse;width:100%;background:white;text-align:left;font-size:15px;line-height:1.4;font-variant-numeric:tabular-nums}
th,td{padding:11px 13px;min-width:105px;border-bottom:1px solid #d5daea}th{color:#fff;background:#1c2b57;text-align:left!important}tr:nth-child(even){background:#eef2fa}
#sources th,#sources td{min-width:0;white-space:nowrap;padding:9px}#sources .scroller{max-height:73vh}#sources thead{position:sticky;top:0}
.H{color:#0c735b}.L{color:#9a431e}.H,.L{font-weight:700}li{margin:10px 0}code{overflow-wrap:anywhere;font-size:.88em}pre{white-space:pre-wrap}
@media(max-width:650px){.mast svg{display:none}main,.bar,.mast{padding-inline:18px}.bar{gap:18px}.bar b{display:none}.mast{padding-block:28px}
article{display:block}article header{display:flex;gap:12px;align-items:center;margin-bottom:12px}article header b{font-size:15px}article p{font-size:18px}h1{font-size:29px}}
@media print{nav,button,.controls{display:none}.hero,.mast small{color:#111;background:white}section{break-before:page}#script{break-before:auto}article{padding:12px 0}article p,article p:has(em){font-size:11pt}body{font-size:11pt}#sources .scroller,.scroller{max-height:none;overflow:visible}th,td,#sources th,#sources td{padding:3px;min-width:0;white-space:normal;overflow-wrap:anywhere;font-size:7pt}th{color:black}tr{break-inside:avoid}}
</style>
<nav><div class="bar"><b>75 SEC</b><a href="#script">Screenplay</a><a href="#cast">Cast &amp; direction</a><a href="#study">Findings</a><a href="#sources">70 TikToks</a><a href="#methods">Methods</a></div></nav>
<div class="hero"><div class="mast"><div><small>IN THIS TOWN &nbsp; / &nbsp; SCRIPT FOR REVIEW</small><h1>Watch the Clock</h1><p>19 beats &nbsp; · &nbsp; 214 words &nbsp; · &nbsp; 75 seconds</p></div>
<svg viewBox="0 0 180 180" aria-hidden="true"><circle cx="90" cy="90" r="77" fill="#ffda56" stroke="#121d47" stroke-width="8"/><circle cx="90" cy="90" r="60" fill="#fff9ec" stroke="#18244d" stroke-width="10" stroke-dasharray="3.5 27.916"/><path d="M77 43L90 90V37" stroke="#15234a" stroke-width="8" stroke-linejoin="round" fill="none"/><path d="M91 90L138 109" stroke="#dc3443" stroke-width="5"/><circle cx="90" cy="90" r="7" fill="#18244d"/></svg></div></div>
<main><section id="script"><div class="controls"><button id="mode" aria-pressed="false">Dialogue only</button><a href="#beat9">Spider entrance · 33.00 s</a><a href="#beat18">Payoff · 67.10 s</a></div>"""
page += "".join(chapters) + "<h2>Timing notes</h2>" + render(notes, here) + "</section>"
page += '<section id="cast">' + md(here / "README.md") + "</section>"
page += '<section id="study">' + md(study / "README.md") + "</section>"
page += """<section id="sources"><h1>The 70 original posts</h1>
<p>Open a handle to see its TikTok. Pair numbers link two posts of similar age. “2+” counts pictures with at least two visible figures. Shares are per 1,000 views. Counts reflect the December 31 snapshot.</p>
<div class="controls"><input aria-label="Search sources" id="query" type="search" placeholder="Find account or subject"><select aria-label="Like band" id="band"><option value="">Both groups</option><option value="H">Higher likes</option><option value="L">Lower likes</option></select><strong id="count" aria-live="polite">70 posts</strong></div>
<div class="scroller"><table><thead><tr><th>Pair</th><th>Likes band</th><th>TikTok</th><th>Subject</th><th>Likes</th><th>Views</th><th>Sec</th><th>Cuts/min</th><th>2+</th><th>Shares/1k</th><th>Index</th></tr></thead><tbody>"""
page += "".join(links) + "</tbody></table></div></section>"
page += '<section id="methods">' + md(study / "METHODS.md") + "</section></main>"
page += """<script>
const byId = id=>document.getElementById(id);
byId('mode').onclick = function(){
 const active=byId('script').classList.toggle('dialogue');
 this.setAttribute('aria-pressed',String(active));
 this.textContent=active?'Show stage directions':'Dialogue only';
};
function filterRows(){
 const term=byId('query').value.trim().toLowerCase(), g=byId('band').value;
 let n=0;
 for (const row of document.querySelectorAll('#sources tbody tr')){
 row.hidden=!!((g && row.dataset.g!==g)||!row.textContent.toLowerCase().includes(term));
 if (!row.hidden) n++;
 }
 byId('count').textContent=n+(n===1?' post':' posts');
}
byId('query').oninput=byId('band').onchange=filterRows;
</script></html>"""
(here / "Review.html").write_text(page, encoding="utf8")
print(
    "Verified 75 s, 2250 frames, 19 beats, 214 words, group budget 990, close budget 293, 70 linked posts."
)
