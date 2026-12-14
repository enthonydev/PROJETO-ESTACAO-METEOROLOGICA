import os, time, subprocess, sys
from pathlib import Path
import psycopg
url = os.environ['DATABASE_URL']
for attempt in range(30):
    try:
        with psycopg.connect(url) as conn:
            conn.execute('SELECT pg_advisory_xact_lock(172023)')
            if conn.execute("SELECT to_regclass('public.stations')").fetchone()[0] is None:
                conn.execute(Path('/app/database/migrations/001_schema_inicial.sql').read_text())
            conn.execute(Path('/app/database/migrations/002_digital.sql').read_text())
        break
    except psycopg.OperationalError:
        if attempt == 29: raise
        time.sleep(2)
subprocess.Popen([sys.executable, '-m', 'app.workers.mqtt_consumer'])
os.execv(sys.executable,[sys.executable,'-m','uvicorn','app.main:app','--host','0.0.0.0','--port',os.getenv('PORT','8080')])
