#!/usr/bin/env python3
"""Offline UI quality plan and receipt shape checker. Never launches a browser."""
import argparse
import json
from pathlib import Path
import re
import sys
ROOT=Path(__file__).resolve().parent
IDS=('ui','motion','studio')
PROFILES={'ui-review':('ui','studio'),'motion-review':('motion','studio'),'full-review':IDS}
GATES={
 'baseline':'Capture approved UI, build revision, browser version, viewport/theme, route and intended behavior before changes.',
 'design':'Inspect spacing/typography/color tokens, labels, hierarchy, aligned controls and existing functionality; one design system per product.',
 'responsive':'Review actual screenshots and overflow at desktop and narrow widths; test dialogs, long labels, empty/error states.',
 'keyboard':'Check Tab/Shift+Tab, visible focus, Escape, restoration, labels and no keyboard trap; record sequences.',
 'motion':'Check feedback intent, start/end state, timing, interruption/cancel and rapid repeated inputs in a real browser.',
 'reduced-motion':'Set prefers-reduced-motion: reduce; remove nonessential spatial/repeating motion while preserving feedback, focus, readability and operation.',
 'recovery':'Observe loading, error, cancel, retry, back navigation and restart; no hidden loss of work.',
 'performance':'Record target browser/device, frame duration or layout/paint measures and latency; compare fixed baseline and agreed budget.',
 'release':'Record real build/test/export logs and visual acceptance on target platform. Distinguish fixtures/mocks from live model/API/GPU. Human approval required.'}
class ReviewError(ValueError):pass

def require(ok,msg):
    if not ok:raise ReviewError(msg)

def safe_path(s):return isinstance(s,str) and re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*',s) and not any(p in ('.','..') for p in s.split('/'))

def validate(data):
    require(isinstance(data,dict) and data.get('schema')==1,'invalid schema')
    rows=data.get('items');require(isinstance(rows,list) and len(rows)==3,'expected 3 records')
    seen=set();repos=set()
    for r in rows:
        require(isinstance(r,dict) and isinstance(r.get('id'),str) and r['id'] in IDS and r['id'] not in seen,'invalid/duplicate ID');seen.add(r['id'])
        repo=r.get('repo');require(safe_path(repo) and repo.count('/')==1 and repo.lower() not in repos,'invalid repo');repos.add(repo.lower())
        require(r.get('url')=='https://github.com/'+repo,'invalid URL')
        require(isinstance(r.get('commit'),str) and re.fullmatch('[0-9a-f]{40}',r['commit']),'invalid commit')
        require(safe_path(r.get('readme')) and isinstance(r.get('supplementary_sources'),list) and all(safe_path(x) for x in r['supplementary_sources']),'invalid path')
        require(r.get('verification')=='metadata-source-review-only','invalid evidence claim')
        rel=r.get('release')
        if rel is not None:
            require(isinstance(rel,dict) and safe_path(rel.get('tag')) and rel.get('url')==r['url']+'/releases/tag/'+rel['tag'] and rel.get('prerelease') is False,'invalid stable release')
            require(isinstance(rel.get('commit'),str) and re.fullmatch('[0-9a-f]{40}',rel['commit']),'invalid release SHA')
        for k in ('summary_en','summary_ja','runtime_en','runtime_ja','review_en','review_ja'):
            require(isinstance(r.get(k),str) and r[k].strip(),'missing '+k)
    return data

def load():return validate(json.loads((ROOT/'sources.lock.json').read_text(encoding='utf-8')))

def plan(data,profile):
    require(profile in PROFILES,'invalid profile')
    return {'profile':profile,'mode':'review-only','components':[{'id':r['id'],'reference':r['url']+'/blob/'+r['commit']+'/'+r['readme'],'release_candidate':r['release'],'review_ja':r['review_ja'],'state':'unexecuted'} for r in data['items'] if r['id'] in PROFILES[profile]],'gates':[{'id':k,'description':v,'state':'pending'} for k,v in GATES.items()]}

def receipt_template(profile):
    require(profile in PROFILES,'invalid profile')
    return {'schema':1,'profile':profile,'target_revision':'','platform':'','browser_version':'','viewport':'','theme':'','evidence_kind':'actual-observation-required','gates':[{'id':k,'status':'pending','evidence':[],'note':''} for k in GATES]}

def check(receipt):
    require(isinstance(receipt,dict) and receipt.get('schema')==1 and receipt.get('profile') in PROFILES and receipt.get('evidence_kind')=='actual-observation-required','invalid receipt')
    run_fields=('target_revision','platform','browser_version','viewport','theme')
    missing_fields=[k for k in run_fields if not isinstance(receipt.get(k),str) or not receipt[k].strip()]
    rows=receipt.get('gates');require(isinstance(rows,list),'gates missing')
    seen=set();incomplete=[]
    for r in rows:
        require(isinstance(r,dict) and isinstance(r.get('id'),str) and r['id'] in GATES and r['id'] not in seen,'unknown/duplicate gate');seen.add(r['id'])
        require(r.get('status') in ('pending','fail','observed'),'invalid status')
        refs=r.get('evidence');note=r.get('note');require(isinstance(refs,list) and all(isinstance(x,str) and bool(x.strip()) for x in refs) and isinstance(note,str),'invalid evidence structure')
        if r['status']!='observed' or not refs or not note.strip():incomplete.append(r['id'])
    incomplete.extend(k for k in GATES if k not in seen)
    return {'state':'incomplete-or-failed' if incomplete or missing_fields else 'receipt-fields-complete','missing_fields':missing_fields,'blocked_gates':incomplete,'warning':'Receipt structure only. References, screenshots, accessibility, performance and actual browser/app behavior are not verified. Not a release approval.'}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('validate');sub.add_parser('sources')
    for name in ('plan','template'):
        q=sub.add_parser(name);q.add_argument('--profile',required=True,choices=PROFILES)
    q=sub.add_parser('check');q.add_argument('receipt',type=Path)
    a=p.parse_args(argv)
    try:
        data=load()
        if a.cmd=='validate':print('PASS: 3 pinned source records; metadata only.');return 0
        if a.cmd=='sources':out=data
        elif a.cmd=='plan':out=plan(data,a.profile)
        elif a.cmd=='template':out=receipt_template(a.profile)
        else:out=check(json.loads(a.receipt.read_text(encoding='utf-8')))
        print(json.dumps(out,ensure_ascii=False,indent=2))
        return 1 if a.cmd=='check' and out['state']!='receipt-fields-complete' else 0
    except (OSError,ValueError,TypeError,KeyError) as e:print(f'Review error: {e}',file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
