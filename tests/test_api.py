from uuid import uuid4
from fastapi.testclient import TestClient
from backend.main import app
from backend import engine
client=TestClient(app)
def turn(text,session=None,language='en'):
 return client.post('/api/chat',json={'session_id':str(session or uuid4()),'text':text,'language':language}).json()
def test_payment():
 s=uuid4(); assert turn('farmer payment',s)['intent']=='farmer'; assert turn('F 101',s)['pending']=='F101'; assert turn('yes',s)['result']['status']=='paid'
def test_pension():
 s=uuid4(); assert turn('Na pension status check cheyyi',s,'te')['intent']=='pension'; assert turn('P102',s,'te')['pending']=='P102'; assert turn('అవును',s,'te')['result']['status']=='pending'
def test_hindi():
 s=uuid4(); assert turn('किसान भुगतान',s)['language']=='hi'; assert turn('F१०२',s,'hi')['pending']=='F102'; assert turn('हाँ',s,'hi')['result']['status']=='pending'
def test_scheme():
 s=uuid4(); turn('scheme eligibility',s); assert turn('65',s)['result']['criterion_met']; assert not turn('45',s)['result']['criterion_met']; assert turn('999',s)['result'] is None
def test_correction():
 s=uuid4(); turn('F101',s); assert turn('no',s)['pending']==''; turn('F102',s); assert turn('yes',s)['result']['reference']=='F102'
def test_invalid():
 s=uuid4(); turn('F999',s); assert turn('yes',s)['result'] is None
def test_cross_service():
 s=uuid4(); turn('pension',s); assert turn('F101',s)['pending']==''; assert turn('yes',s)['result'] is None
def test_isolation():
 s=uuid4(); turn('F101',s); assert turn('yes')['result'] is None; assert turn('yes',s)['result']['status']=='paid'
def test_privacy():
 assert 'personal' in turn('my aadhaar 1234 5678 9012')['reply']; assert turn('OTP 123456')['result'] is None
def test_failure(monkeypatch):
 monkeypatch.setenv('DEMO_API_FAILURE','true'); s=uuid4();turn('F101',s); a=turn('yes',s);assert a['result'] is None and 'unavailable' in a['reply']
def test_reset():
 s=uuid4();turn('F101',s);client.post('/api/reset',json={'session_id':str(s)});assert turn('yes',s)['result'] is None
def test_input_validation():
 assert client.post('/api/chat',json={'session_id':'bad','text':'hi'}).status_code==422
 assert client.post('/api/chat',json={'session_id':str(uuid4()),'text':'x'*501}).status_code==422
def test_gemini_failure(monkeypatch):
 monkeypatch.setenv('ENABLE_GEMINI','true');monkeypatch.setenv('GEMINI_API_KEY','fake');
 def fail(*a,**kw): raise engine.httpx.ConnectError('offline')
 monkeypatch.setattr(engine.httpx,'post',fail); assert turn('unrecognized request')['intent']==''
def test_health(): assert client.get('/health').json()['status']=='ok'
def test_ambiguous_reference():
 s=uuid4();assert turn('farmer F101 F102',s)['pending']==''
def test_unrecognized_confirmation():
 s=uuid4();turn('F101',s);assert turn('maybe',s)['pending']=='F101';assert turn('yes',s)['result']['status']=='paid'
def test_static():
 assert client.get('/').status_code==200
 assert 'Sahayak' in client.get('/').text
 assert client.get('/offline.js').status_code==200
def test_model_cannot_supply_status(monkeypatch):
 monkeypatch.setattr(engine,'gemini_intent',lambda text:'farmer'); s=uuid4(); a=turn('something obscure',s);assert a['result'] is None and a['classifier']=='gemini';turn('F101',s);assert turn('yes',s)['result']['amount']==6000
def test_privacy_preserves_no_lookup():
 s=uuid4();turn('F101',s);assert turn('OTP 123456',s)['result'] is None
