from flask import Blueprint,request,jsonify,send_from_directory
from core.database import catalog,uid,rows,ROOT
import json
bp=Blueprint('library',__name__)
@bp.route('/api/species',methods=['GET','POST'])
def species():
    with catalog() as c:
        if request.method=='GET':return jsonify(rows(c,'species'))
        d=dict(request.json);sid=d.pop('id',None) or uid()
        if not d.get('name'):return jsonify(error='Nom requis'),400
        c.execute('insert or replace into species values (?,?)',(sid,json.dumps(d)))
        return jsonify(id=sid,**d)
@bp.post('/api/assets')
def asset():
    f=request.files['file']; ext=f.filename.rsplit('.',1)[-1].lower()
    if ext not in ('svg','png','jpg','jpeg','webp'):return jsonify(error='Format interdit'),400
    name=uid()+'.'+ext; f.save(ROOT/'assets'/name)
    return jsonify(url='/assets/'+name)
@bp.get('/assets/<name>')
def get_asset(name):
    r=send_from_directory(ROOT/'assets',name)
    r.headers['Content-Security-Policy']="default-src 'none'; style-src 'unsafe-inline'; sandbox"
    r.headers['X-Content-Type-Options']='nosniff'
    return r
