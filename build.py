# 우주 버전(space.html)과 상세페이지를 만든다. 고친 뒤: python3 build.py
import re, os

def img(n, alt, eager=False):
    return f'<img src="img/{n}.jpg" alt="{alt}"' + ('' if eager else ' loading="lazy"') + ' draggable="false">'

def screen(imgs, nav=None, pad=0, side='top'):
    """화면 안은 흐르고, nav 그림은 제자리에 고정된다. pad = nav 높이 / 화면 너비(%)."""
    fix = f'<img class="fix {side}" src="img/{nav}.png" alt="">' if nav else ''
    style = f' style="padding-{side}:{pad}%"' if nav else ''
    return f'<div class="roll"{style}>{imgs}</div>{fix}'

FIXED = {'vortex': 5, 'burger': 6.67}  # 랜딩페이지 상단 고정 바 높이(%)

def monitor(n, alt):
    nav = 'nav_' + n if n in FIXED else None
    return f'<div class="monitor"><div class="screen">{screen(img("long_" + n, alt), nav, FIXED.get(n, 0))}</div><div class="neck"></div><div class="foot"></div></div>'

def flow(cls, title, items):
    """여러 개가 한 화면에 보이고, 스크롤하면 목록 전체가 옆으로 흐른다."""
    return (f'<div class="car flow {cls}" aria-label="{title}"><div class="pin"><h3>{title}</h3>'
            f'<div class="view"><div class="track">{items}</div></div></div></div>')

banners = ''.join(f'<figure>{img("banner_"+n, name+" banner")}<figcaption><b>{name}</b><span>{desc}</span></figcaption></figure>' for n, name, desc in [
    ('01','Tax Refund','Fintech service'), ('02','Snack Light','New snack launch'), ('13','Skin, in its quiet era','Skincare brand'),
    ('12','Run the Future','Sneaker release'), ('17','New Season','Fashion season opening'), ('16','Neon Nights','Festival lineup')])
posters = '<div class="posters">' + '<div class="empty">Coming soon</div>' * 4 + '</div>'

# (slug, 이름, 한 줄, 디자인 포인트 3개)
details = [
  ('dune','MODUL Dune Sofa','A modular sofa that fits the space you have',
   ['Introduces a modular sofa in deep green boucle on an oak frame.','Deep green, oak and generous spacing bring out the texture.','Opens with a sofa stuck at the door, then answers it with modules.']),
  ('orrin','ORRIN','Body lotion for the dry season',
   ['Introduces a body lotion scented with sandalwood and fig.','Warm beige and serif headlines set a calm mood.','Starts from dry skin and follows through to how it feels after.']),
  ('mac','Mac mini','A small desktop for a clear desk',
   ['Shows the size and uses of a palm-sized desktop computer.','Numbered callouts and handwritten notes on light gray point out features.','Shows a cluttered desk first, then the fix.']),
  ('matin','MATIN Muesli','A nutty start to the morning',
   ['Introduces muesli with whole oats, nuts, seeds and dried fruit.','Pale pink and red handwriting make a bright, friendly breakfast mood.','Opens by comparing it with a soggy bowl of cereal.'])]
# 상세페이지 쇼케이스: 설명 · 휴대폰(상품 고르기) · 고른 상세페이지 화면
tabs = ''.join(f'<button type="button" aria-pressed="{str(i == 1).lower()}" data-k="{i-1}"><em>{i:02d}</em>{img("m_"+s, n)}<span>{n}</span></button>' for i, (s, n, *_) in enumerate(details, 1))
texts = ''.join(f'<div class="pane"{"" if i == 1 else " hidden"}><h4>{n}</h4><p>{d}</p><p>{pts[1]} {pts[2]}</p><a class="btn" href="detail-{s}.html">View full page →</a></div>' for i, (s, n, d, pts) in enumerate(details, 1))
panels = ''.join(f'<div class="pane"{"" if i == 1 else " hidden"}><h4>{i:02d} {n}</h4><div class="shot roll"><a href="detail-{s}.html" draggable="false">{img("d_"+s, n+" product detail page")}</a></div></div>' for i, (s, n, *_) in enumerate(details, 1))
showcase = (f'<div class="show"><div class="show-text">{texts}</div>'
            f'<div class="phone show-phone"><div class="screen"><small>PRODUCT DETAIL</small><div class="picks">{tabs}</div></div></div>'
            f'<div class="show-panel"><small>SCREEN DETAIL</small>{panels}</div></div>')

