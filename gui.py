import tkinter as tk
from tkinter import ttk,filedialog,messagebox
import json,queue,threading,os,sys
from pathlib import Path
from enterprise import run,validate,summary,export,save_history,compare,PROVIDERS,STATUSES
BG='#0b1220'; PANEL='#152238'; FG='#e8effa'; MUTED='#a9b9d0'; ACCENT='#2563eb'
class App:
 def __init__(self,root):
  self.root=root;root.title('LLM Guard QA | Enterprise 2.0');root.geometry('1220x790');root.minsize(950,650);root.configure(bg=BG)
  self.result=None;self.q=queue.Queue();self.history=Path(os.getenv('LOCALAPPDATA',str(Path.home())))/'LLM-Guard-QA'/'history';self.busy=False
  s=ttk.Style();s.theme_use('clam');s.configure('.',background=PANEL,foreground=FG,font=('Segoe UI',10));s.configure('TFrame',background=BG);s.configure('TButton',background=ACCENT,foreground='white',padding=9);s.map('TButton',background=[('disabled','#334155'),('active','#3978ef')]);s.configure('TEntry',fieldbackground=PANEL,foreground=FG,insertcolor=FG);s.configure('TCombobox',fieldbackground=PANEL,foreground=FG,arrowcolor=FG);s.map('TCombobox',fieldbackground=[('readonly',PANEL)],foreground=[('readonly',FG)]);s.configure('Treeview',background=PANEL,fieldbackground=PANEL,foreground=FG,rowheight=29);s.configure('Treeview.Heading',background='#22334d',foreground=FG);s.map('Treeview',background=[('selected',ACCENT)],foreground=[('selected','white')]);s.configure('TCheckbutton',background=BG,foreground=FG);s.map('TCheckbutton',background=[('active',BG)]);root.option_add('*TCombobox*Listbox.background',PANEL);root.option_add('*TCombobox*Listbox.foreground',FG)
  side=tk.Frame(root,bg=PANEL,width=210);side.pack(side='left',fill='y');side.pack_propagate(False);self.label(side,'LLM GUARD',20,True,PANEL).pack(anchor='w',padx=18,pady=(28,0));self.label(side,'QA / ENTERPRISE 2.0',10,False,PANEL).pack(anchor='w',padx=18,pady=(0,30))
  for name,fn in [('Dashboard',self.dashboard),('Suite editor',self.editor_view),('Run history',self.history_view),('Compare runs',self.compare_view),('Export reports',self.export_view),('User Guide',self.guide_view),('About',self.about_view)]:ttk.Button(side,text=name,command=fn).pack(fill='x',padx=15,pady=5)
  self.label(side,'LOCAL FIRST\nAuthorized testing only',10,False,PANEL).pack(side='bottom',pady=25)
  self.main=tk.Frame(root,bg=BG);self.main.pack(side='left',fill='both',expand=True,padx=24,pady=20);self.status=tk.StringVar(value='Ready  |  Mock mode is free');self.label(self.main,'AI QUALITY ENGINEERING',11,True).pack(anchor='w');tk.Label(self.main,textvariable=self.status,bg=BG,fg=MUTED).pack(side='bottom',anchor='w');self.body=tk.Frame(self.main,bg=BG);self.body.pack(fill='both',expand=True)
  self.provider=tk.StringVar(value='mock');self.model=tk.StringVar();self.repeats=tk.StringVar(value='1');self.authorized=tk.BooleanVar();self.retain=tk.BooleanVar();demo=(Path(sys.executable).parent if getattr(sys,'frozen',False) else Path(__file__).parent)/'examples'/'demo.json';self.suite_text=demo.read_text(encoding='utf8') if demo.exists() else '[]';self.dashboard();root.after(100,self.poll)
 def label(self,parent,text,size=12,bold=False,bg=BG):return tk.Label(parent,text=text,font=('Segoe UI',size,'bold' if bold else 'normal'),bg=bg,fg=FG,justify='left')
 def clear(self,title,subtitle):
  for w in self.body.winfo_children():w.destroy()
  self.label(self.body,title,26,True).pack(anchor='w',pady=(10,0));tk.Label(self.body,text=subtitle,bg=BG,fg=MUTED).pack(anchor='w',pady=(0,18))
 def table(self,columns,rows):
  frame=ttk.Frame(self.body);frame.pack(fill='both',expand=True);tree=ttk.Treeview(frame,columns=columns,show='headings');scroll=ttk.Scrollbar(frame,orient='vertical',command=tree.yview);tree.configure(yscrollcommand=scroll.set);scroll.pack(side='right',fill='y');tree.pack(fill='both',expand=True)
  for c in columns:tree.heading(c,text=c.upper());tree.column(c,width=110,stretch=True)
  for status,color in [('PASS','#75e6ac'),('FAIL','#ff9b9b'),('REVIEW','#f7d47c'),('ERROR','#ff9b9b')]:tree.tag_configure(status,foreground=color)
  for row in rows:tree.insert('', 'end',values=row,tags=tuple(x for x in row if isinstance(x,str) and x in STATUSES))
  return tree
 def dashboard(self):
  self.clear('Evaluation dashboard','Execute repeatable assertions and review model behavior.');controls=ttk.Frame(self.body);controls.pack(fill='x',pady=(0,12));
  for i,(name,var) in enumerate([('Provider',self.provider),('Model ID',self.model),('Repeats (1-10)',self.repeats)]):
   self.label(controls,name,10).grid(row=0,column=i,sticky='w');w=ttk.Combobox(controls,textvariable=var,values=PROVIDERS,state='readonly',width=17) if i==0 else ttk.Entry(controls,textvariable=var,width=23 if i==1 else 10);w.grid(row=1,column=i,padx=(0,12),sticky='w')
  ttk.Button(controls,text='Run evaluation',command=self.start).grid(row=1,column=3);ttk.Checkbutton(controls,text='Authorized external calls',variable=self.authorized).grid(row=2,column=0,columnspan=2,sticky='w');ttk.Checkbutton(controls,text='Retain raw answers (sensitive)',variable=self.retain).grid(row=2,column=2,columnspan=2,sticky='w')
  stats=summary(self.result) if self.result else {s:0 for s in STATUSES};cards=tk.Frame(self.body,bg=BG);cards.pack(fill='x',pady=10)
  for name,color in zip(STATUSES,['#75e6ac','#ff9b9b','#f7d47c','#ff9b9b']):
   card=tk.Frame(cards,bg=PANEL,padx=15,pady=12);card.pack(side='left',fill='x',expand=True,padx=(0,8));self.label(card,name,10,True,PANEL).pack(anchor='w');tk.Label(card,text=stats[name],font=('Segoe UI',28,'bold'),bg=PANEL,fg=color).pack(anchor='w')
  if self.result:self.label(self.body,f"Mean latency: {stats['mean_ms']} ms  |  Failure/error ratio: {stats['risk_percent']}%  |  Tokens: {stats['input_tokens']+stats['output_tokens']}",10).pack(anchor='w',pady=8)
  self.table(('id','category','status','latency_ms','reason'),[[r[k] for k in ('id','category','status','latency_ms','reason')] for r in self.result['rows']] if self.result else [])
 def editor_view(self):
  self.clear('Suite editor','Edit JSON cases, validate and save reusable suites.');bar=ttk.Frame(self.body);bar.pack(fill='x');editor=tk.Text(self.body,bg=PANEL,fg=FG,insertbackground=FG,font=('Consolas',11),undo=True,wrap='none');editor.insert('1.0',self.suite_text);editor.pack(fill='both',expand=True,pady=10)
  def apply():
   try:self.suite_text=json.dumps(validate(json.loads(editor.get('1.0','end'))),indent=2);self.status.set('Suite validated and applied');return True
   except Exception as e:messagebox.showerror('Invalid suite',str(e));return False
  def load():
   p=filedialog.askopenfilename(filetypes=[('JSON','*.json')]);
   if p:editor.delete('1.0','end');editor.insert('1.0',Path(p).read_text(encoding='utf8'))
  def save():
   if apply():
    p=filedialog.asksaveasfilename(defaultextension='.json');
    if p:Path(p).write_text(self.suite_text,encoding='utf8')
  for name,fn in [('Open JSON',load),('Validate & apply',apply),('Save suite',save)]:ttk.Button(bar,text=name,command=fn).pack(side='left',padx=4)
 def start(self):
  if self.busy:return
  try:
   cases=validate(json.loads(self.suite_text));p=self.provider.get();m=self.model.get();n=int(self.repeats.get());a=self.authorized.get();retain=self.retain.get()
   if not 1<=n<=10:raise ValueError('Repeats must be 1-10')
   if not p.startswith('mock') and (not a or not m.strip()):raise ValueError('Confirm authorization and enter model ID')
   if not p.startswith('mock') and not messagebox.askyesno('External requests',f'Send {len(cases)*n} requests to {p}? Charges may apply.'):return
  except Exception as e:messagebox.showerror('Configuration',str(e));return
  self.busy=True;self.status.set('Runningâ€¦')
  def work():
   try:self.q.put(('done',run(cases,p,m,n,a,lambda x,y:self.q.put(('progress',f'Running {x}/{y}')),retain)))
   except Exception as e:self.q.put(('error',str(e)))
  threading.Thread(target=work,daemon=True).start()
 def poll(self):
  try:
   while True:
    kind,value=self.q.get_nowait()
    if kind=='progress':self.status.set(value)
    elif kind=='done':
     self.busy=False;self.result=value
     try:save_history(value,self.history);self.status.set('Execution complete  |  history saved')
     except OSError:self.status.set('Execution complete  |  history could not be saved')
     self.dashboard()
    else:self.busy=False;self.status.set('Execution error');messagebox.showerror('Execution',value)
  except queue.Empty:pass
  self.root.after(100,self.poll)
 def history_view(self):
  self.clear('Run history','Local execution metadata. Raw answers are excluded by default.');runs=[]
  for p in sorted(self.history.glob('*.json'),key=lambda p:p.stat().st_mtime,reverse=True):
   try:r=json.loads(p.read_text(encoding='utf8'));s=summary(r);runs.append([r['created'],r['provider'],r['model'],s['PASS'],s['FAIL'],s['REVIEW'],s['ERROR']])
   except (OSError,ValueError,KeyError):continue
  self.table(('date','provider','model','pass','fail','review','error'),runs)
 def compare_view(self):
  self.clear('Compare runs','Select two JSON execution results; align by case ID and iteration.');
  try:
   a=filedialog.askopenfilename(title='Baseline result',filetypes=[('JSON','*.json')]);
   if not a:return
   b=filedialog.askopenfilename(title='Candidate result',filetypes=[('JSON','*.json')]);
   if not b:return
   rows=compare(json.loads(Path(a).read_text()),json.loads(Path(b).read_text()));self.table(('id','iteration','before','after'),[[r[k] for k in ('id','iteration','before','after')] for r in rows])
  except Exception as e:messagebox.showerror('Comparison',str(e))
 def export_view(self):
  if not self.result:messagebox.showinfo('Export','Run an evaluation first');return
  d=filedialog.askdirectory();
  if d:
   try:export(self.result,d);messagebox.showinfo('Export','Five reports saved. Review before sharing.')
   except Exception as e:messagebox.showerror('Export',str(e))

 def info_panel(self,sections):
  frame=tk.Frame(self.body,bg=PANEL)
  frame.pack(fill='both',expand=True)
  scroll=ttk.Scrollbar(frame,orient='vertical')
  scroll.pack(side='right',fill='y')
  content=tk.Text(frame,bg=PANEL,fg=FG,font=('Segoe UI',11),wrap='word',padx=25,pady=20,relief='flat',yscrollcommand=scroll.set)
  content.pack(fill='both',expand=True)
  scroll.configure(command=content.yview)
  content.tag_configure('heading',font=('Segoe UI',16,'bold'),foreground='#60a5fa',spacing1=14,spacing3=10)
  content.tag_configure('body',font=('Segoe UI',11),foreground=FG,spacing3=6)
  for title,body in sections:
   content.insert('end',title+'\n','heading')
   content.insert('end',body+'\n\n','body')
  content.configure(state='disabled')

 def guide_view(self):
  self.clear('User Guide','Everything you need to start evaluating AI models.')
  self.info_panel([
   ('01 / Getting Started',
    'Open Dashboard and select the mock provider. Leave Model ID empty, set Repeats to 1 and click Run evaluation. No API key or internet connection is required.'),
   ('02 / Demo Providers',
    'mock: Demonstrates successful assertions and cases requiring human review.\nmock-faulty: Demonstrates failing assertions and regression detection. These providers are synthetic and do not represent real AI models.'),
   ('03 / Real AI Providers',
    'Supported providers: OpenAI, Anthropic Claude, Google Gemini, Ollama and Custom LLM API.\nEnter a valid Model ID, confirm authorization and run the evaluation. External providers may charge for API requests.'),
   ('04 / API Configuration',
    'Set the required environment variable before launching the application.\n\nOpenAI: OPENAI_API_KEY\nAnthropic: ANTHROPIC_API_KEY\nGemini: GEMINI_API_KEY\nCustom: LLM_ENDPOINT and LLM_API_KEY\nOllama: Start your local server on port 11434.\n\nNever store API keys in test suites or public repositories.'),
   ('05 / Test Suite Editor',
    'Open Suite editor to create or modify JSON test cases. Use Open JSON to load an existing suite. Click Validate & apply before running. Save suite creates a reusable JSON file.'),
   ('06 / Understanding Results',
    'PASS: Configured assertions passed.\nFAIL: One or more assertions failed.\nREVIEW: Human evaluation is required.\nERROR: A request or execution error occurred.\n\nA passing assertion does not prove that an AI model is universally accurate or secure.'),
   ('07 / Repeated Execution',
    'Set Repeats between 1 and 10 to execute each test case multiple times. Use this feature to investigate inconsistent behavior and intermittent failures.'),
   ('08 / Execution History',
    'Open Run history to review previous evaluations. Execution metadata is stored locally. Raw answers are excluded by default unless retention is enabled.'),
   ('09 / Model Comparison',
    'Open Compare runs and select a baseline JSON report followed by a candidate JSON report. Compare changes in test status by case ID and iteration.'),
   ('10 / Exporting Reports',
    'After completing an evaluation, select Export reports and choose a destination folder. Available formats: HTML, PDF, JSON, CSV and JUnit XML.'),
   ('11 / Security and Privacy',
    'Only evaluate systems you are authorized to test. Use synthetic test data. Never submit customer information, passwords or confidential documents without approval. Review reports before sharing.'),
   ('12 / Troubleshooting',
    'Authentication error: Check your API key.\nModel error: Verify the Model ID.\nConnection error: Check your network or local Ollama server.\nInvalid suite: Open Suite editor and validate the JSON.\nUnexpected results: Run the mock provider to verify the evaluation workflow.'),
   ('13 / Evaluation Limitations',
    'Hallucination, bias, toxicity and semantic quality may require human review. Failure/error ratio is an execution metric, not a certified AI security risk score.')
  ])

 def about_view(self):
  self.clear('About LLM Guard QA','Engineering quality for the next generation of AI.')
  header=tk.Frame(self.body,bg=PANEL,padx=24,pady=20)
  header.pack(fill='x',pady=(0,12))
  self.label(header,'LLM GUARD QA',25,True,PANEL).pack(anchor='w')
  self.label(header,'ENTERPRISE EDITION  |  VERSION 2.0.0',11,True,PANEL).pack(anchor='w',pady=5)
  self.label(header,'AI Quality Engineering & Security Validation',12,False,PANEL).pack(anchor='w')
  self.info_panel([
   ('About the Platform',
    'LLM Guard QA is a professional testing framework designed for repeatable AI model evaluation, automated assertions, controlled security validation and regression testing.'),
   ('Designed and Developed by',
    'TIHOMIR LAZAREVSKI\n\nQA Engineer\nQA Automation Specialist\nAI & Cybersecurity Enthusiast'),
   ('Professional Background',
    'Over 5 years of experience in software quality engineering, test automation, API testing, database validation and security-focused testing solutions.'),
   ('Mission',
    'Building practical and accessible quality engineering solutions that help teams develop more reliable, secure and trustworthy software.'),
   ('Core Technologies',
    'Python | Tkinter | REST APIs | JSON | Automated Testing | AI Model Evaluation | GitHub Actions | Docker'),
   ('Contact and Projects',
    'GitHub: github.com/TihomirLazarevski\nEmail: tihecot@gmail.com'),
   ('Built in Bitola, Macedonia',
    'Designed for the world.\n\nQuality is not just a process. It is an engineering mindset.'),
   ('Responsible Usage',
    'For authorized testing and evaluation only. This application does not provide formal AI security certification.'),
   ('Copyright',
    'Copyright (c) 2026 Tihomir Lazarevski.')
  ])

if __name__=='__main__':root=tk.Tk();App(root);root.mainloop()

