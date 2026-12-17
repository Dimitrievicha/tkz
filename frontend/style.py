
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Special+Elite&family=Caveat:wght@500;700&display=swap');

:root{
  --paper:#f1e4c3; --paper-light:#fbf7ea; --manila:#e8d49b; --ink:#2b1d14; --wax:#9b2018;
  --gold:#d9b45c; --blotter:#1e3b2d; --wood:#3b2614;
  --type:'Special Elite','Courier New',Courier,monospace;
  --hand:'Caveat','Segoe Print','Comic Sans MS',cursive;
}

[data-testid="stAppViewContainer"]{
  background:
    radial-gradient(ellipse at 50% 20%, rgba(255,214,150,.10) 0%, rgba(0,0,0,0) 45%),
    radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 40%, rgba(0,0,0,.65) 100%),
    repeating-linear-gradient(92deg,#4a2f1b 0 7px,#3f2716 7px 8px,#4f3420 8px 17px,#3a2413 17px 18px,#47301c 18px 29px),
    var(--wood) !important;
  background-attachment: fixed !important;
}
[data-testid="stHeader"]{background:transparent !important;}
#MainMenu, footer, [data-testid="stDeployButton"]{visibility:hidden;}

.block-container, [data-testid="stMainBlockContainer"]{
  max-width:1180px !important;
  margin:1.2rem auto 2.5rem !important;
  padding:2rem 2.4rem 3rem !important;
  background:
    radial-gradient(circle at 20% 10%, rgba(255,255,255,.05), rgba(255,255,255,0) 40%),
    repeating-linear-gradient(45deg, rgba(255,255,255,.012) 0 2px, rgba(0,0,0,.02) 2px 4px),
    var(--blotter);
  border-radius:8px;
  box-shadow:0 0 0 9px #5a3a22, 0 0 0 11px #2a170a, 0 28px 70px rgba(0,0,0,.65);
  outline:2px dashed rgba(217,180,92,.35); outline-offset:-16px;
  color:var(--paper);
}
.block-container p, .block-container label, .block-container span{font-family:var(--type);}