# 프로젝트: (파일, 이름, 분류, 제목, 소개, 방향, 도구, 화면 구성, 주소, 대표색, 보조색들, 글꼴)
W = 'HTML · CSS · JavaScript'
apps = [
  ('dday','24dday','Mobile App','Every moving task, counted from one date','An app that keeps the schedule, money and quotes for a home move in one place, based on the final payment date.',
   'What to do now and how many days are left come first, on white with a single blue accent.',W,'Schedule · Money · Quotes','https://24ddayblue.vercel.app',
   '#3D5AFE',['#ECEFFF','#F2F4F6','#0B8A60','#191F28'],'Pretendard'),
  ('walk','Step Hero','Mobile App','Screen off while walking, and Pori grows','A walking safety app for children that rewards them for not looking at the screen on the move.',
   'A growing character and soft colors let children keep the habit without being scolded.','React Native · Expo','Child home · Parent home · Reward shop','https://stephero-demo.vercel.app',
   '#33407A',['#F7F4EE','#EFE9DF','#C9CEEC','#FFB627'],'System Font')]
webs = [
  ('auren','AUREN','Fashion Mall','A calm way to shop for clothes','A multi-category clothing store where categories, recommendations and new arrivals are easy to scan.',
   'Neutral colors and light type keep the product photos in front.',W,'Home · Categories · Recommendations','https://auren-shop-woad.vercel.app',
   '#111111',['#F3F2F0','#2D2D2D','#666666','#10226B'],'Jost'),
  ('furniture','STILLFORM','Furniture','Furniture shown with room to breathe','A furniture store where you can take your time with shape and material.',
   'Large type, wide margins and an almost colorless screen keep the eye on the furniture.',W,'Collection · Featured item · Categories','https://stillform-zeta.vercel.app',
   '#262626',['#F6F6F6','#FFFFFF','#6F6F6F','#B5B5B5'],'Inter Tight'),
  ('aurelune','AURELUNE','Hair Oil','An oil routine that starts at the scalp','A hair oil store that helps you pick by scalp and hair concern.',
   'Ivory and burgundy give it the feel of an elegant beauty brand.',W,'By concern · Routine · Best sellers','https://01aurelune.vercel.app',
   '#7B2737',['#EEE7DE','#F8F5F0','#FFFDF9','#2C2422'],'Arial')]

def case(i, p, app):
    n, name, kind, title, intro, direction, tools, screensinfo, url, main, pal, font = p
    if app:
        # (화면 그림들, 고정 nav, nav 높이 %, 위치)
        phones = ([(['long_app1'], 'nav_app1', 16, 'bottom'), (['long_app2'], 'nav_app2', 16, 'bottom')] if n == 'dday' else
                  [(['w2b','w3b','w4b'], 'nav_child', 26.67, 'top'), (['w6b','w7b','w8b'], 'nav_parent', 26.67, 'top')])
        device = '<div class="phones">' + ''.join('<div class="phone">'
                 + screen(''.join(img(x, f'{name} screen') for x in g), nav, pad, side) + '</div>' for g, nav, pad, side in phones) + '</div>'
    else:
        device = monitor(n, name + ' full page')
    sw = lambda c: f'<li><i style="background:{c}"></i>{c}</li>'
    return (f'<article class="case" style="--brand:{main}"><header><span class="no">{i:02d}</span><h3>{name}</h3><p>{kind}</p></header>'
            f'<div class="case-body"><a class="device" href="{url}" target="_blank" rel="noopener" aria-label="Open the live {name} page">{device}</a>'
            f'<div class="case-info"><h4>{title}</h4><p>{intro}</p><h5>Design Direction</h5><p>{direction}</p>'
            f'<dl><dt>Tools</dt><dd>{tools}</dd><dt>Screens</dt><dd>{screensinfo}</dd></dl><a class="btn" href="{url}" target="_blank" rel="noopener">Visit site ↗</a></div></div>'
            f'<div class="system"><div><h5>Main Color</h5><ul>{sw(main)}</ul></div><div><h5>Color Palette</h5><ul>{"".join(map(sw, pal))}</ul></div>'
            f'<div><h5>Typography</h5><strong>{font}</strong></div></div></article>')

cases = lambda items, app, start: ''.join(case(i, p, app) for i, p in enumerate(items, start))
lands = [
  ('vortex','VORTEX','Landing Page','A silhouette without borders: a 300-piece drop','A landing page announcing a limited eyewear capsule collection.',
   'Large product photos on a dark ground with a blue accent make it cinematic.',W,'Drop perks · Lineup · Comparison','https://theblueyoung.github.io/vortex/',
   '#3B82F6',['#09090B','#1A1A20','#A1A1AA','#F4F4F5'],'SUIT Variable'),
  ('burger','GGUK BURGER','Landing Page','Press it. That is the taste.','A landing page introducing a smash burger brand.',
   'A strong blue and yellow contrast with heavy type gives the shop a playful mood.',W,'Brand story · Menu · Build your own','https://theblueyoung.github.io/gguk_burger/',
   '#1C3FC4',['#0F2170','#F6C517','#F6EEDA','#C4341D'],'Black Han Sans')]
