#!/usr/bin/env python3
"""Read-only reference annex checker; base workbench CLI remains unchanged."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent
LOCK=ROOT/'anti_slop.lock.json'
IDS={'affectui','design-anti-slop','impeccable','ui-ux-pro-max','taste','no-slop-ui','frontend-design','no-slop-design','hallmark','emil','semi-design'}
CATEGORIES={'components','layout','review','creative','motion','system'}

class AnnexError(ValueError): pass


def require(ok,msg):
    if not ok: raise AnnexError(msg)


def safe_path(s):
    return isinstance(s,str) and bool(re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*',s)) and all(x not in ('.','..') for x in s.split('/'))


def validate(data):
    require(isinstance(data,dict) and type(data.get('schema')) is int and data['schema']==1,'invalid schema')
    require(isinstance(data.get('reviewed_at_utc'),str) and data['reviewed_at_utc'].endswith('+00:00'),'invalid timestamp')
    require(isinstance(data.get('scope'),str) and data['scope'].strip(),'missing scope')
    rows=data.get('items'); require(isinstance(rows,list) and len(rows)==11,'expected 10 references plus one system candidate')
    seen=set(); repos=set()
    for r in rows:
        require(isinstance(r,dict),'invalid row')
        for k in ('id','stage','category','repository','url','branch','commit','readme','license','license_evidence','summary_en','summary_ja','review_en','review_ja','verification'):
            require(isinstance(r.get(k),str) and r[k].strip() and all(ord(c)>=32 for c in r[k]),f'invalid {k}')
        rid=r['id']; repo=r['repository']; require(rid in IDS and rid not in seen and r['category'] in CATEGORIES,'invalid/duplicate source ID')
        require((rid=='semi-design')==(r['category']=='system'),'Semi Design must remain in separate system category')
        require(safe_path(repo) and len(repo.split('/'))==2 and repo.lower() not in repos and r['url']=='https://github.com/'+repo,'invalid repository')
        require(re.fullmatch('[0-9a-f]{40}',r['commit']) and safe_path(r['readme']) and safe_path(r['license_evidence']),'invalid source ref')
        inspected=r.get('inspected_paths'); skills=r.get('skill_paths')
        require(isinstance(inspected,list) and bool(inspected) and all(safe_path(x) for x in inspected) and len(inspected)==len(set(inspected)),'invalid inspected paths')
        require(isinstance(skills,list) and bool(skills) and all(isinstance(x,str) and x.endswith('SKILL.md') and x in inspected for x in skills) and len(skills)==len(set(skills)),'invalid skill refs')
        require(r['license_evidence']==r['readme'] or r['license_evidence'] in inspected,'license evidence not inspected')
        require(type(r.get('archived')) is bool and r['verification']=='metadata-pinned-source-review-only','invalid verification claim')
        require(r.get('github_license') is None or isinstance(r['github_license'],str),'invalid metadata license')
        seen.add(rid); repos.add(repo.lower())
    return data


def plan(data,category,system):
    require(category in CATEGORIES and system in ('existing','semi-comparison'),'unknown choice')
    require((category=='system')==(system=='semi-comparison'),'Semi comparison requires system category and explicit comparison mode')
    rows=[r for r in data['items'] if r['category']==category]
    return {'mode':'reference-review-only','system':system,'system_policy':'Retain one existing design system; comparison does not replace or merge tokens/components.', 'candidates':[{'id':r['id'],'source':r['url']+'/blob/'+r['commit']+'/'+r['skill_paths'][0],'review':r['review_en'],'status':'unexecuted'} for r in rows], 'gates':['Baseline exact existing screens and behaviors','Review one targeted candidate','Actual screenshots at supported widths/themes','Keyboard/focus/labels/contrast and reduced motion','Loading/error/cancel/restart state recovery','Comparable performance and functional regression tests','Independent human acceptance; no release action']}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest='cmd',required=True); sub.add_parser('validate'); sub.add_parser('sources'); a=sub.add_parser('plan'); a.add_argument('--category',choices=sorted(CATEGORIES),required=True); a.add_argument('--system',choices=['existing','semi-comparison'],default='existing'); args=parser.parse_args(argv)
    try:
        d=validate(json.loads(LOCK.read_text(encoding='utf8')))
        if args.cmd=='validate': print('PASS: 10 design reference records + 1 separate design-system comparison; metadata only.'); return 0
        result=d if args.cmd=='sources' else plan(d,args.category,args.system)
        print(json.dumps(result,ensure_ascii=False,indent=2)); return 0
    except (OSError,ValueError,KeyError,TypeError) as e: print(f'Annex error: {e}',file=sys.stderr); return 2

if __name__=='__main__': raise SystemExit(main())
