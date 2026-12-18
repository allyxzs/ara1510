
import datetime
REF=datetime.date(2026,12,18)
FIELDS=["consumer","company","product","purchase_date","amount","issue","desired_resolution"]
def analyze(data):
    if not isinstance(data,dict): raise ValueError("input must be a JSON object")
    missing=[f for f in FIELDS if not str(data.get(f,"")).strip()]
    evidence=data.get("evidence") or []
    attempts=int(data.get("prior_attempts") or 0)
    score=round(100*(len(FIELDS)-len(missing))/len(FIELDS)*0.7 + min(len(evidence),3)/3*20 + (10 if attempts>0 else 0))
    deadline=REF+datetime.timedelta(days=10)
    amount=float(data.get("amount") or 0)
    letter=("\n".join([
      f"{REF.isoformat()}",
      f"To: {data.get('company','[company]')}",
      f"From: {data.get('consumer','[consumer]')}",
      f"Subject: Complaint — {data.get('product','[product]')} (purchased {data.get('purchase_date','[date]')}, amount {amount:.2f})",
      "",
      "Dear Sir or Madam,",
      f"I am writing about {data.get('product','the product')} purchased on {data.get('purchase_date','[date]')} for {amount:.2f}.",
      f"What happened: {data.get('issue','[describe the problem]')}",
      f"Previous attempts to resolve this: {attempts}.",
      ("Evidence attached: "+", ".join(map(str,evidence))+".") if evidence else "Evidence attached: none yet — attach invoice, tickets and photos.",
      f"Requested resolution: {data.get('desired_resolution','[repair, replacement or refund]')}.",
      f"Please reply in writing by {deadline.isoformat()} (10 calendar days) with a protocol number.",
      "Kind regards,", str(data.get('consumer','[consumer]'))]))
    rows=[f"Completeness score: {score}/100",
          "Missing fields: "+(", ".join(missing) if missing else "none"),
          f"Evidence items: {len(evidence)}", f"Prior attempts: {attempts}",
          f"Suggested reply deadline: {deadline.isoformat()}"]
    notes=["Keep the protocol number of every contact.","Send by a channel that proves delivery and keep copies.",
           "General information only — not legal advice; consumer rules and deadlines vary by country."]
    chart=[{"label":"completeness","value":score},{"label":"evidence x10","value":len(evidence)*10},{"label":"attempts x10","value":attempts*10}]
    return {"agente":"ara1510","reference_date":REF.isoformat(),"score":score,"missing":missing,
      "deadline":deadline.isoformat(),"letter":letter,
      "metrics":[{"label":"score /100","value":str(score)},{"label":"evidence","value":str(len(evidence))},{"label":"reply by","value":deadline.isoformat()}],
      "rows":rows,"notes":notes,"chart":chart,"input":data}
def demo_data(): return {'consumer': 'Ana Example', 'company': 'Loja Exemplo Ltd.', 'product': 'Wireless headphones X200', 'purchase_date': '2026-11-02', 'amount': 349.9, 'issue': 'The left earbud stopped working after three weeks and support closed the ticket without a repair.', 'desired_resolution': 'Repair, replacement or full refund', 'evidence': ['invoice 12345', 'ticket 7781', 'photos of the defect'], 'prior_attempts': 2}

def chart_svg(result=None):
    r=result or analyze(demo_data()); items=r["chart"]; mx=max([float(i["value"]) for i in items]+[1])
    bars=""
    for idx,i in enumerate(items):
        y=70+idx*54; wdt=int(520*float(i["value"])/mx)
        bars+=f'<text x="24" y="{y+22}" font-family="sans-serif" font-size="15" fill="#f4f7fb">{i["label"]}</text>'
        bars+=f'<rect x="210" y="{y}" width="{wdt}" height="30" rx="8" fill="#facc15"/>'
        bars+=f'<text x="{222+wdt}" y="{y+22}" font-family="sans-serif" font-size="15" fill="#a7b3c4">{i["value"]}</text>'
    h=90+len(items)*54
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 {h}"><rect width="820" height="{h}" rx="24" fill="#0b0f17"/><text x="24" y="42" font-family="sans-serif" font-size="22" font-weight="bold" fill="#f4f7fb">ARA 1510 — Consumer Complaint Builder</text>{bars}</svg>\n'
