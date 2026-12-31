import sys,rig
from playwright.sync_api import sync_playwright
from pathlib import Path
FONT='file://'+str(Path(__file__).resolve().parents[1]/'character/baloo.ttf')
def page_html(): return f'<meta charset=utf8><style>@font-face{{font-family:B;src:url({FONT});font-weight:400 800}}body{{margin:0;background:#000}}text{{font-family:B}}</style><svg id="v" width="1080" height="1920" stroke-linecap="round" stroke-linejoin="round"></svg>'
def shot(svgs,sizes):
    open('/tmp/reel/p.html','w').write(page_html())
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file:///tmp/reel/p.html')
        for i,(s,vb) in enumerate(zip(svgs,sizes)):
            pg.evaluate('([s,v])=>{const e=document.getElementById("v");e.setAttribute("viewBox",v);e.innerHTML=s;return document.fonts.ready.then(()=>1)}',[s,vb]); pg.wait_for_timeout(150); pg.screenshot(path=f'/tmp/reel/still{i}.png')
import glob
EXE=(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')+[None])[0]
