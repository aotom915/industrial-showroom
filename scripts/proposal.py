"""python3 proposal.py brief.json output.html — offline stills, no external requests."""
import base64,json,sys,html
from pathlib import Path
def build(src,out):
 d=json.loads(src.read_text()); E=html.escape
 assert d['slides'] and len(d['slides'])<=12
 panels=[];tabs=[]
 for i,s in enumerate(d['slides']):
  p=(src.parent/s['image']).resolve()
  if not p.is_relative_to(src.parent.resolve()):raise ValueError('图片应在提案目录内')
  mime={'.png':'png','.jpg':'jpeg','.jpeg':'jpeg','.webp':'webp'}[p.suffix.lower()]
  img='data:image/'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
  tabs.append(f'<button aria-controls="p{i}" aria-pressed="{str(i==0).lower()}">{i+1:02}　{E(s["label"])}</button>')
  panels.append(f'''<section id="p{i}" {"" if not i else "hidden"}><figure><img src="{img}" alt="{E(s["alt"])}"><figcaption>{E(s["caption"])}</figcaption></figure><article><small>{E(s["label"])}　 /　 {i+1:02}</small><h1>{E(s["title"])}</h1><p>{E(s["body"])}</p><details><summary>{E(d.get("more","查看依据"))}</summary><p>{E(s["evidence"])}</p></details></article></section>''')
 out.parent.mkdir(parents=True,exist_ok=True)
 page='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none';img-src data:;style-src 'unsafe-inline';script-src 'unsafe-inline'"><title>'''+E(d['title'])+'''</title><style>
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 22% 15%,#263746,transparent 65%),#10161e;color:#f6f6f4;font:16px/1.75 system-ui,'PingFang SC',sans-serif;padding:4vh 4.5vw}header,nav{display:flex;gap:12px;align-items:center;flex-wrap:wrap}header{justify-content:space-between;border-bottom:1px solid #ffffff24;padding-bottom:2vh;letter-spacing:.1em}small,summary{color:#efb88c;font-weight:600}section:not([hidden]){display:grid;grid-template-columns:minmax(0,2fr) 1fr;gap:4vw;align-items:center;min-height:73vh;animation:enter .34s ease-out}figure{margin:0}img{width:100%;max-height:65vh;object-fit:contain;display:block;border-radius:12px}figcaption,header span{font-size:13px;color:#bdcbd6}figcaption{margin-top:12px}h1{font-size:clamp(28px,2.9vw,58px);line-height:1.26;letter-spacing:-.035em;margin:.5em 0}p{color:#d2dce4;white-space:pre-line}details{border-top:1px solid #ffffff30;padding-top:16px}details p{font-size:14px}nav{justify-content:center;padding:1.5vh 0}button{background:#ffffff0b;border:1px solid #ffffff26;padding:12px 20px;cursor:pointer;border-radius:40px;color:white;font-size:15px}button[aria-pressed=true]{background:#f7f4ef;color:#14202c}summary{cursor:pointer}button:focus-visible,summary:focus-visible{outline:3px solid #f4bb83}@keyframes enter{from{opacity:.3;transform:translateY(6px)}}@media(prefers-reduced-motion:reduce){section:not([hidden]){animation:none}}@media(max-width:920px){section:not([hidden]){display:block;min-height:0;padding:20px 0}article{margin-top:16px}nav{justify-content:start;flex-wrap:nowrap;overflow:auto}button{flex:none}}
</style><header><b>'''+E(d['title'])+'</b><span>'+E(d['subtitle'])+'</span></header><main aria-live="polite">'+''.join(panels)+'</main><nav>'+''.join(tabs)+'''</nav><script>
let buttons=[...document.querySelectorAll("button")],pages=document.querySelectorAll("section"),n=0;
function go(i){n=(i+buttons.length)%buttons.length;buttons.forEach((b,k)=>{pages[k].hidden=k!==n;b.setAttribute("aria-pressed",k===n)});buttons[n].focus({preventScroll:true});buttons[n].scrollIntoView({block:"nearest",inline:"nearest"})}
buttons.forEach((b,i)=>b.onclick=()=>go(i));addEventListener("keydown",e=>{if(!e.altKey&&!e.metaKey&&["ArrowLeft","ArrowRight"].includes(e.key)){e.preventDefault();go(n+(e.key==="ArrowLeft"?-1:1))}})
</script></html>'''
 out.write_text(page,encoding='utf-8')
if __name__=='__main__':build(Path(sys.argv[1]),Path(sys.argv[2]))
