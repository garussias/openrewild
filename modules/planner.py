from flask import Blueprint,request,jsonify
from core.database import garden,rows,uid
import json
bp=Blueprint('planner',__name__)
@bp.route('/api/projects/<pid>/elements',methods=['GET','POST'])
def elements(pid):
    try:
        with garden(pid) as c:
            if request.method=='GET':return jsonify(rows(c,'elements'))
            data=request.json
            if not isinstance(data,list):return jsonify(error='Liste requise'),400
            c.execute('delete from elements')
            for item in data:
                d=dict(item);i=d.pop('id',None) or uid()
                c.execute('insert into elements values (?,?)',(i,json.dumps(d)))
            return jsonify(ok=True)
    except KeyError:return jsonify(error='Projet inconnu'),404
