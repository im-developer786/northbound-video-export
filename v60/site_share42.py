import html
from playwright.sync_api import sync_playwright
import re,base64
R='/home/claude/northbound-sources/';t=open(R+'ep42/index.html').read()
svg=re.search(r'<svg class="cmp".*?</svg>',t,re.S)[0];T=re.search(r'<h1>(.*?)</h1>',t,re.S)[1]
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
H=f'''<style>@font-face{{font-family:Oswald;src:url(data:font/woff2;base64,{b(R+'assets/oswald.woff2')});font-weight:400 700}}@font-face{{font-family:LF;src:url(data:font/woff2;base64,{b(R+'assets/franklin.woff2')});font-weight:100 900}}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;position:relative;overflow:hidden;background:#081630}}
.t{{position:absolute;inset:0 0 auto;height:95px;background:#07142c;border-bottom:3px solid #e6a11f;display:flex;align-items:center;padding-left:20px;gap:14px;z-index:2;color:#fff}}.t svg{{width:62px;height:72px}}.w{{font:700 31px Oswald;letter-spacing:1.5px;line-height:1.1}}.g{{font:700 12.5px LF;letter-spacing:1.2px;color:#4fc0b0;border-top:2px solid #e6a11f;margin-top:5px;padding-top:6px}}
.i{{position:absolute;left:0;right:0;top:95px;height:535px;background:url(data:image/png;base64,{b('/home/claude/nb42w/hero42.png')}) center 30%/1200px}}
.e{{position:absolute;left:34px;bottom:226px;background:#dc1f2c;border:3px solid #fff;color:#fff;font:600 19px Oswald;padding:9px 17px;z-index:3}}.h{{position:absolute;left:20px;width:1161px;bottom:72px;height:157px;background:#fff;display:flex;align-items:center;padding:0 18px;font:italic 700 48px/1.3 Oswald;color:#0a0f1d}}</style><div class=i></div><div class=t>{svg}<div><div class=w>NORTHBOUND</div><div class=g>GLOBAL CRISIS · POWER · IMPACT</div></div></div><div class=e>EPISODE 42</div><div class=h><span style="text-wrap:balance">{T}</span></div>'''
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1200,'height':630});g.set_content(H);g.wait_for_timeout(500);g.screenshot(path=R+'ep42/share.jpg',type='jpeg',quality=88)
