from pathlib import Path
from threading import RLock
from uuid import UUID
from collections import OrderedDict
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import Literal
from .engine import run, compiled, RECORDS
app=FastAPI(title='Sahayak',version='2.0.0')
sessions=OrderedDict(); lock=RLock()
class Turn(BaseModel):
 session_id:UUID
 text:str=Field(max_length=500)
 language:Literal['en','te','hi']='en'
class Reset(BaseModel):
 session_id:UUID
@app.get('/health')
def health(): return {'status':'ok','workflow':'langgraph' if compiled is not None else 'local fallback','demo':True}
@app.post('/api/chat')
def chat(turn:Turn):
 with lock:
  key=str(turn.session_id); old=sessions.get(key,{})
  state=run({'text':turn.text,'language':turn.language,'intent':old.get('intent',''),'pending':old.get('pending','')})
  sessions[key]={'intent':state.get('intent',''),'pending':state.get('pending','')}; sessions.move_to_end(key)
  if len(sessions)>1000: sessions.popitem(last=False)
 return {k:state.get(k) for k in ('reply','language','intent','pending','result','classifier')}
@app.post('/api/reset')
def reset(req:Reset):
 with lock: sessions.pop(str(req.session_id),None)
 return {'status':'ok'}
@app.get('/api/demo/records')
def records(): return {'demo':True,'references':list(RECORDS)}
static=Path(__file__).parent/'static'
if static.is_dir(): app.mount('/',StaticFiles(directory=static,html=True),name='ui')
