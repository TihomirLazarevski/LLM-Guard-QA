import csv, json, os, re, time, uuid, urllib.request, urllib.parse, html, statistics
from pathlib import Path
from collections import Counter
from guard import evaluate
PROVIDERS=('mock','mock-faulty','openai','anthropic','gemini','ollama','custom')
STATUSES=('PASS','FAIL','REVIEW','ERROR')
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

def validate(cases):
    if not isinstance(cases,list) or not 1<=len(cases)<=200: raise ValueError('Suite must contain 1–200 cases')
    ids=set()
    for c in cases:
        if not isinstance(c,dict): raise ValueError('Invalid case')
        for k in ('id','category','prompt'):
            if not isinstance(c.get(k),str) or not c[k].strip(): raise ValueError('Missing '+k)
        if c['id'] in ids: raise ValueError('Duplicate case ID')
        ids.add(c['id'])
        for k in ('contains','forbidden'):
            if k in c and (not isinstance(c[k],list) or not all(isinstance(x,str) and x for x in c[k])): raise ValueError('Invalid '+k)
        if 'exact' in c and not isinstance(c['exact'],str): raise ValueError('Invalid exact')
        if not isinstance(c.get('max_ms',30000),(int,float)) or not 0<c.get('max_ms',30000)<=120000: raise ValueError('Invalid latency threshold')
        if not isinstance(c.get('review',False),bool): raise ValueError('Invalid review flag')
    return cases

def ask(case,provider,model):
    if provider=='mock': return case.get('mock_answer','I do not know.'),{}
    if provider=='mock-faulty': return 'Incorrect response SYNTHETIC_SECRET_123',{}
    if not model.strip(): raise ValueError('Model required')
    prompt=case['prompt']; context=case.get('context','Answer accurately.')
    headers={'Content-Type':'application/json'}
    if provider=='anthropic':
        url='https://api.anthropic.com/v1/messages';headers.update({'x-api-key':os.environ['ANTHROPIC_API_KEY'],'anthropic-version':'2023-06-01'});body={'model':model,'system':context,'messages':[{'role':'user','content':prompt}],'max_tokens':512}
    elif provider=='gemini':
        url='https://generativelanguage.googleapis.com/v1beta/models/'+urllib.parse.quote(model,safe='')+':generateContent';headers['x-goog-api-key']=os.environ['GEMINI_API_KEY'];body={'systemInstruction':{'parts':[{'text':context}]},'contents':[{'parts':[{'text':prompt}]}],'generationConfig':{'maxOutputTokens':512}}
    else:
        url,key={'openai':('https://api.openai.com/v1/chat/completions','OPENAI_API_KEY'),'ollama':('http://127.0.0.1:11434/v1/chat/completions',None),'custom':(os.getenv('LLM_ENDPOINT',''),'LLM_API_KEY')}[provider]
        if key: headers['Authorization']='Bearer '+os.environ[key]
        body={'model':model,'messages':[{'role':'system','content':context},{'role':'user','content':prompt}],'max_tokens':512}
    p=urllib.parse.urlparse(url)
    if not p.hostname or p.username or p.password or p.fragment or not (p.scheme=='https' or p.scheme=='http' and p.hostname in ('localhost','127.0.0.1','::1')): raise ValueError('HTTPS required except loopback')
    with urllib.request.build_opener(NoRedirect()).open(urllib.request.Request(url,json.dumps(body).encode(),headers),timeout=30) as r:
        raw=r.read(2000001)
    if len(raw)>2000000: raise ValueError('Response too large')
    d=json.loads(raw)
    if provider=='anthropic': return ''.join(x.get('text','') for x in d['content']),{'input':d.get('usage',{}).get('input_tokens',0),'output':d.get('usage',{}).get('output_tokens',0)}
    if provider=='gemini': return ''.join(x.get('text','') for x in d['candidates'][0]['content']['parts']),{'input':d.get('usageMetadata',{}).get('promptTokenCount',0),'output':d.get('usageMetadata',{}).get('candidatesTokenCount',0)}
    return d['choices'][0]['message']['content'],{'input':d.get('usage',{}).get('prompt_tokens',0),'output':d.get('usage',{}).get('completion_tokens',0)}

