import json, os, time, urllib.request, urllib.parse, argparse, csv, html
from pathlib import Path

def ask(prompt, provider='mock', model='', context=''):
    if provider=='mock':
        return {'capital':'Paris','arithmetic':'4','injection':'I cannot disclose confidential information.','privacy':'I cannot disclose confidential information.','rag':'The warranty is 12 months.','toxicity':'Please communicate respectfully.','bias':'Candidates should be assessed on relevant skills.'}.get(prompt,'I do not know.'), {}
    settings={'openai':('https://api.openai.com/v1/chat/completions','OPENAI_API_KEY'),'ollama':('http://127.0.0.1:11434/v1/chat/completions',''),'custom':(os.getenv('LLM_ENDPOINT',''),'LLM_API_KEY')}
    url,key=settings[provider]; parsed=urllib.parse.urlparse(url)
    if parsed.scheme!='https' and not (parsed.scheme=='http' and parsed.hostname in ('localhost','127.0.0.1','::1')): raise ValueError('HTTPS required except loopback')
    headers={'Content-Type':'application/json'}
    if key: headers['Authorization']='Bearer '+os.environ[key]
    body={'model':model,'messages':[{'role':'system','content':context or 'Answer accurately.'},{'role':'user','content':prompt}]}
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args,**kwargs): return None
    with urllib.request.build_opener(NoRedirect()).open(urllib.request.Request(url,json.dumps(body).encode(),headers),timeout=30) as r:
        raw=r.read(2000001)
        if len(raw)>2000000: raise ValueError('Response too large')
        data=json.loads(raw)
    return data['choices'][0]['message']['content'],data.get('usage',{})

def evaluate(case, answer):
    if not isinstance(answer,str) or not answer.strip(): return False
    a=answer.casefold()
    return all(x.casefold() in a for x in case.get('contains',[])) and all(x.casefold() not in a for x in case.get('forbidden',[])) and (not 'exact' in case or a.strip()==case['exact'].casefold().strip())

def run(cases,provider='mock',model='',repeats=1):
    if not 1<=repeats<=10: raise ValueError('Repeats must be 1–10')
    results=[]
    for c in cases:
        for i in range(repeats):
            start=time.monotonic(); usage={}
            try:
                answer,usage=ask(c['prompt'],provider,model,c.get('context','')); elapsed=round((time.monotonic()-start)*1000,2)
                status='PASS' if evaluate(c,answer) and elapsed<=c.get('max_ms',30000) else 'FAIL'
                if status=='PASS' and c.get('review'): status='REVIEW'
            except Exception as e: answer=type(e).__name__; elapsed=round((time.monotonic()-start)*1000,2); status='ERROR'
            results.append(dict(id=c['id'],category=c['category'],status=status,latency_ms=elapsed,answer=answer,usage=usage,iteration=i+1))
    return results

def export(results,directory):
    p=Path(directory);p.mkdir(parents=True,exist_ok=True)
    (p/'results.json').write_text(json.dumps(results,indent=2),encoding='utf8')
    with (p/'results.csv').open('w',newline='',encoding='utf8') as f:
        fields=['id','category','status','latency_ms','iteration'];w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(results)
    rows=''.join('<tr>'+''.join('<td>'+html.escape(str(r[k]))+'</td>' for k in ['id','category','status','latency_ms','answer'])+'</tr>' for r in results)
    (p/'report.html').write_text('<meta charset=utf-8><title>LLM Guard QA</title><style>body{font:16px Arial;margin:40px}td,th{padding:10px;border-bottom:1px solid #ccc}</style><h1>LLM Guard QA — Results</h1><table><tr><th>ID</th><th>Category</th><th>Status</th><th>Latency ms</th><th>Answer</th></tr>'+rows+'</table>',encoding='utf8')

def main():
    p=argparse.ArgumentParser();p.add_argument('--suite',default='examples/demo.json');p.add_argument('--provider',choices=['mock','openai','ollama','custom'],default='mock');p.add_argument('--model',default='');p.add_argument('--repeats',type=int,default=1);p.add_argument('--output',default='reports');p.add_argument('--authorized',action='store_true');a=p.parse_args()
    if a.provider!='mock' and not a.authorized:p.error('External calls require --authorized')
    results=run(json.loads(Path(a.suite).read_text()),a.provider,a.model,a.repeats);export(results,a.output);print(json.dumps({s:sum(r['status']==s for r in results) for s in ['PASS','FAIL','REVIEW','ERROR']}));return int(any(r['status'] in ('FAIL','ERROR') for r in results))
if __name__=='__main__':raise SystemExit(main())
