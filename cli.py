import argparse,json
from pathlib import Path
from enterprise import run,export,summary,PROVIDERS

def main():
 p=argparse.ArgumentParser();p.add_argument('--suite',default='examples/demo.json');p.add_argument('--provider',choices=PROVIDERS,default='mock');p.add_argument('--model',default='');p.add_argument('--repeats',type=int,default=1);p.add_argument('--authorized',action='store_true');p.add_argument('--output',default='reports');p.add_argument('--strict-review',action='store_true');a=p.parse_args();r=run(json.loads(Path(a.suite).read_text(encoding='utf8')),a.provider,a.model,a.repeats,a.authorized);export(r,a.output);s=summary(r);print(json.dumps(s,indent=2));return int(bool(s['FAIL'] or s['ERROR'] or a.strict_review and s['REVIEW']))
if __name__=='__main__':raise SystemExit(main())