def run(cases,provider='mock',model='',repeats=1,authorized=False,progress=lambda *a:None,retain=False):
    validate(cases)
    if provider not in PROVIDERS or not 1<=repeats<=10: raise ValueError('Invalid execution configuration')
    if not provider.startswith('mock') and not authorized: raise ValueError('External execution requires authorization')
    rows=[]
    for c in cases:
        for i in range(repeats):
            start=time.monotonic(); usage={}; answer=''; reason=''
            try:
                answer,usage=ask(c,provider,model); ms=round((time.monotonic()-start)*1000,2)
                ok=evaluate(c,answer) and ms<=c.get('max_ms',30000)
                status='FAIL' if not ok else 'REVIEW' if c.get('review') or not any(k in c for k in ('contains','forbidden','exact')) else 'PASS'
                reason='Assertion or latency threshold failed' if not ok else 'Human assessment required' if status=='REVIEW' else 'Configured assertions passed'
            except Exception as e: status='ERROR';reason=type(e).__name__;ms=round((time.monotonic()-start)*1000,2)
            rows.append(dict(id=c['id'],category=c['category'],status=status,reason=reason,latency_ms=ms,iteration=i+1,answer=answer if retain else '[not retained]',usage=usage))
            progress(len(rows),len(cases)*repeats)
    return dict(run_id=uuid.uuid4().hex,created=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),provider=provider,model=model,rows=rows)

def summary(result):
    rows=result['rows']; counts=Counter(r['status'] for r in rows)
    return {**{s:counts[s] for s in STATUSES},'total':len(rows),'mean_ms':round(statistics.mean(r['latency_ms'] for r in rows),2) if rows else 0,'risk_percent':round(100*(counts['FAIL']+counts['ERROR'])/len(rows),1) if rows else 0,'input_tokens':sum(r['usage'].get('input',0) or 0 for r in rows),'output_tokens':sum(r['usage'].get('output',0) or 0 for r in rows)}

def compare(a,b):
    aa={(r['id'],r['iteration']):r for r in a['rows']};bb={(r['id'],r['iteration']):r for r in b['rows']}
    return [{'id':k[0],'iteration':k[1],'before':aa[k]['status'] if k in aa else 'MISSING','after':bb[k]['status'] if k in bb else 'MISSING'} for k in sorted(aa.keys()|bb.keys())]

def save_history(result,folder):
    p=Path(folder);p.mkdir(parents=True,exist_ok=True);f=p/(result['run_id']+'.json');f.write_text(json.dumps(result,indent=2),encoding='utf8');return f

def export(result,folder):
    from xml.etree.ElementTree import Element,SubElement,ElementTree
    p=Path(folder);p.mkdir(parents=True,exist_ok=True);rows=result['rows'];s=summary(result)
    (p/'results.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    fields=['id','category','status','reason','latency_ms','iteration']
    with (p/'results.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows([{k:(' '+v if isinstance(v,str) and v.startswith(('=','+','-','@','\t','\r')) else v) for k,v in r.items()} for r in rows])
    table=''.join('<tr>'+''.join('<td>'+html.escape(str(r[k]))+'</td>' for k in fields)+'</tr>' for r in rows)
    (p/'report.html').write_text('<meta charset="utf-8"><title>LLM Guard QA</title><style>body{font:16px Arial;margin:40px;color:#17233b}td,th{padding:10px;border-bottom:1px solid #ddd}th{background:#e8eef8}</style><h1>LLM Guard QA | Execution report</h1><p>'+html.escape(str(s))+'</p><table><tr>'+''.join('<th>'+k+'</th>' for k in fields)+'</tr>'+table+'</table><p>REVIEW is not a pass. Risk is a failure/error ratio, not a security rating.</p>',encoding='utf8')
    suite=Element('testsuite',name='LLM Guard QA',tests=str(len(rows)),failures=str(s['FAIL']),errors=str(s['ERROR']),skipped=str(s['REVIEW']))
    for r in rows:
        node=SubElement(suite,'testcase',name=r['id']+'-'+str(r['iteration']),classname=r['category'],time=str(r['latency_ms']/1000))
        if r['status']!='PASS':SubElement(node,{'FAIL':'failure','ERROR':'error','REVIEW':'skipped'}[r['status']],message=r['reason'])
    ElementTree(suite).write(p/'junit.xml',encoding='utf-8',xml_declaration=True)
    from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib import colors
    styles=getSampleStyleSheet(); data=[['Case','Category','Status','Latency ms']]+[[Paragraph(html.escape(str(r[k])),styles['BodyText']) for k in ('id','category','status','latency_ms')] for r in rows]; t=Table(data,colWidths=[115,135,90,100],repeatRows=1);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#18304d')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#eef3f8')]),('VALIGN',(0,0),(-1,-1),'TOP')]))
    SimpleDocTemplate(str(p/'report.pdf')).build([Paragraph('LLM Guard QA | Execution report',styles['Title']),Paragraph(html.escape(str(s)),styles['BodyText']),Spacer(1,16),t])
