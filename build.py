import csv,sqlite3,re,json,zipfile,unicodedata,sys,datetime,pathlib,hashlib
from phonenumbers import PhoneMetadata
P=pathlib.Path
raw=P(sys.argv[1]);out=P(sys.argv[2]);out.mkdir(exist_ok=True)
day=datetime.date.today().strftime('%Y%m%d')
sources={}
def add(i,name,agency,url):
 sources[i]=(name,agency,url)
for i,(name,k) in enumerate(zip(['醫學中心','區域醫院','地區醫院','診所','藥局'],['01-003','02-005','03-003','04-009','05-001']),39280):
 add(i,'健保特約醫事機構-'+name,'衛生福利部中央健康保險署','https://info.nhi.gov.tw/api/iode0000s01/Dataset?rId=A21030000I-D210'+k)
add(6041,'金融機構基本資料查詢','金融監督管理委員會','https://stat.fsc.gov.tw/api/v1/public/datasets/6041/export')
for i,n,k in [(18419,'上市','L'),(25036,'上櫃','O'),(28567,'公開發行','P')]:
 add(i,n+'公司基本資料','金融監督管理委員會證券期貨局',f'https://mopsfin.twse.com.tw/opendata/t187ap03_{k}.csv')
for i,n,k in [(7779,'餐飲','Restaurant'),(7780,'旅館民宿','Hotel')]:
 add(i,n+' - 觀光資訊資料庫','交通部觀光署',f'https://media.taiwan.net.tw/XMLReleaseAll_public/v2.0/Zh_tw/{k}-json.zip')
add(79641,'出進口廠商登記資料','經濟部國際貿易署','https://www.trade.gov.tw/OpenData/getOpenData.aspx?oid=678DFEBC68102C72')
if '--download' in sys.argv:
 import requests
 raw.mkdir(exist_ok=True)
 for i,(_,_,url) in sources.items():
   print('Downloading',i,flush=True)
  for attempt in range(3):
   try:
    r=requests.get(url,timeout=(15,150));r.raise_for_status()
    if len(r.content)<10000:raise ValueError('empty response')
    break
   except Exception:
    if attempt==2:raise
   import time;time.sleep(8)
  (raw/str(i)).write_bytes(r.content)
meta=PhoneMetadata.metadata_for_region('TW')
valid=re.compile(meta.fixed_line.national_number_pattern)
def norm(v):
 s=unicodedata.normalize('NFKC',v or '').strip()
 s=re.split(r'[#轉分機,、;/~或]|ext\.?|x',s,flags=re.I)[0]
 s=re.sub(r'[\s().-]','',s)
 s=re.sub(r'^(?:\+886|886)0?','0',s)
 if not re.fullmatch('0[2-8][0-9]{7,8}',s) or not valid.fullmatch(s[1:]):return
 if re.search(r'(\d)\1{5}$|12345678$|87654321$',s):return
 return s
assert norm('+886 (2) 2345-6789#33')=='0223456789' and not norm('0912345678')
def rows(i,f):
 if i in (7779,7780):
  k='Restaurant' if i==7779 else 'Hotel'
  for a in json.loads(zipfile.ZipFile(f).read(k+'List.json'))[k+'s']:
   for t in a.get('Telephones') or []: yield a[k+'Name'],t.get('Tel')
  return
 with f.open(encoding='utf-8-sig',newline='') as h:
  for a in csv.DictReader(h):
   if None in a or None in a.values():continue
   if i==79641:
    if '有' in (a['進口資格'],a['出口資格']):yield a['廠商中文名稱'],a['電話號碼']
   elif i==6041:yield a['機構名稱'],a['電話']
   elif 39280<=i<=39284:
    if (a['終止合約或歇業日期'].strip() or '99999999')>=day:yield a['醫事機構名稱'],a['電話']
   else:yield a['公司名稱'],a['總機電話']
db=sqlite3.connect(out/'build.tmp')
q=db.execute
db.executescript("""
CREATE TABLE sources(id INTEGER PRIMARY KEY,title TEXT,agency TEXT,url TEXT,download TEXT,sha256 TEXT,license TEXT,snapshot TEXT);
CREATE TABLE listings(phone TEXT,name TEXT,source_id INTEGER REFERENCES sources(id),PRIMARY KEY(phone,name,source_id)) WITHOUT ROWID;
CREATE TABLE phones(phone TEXT PRIMARY KEY, name_count INTEGER,source_count INTEGER) WITHOUT ROWID;
""")
lic='政府資料開放授權條款第1版 https://data.gov.tw/license'
notes=['MyCall  台灣機構市話簿  '+day,'','此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。',lic,'','各資料集採下載當日版本，括號內為各來源內去重市話數，跨來源可能重疊。']
for i,(title,agency,url) in sources.items():
 f=raw/str(i)
 date=datetime.date.fromtimestamp(f.stat().st_mtime).isoformat()
 link='https://data.gov.tw/dataset/'+str(i)
 q('INSERT INTO sources VALUES(?,?,?,?,?,?,?,?)',(i,title,agency,link,url,hashlib.sha256(f.read_bytes()).hexdigest(),lic,date))
 data=set()
 for name,num in rows(i,f):
  n=norm(num)
  if n and name and name.strip() and not name.strip().startswith(('=','+','-','@')):data.add((n,' '.join(name.split()),i))
 c=len({x[0] for x in data})
 assert c>={39280:15,39281:50,39282:200,39283:17000,39284:6000,6041:3000,18419:650,25036:600,28567:100,7779:2300,7780:5000,79641:180000}[i],i
 notes.append(f'{agency}　{date}　{title}（{c:,}）　{link}')
 print(i,c,flush=True)
 db.executemany('INSERT INTO listings VALUES(?,?,?)',sorted(data))
q('INSERT INTO phones SELECT phone,count(distinct name),count(distinct source_id) FROM listings GROUP BY phone')
print(q('select count(*),sum(name_count>1),sum(source_count>1) from phones').fetchone())
print(q('select count(distinct phone) from listings where source_id<>79641').fetchone())
assert q('select count(*) from phones').fetchone()[0]>225000
db.commit()
assert q('pragma integrity_check').fetchone()==('ok',) and not q('pragma foreign_key_check').fetchall()
db.close()
(out/'build.tmp').replace(out/'MyCall.sqlite')
(out/'來源與授權.txt').write_text('\n'.join(notes),encoding='utf-8-sig')

