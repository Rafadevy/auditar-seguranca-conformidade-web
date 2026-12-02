import unittest, sys, pathlib, copy
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
from governanca import evaluate, compare, SCHEMA

def fixture():
    ids=SCHEMA['properties']['controles']['items']['properties']['id']['enum']
    return dict(alvo='demo',ambiente='teste',escopo='demo',revisao='1',criticos=['1.1'],cobertura_suficiente=True,bloqueio_explicito=False,gate='SEM BLOQUEIOS IDENTIFICADOS NO ESCOPO',achados=[],controles=[dict(id=i,status='Atendido',justificativa='Sintético',confianca='alta',evidencia='Fixture') for i in ids])
class Tests(unittest.TestCase):
    def test_valid(self): self.assertEqual(evaluate(fixture())['cobertura'],100)
    def test_duplicate(self):
        r=fixture(); r['controles'][0]=r['controles'][1]; self.assertRaises(Exception,evaluate,r)
    def test_missing_evidence(self):
        r=fixture(); r['controles'][0].pop('evidencia'); self.assertRaises(ValueError,evaluate,r)
    def test_gate(self):
        r=fixture(); r['bloqueio_explicito']=True; self.assertRaises(ValueError,evaluate,r)
    def test_critical(self):
        r=fixture(); next(x for x in r['controles'] if x['id']=='1.1')['status']='Não verificado'; r['gate']='INCONCLUSIVO'; self.assertEqual(evaluate(r)['gate'],'INCONCLUSIVO')
    def test_scope(self):
        a=fixture(); b=fixture(); b['escopo']='outro'; self.assertRaises(ValueError,compare,a,b)
    def test_compare(self): self.assertEqual(compare(fixture(),fixture())['novos'],[])
    def test_negative_without_finding(self):
        r=fixture(); r['controles'][0]['status']='Ausente'; self.assertRaises(ValueError,evaluate,r)
if __name__=='__main__': unittest.main()
