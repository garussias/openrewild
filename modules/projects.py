from flask import Blueprint,request,jsonify
from core.database import catalog,garden,uid
bp=Blueprint('projects',__name__)
@bp.route('/api/projects',methods=['GET','POST'])
def projects():
    with catalog() as c:
        if request.method=='POST':
            name=request.json.get('name','').strip()
            if not name:return jsonify(error='Nom requis'),400
            pid=uid();c.execute('insert into projects values (?,?)',(pid,name))
            return jsonify(id=pid,name=name)
        return jsonify([dict(r) for r in c.execute('select * from projects')])
