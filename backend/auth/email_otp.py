import random, time, sqlite3, os
# Use absolute path for database file
DB = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'saptcore_otps.db'))
def _init():
    c=sqlite3.connect(DB)
    c.execute('CREATE TABLE IF NOT EXISTS otps(id INTEGER PRIMARY KEY, email TEXT, otp TEXT, ts REAL)')
    c.commit(); c.close()
_init()
def send_otp(email):
    otp=str(random.randint(100000,999999))
    c=sqlite3.connect(DB); c.execute('INSERT INTO otps(email,otp,ts) VALUES (?,?,?)',(email,otp,time.time())); c.commit(); c.close()
    return otp
def verify_otp(email, otp, expiry=300):
    c=sqlite3.connect(DB); cur=c.cursor(); cur.execute('SELECT otp,ts FROM otps WHERE email=? ORDER BY id DESC LIMIT 1',(email,)); row=cur.fetchone(); c.close()
    if not row: return False
    if time.time()-row[1] > expiry: return False
    return row[0]==str(otp)
