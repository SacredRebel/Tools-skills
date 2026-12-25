"""Build a single-page house tour from a JSON config. python tour.py tour.json tour.html"""
import json, sys
from pathlib import Path

PAGE = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tour</title><style>
body{margin:0;font:16px system-ui;background:#111;color:#fff}h1{font-size:20px;margin:12px 16px}
#stage{position:relative;max-width:1200px;margin:auto}#stage>img{width:100%;display:block}
button{font:inherit;border:0;border-radius:99px;padding:8px 14px;cursor:pointer;background:#fff;color:#111}
.spot{position:absolute;transform:translate(-50%,-50%)}.spot span{display:none;font-size:13px}
.spot:hover span,.spot:focus span{display:block}
#bar{display:flex;flex-wrap:wrap;gap:8px;padding:12px 16px}
#map{position:absolute;right:10px;top:10px;width:150px;height:110px;background:#000b;border-radius:10px}
#map i{position:absolute;width:12px;height:12px;border-radius:9px;background:#888;transform:translate(-50%,-50%)}
#map i.on{background:#4ade80}small{display:block;padding:0 16px 16px;color:#bbb}
</style><h1></h1><div id="stage"><img alt=""></div><div id="bar"></div><small></small>
<script>
const C=__CONFIG__,$=s=>document.querySelector(s),stage=$('#stage'),img=$('#stage>img'),bar=$('#bar');
$('h1').textContent=C.title;$('small').textContent=C.note||'';
function el(tag,text,parent,click){const e=document.createElement(tag);e.textContent=text;parent.append(e);if(click)e.onclick=click;return e}
function clear(){bar.textContent='';stage.querySelectorAll('.spot,#map').forEach(e=>e.remove())}
function overview(){clear();img.src=C.overview;img.alt=C.title;
 C.houses.forEach(h=>{const b=el('button',h.name,stage,()=>room(h.start));b.className='spot';b.style.left=h.x+'%';b.style.top=h.y+'%';
  el('span',h.type+' · '+h.beds+' bed · '+h.price,b)})}
function room(id){clear();const r=C.rooms[id];img.src=r.image;img.alt=r.label;
 el('button','All houses',bar,overview);
 (r.doors||[]).forEach(d=>el('button','Go to '+C.rooms[d].label,bar,()=>room(d)));
 Object.entries(r.floors||{}).forEach(([n,src])=>el('button','Floor: '+n,bar,()=>img.src=src));
 const m=el('div','',stage);m.id='map';m.title=r.label;
 Object.entries(C.rooms).forEach(([k,v])=>{const i=el('i','',m,()=>room(k));i.title=v.label;i.style.left=v.x+'%';i.style.top=v.y+'%';if(k===id)i.className='on'})}
overview();
</script>"""

def build(config):
    rooms = config["rooms"]
    for h in config["houses"]:
        if h["start"] not in rooms:
            raise ValueError(f"house {h['name']}: unknown start room {h['start']}")
    for key, room in rooms.items():
        for door in room.get("doors", []):
            if door not in rooms:
                raise ValueError(f"room {key}: unknown door {door}")
    return PAGE.replace("__CONFIG__", json.dumps(config).replace("</", "<\\/"))

if __name__ == "__main__":
    src, out = sys.argv[1:3]
    Path(out).write_text(build(json.loads(Path(src).read_text(encoding="utf-8"))), encoding="utf-8")
    print(out)
