from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from .db import connect, init_db
from .scoring import score_job
from .compliance import decision
import requests
from bs4 import BeautifulSoup

app = FastAPI(title='Universal AI Job Agent', version='0.1.0')
templates = Jinja2Templates(directory='app/templates')
app.mount('/static', StaticFiles(directory='app/static'), name='static')
init_db()

class JobIn(BaseModel):
    source: str
    external_id: str = ''
    title: str
    company: str = ''
    location: str = ''
    url: str = ''
    description: str = ''
    salary: str = ''

@app.get('/', response_class=HTMLResponse)
def dashboard(request: Request):
    c=connect(); profile=c.execute('SELECT * FROM profile WHERE id=1').fetchone(); jobs=c.execute('SELECT * FROM jobs ORDER BY score DESC, id DESC LIMIT 50').fetchall(); apps=c.execute('SELECT COUNT(*) n FROM applications').fetchone()['n']; c.close()
    return templates.TemplateResponse('index.html', {'request':request,'profile':profile,'jobs':jobs,'applications':apps})

@app.post('/profile')
def save_profile(name:str=Form(''), email:str=Form(''), phone:str=Form(''), headline:str=Form(''), summary:str=Form(''), skills:str=Form(''), experience:str=Form(''), education:str=Form(''), preferences:str=Form('')):
    c=connect(); c.execute('UPDATE profile SET name=?,email=?,phone=?,headline=?,summary=?,skills=?,experience=?,education=?,preferences=? WHERE id=1',(name,email,phone,headline,summary,skills,experience,education,preferences)); c.commit(); c.close(); return RedirectResponse('/',status_code=303)

@app.post('/jobs')
def add_job(job: JobIn):
    c=connect(); p=dict(c.execute('SELECT * FROM profile WHERE id=1').fetchone()); j=job.model_dump(); s=score_job(j,p); decision_name='APPLY' if s>=70 else ('REVIEW' if s>=45 else 'WATCH')
    c.execute('INSERT OR REPLACE INTO jobs(source,external_id,title,company,location,url,description,salary,score,decision) VALUES(?,?,?,?,?,?,?,?,?,?)',(j['source'],j['external_id'] or j['url'],j['title'],j['company'],j['location'],j['url'],j['description'],j['salary'],s,decision_name)); c.commit(); c.close(); return {'ok':True,'score':s,'decision':decision_name}

@app.get('/api/policies')
def policies():
    c=connect(); rows=[dict(x) for x in c.execute('SELECT * FROM policies ORDER BY platform')]; c.close(); return rows

@app.get('/api/compliance/{platform}/{action}')
def compliance(platform:str, action:str): return decision(platform,action)

@app.post('/api/prepare/{job_id}')
def prepare(job_id:int):
    c=connect(); job=c.execute('SELECT * FROM jobs WHERE id=?',(job_id,)).fetchone(); profile=c.execute('SELECT * FROM profile WHERE id=1').fetchone();
    if not job: c.close(); return JSONResponse({'error':'Job not found'},404)
    # Conservative preparation: no submission. Generate an evidence-grounded draft.
    cover=f"I am interested in the {job['title']} opportunity at {job['company']}. My background includes {profile['headline'] or 'relevant professional experience'} and skills including {profile['skills'][:300]}. I would welcome the opportunity to discuss how my experience can contribute to the role."
    c.execute('INSERT INTO applications(job_id,status,resume_version,cover_letter,answers) VALUES(?,?,?,?,?)',(job_id,'PREPARED','Master Resume',cover,'Draft answers should be reviewed against the user profile before submission.')); c.commit(); c.close(); return {'ok':True,'status':'PREPARED','cover_letter':cover}

@app.post('/api/fetch-url')
def fetch_url(url:str=Form(...)):
    # User-directed fetch only; does not crawl or bypass controls.
    r=requests.get(url,timeout=10,headers={'User-Agent':'UniversalJobAgent/0.1 (user-directed retrieval)'})
    soup=BeautifulSoup(r.text,'html.parser')
    title=soup.title.get_text(' ',strip=True) if soup.title else ''
    text=soup.get_text(' ',strip=True)
    return {'status_code':r.status_code,'title':title,'text':text[:20000]}
