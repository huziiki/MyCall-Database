import json,sqlite3,gzip,hashlib,pathlib,sys,datetime
out=pathlib.Path(sys.argv[1])
f=out/'MyCall.sqlite'
db=sqlite3.connect(f)
n=db.execute('select count(*) from phones').fetchone()[0]
assert 225000<=n<=600000
assert db.execute('select count(*) from sources').fetchone()==(12,)
assert db.execute("select count(*) from phones where phone glob '*[^0-9]*' or phone not glob '0[2-8]*' or length(phone) not in (9,10)").fetchone()==(0,)
data=f.read_bytes()
(out/'phonebook.gz').write_bytes(gzip.compress(data,compresslevel=6,mtime=0))
(out/'manifest.json').write_text(json.dumps(dict(schema=1,tag=sys.argv[2],count=n,date=datetime.date.today().isoformat(),sha256=hashlib.sha256(data).hexdigest()),indent=2))
