"""Read-only bibliographic audit; never modifies the Lattes baseline."""
import os,json,re,urllib.request,urllib.parse,datetime,concurrent.futures
from pathlib import Path
ROOT=Path(__file__).resolve().parent
ORCID='0000-0002-3608-0503'
def doi(v):
    return re.sub(r'^(https?://(dx\.)?doi\.org/|doi:\s*)','',str(v or '').strip(),flags=re.I).lower()
def get(url,headers=None):
    return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'WegFavaMemorial/1.0', 'Accept':'application/json',**(headers or {})}),timeout=20))
def audit(base,external):
    known={doi(x.get('doi')) for x in base if x.get('doi')}; seen=set(); out=[]
    for x in external:
        d=doi(x.get('doi')); key=d or (x.get('title','').casefold(),str(x.get('year','')))
        if not x.get('title') or key in seen: continue
        seen.add(key);out.append({**x,'doi':d,'status':'doi_match' if d and d in known else 'review_required'})
    return out
def run():
    base=json.loads((ROOT/'publicacoes.json').read_text()); external=[]; errors={}; metrics={}; checks=[]
    try:
        h={'Accept':'application/vnd.orcid+json'}
        if os.getenv('ORCID_TOKEN'): h['Authorization']='Bearer '+os.environ['ORCID_TOKEN']
        data=get(f'https://pub.orcid.org/v3.0/{ORCID}/works',h)
        for group in data.get('group',[]):
            for w in group.get('work-summary',[]):
                ids=w.get('external-ids',{}).get('external-id',[]); d=next((i['external-id-value'] for i in ids if i.get('external-id-type')=='doi' and i.get('external-id-relationship')=='self'),'')
                external.append(dict(source='ORCID',title=(w.get('title') or {}).get('title',{}).get('value',''),year=(((w.get('publication-date') or {}).get('year') or {}).get('value','')),doi=d))
    except Exception as e: errors['ORCID']=type(e).__name__+': '+str(e)
    try:
        key=os.getenv('OPENALEX_API_KEY',''); args={'api_key':key} if key else {}
        a=get('https://api.openalex.org/authors/https://orcid.org/'+ORCID+'?'+urllib.parse.urlencode(args)); metrics['OpenAlex']={k:a.get(k) for k in ['id','works_count','cited_by_count','summary_stats']}
        cursor='*'
        while cursor:
            q={**args,'filter':'author.id:'+a['id'].split('/')[-1],'per_page':100,'cursor':cursor}
            data=get('https://api.openalex.org/works?'+urllib.parse.urlencode(q))
            for w in data['results']: external.append(dict(source='OpenAlex',title=w.get('title'),year=w.get('publication_year'),doi=w.get('doi'),id=w.get('id')))
            cursor=data.get('meta',{}).get('next_cursor') if data['results'] else None
    except Exception as e: errors['OpenAlex']=type(e).__name__+': '+str(e)
    def check(d):
        try:
            m=get('https://api.crossref.org/works/'+urllib.parse.quote(d,safe=''))['message'];return dict(doi=d,status='resolved',title=(m.get('title') or [''])[0])
        except Exception as e:return dict(doi=d,status='unverified',error=str(e))
    for d in sorted({doi(x.get('doi')) for x in base if x.get('doi')}): checks.append(check(d))
    report=dict(generated_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline_count=len(base),external=audit(base,external),crossref=checks,metrics=metrics,errors=errors)
    (ROOT/'relatorio-integracao.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print('Report saved; baseline unchanged.')
if __name__=='__main__':run()
