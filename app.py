from flask import Flask,render_template
from modules import projects,library,planner,packs
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=8*1024*1024
for m in (projects,library,planner,packs):app.register_blueprint(m.bp)
@app.get('/')
def home():return render_template('index.html')
if __name__=='__main__':app.run(host='127.0.0.1',port=5056)
