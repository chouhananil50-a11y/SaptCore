import os, sqlite3
try:
    import openai
    OPENAI=True
except:
    OPENAI=False

# Use absolute path for database file
DB = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'saptcore_memory.db'))
class ShadowCore:
    def __init__(self):
        self.db=sqlite3.connect(DB, check_same_thread=False)
        self._init()
        self.model=os.getenv('LLM_MODEL','gpt-4')
        if OPENAI and os.getenv('OPENAI_API_KEY'):
            openai.api_key=os.getenv('OPENAI_API_KEY')
    def _init(self):
        self.db.execute('CREATE TABLE IF NOT EXISTS memory(id INTEGER PRIMARY KEY, role TEXT, content TEXT)')
        self.db.commit()
    def _save(self,role,content):
        self.db.execute('INSERT INTO memory(role,content) VALUES (?,?)',(role,content))
        self.db.commit()
    def _load(self):
        cur=self.db.execute('SELECT role,content FROM memory ORDER BY id ASC')
        return cur.fetchall()
    def respond(self,prompt,task_type='general',offline=False):
        if offline or (not OPENAI) or (not os.getenv('OPENAI_API_KEY')):
            resp=f"[offline] Echo: {prompt}"
            self._save('user',prompt); self._save('ai',resp); return resp
        msgs=[]
        for r,c in self._load():
            role = 'assistant' if r=='ai' else ('user' if r=='user' else 'user')
            msgs.append({'role':role,'content':c})
        msgs.append({'role':'user','content':prompt})
        try:
            res=openai.ChatCompletion.create(model=self.model,messages=msgs,max_tokens=600)
            ans=res.choices[0].message['content']
        except Exception as e:
            ans=f"[LLM error] {e}"
        self._save('user',prompt); self._save('ai',ans)
        return ans