plays = '<div class="duo">' + ''.join(f'<article><a href="{url}" target="_blank" rel="noopener">{img(n, name)}</a><h4>{name}</h4><p>{desc}</p>'
        f'<a class="btn" href="{url}" target="_blank" rel="noopener">Visit site ↗</a></article>' for n, name, desc, url in [
    ('lego','Lego Room','A 3D room where you move the character yourself.','https://portfolio-lego.vercel.app'),
    ('bike','Bike Journey','A 3D journey by bike. Work in progress.','https://portfolio-bike-omega.vercel.app')]) + '</div>'

BODY = f'''
<section id="about" class="about" aria-label="Introduction">
  <div class="cols"><div><p class="say">I look for where people get stuck,<br>and put the smallest helpful motion there.</p>
  <p class="story">From research and wireframes to prototypes and final visuals, I design the whole flow. Each project gets its own color, type and motion, while the layout stays clear enough to use without explanation.</p></div>
  <dl><dt>Name</dt><dd>Yooyoung Jeon</dd><dt>Role</dt><dd>UI/UX Design · Web Design · Ad Visuals</dd><dt>Skills</dt><dd>Research &amp; Planning · Interaction &amp; Prototyping · Visual/UI · Inclusive design</dd></dl></div>
</section>
<section id="visual" class="visual"><h2>Visual Works</h2>
  {flow("banners", "Banner", banners)}
  <h3>Poster</h3>{posters}
</section>
<section id="project" class="project"><h2>Projects</h2>
  <h3 class="group">App</h3>{cases(apps, True, 1)}
  <h3 class="group">Web</h3>{cases(webs, False, 3)}
  <h3 class="group">Landing</h3>{cases(lands, False, 6)}
  <h3 class="group">Detail Page</h3>{showcase}
</section>
<section id="play" class="play"><h2>Playground</h2><p class="lead">3D experiments beyond the screen.</p>{plays}</section>
'''

NAV = '<nav><a class="logo" href="#top">YOOYOUNG JEON</a><ul>' + ''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in
    [('about','About'),('visual','Visual'),('project','Project'),('play','Playground'),('contact','Contact')]) + '</ul></nav>'
SWITCH = ''
EMAIL = 'yooyoungjeon.design@gmail.com'  # portfolio_space/lib/site.ts 의 값

