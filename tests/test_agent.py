
import json,os,re,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from complaint_builder.core import analyze,demo_data,chart_svg
from complaint_builder.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class T(unittest.TestCase):
    def test_letter_and_score(self):
        r=analyze(demo_data()); self.assertGreaterEqual(r["score"],80); self.assertIn("Loja Exemplo",r["letter"]); self.assertEqual(r["missing"],[])
    def test_missing_fields_lower_score(self):
        r=analyze({"consumer":"Ana"}); self.assertLess(r["score"],50); self.assertIn("company",r["missing"])

    def test_demo_deterministic(self): self.assertEqual(analyze(demo_data()),analyze(demo_data()))
    def test_chart_deterministic(self): self.assertEqual(chart_svg(),chart_svg()); self.assertIn("<svg",chart_svg())
    def test_i18n_three_languages(self):
        m=re.search(r"const I18N=(\{.*?\});let lang",PAGE,re.S); self.assertIsNotNone(m)
        d=json.loads(m.group(1)); self.assertEqual(sorted(d),["en","es","pt"])
        self.assertEqual(set(d["en"]),set(d["pt"])); self.assertEqual(set(d["en"]),set(d["es"]))
        self.assertIn('data-lang="pt"',PAGE); self.assertIn("localStorage",PAGE); self.assertIn('lang="en"',PAGE)
    def test_readmes_linked(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            t=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ["README.md","README.pt-BR.md","README.es.md"]: self.assertIn(other,t)
            self.assertIn("assets/demo.gif",t)
if __name__=="__main__": unittest.main()
