# ARA 1510 — Consumer Complaint Builder

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1510 logo">

> Turn purchase facts into a clear, dated complaint letter with a completeness score and evidence checklist.

## What it does

**Consumer Complaint Builder** (Python, local-first) — builds a structured consumer complaint letter. UI metaphor: *complaint envelope desk*, accent `#facc15`, dark premium glass dashboard. The web interface is complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and the preference saved in `localStorage`.

## Screenshot

![print](assets/print.png)

## Deterministic demo

```bash
./bin/ara1510 demo
./bin/ara1510 build exemplo/caso.json
```

```text
{
  "agente": "ara1510",
  "reference_date": "2026-12-18",
  "score": 100,
  "missing": [],
  "deadline": "2026-12-28",
  "letter": "2026-12-18\nTo: Loja Exemplo Ltd.\nFrom: Ana Example\nSubject: Complaint — Wireless headphones X200 (purchased 2026-11-02, amount 349.90)\n\nDear Sir or Madam,\nI am writing about Wireless headphones X200 purchased on 2026-11-02 for 349.90.\nWhat happened: The left earbud stopped working after three weeks and support closed the ticket without a repair.\nPrevious attempts to resolve this: 2.\nEvidence attached: invoice 12345, ticket 7781, photos of the defect.\nRequested resolution: Repair, replacement or full refund.\nPlease reply in writing by 2026-12-28 (10 calendar days) with a protocol number.\nKind regards,\nAna Example",
  "metrics": [
    {
      "label": "score /100",
      "value": "100"
    },
    {
      "label": "evidence",
      "value": "3"
    },
    {
      "label": "reply by",
      "value": "2026-12-28"
    }
  ],
  "rows": [
    "Completeness score: 100/100",
    "Missing fields: none",
    "Evidence items: 3",
    "Prior attempts: 2",
    "Suggested reply deadline: 2026-12-28"
  ],
  "notes": [
    "Keep the protocol number of every contact.",
    "Send by a channel that proves delivery and keep copies.",
    "General information only — not legal advice; consumer rules and deadlines vary by country."
  ],
  "chart": [
    {
   
…
```

## Chart

![chart](assets/grafico.svg)

## Run it

```bash
./bin/ara1510 serve          # http://127.0.0.1:15100
./bin/ara1510 --version
make check
```

## Local API

- `GET /api/health` → `{"ok":true,"agente":"ara1510","porta":15100}`
- `GET /api/demo` → deterministic demo result (reference date 2026-12-18, fictional data)
- `POST /api/build` → JSON body like `exemplo/caso.json`

## Tests

```bash
make check   # tests + demo + chart diff + example command, in a clean copy too
```

Tests cover the domain core, the three interface languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacy

Runs only on `127.0.0.1`, standard library only, zero dependencies, no account, no telemetry and no external network calls. Your JSON stays on your machine.

## Honest limits

Honest limit: general information and organization only — not legal advice and no substitute for a lawyer, consumer-protection body, bank ombudsman or official authority. Rules and deadlines vary by country and contract; verify before acting.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
