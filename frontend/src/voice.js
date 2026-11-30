export const locales={en:'en-IN',te:'te-IN',hi:'hi-IN'};
export function selectVoice(voices,lang){return voices.find(v=>v.lang.toLowerCase()===locales[lang].toLowerCase())||voices.find(v=>v.lang.toLowerCase().startsWith(lang+'-'))||null;}
export function normalizeTranscript(text){return text.trim().replace(/\s+/g,' ');}
export function recognitionMessage(error){return ({'not-allowed':'Microphone permission denied. Allow access or use dictation/text.','no-speech':'No clear speech detected. Try again in a quieter place.','audio-capture':'No microphone detected. Use Wispr Flow or text.','network':'Speech service unavailable. Try dictation or text.'})[error]||'Speech recognition interrupted. Please retry.';}