.desk-header{text-align:center; margin-bottom:1.2rem;}
.desk-kicker{font-family:var(--type); letter-spacing:.35em; text-transform:uppercase; font-size:.75rem; color:var(--gold);}
.desk-title{font-family:var(--type) !important; font-weight:400 !important; font-size:3rem !important; margin:.2rem 0 0 !important;
  color:var(--paper); text-shadow:0 2px 0 #000a, 0 0 22px rgba(217,180,92,.25); padding:0 !important;}
.desk-sub{font-family:var(--hand); font-size:1.5rem; color:var(--gold); margin:.2rem 0 1rem;}
.tape{background:repeating-linear-gradient(-45deg,#f2c230 0 16px,#e8b923 16px 32px); color:#1a1a1a; font-family:var(--type);
  font-weight:700; letter-spacing:.2em; font-size:.8rem; white-space:nowrap; overflow:hidden; padding:5px 0;
  transform:rotate(-.8deg); margin:0 -2.4rem; box-shadow:0 3px 8px rgba(0,0,0,.5);}

[data-baseweb="tab-list"]{gap:6px; border-bottom:3px solid var(--manila);}
button[data-baseweb="tab"]{font-family:var(--type) !important; background:#b9a468; color:var(--ink) !important;
  border-radius:10px 10px 0 0; padding:.55rem 1.4rem; opacity:.85;}
button[data-baseweb="tab"][aria-selected="true"]{background:var(--manila); opacity:1; box-shadow:0 -3px 8px rgba(0,0,0,.3);}
button[data-baseweb="tab"] p{color:var(--ink) !important; font-size:1.05rem;}
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"]{display:none;}

[data-testid="stSidebar"]{
  background:repeating-linear-gradient(0deg,rgba(255,255,255,.015) 0 2px,rgba(0,0,0,.03) 2px 4px),#2a1a10 !important;
  border-right:4px solid #140a04; box-shadow:inset -6px 0 14px rgba(0,0,0,.5);}
[data-testid="stSidebar"] *{font-family:var(--type);}
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3{color:var(--gold); letter-spacing:.08em; text-transform:uppercase;}

.stButton>button, .stDownloadButton>button{font-family:var(--type) !important; border-radius:4px; border:2px solid #0006;
  background:var(--manila); color:var(--ink); box-shadow:0 3px 0 #0006; transition:transform .08s, box-shadow .08s;}
.stButton>button:hover{transform:translateY(-1px); box-shadow:0 4px 0 #0006; border-color:var(--wax); color:var(--wax);}
.stButton>button:active{transform:translateY(2px); box-shadow:0 1px 0 #0006;}
.stButton>button[kind="primary"]{background:var(--wax); color:var(--paper); border-color:#5c0f0a;}
.stButton>button[kind="primary"]:hover{background:#b02a20; color:#fff;}
.stButton>button p{font-family:var(--type) !important;}

[data-testid="stFileUploaderDropzone"]{background:var(--paper); border:3px dashed #7a5a2e; border-radius:6px; transform:rotate(-.3deg);}
[data-testid="stFileUploaderDropzone"] *{color:var(--ink) !important;}
[data-testid="stFileUploaderDropzone"] button{background:var(--wax) !important; color:var(--paper) !important; border:none;}
[data-testid="stFileUploaderDropzone"] button *{color:var(--paper) !important;}

.folder{margin:1.2rem 0 1.8rem;}
.folder-tab{display:inline-block; font-family:var(--type); background:var(--manila); color:var(--ink); padding:.35rem 1.2rem;
  border-radius:12px 12px 0 0; letter-spacing:.12em; font-size:.95rem; box-shadow:0 -2px 6px rgba(0,0,0,.25);}
.folder-body{position:relative; background:
    repeating-linear-gradient(0deg,rgba(120,90,40,.05) 0 1px,rgba(0,0,0,0) 1px 26px), var(--manila);
  color:var(--ink); border-radius:0 8px 8px 8px; padding:1.8rem 1.6rem 1.6rem; box-shadow:0 12px 30px rgba(0,0,0,.55);}
.folder-body *{font-family:var(--type);}

.photos{display:flex; flex-wrap:wrap; gap:34px; justify-content:center; padding:14px 0 6px;}
.polaroid{position:relative; flex:1 1 280px; max-width:520px; background:var(--paper-light); padding:12px 12px 8px;
  transform:rotate(var(--tilt)); box-shadow:0 10px 22px rgba(0,0,0,.45), 0 1px 3px rgba(0,0,0,.4);}
.polaroid::before{content:""; position:absolute; top:-14px; left:50%; width:96px; height:28px; margin-left:-48px;
  background:rgba(236,221,150,.82); transform:rotate(-3deg); box-shadow:0 1px 3px rgba(0,0,0,.25);}
.polaroid img{display:block; width:100%; height:auto; max-height:520px; object-fit:contain; background:#111;}
.polaroid .cap{font-family:var(--hand) !important; font-size:1.7rem; text-align:center; color:var(--ink); padding:6px 0 2px;}

.polaroid.marked{flex-basis:100%; max-width:900px;}
.polaroid .shot{position:relative;}
.polaroid .shot img{max-height:none;}
.spot{position:absolute; aspect-ratio:1; min-width:22px; transform:translate(-50%,-50%); z-index:4;}
.spot summary{display:block; width:100%; height:100%; border-radius:50%; cursor:pointer; list-style:none;}
.spot summary::-webkit-details-marker{display:none;}
.spot summary:hover, .spot[open] summary{box-shadow:0 0 0 3px #ffd60a;}
.spot[open]{z-index:6;}
.spot .tip{position:absolute; top:110%; left:0; white-space:nowrap; background:#222; color:#fff;
  padding:4px 10px; border-radius:6px; font-size:.95rem; box-shadow:0 4px 10px #0008;}
.spot.left .tip{left:auto; right:0;}
.spot.up .tip{top:auto; bottom:110%;}

.stamp{position:absolute; top:12px; right:18px; z-index:3; font-family:var(--type); font-size:1.5rem; letter-spacing:.14em;
  text-transform:uppercase; color:var(--wax); border:4px double var(--wax); padding:4px 14px; transform:rotate(-8deg);
  opacity:.82; mix-blend-mode:multiply; pointer-events:none;}
.stamp-empty{color:#555; border-color:#555;}

.stats{display:flex; flex-wrap:wrap; gap:14px; justify-content:center; margin:1.4rem 0 .6rem;}
.stat{background:var(--paper-light); border:1px dashed #7a5a2e; padding:.5rem 1.3rem; text-align:center; min-width:150px; box-shadow:0 2px 0 #0003;}
.stat-v{font-size:1.7rem; color:var(--wax);}
.stat-k{font-size:.78rem; letter-spacing:.1em; text-transform:uppercase; color:#6b5232;}

.notes{display:flex; flex-wrap:wrap; align-items:center; gap:18px; margin:1rem 0 .4rem;}
.sticky{font-family:var(--hand) !important; font-size:1.55rem; line-height:1.15; background:#fff08a; color:#3a3200; padding:14px 18px;
  max-width:640px; transform:rotate(var(--tilt)); box-shadow:0 6px 12px rgba(0,0,0,.35); border-bottom-right-radius:26px 8px;}
.badge{background:var(--ink); color:var(--gold); padding:.3rem .9rem; border-radius:20px; font-size:.85rem;}

.ev-heading{font-size:1.05rem; letter-spacing:.14em; text-transform:uppercase; margin:1.4rem 0 .6rem; padding-bottom:.3rem;
  border-bottom:2px solid var(--ink);}
.evidence{display:flex; gap:14px; align-items:center; background:var(--paper-light); border-left:7px solid var(--c);
  padding:.7rem 1rem; margin:.65rem 0; box-shadow:0 3px 8px rgba(0,0,0,.25);}
.ev-num{flex:0 0 40px; height:40px; border-radius:50%; background:var(--c); color:#fff; display:flex; align-items:center;
  justify-content:center; font-size:1.2rem; box-shadow:0 0 0 3px #fff, 0 2px 4px rgba(0,0,0,.4);}
.ev-body{flex:1;}
.ev-title{font-size:1.25rem;}
.ev-conf{float:right; color:var(--wax);}
.bar{height:8px; background:#dccfa6; border-radius:4px; margin-top:.5rem; overflow:hidden;}
.bar span{display:block; height:100%; background:var(--c);}

.arch-card{position:relative; background:var(--paper); color:var(--ink); padding:14px 12px 12px; margin:14px 4px 6px;
  transform:rotate(var(--tilt)); box-shadow:0 8px 16px rgba(0,0,0,.5);}
.arch-card *{font-family:var(--type);}
.arch-card img{width:100%; height:170px; object-fit:cover; display:block; background:#111; border:3px solid #fff;}
.no-thumb{height:170px; display:flex; align-items:center; justify-content:center; background:#ddd; color:#777;}
.pin{position:absolute; top:-9px; left:50%; width:18px; height:18px; margin-left:-9px; border-radius:50%;
  background:radial-gradient(circle at 35% 30%, #ff6b5e, #8c1409 70%); box-shadow:0 4px 5px rgba(0,0,0,.5);}
.arch-no{margin-top:.6rem; font-size:1.05rem; color:var(--wax);}
.arch-meta{font-size:.74rem; color:#6b5232; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;}
.chips{margin-top:.45rem; display:flex; flex-wrap:wrap; gap:5px;}
.chip{background:var(--manila); border-radius:12px; padding:1px 9px; font-size:.78rem;}
.chip-empty{background:#ddd; color:#666;}

.hint{font-family:var(--hand); font-size:1.5rem; color:var(--gold); text-align:center; margin:.6rem 0;}
.section-title{font-family:var(--type); font-size:1.4rem; letter-spacing:.1em; text-transform:uppercase; color:var(--paper);
  border-bottom:2px dashed rgba(217,180,92,.5); padding-bottom:.3rem; margin:.8rem 0 .4rem;}

@media (max-width:700px){
  .block-container, [data-testid="stMainBlockContainer"]{padding:1.2rem 1rem 2rem !important; outline-offset:-8px;}
  .desk-title{font-size:2rem !important;} .stamp{font-size:1rem; top:6px; right:8px;} .tape{margin:0 -1rem;}
}
</style>
"""