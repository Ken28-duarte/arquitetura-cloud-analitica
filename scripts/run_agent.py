# run_agent.py - calls local Ollama or OpenAI fallback (simplified)
import os, sys, json, requests
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / "outputs"
OUT.mkdir(parents=True, exist_ok=True)
OLLAMA = os.getenv('OLLAMA_LOCAL_URL','http://127.0.0.1:11434')
OPENAI = os.getenv('OPENAI_API_KEY','')
def call_ollama(prompt):
    try:
        r = requests.post(f"{OLLAMA}/api/llm/mistral", json={'prompt':prompt}, timeout=30)
        return r.json()
    except Exception as e:
        print('Ollama failed:', e); return None
def call_openai(prompt):
    if not OPENAI: return None
    headers = {'Authorization':f'Bearer {OPENAI}','Content-Type':'application/json'}
    data = {'model':'gpt-4o-mini','messages':[{'role':'user','content':prompt}], 'max_tokens':800}
    r = requests.post('https://api.openai.com/v1/chat/completions', headers=headers, json=data, timeout=30)
    return r.json()
if __name__ == '__main__':
    if len(sys.argv)<2:
        print('Uso: python run_agent.py <processed_csv>')
        sys.exit(1)
    csv = sys.argv[1]
    prompt = 'Analise o arquivo: ' + csv
    res = call_ollama(prompt) or call_openai(prompt)
    out = OUT / f'ai_response_{Path(csv).stem}.json'
    out.write_text(json.dumps({'response':res}, ensure_ascii=False, indent=2))
    print(out)
