import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / 'data' / 'agent.db'
DB.parent.mkdir(parents=True, exist_ok=True)

def connect():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    c = connect()
    c.executescript('''
    CREATE TABLE IF NOT EXISTS profile (
      id INTEGER PRIMARY KEY CHECK(id=1),
      name TEXT DEFAULT '', email TEXT DEFAULT '', phone TEXT DEFAULT '',
      headline TEXT DEFAULT '', summary TEXT DEFAULT '', skills TEXT DEFAULT '',
      experience TEXT DEFAULT '', education TEXT DEFAULT '', preferences TEXT DEFAULT ''
    );
    CREATE TABLE IF NOT EXISTS jobs (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      source TEXT NOT NULL, external_id TEXT, title TEXT NOT NULL,
      company TEXT DEFAULT '', location TEXT DEFAULT '', url TEXT DEFAULT '',
      description TEXT DEFAULT '', salary TEXT DEFAULT '',
      score REAL DEFAULT 0, decision TEXT DEFAULT 'REVIEW',
      created_at TEXT DEFAULT CURRENT_TIMESTAMP,
      UNIQUE(source, external_id)
    );
    CREATE TABLE IF NOT EXISTS applications (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      job_id INTEGER NOT NULL, status TEXT DEFAULT 'PREPARED',
      resume_version TEXT DEFAULT '', cover_letter TEXT DEFAULT '',
      answers TEXT DEFAULT '', notes TEXT DEFAULT '',
      created_at TEXT DEFAULT CURRENT_TIMESTAMP, updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY(job_id) REFERENCES jobs(id)
    );
    CREATE TABLE IF NOT EXISTS policies (
      platform TEXT PRIMARY KEY, version TEXT, discovery TEXT, read_job TEXT,
      prepare TEXT, fill TEXT, submit TEXT, notes TEXT
    );
    ''')
    c.execute('INSERT OR IGNORE INTO profile(id) VALUES(1)')
    defaults = [
      ('LinkedIn','2026-08','RESTRICTED','RESTRICTED','ALLOWED','BLOCKED','BLOCKED','Use user-assisted flow; no prohibited automation.'),
      ('Indeed','2026-08','RESTRICTED','RESTRICTED','ALLOWED','HUMAN_REQUIRED','BLOCKED','Use authorized tooling/integrations only for automated Indeed Apply.'),
      ('Greenhouse Public Job Board','2026-08','ALLOWED','ALLOWED','ALLOWED','REVIEW','AUTH_REQUIRED','Public job discovery is distinct from candidate-service automation.'),
      ('Workday','2026-08','RESTRICTED','RESTRICTED','ALLOWED','HUMAN_REQUIRED','BLOCKED','No robots/scraping/unauthorized interaction.'),
      ('Wellfound','2026-08','RESTRICTED','RESTRICTED','ALLOWED','HUMAN_REQUIRED','BLOCKED','Avoid harvesting and excessive automated access.'),
      ('Foundit','2026-08','RESTRICTED','RESTRICTED','ALLOWED','HUMAN_REQUIRED','BLOCKED','No disruptive, abusive, or unauthorized data collection.'),
      ('SmartRecruiters','2026-08','RESTRICTED','RESTRICTED','ALLOWED','HUMAN_REQUIRED','BLOCKED','Use official interfaces/integrations where authorized.'),
      ('iCIMS','2026-08','RESTRICTED','RESTRICTED','ALLOWED','HUMAN_REQUIRED','AUTH_REQUIRED','Use authorized API access; respect AI/data-use restrictions.')
    ]
    c.executemany('INSERT OR IGNORE INTO policies VALUES (?,?,?,?,?,?,?,?)', defaults)
    c.commit(); c.close()
