import sqlite3,json,uuid,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'data'
def connect(path):
    c=sqlite3.connect(path); c.row_factory=sqlite3.Row; return c
def catalog():
    ROOT.mkdir(exist_ok=True)
    (ROOT/'projects').mkdir(exist_ok=True)
    if not (ROOT/'catalog.sqlite').exists() and (ROOT/'catalog.seed.sqlite').exists():
        shutil.copyfile(ROOT/'catalog.seed.sqlite', ROOT/'catalog.sqlite')
    c=connect(ROOT/'catalog.sqlite')
    c.execute('create table if not exists species(id text primary key,data text)')
    c.execute('create table if not exists projects(id text primary key,name text)')
    return c
def garden(pid):
    with catalog() as c:
        if not c.execute('select 1 from projects where id=?',(pid,)).fetchone(): raise KeyError(pid)
    p=ROOT/'projects'/pid; p.mkdir(exist_ok=True)
    c=connect(p/'garden.sqlite')
    c.execute('create table if not exists elements(id text primary key,data text)')
    return c
def uid(): return uuid.uuid4().hex
def rows(c,table): return [dict(id=r['id'],**json.loads(r['data'])) for r in c.execute('select * from '+table)]