BASE_CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{background:var(--bg);color:var(--ink);font:16px/1.65 var(--body);word-break:keep-all;overflow-x:clip;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%}button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
mark{background:#fff3b0;color:#141414;padding:0 4px}
nav{position:fixed;inset:0 0 auto;z-index:30;display:flex;justify-content:space-between;align-items:center;gap:16px;height:64px;padding:0 var(--pad);background:var(--nav);backdrop-filter:blur(12px);font-size:14px}
nav ul{display:flex;gap:clamp(14px,2.6vw,32px);list-style:none;overflow-x:auto;white-space:nowrap;scrollbar-width:none}.logo{white-space:nowrap;letter-spacing:.14em}
:root{--pad:clamp(20px,5vw,72px)}
section,footer{position:relative;padding:clamp(72px,10vw,136px) var(--pad)}
h2{font-family:var(--display);font-size:var(--h2);line-height:1.05;margin-bottom:56px;text-align:var(--align)}
h3{font-size:24px;margin:88px 0 24px;letter-spacing:-.01em}h2+h3,h2+.app{margin-top:0}h3 small{font-size:14px;font-weight:400;opacity:.6}
h4{font-family:var(--display);font-size:26px;line-height:1.25}
.lead{margin:-32px 0 48px;text-align:var(--align);opacity:.75}
.btn{display:inline-block;margin-top:20px;padding:10px 20px;border:1px solid currentColor;border-radius:99px;font-size:14px;transition:background-color .15s}
.btn:hover{background:color-mix(in srgb,currentColor 14%,transparent)}
.say{font-family:var(--display);font-size:clamp(24px,2.8vw,38px);line-height:1.4;letter-spacing:-.02em}.story{margin-top:24px;opacity:.75;max-width:32em}.cols{display:grid;grid-template-columns:1fr 1fr;gap:40px;max-width:1100px;margin:auto}
dl{display:grid;grid-template-columns:100px 1fr;gap:12px 16px;border-top:1px solid var(--line);padding-top:20px}dt{opacity:.6}
.car{max-width:1180px;margin:0 auto;min-height:100svh}
.pin{position:sticky;top:64px;height:calc(100svh - 64px);display:flex;flex-direction:column;justify-content:center;gap:20px;padding:20px 0;cursor:grab;user-select:none;touch-action:pan-y}
.pin.drag{cursor:grabbing}.pin>h3{margin:0}
.view{overflow:hidden;min-height:0;min-width:0}.track{display:flex;transition:transform .6s cubic-bezier(.22,1,.36,1)}
.flow .track{transition-duration:.25s;padding:4px 0;width:max-content}
.banners .track{display:grid;grid-auto-flow:column;grid-auto-columns:calc((min(1180px,100vw - 2 * var(--pad)) - 48px) / 3);gap:24px}.banners img{width:100%;border-radius:14px}
figcaption{display:flex;justify-content:space-between;gap:16px;margin-top:10px;font-size:14px}figcaption span{opacity:.6}
.posters{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;max-width:1180px;margin:auto}.empty{aspect-ratio:4/5;display:grid;place-items:center;border:1px dashed var(--line);border-radius:16px;opacity:.6}
.visual>h3{margin:88px auto 32px}.visual .pin>h3{margin:0;width:100%}
.car.banners{min-height:0}.banners .pin{height:auto;top:calc(50svh - 170px);padding:0}
h3.group,.visual h3{font-family:var(--display);font-size:clamp(28px,3.2vw,42px);font-weight:600;color:var(--accent);max-width:1180px;margin:120px auto 0;padding-top:20px;border-top:2px solid currentColor;text-align:left}
h2+h3.group{margin-top:0}h3.group+.case{padding-top:40px}
.case{max-width:1180px;margin:0 auto;padding:88px 0;border-bottom:1px solid var(--line)}
.case header{display:flex;align-items:baseline;gap:20px;margin-bottom:40px}.case header h3{margin:0;font-family:var(--display);font-size:clamp(22px,2.2vw,30px);line-height:1.2}.case header p,.case header .no{opacity:.6;font-size:14px}
.case-body{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:48px;align-items:center}.device{display:block;min-width:0}
.case-info h4{font-size:20px}.case-info p{margin-top:10px;opacity:.75}.case-info h5,.system h5{margin:28px 0 8px;font-size:14px;letter-spacing:.04em}
.case-info dl{grid-template-columns:72px 1fr;margin-top:24px;font-size:14px}
.system{display:grid;grid-template-columns:1fr 3fr 1.4fr;gap:32px;margin-top:40px}.system ul{display:flex;flex-wrap:wrap;gap:16px;list-style:none}
.system li{display:grid;justify-items:center;gap:8px;font-size:12px;font-variant-numeric:tabular-nums}.system i{width:56px;height:56px;border-radius:50%;box-shadow:inset 0 0 0 1px var(--line)}
.system strong{display:block;font-size:28px;line-height:56px}
.monitor{max-width:calc((100svh - 260px) * 1.55);margin:auto;width:100%}
.monitor .screen{position:relative;overflow:hidden;border:12px solid #1b1b1f;border-radius:18px;background:#000;aspect-ratio:16/10;box-shadow:0 0 0 1px #55555c}
.roll{height:100%;overflow-y:auto;scrollbar-width:none}.roll img{width:100%}
.fix{position:absolute;left:0;width:100%;pointer-events:none}.fix.top{top:0}.fix.bottom{bottom:0}
.monitor .neck{width:14%;height:44px;margin:auto;background:linear-gradient(#77777f,#b9b9c0)}
.monitor .foot{width:32%;height:10px;margin:auto;border-radius:10px 10px 3px 3px;background:#c4c4cb}
.phones{display:flex;gap:16px;justify-content:center}
.phone{flex:1;min-width:0;max-width:240px;aspect-ratio:9/19;position:relative;border:7px solid #16161a;border-radius:34px;background:#fff;overflow:hidden;box-shadow:0 0 0 1px #5a5a62}
.phone::before{content:"";position:absolute;top:8px;left:50%;translate:-50% 0;width:30%;height:16px;border-radius:20px;background:#16161a;z-index:1}
.show{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1.25fr);gap:40px;align-items:center;max-width:1180px;margin:40px auto 0}
.show-text h4{font-size:24px}.show-text p{margin-top:12px;opacity:.75}
.show-phone{flex:none;width:280px;max-width:100%;color:#141414}.show-phone .screen{height:100%;display:flex;flex-direction:column;justify-content:center;gap:16px;padding:40px 14px 16px;text-align:center}
.picks{display:grid;grid-template-columns:1fr 1fr;gap:14px 10px}.picks button{position:relative;display:grid;gap:4px;font-size:11px;color:#141414;padding:4px;border:2px solid transparent;border-radius:14px}
.picks button[aria-pressed="true"]{border-color:#141414}.picks img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:8px}
.picks em{position:absolute;top:-8px;left:-6px;width:24px;height:24px;display:grid;place-items:center;border-radius:50%;background:#141414;color:#fff;font:700 10px/1 var(--body);font-style:normal}
.show-panel{min-width:0;background:#fff;color:#141414;border:1px solid #ddd;border-radius:20px;padding:20px}.show small{font-size:11px;font-weight:700;letter-spacing:.16em;opacity:.6}.show-panel h4{margin:4px 0 12px;font-size:20px}
.shot{height:min(600px,70svh);border-radius:14px;background:#eee}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:32px;max-width:1180px;margin:auto}.duo img{width:100%;aspect-ratio:4/3;object-fit:cover;object-position:top;border-radius:20px}.duo h4{margin-top:20px}.duo p{opacity:.75}
.switch{position:fixed;left:16px;bottom:16px;z-index:40;display:flex;gap:4px;padding:4px;background:#fff;color:#141414;border:1px solid #ccc;border-radius:99px;font-size:13px}.switch a{padding:6px 14px;border-radius:99px}.switch a:hover{background:#eee}
footer{text-align:center}footer h2{text-align:center}
@media(max-width:900px){.posters{grid-template-columns:repeat(2,minmax(0,1fr))}.cols,.case-body,.system,.show,.duo{grid-template-columns:minmax(0,1fr)}.logo{display:none}
.monitor .screen{border-width:7px}.phones{gap:8px}.phone{border-width:4px;border-radius:20px}.case{padding:56px 0}.show-phone{margin:auto}.banners .track{grid-auto-columns:70vw}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
'''

JS = '''<script>
const cars=[...document.querySelectorAll('.car')].map(c=>{
  const pin=c.querySelector('.pin'), view=c.querySelector('.view'), track=c.querySelector('.track');
  const range=()=>c.offsetHeight-pin.offsetHeight;
  const update=()=>{
    const extra=Math.max(0,track.offsetWidth-view.clientWidth);
    c.style.height=(pin.offsetHeight+extra)+'px';
    const p=range()>0?Math.min(1,Math.max(0,((parseFloat(getComputedStyle(pin).top)||0)-c.getBoundingClientRect().top)/range())):0;
    track.style.transform=`translateX(${-extra*p}px)`;
  };
  // 옆으로 끌거나 트랙패드로 옆으로 밀면 그만큼 페이지를 내려 목록을 넘긴다
  const move=d=>scrollBy({top:d,behavior:'instant'});
  let x=null, moved=false;
  pin.addEventListener('pointerdown',e=>{moved=false;if(e.button===0&&!e.target.closest('button,.btn'))x=e.clientX});
  pin.addEventListener('pointermove',e=>{
    if(x===null) return;
    if(!moved){if(Math.abs(e.clientX-x)<6) return; moved=true; pin.setPointerCapture(e.pointerId); pin.classList.add('drag')}
    move(x-e.clientX); x=e.clientX;
  });
  ['pointerup','pointercancel','pointerleave'].forEach(t=>pin.addEventListener(t,()=>{x=null;pin.classList.remove('drag')}));
  pin.addEventListener('click',e=>{if(moved){e.preventDefault();moved=false}},true);
  pin.addEventListener('dragstart',e=>e.preventDefault());
  pin.addEventListener('wheel',e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){e.preventDefault();move(e.deltaX)}},{passive:false});
  return update;
});
const updateAll=()=>cars.forEach(f=>f());
addEventListener('scroll',updateAll,{passive:true}); addEventListener('resize',updateAll); addEventListener('load',updateAll); updateAll();
const show=document.querySelector('.show');
if(show) show.querySelectorAll('.picks button').forEach(b=>b.onclick=()=>{
  const k=+b.dataset.k;
  show.querySelectorAll('.picks button').forEach(o=>o.setAttribute('aria-pressed',o===b));
  show.querySelectorAll('.show-text,.show-panel').forEach(box=>box.querySelectorAll('.pane').forEach((p,i)=>{p.hidden=i!==k;const s=p.querySelector('.shot');if(s)s.scrollTop=0}));
});
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
  const rolls=[...document.querySelectorAll('.roll')].map(el=>({el,y:0,wait:0}));
  setInterval(()=>rolls.forEach(r=>{
    const el=r.el, box=el.getBoundingClientRect(), hold=el.closest('.device,.shot');
    if(!box.height||box.bottom<0||box.top>innerHeight) return;
    if(hold.matches(':hover,:focus-within')){r.y=el.scrollTop;return}
    const end=el.scrollHeight-el.clientHeight;
    if(end<1) return;
    if(r.y>=end){ if(++r.wait>60){r.wait=0;r.y=0;el.scrollTop=0} return }  // 끝에서 잠깐 쉬고 처음으로
    r.y=Math.min(end,r.y+1.5); el.scrollTop=r.y;
  }),30);
}
document.querySelectorAll('.car img').forEach(i=>i.addEventListener('load',updateAll));
</script>'''

def page(name, title, fonts, css, hero, extra='', foot='', body=None, nav=None):
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>{css}{BASE_CSS}</style></head>
<body id="top">{nav or NAV}{hero}{body or BODY}{foot}{SWITCH}{JS}{extra}</body></html>'''
    open(name, 'w').write(html)

# ---- 우주 (portfolio_space 의 모양) ----
space_hero = '''<header class="hero" id="sp"><div><small>INTERACTION DESIGNER <i>/</i> UX/UI DESIGNER</small><h1><span>Where Human&#8209;Centric</span><br><span>Design Meets AI</span><br><em>Experience</em></h1><p>I design intuitive, emotional and intelligent digital experiences — blending research, interaction and AI to create products people genuinely love to use.</p></div><a class="cue" href="#after-hero"><i></i>SCROLL TO EXPLORE</a></header><span id="after-hero"></span>'''
space_css = ''':root{--bg:#07061a;--ink:#fff;--accent:#c8b6ff;--line:rgba(200,182,255,.28);--nav:rgba(7,6,26,.55);--body:Inter,"Pretendard Variable",system-ui,sans-serif;--display:Sora,"Pretendard Variable",system-ui,sans-serif;--h2:clamp(34px,5vw,68px);--align:left}
h2{font-weight:300;letter-spacing:-.025em}footer h2{text-align:center}
.visual,.landing{background:radial-gradient(60% 40% at 85% 10%,rgba(169,155,255,.16),transparent),radial-gradient(50% 35% at 5% 70%,rgba(244,185,227,.1),transparent),#0c0a2a}
.hero{position:relative;height:100svh;min-height:600px;display:flex;align-items:center;padding:64px var(--pad) 0;background:url(img/hero-base.jpg) center/cover}
.hero::before{content:"";position:absolute;inset:0;z-index:1;background:radial-gradient(ellipse 62% 78% at 8% 56%,rgba(9,7,32,.66),rgba(9,7,32,.42) 32%,rgba(9,7,32,.16) 58%,transparent 78%),linear-gradient(transparent 85%,var(--bg))}
.hero::after{content:"";position:absolute;inset:0;background:url(img/hero-reveal-day.jpg) center/cover;opacity:0;transition:opacity .5s;-webkit-mask-image:radial-gradient(circle 260px at var(--x,-999px) var(--y,-999px),#000 45%,rgba(0,0,0,.75) 62%,rgba(0,0,0,.3) 80%,transparent 100%);mask-image:radial-gradient(circle 260px at var(--x,-999px) var(--y,-999px),#000 45%,rgba(0,0,0,.75) 62%,rgba(0,0,0,.3) 80%,transparent 100%)}
.hero.on::after{opacity:1}.hero>div,.cue{position:relative;z-index:2;text-shadow:0 2px 24px rgba(0,0,0,.7)}
.hero small{letter-spacing:.3em;font-size:12px}.hero small i{font-style:normal;color:var(--accent);margin:0 6px}
.hero h1{font-family:var(--display);font-weight:300;font-size:clamp(30px,3.2vw,56px);line-height:1.08;letter-spacing:-.025em;margin:24px 0 28px}.hero h1 span{white-space:nowrap}
.hero p{max-width:min(440px,34vw);color:rgba(255,255,255,.78)}
.hero em{font-style:normal;background:linear-gradient(90deg,#c8b6ff,#f4b9e3);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero .cue{position:absolute;left:var(--pad);bottom:88px;display:flex;align-items:center;gap:16px;font-size:11px;letter-spacing:.34em}.cue i{width:1px;height:48px;background:linear-gradient(transparent,var(--accent),transparent)}
@media(max-width:700px){.hero p{max-width:100%}}
.phone{box-shadow:0 40px 90px -40px #000,0 0 0 1px var(--line)}
.phone{transition:transform .35s cubic-bezier(.22,1,.36,1)}.phone:hover{transform:translateY(-10px)}
.monitor{filter:drop-shadow(0 30px 60px rgba(169,155,255,.22))}
.reveal{opacity:0;transform:translateY(36px)}.reveal.in{opacity:1;transform:none;transition:opacity 1s,transform 1s cubic-bezier(.22,1,.36,1)}
'''
space_js = '''<script>
const sp=document.getElementById('sp');
sp.addEventListener('pointermove',e=>{const r=sp.getBoundingClientRect();sp.style.setProperty('--x',e.clientX-r.left+'px');sp.style.setProperty('--y',e.clientY-r.top+'px');sp.classList.add('on')});
sp.addEventListener('pointerleave',()=>sp.classList.remove('on'));
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}));
  document.querySelectorAll('section h2,section>h3,.case header').forEach(el=>{el.classList.add('reveal');io.observe(el)});
}
</script>'''
def space_foot(links):
    items = ''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in links)
    social = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n} ↗</a></li>' for n, u in [
        ('LinkedIn','https://www.linkedin.com/'), ('Behance','https://www.behance.net/'),
        ('Instagram','https://www.instagram.com/'), ('GitHub','https://github.com/theblueyoung')])
    return (f'<footer id="contact" class="sfoot"><canvas id="dust" aria-hidden="true"></canvas><div class="in"><small>CONTACT</small>'
            f'<h2>Let’s build something <em>alive</em> together.</h2>'
            f'<a class="create" href="mailto:{EMAIL}?subject=Let%27s%20create%20something%20together">Let’s Create<i aria-hidden="true">→</i></a>'
            f'<div class="fcols"><div><b>YOOYOUNG JEON</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>'
            f'<div><small>NAVIGATE</small><ul>{items}</ul></div><div><small>ELSEWHERE</small><ul>{social}</ul></div></div>'
            f'<p class="end"><span>© 2026 YOOYOUNG JEON. All rights reserved.</span><a href="#top">BACK TO TOP ↑</a></p></div></footer>')

space_css += '''footer.sfoot{overflow:hidden;text-align:left;padding-bottom:72px;background:radial-gradient(70% 45% at 50% 100%,rgba(200,182,255,.2),transparent 70%),radial-gradient(45% 40% at 50% 90%,rgba(42,31,99,.9),transparent),linear-gradient(var(--bg),#04030f)}
#dust{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.sfoot .in{position:relative;max-width:1360px;margin:auto}
.sfoot small{font-size:11px;letter-spacing:.34em;color:var(--accent)}
.sfoot h2{text-align:left;max-width:1300px;margin:32px 0 64px;font-weight:200;font-size:clamp(44px,8vw,128px);line-height:.98;letter-spacing:-.04em}.sfoot h2 em{font-style:normal;font-weight:300;background:linear-gradient(90deg,#c8b6ff,#f4b9e3);-webkit-background-clip:text;background-clip:text;color:transparent}
.create{display:inline-flex;align-items:center;gap:24px;padding:12px 12px 12px 36px;border:1px solid var(--line);border-radius:99px;font:300 20px var(--display);background:rgba(255,255,255,.04)}.create i{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:linear-gradient(135deg,#c8b6ff,#f4b9e3);color:#07061a;font-style:normal;transition:transform .5s}.create:hover i{transform:rotate(-45deg) scale(1.1)}
.fcols{display:grid;grid-template-columns:repeat(3,1fr);gap:48px;margin-top:128px;padding:48px 0;border-top:1px solid var(--line);font-size:14px}.fcols b{display:block;letter-spacing:.3em;font-weight:500;font-size:13px}.fcols ul{list-style:none;margin-top:16px;display:grid;gap:8px}.fcols a{opacity:.7;display:inline-block;margin-top:4px}.fcols a:hover{opacity:1;color:var(--accent)}
.sfoot .end{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;padding-top:32px;border-top:1px solid var(--line);font-size:12px;opacity:.55}
@media(max-width:700px){.fcols{grid-template-columns:1fr;margin-top:80px}}
'''
space_js += '''<script>
(()=>{const c=document.getElementById('dust'),x=c.getContext('2d'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;let ps=[],w=0,h=0,on=false;
const size=()=>{w=c.width=c.offsetWidth;h=c.height=c.offsetHeight;ps=Array.from({length:Math.round(w*h/9000)},()=>({x:Math.random()*w,y:Math.random()*h,r:Math.random()*1.4+.3,v:Math.random()*.25+.05,a:Math.random()*.6+.2}))};
const draw=()=>{x.clearRect(0,0,w,h);for(const p of ps){if(!still){p.y-=p.v;if(p.y<-5)p.y=h+5}x.fillStyle=`rgba(220,205,255,${p.a})`;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill()}if(on&&!still)requestAnimationFrame(draw)};
size();addEventListener('resize',()=>{size();draw()});new IntersectionObserver(([e])=>{const was=on;on=e.isIntersecting;if(on&&!was)draw()}).observe(c)})();
</script>'''
page('space.html', 'Yooyoung Jeon Portfolio · Space', 'family=Sora:wght@300;400;600&family=Inter:wght@400;500', space_css, space_hero, space_js,
     space_foot([('about','About'),('visual','Visual'),('project','Project'),('play','Playground')]))

# 상세페이지
for s, name, desc, points in details:
    side = ''.join(f'<a href="detail-{k}.html"' + (' aria-current="page"' if k == s else '') + f'>{img("m_"+k, n)}<span>{n}</span></a>' for k, n, *_ in details)
    pts = ''.join(f'<li><em>{i:02d}</em><b>{t}</b><p>{p}</p></li>' for i, (t, p) in enumerate(zip(['Concept','Visual','Story'], points), 1))
    open(f'detail-{s}.html', 'w').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{name} Product Detail</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>*{{box-sizing:border-box;margin:0;padding:0}}body{{font:15px/1.7 "Pretendard Variable",system-ui,sans-serif;color:#161616;background:#fff;text-align:center;word-break:keep-all;-webkit-font-smoothing:antialiased}}a{{color:inherit;text-decoration:none}}
header{{padding:96px 24px 72px}}header b{{font-size:18px}}header p{{font-size:clamp(17px,2.2vw,24px);margin-top:8px}}h1{{font-size:clamp(40px,8vw,88px);letter-spacing:-.04em;line-height:1.05;margin-top:32px;text-wrap:balance}}
h2{{font-size:17px;font-weight:500}}ul{{list-style:none;margin:32px auto 0;display:grid;gap:32px;max-width:640px;padding:0 24px}}li em{{display:block;font-style:normal;color:#a4401f;font-weight:700;font-size:13px}}li p{{opacity:.7}}
main img{{display:block;width:min(100%,860px);margin:0 auto}}
.x,.top{{position:fixed;right:20px;width:48px;height:48px;border-radius:50%;background:#fff;box-shadow:0 2px 14px rgba(0,0,0,.16);display:grid;place-items:center;font-size:20px;z-index:2}}.x{{top:20px}}.top{{bottom:20px;font-size:11px;font-weight:700}}
.side{{display:flex;justify-content:center;gap:12px;overflow-x:auto;padding:0 16px 40px}}.side a{{display:flex;align-items:center;gap:10px;font-size:12px;opacity:.45;flex:none}}.side a[aria-current],.side a:hover,.side a:focus-visible{{opacity:1}}.side img{{width:52px;height:52px;object-fit:cover;border-radius:10px}}.side span{{display:none}}
@media(min-width:720px){{.side span{{display:inline}}}}</style></head>
<body><a class="x" href="space.html#visual" aria-label="Close" onclick="if(history.length>1&&document.referrer){{history.back();return false}}">✕</a>
<header><b>{name}</b><p>{desc}</p><h1>PRODUCT DETAIL</h1></header><h2>Design Point</h2><ul>{pts}</ul>
<div style="height:72px"></div><nav class="side" aria-label="Detail pages">{side}</nav><main>{img("d_"+s, name+" product detail page", True)}</main>
<a class="top" href="#" aria-label="Back to top">TOP</a></body></html>''')

# 이미지·스크립트 주소 뒤에 수정 시각을 붙인다. 같은 이름으로 바꿔도 브라우저가 예전 것을 쓰지 않게
stamp = lambda m: f'src="{m[1]}?v={int(os.path.getmtime(m[1]))}"'
for f in ['space.html'] + [f'detail-{d[0]}.html' for d in details]:
    h = open(f).read()
    open(f,'w').write(re.sub(r'src="((?:(?:img|face)/[\w-]+\.\w+)|face\.js)"', stamp, h))

# 캐러셀·이미지 자가 점검
for f in ['space.html'] + [f'detail-{d[0]}.html' for d in details]:
    h = open(f).read()
    missing = [p for p in set(re.findall(r'(?:src="|url\()((?:img|face)/[\w-]+\.\w+)', h)) if not os.path.exists(p)]
    assert not missing, (f, missing)
    if f == 'space.html':
        assert h.count('class="car ') == 1 and h.count('class="case"') == 7 and h.count('data-k="') == 4
        assert 'detail-dune.html' in h and 'pop_' not in h
    text = re.sub(r'<(script|style).*?</\1>', '', h, flags=re.S)
    assert not re.search('[가-힣]', text), (f, re.findall('.{0,20}[가-힣]+.{0,20}', text)[:5])
    print('ok', f)
