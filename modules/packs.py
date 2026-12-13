from flask import Blueprint,jsonify
from pathlib import Path
import json
bp=Blueprint('packs',__name__)
@bp.get('/api/packs')
def packs():
    out=[]
    for p in (Path(__file__).resolve().parents[1]/'static'/'packs').glob('*/manifest.json'):
        try:
            d=json.loads(p.read_text())
            for t in d.get('textures',[]):
                out.append(dict(id=p.parent.name+':'+t['id'],name=t['name'],url='/static/packs/'+p.parent.name+'/'+t['svg']))
        except (ValueError,KeyError,OSError):continue
    return jsonify(out)
