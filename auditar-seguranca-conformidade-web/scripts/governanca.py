"""Valida somente relatórios sanitizados; não executa código do alvo."""
import argparse, collections, hashlib, html, json, pathlib, sys
from jsonschema import Draft202012Validator
ROOT=pathlib.Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/'references/registro.schema.json').read_text())
def load(p):
    return json.loads(pathlib.Path(p).read_text(encoding='utf-8'))
def evaluate(r):
    Draft202012Validator(SCHEMA).validate(r)
    c={x['id']:x for x in r['controles']}; a={x['id']:x for x in r['achados']}
    if len(a)!=len(r['achados']): raise ValueError('IDs de achados duplicados')
    for x in c.values():
        if x['status'] in ('Atendido','Parcial','Ausente') and not x.get('evidencia','').strip(): raise ValueError('Evidência obrigatória')
        links=set(x.get('achados',[]))
        if links!={k for k,v in a.items() if x['id'] in v['controles']}: raise ValueError('Vínculos de achados inconsistentes')
        if x['status'] in ('Parcial','Ausente') and not any(a[k]['severidade']!='P4' for k in links): raise ValueError('Falha sem achado de risco')
    for x in a.values():
        if x['severidade']!='P4' and not any(c[k]['status'] in ('Parcial','Ausente') for k in x['controles']): raise ValueError('Risco sem controle negativo')
    n=collections.Counter(x['status'] for x in c.values()); applicable=len(c)-n['Não se aplica']; risks=collections.Counter(x['severidade'] for x in a.values())
    critical_gap=any(c[k]['status']!='Atendido' for k in r['criticos'])
    low=any(x['confianca']=='baixa' and x['status'] in ('Atendido','Parcial','Ausente') for x in c.values())
    if risks['P0'] or risks['P1'] or r['bloqueio_explicito']: gate='NÃO LIBERAR'
    elif not applicable or critical_gap or low or not r['cobertura_suficiente']: gate='INCONCLUSIVO'
    elif risks['P2'] or risks['P3']: gate='LIBERAR CONDICIONALMENTE'
    else: gate='SEM BLOQUEIOS IDENTIFICADOS NO ESCOPO'
    if r['gate']!=gate: raise ValueError('Gate divergente: '+gate)
    return {'gate':gate,'status':dict(n),'riscos':dict(risks),'cobertura':round(100*(n['Atendido']+n['Parcial']+n['Ausente'])/applicable,2) if applicable else None,'atendimento':round(100*n['Atendido']/applicable,2) if applicable else None,'backlog':sorted(r['achados'],key=lambda x:(x['severidade'],x['id']))}
def compare(old,new):
    evaluate(old); evaluate(new)
    if any(old[k]!=new[k] for k in ('alvo','ambiente','escopo')): raise ValueError('Escopos incompatíveis')
    def key(x): return (x['componente'],x['causa'],tuple(sorted(x['controles'])))
    a={key(x):x for x in old['achados']}; b={key(x):x for x in new['achados']}
    if len(a)!=len(old['achados']) or len(b)!=len(new['achados']): raise ValueError('Identidades de risco ambíguas')
    return {'novos':[b[k]['id'] for k in sorted(b.keys()-a.keys())],'persistentes':[b[k]['id'] for k in sorted(a.keys()&b.keys())],'agravados':[b[k]['id'] for k in sorted(a.keys()&b.keys()) if b[k]['severidade']<a[k]['severidade']],'nao_revalidados':[a[k]['id'] for k in sorted(a.keys()-b.keys())]}
def main():
    p=argparse.ArgumentParser(); p.add_argument('relatorio'); p.add_argument('--anterior'); p.add_argument('--historico'); p.add_argument('--dashboard'); p.add_argument('--ci',action='store_true'); args=p.parse_args()
    try:
        r=load(args.relatorio); result=evaluate(r)
        if args.anterior: result['comparacao']=compare(load(args.anterior),r)
        if args.historico:
            folder=pathlib.Path(args.historico); folder.mkdir(parents=True,exist_ok=True); raw=json.dumps(r,sort_keys=True,ensure_ascii=False).encode(); dest=folder/(hashlib.sha256(raw).hexdigest()+'.json')
            if not dest.exists():
                with dest.open('xb') as f: f.write(raw)
        if args.dashboard:
            summary={k:v for k,v in result.items() if k!='backlog'}
            pathlib.Path(args.dashboard).write_text('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Governança</title><h1>Dashboard de auditoria</h1><p>Não representa certificação.</p><pre>'+html.escape(json.dumps(summary,ensure_ascii=False,indent=2))+'</pre></html>',encoding='utf-8')
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 2 if args.ci and result['gate']!='SEM BLOQUEIOS IDENTIFICADOS NO ESCOPO' else 0
    except Exception as e:
        print('Relatório inválido ou operação indisponível: '+type(e).__name__,file=sys.stderr); return 1
if __name__=='__main__': sys.exit(main())
